"""List IDs in authorized X search exports that still need review. No network."""
import argparse
import csv
from pathlib import Path
import sys
import time

if __package__:
    from .x_coverage import exported, normalize
else:
    from x_coverage import exported, normalize


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "library" / "voices.csv"
INBOX = ROOT / "private" / "x-inbox"


def scan(folder, seen, index=BASE):
    """Validate each complete export before queuing any row from that file."""
    with index.open(encoding="utf-8", newline="") as src:
        known = {r["public_post_id"].removeprefix("x-") for r in csv.DictReader(src)}
    candidates = {}
    rejected = 0
    for path in sorted(folder.glob("*.jsonl")):
        if not path.is_file() or path.is_symlink():
            continue
        batch = {}
        cursors = set()
        more = True
        try:
            for page in exported(path):
                if not more:
                    raise ValueError("unexpected extra page")
                rows, token = normalize(page)
                if token and token in cursors:
                    raise ValueError("loop in export")
                cursors.add(token)
                more = bool(token)
                for pid, hour in rows:
                    if batch.setdefault(pid, hour) != hour or candidates.get(pid, hour) != hour:
                        raise ValueError("inconsistent timestamp")
            if more:
                raise ValueError("incomplete export")
        except (OSError, ValueError):
            rejected += 1
            continue
        candidates.update(batch)
    fresh = sorted((hour, pid) for pid, hour in candidates.items()
                   if pid not in known and pid not in seen)
    return fresh, rejected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--watch", action="store_true",
                        help="check the local inbox every 3 hours until interrupted")
    args = parser.parse_args()
    INBOX.mkdir(parents=True, exist_ok=True)
    seen = set()
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["utc_hour", "public_post_id", "review_link"])
    while True:
        fresh, errors = scan(INBOX, seen)
        for hour, pid in fresh:
            out.writerow([hour, f"x-{pid}", f"https://x.com/i/web/status/{pid}"])
            seen.add(pid)
        sys.stdout.flush()
        print(f"Local exports only. New IDs {len(fresh)}. Rejected files {errors}.",
              file=sys.stderr, flush=True)
        if not args.watch:
            return int(bool(errors))
        time.sleep(3 * 60 * 60)


if __name__ == "__main__":
    raise SystemExit(main())
