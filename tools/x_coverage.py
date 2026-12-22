"""Offline coverage of authorized X search exports. No HTTP client or credentials."""
import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sqlite3

ROOT = "2134118897267728668"
QUERIES = {
    "thread": f"conversation_id:{ROOT} -is:retweet",
    "quotes": f"quotes_of_tweet_id:{ROOT} -is:retweet",
    "topic": '(Claude OR Anthropic) (pretraining OR "pre-training" OR 预训练 OR MITNC OR "MIT + NO CLAUDE") -is:retweet',
}
CSV = Path(__file__).resolve().parents[1] / "library" / "replies-2026-12-20.csv"


def database(path=":memory:"):
    con = sqlite3.connect(path)
    con.executescript("""
        CREATE TABLE IF NOT EXISTS posts(id TEXT PRIMARY KEY, hour TEXT NOT NULL);
        CREATE TRIGGER IF NOT EXISTS consistent_hour BEFORE INSERT ON posts
        WHEN EXISTS(SELECT 1 FROM posts WHERE id=NEW.id AND hour!=NEW.hour)
        BEGIN
            SELECT RAISE(ABORT, 'inconsistent UTC hour for post');
        END;
        CREATE TABLE IF NOT EXISTS pages(
            series TEXT, page INTEGER, digest TEXT, received INTEGER, added INTEGER,
            following TEXT, PRIMARY KEY(series, page));
    """)
    return con


def normalize(response):
    if not isinstance(response, dict) or response.get("errors") or response.get("error"):
        raise ValueError("invalid response or partial API error")
    data, meta = response.get("data", []), response.get("meta")
    if (not isinstance(data, list) or not isinstance(meta, dict)
            or type(meta.get("result_count")) is not int or meta["result_count"] != len(data)):
        raise ValueError("result_count mismatch")
    token = meta.get("next_token")
    if token is not None and (not isinstance(token, str) or not token):
        raise ValueError("invalid pagination cursor")
    rows = []
    for row in data:
        if not isinstance(row, dict):
            raise ValueError("expected post object")
        pid, stamp = row.get("id"), row.get("created_at")
        if (not isinstance(pid, str) or not re.fullmatch(r"[1-9][0-9]{0,19}", pid)
                or int(pid) >= 2**64):
            raise ValueError("expected a decimal ID string")
        try:
            dt = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        except (AttributeError, ValueError):
            raise ValueError("invalid created_at") from None
        if dt.tzinfo is None:
            raise ValueError("created_at must have timezone")
        rows.append((pid, dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:00Z")))
    # Store only a fingerprint of the next page marker, never raw tokens or post text.
    return rows, hashlib.sha256(token.encode()).hexdigest() if token else None


def ingest(con, series, pages):
    """Stream a fixed search window, replaying from page 1 after interruptions."""
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", series):
        raise ValueError("bad series name")
    previous = con.execute("SELECT count(*) FROM pages WHERE series=?", (series,)).fetchone()[0]
    seen, count, added, received = set(), 0, 0, 0
    last = None
    for count, response in enumerate(pages, 1):
        if count > 1 and last is None:
            raise ValueError("extra page after terminal response")
        rows, last = normalize(response)
        if last and last in seen:
            raise ValueError("cursor loop")
        seen.add(last)
        fingerprint = hashlib.sha256(json.dumps([rows, last]).encode()).hexdigest()
        old = con.execute("SELECT digest FROM pages WHERE series=? AND page=?", (series, count)).fetchone()
        if old:
            if old[0] != fingerprint:
                raise ValueError("changed page in existing series; choose a new window name")
            continue
        with con:
            before = con.total_changes
            con.executemany("INSERT OR IGNORE INTO posts VALUES(?, ?)", rows)
            delta = con.total_changes - before
            con.execute("INSERT INTO pages VALUES(?, ?, ?, ?, ?, ?)",
                        (series, count, fingerprint, len(rows), delta, last))
        added += delta
        received += len(rows)
    if not count or count < previous:
        raise ValueError("empty or truncated input")
    total = con.execute("SELECT count(*) FROM posts").fetchone()[0]
    return dict(series=series, input_pages=count, pages_replayed=previous, new_rows=received,
                duplicates=received-added, added=added, unique_in_db=total,
                more_available=last is not None)


def replay():
    with CSV.open(encoding="utf-8", newline="") as handle:
        rows = [{"id": r["public_post_id"].removeprefix("x-"),
                 "created_at": "2026-12-20T"+r["utc_2026_12_20"]+"Z"} for r in csv.DictReader(handle)]
    yield {"data": rows, "meta": {"result_count": len(rows)}}


def simulation(n):
    # Fixed 100-row pages. Ten percent of rows repeat IDs from earlier pages.
    for offset in range(0, n, 100):
        meta = {"result_count": 100}
        if offset+100 < n:
            meta["next_token"] = "cursor-"+str(offset+100)
        yield {"meta": meta, "data": [
            {"id": str(1 + i % (9*n//10)), "created_at": "2000-01-01T00:00:00Z"}
            for i in range(offset, offset+100)]}


def exported(path):
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                yield json.loads(line)


def main():
    app = argparse.ArgumentParser(description=__doc__)
    sub = app.add_subparsers(dest="command", required=True)
    sub.add_parser("plan")
    sub.add_parser("replay")
    trial = sub.add_parser("simulate")
    trial.add_argument("n", type=int, choices=(1000, 10000))
    source = sub.add_parser("import-pages")
    source.add_argument("series", help="separate name per query and time window")
    source.add_argument("input", type=Path, help="one X API v2 JSON search response per line, starting at page 1")
    source.add_argument("--hourly", action="store_true")
    args = app.parse_args()
    if args.command == "plan":
        print(json.dumps({"offline_only": True, "queries": QUERIES, "tweet.fields": "created_at",
                          "max_results": 100}, indent=2, ensure_ascii=False))
        return
    if args.command == "import-pages":
        if not args.input.is_file():
            app.error("expected a local export")
        folder = CSV.parents[1] / "private"
        folder.mkdir(mode=0o700, exist_ok=True)
        con = database(folder / "x-coverage.sqlite3")
        result = ingest(con, args.series, exported(args.input))
        if args.hourly:
            result["all_series_by_hour"] = dict(con.execute(
                "SELECT hour, count(*) FROM posts GROUP BY hour ORDER BY hour"))
    elif args.command == "replay":
        result = ingest(database(), "prior-IDs-only", replay())
    else:
        result = ingest(database(), "SYNTHETIC", simulation(args.n))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, sqlite3.Error, OverflowError) as exc:
        raise SystemExit(f"Import stopped ({type(exc).__name__}). Check the export, window and page sequence.") from None
