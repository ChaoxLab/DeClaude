"""Run from the repo root with python3 -m unittest discover -s tests."""
import itertools
import sqlite3
import tempfile
import unittest
from pathlib import Path

from tools.x_coverage import database, ingest, replay, simulation


def make_page(ids, token=None):
    return {"data": [{"id": str(i), "created_at": "2026-12-21T01:02:03+08:00",
                      "text": "discard this body", "author_id": "no-profile-here"} for i in ids],
            "meta": {"result_count": len(ids), "next_token": token}}


def clean(n):
    return (make_page(range(i+1, i+101), str(i+100) if i+100 < n else None)
            for i in range(0, n, 100))


class Coverage(unittest.TestCase):
    def test_volume_with_repeats(self):
        for n in (1000, 10000):
            con = database()
            out = ingest(con, "repeat", simulation(n))
            self.assertEqual((out["input_pages"], out["new_rows"], out["duplicates"],
                              out["unique_in_db"]), (n//100, n, n//10, 9*n//10))
            self.assertFalse(out["more_available"])
            con.close()

    def test_file_restart_and_replay(self):
        for n in (1000, 10000):
            with tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "test.db"
                con = database(path)
                partial = ingest(con, "thread", itertools.islice(clean(n), n//200))
                self.assertTrue(partial["more_available"])
                con.close()
                con = database(path)
                out = ingest(con, "thread", clean(n))
                self.assertEqual(out["pages_replayed"], n//200)
                self.assertEqual(out["added"], n//2)
                self.assertEqual(out["unique_in_db"], n)
                self.assertFalse(out["more_available"])
                self.assertEqual(ingest(con, "thread", clean(n))["new_rows"], 0)
                self.assertEqual(ingest(con, "quotes", [make_page([n, n+1])])["added"], 1)
                self.assertEqual(con.execute("select distinct hour from posts").fetchall(),
                                 [("2026-12-20T17:00Z",)])
                con.close()
                for value in (b"discard this body", b"no-profile-here"):
                    self.assertNotIn(value, path.read_bytes())

    def test_public_ids_replayed_without_network(self):
        con = database()
        self.assertEqual(ingest(con, "replay", replay())["unique_in_db"], 100)
        self.assertEqual(ingest(con, "copy", replay())["duplicates"], 100)
        con.close()

    def test_conflicting_hours_roll_back_page(self):
        con = database()
        ingest(con, "one", [make_page([1])])
        conflict = make_page([2, 1])
        conflict["data"][1]["created_at"] = "2026-12-20T19:00:01Z"
        with self.assertRaises(sqlite3.IntegrityError):
            ingest(con, "two", [conflict])
        self.assertEqual(con.execute("select count(*) from posts").fetchone()[0], 1)
        self.assertEqual(ingest(con, "two", [make_page([1, 2])])["added"], 1)
        con.close()

    def test_rejected_inputs(self):
        con = database()
        for i, response in enumerate([{"meta": {"result_count": 1}},
                                      make_page(["1.2e8"]), make_page([0]), make_page([2**64]),
                                      {"errors": [{}], **make_page([4])},
                                      {"meta": {"result_count": 1}, "data": [{"id": "5"}]}]):
            with self.assertRaises(ValueError):
                ingest(con, str(i), [response])
        self.assertEqual(con.execute("select count(*) from posts").fetchone()[0], 0)
        with self.assertRaises(ValueError):
            ingest(con, "loop", [make_page([1], "token"), make_page([2], "token")])
        with self.assertRaises(ValueError):
            ingest(con, "loop", [make_page([2], "token")])
        with self.assertRaises(ValueError):
            ingest(con, "extra", [make_page([3]), make_page([4])])
        self.assertEqual(ingest(con, "empty", [{"meta": {"result_count": 0}}])["added"], 0)
        con.close()


if __name__ == "__main__":
    unittest.main()
