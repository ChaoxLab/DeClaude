import json
from pathlib import Path
import tempfile
import unittest

from tools.x_review_queue import scan


class ReviewQueueTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.index = self.folder / "test.csv"
        self.index.write_text("public_post_id\nx-123\n")

    def write(self, name, ids, token=None):
        rows = [{"id": pid, "created_at": "2026-12-20T09:35:00+02:00",
                 "text": "not for publication"} for pid in ids]
        page = {"data": rows, "meta": {"result_count": len(rows), "next_token": token}}
        (self.folder / name).write_text(json.dumps(page) + "\n")

    def test_local_dedup_and_repeat(self):
        self.write("a.jsonl", ["123", "456", "456"])
        self.write("b.jsonl", ["456", "789"])
        self.assertEqual(scan(self.folder, {"789"}, self.index),
                         ([("2026-12-20T07:00Z", "456")], 0))
        self.assertEqual(scan(self.folder, {"456", "789"}, self.index), ([], 0))

    def test_partial_or_bad_files_emit_no_rows_and_can_be_retried(self):
        self.write("a.jsonl", ["456"], "more")
        self.write("b.jsonl", ["abc"])
        (self.folder / "c.jsonl").write_text("bad json")
        self.assertEqual(scan(self.folder, set(), self.index), ([], 3))
        self.write("a.jsonl", ["456"])
        self.assertEqual(scan(self.folder, set(), self.index),
                         ([("2026-12-20T07:00Z", "456")], 2))
