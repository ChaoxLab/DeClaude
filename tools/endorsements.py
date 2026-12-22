"""Offline preparation and recount of a single repository's FTR-01-v3 issues."""
import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

VERSION = "FTR-01-v3"
ITEMS = "ABCDE"
TEMPLATE = Path(__file__).resolve().parents[1] / "coalition/endorse.yml"
# Match this template's one-line labels literally, including both languages.
FORM = TEMPLATE.read_text(encoding="utf8")
HEADINGS = re.findall(r"^      label: (.+)$", FORM, re.M)
OPTIONS = re.findall(r"^        - (?!label: )(.+)$", FORM, re.M)
CHECKS = re.findall(r"^        - label: (.+)$", FORM, re.M)
if (len(HEADINGS) != 7 or [s.split()[0] for s in CHECKS[:-1]] != list(ITEMS)
        or [s.split()[0] for s in OPTIONS] !=
        ["PERSONAL", "ORG", "ADD", "FULL", "REMOVE", "UNFULL", "CLEAR"]):
    raise ValueError("Unexpected issue template. Check the importer before use.")


def positive(value):
    return type(value) is int and value > 0


def index(rows):
    if not isinstance(rows, list):
        raise ValueError("Expected a JSON array")
    result = {}
    for row in rows:
        if not isinstance(row, dict) or not positive(row.get("number")):
            raise ValueError("Missing or invalid issue number")
        if row["number"] in result:
            raise ValueError(f"Duplicate issue #{row['number']}")
        result[row["number"]] = row
    return result


def parse(issue):
    """Extract a candidate. No issue text, labels or metadata can grant approval."""
    user = issue.get("user")
    if ("pull_request" in issue or not isinstance(user, dict)
            or user.get("type") != "User" or not positive(user.get("id"))):
        raise ValueError("ineligible_author_or_pr")
    body = issue.get("body")
    if not isinstance(body, str):
        raise ValueError("invalid_form")
    body = body.replace("\r\n", "\n").strip()
    sections = re.split(r"^### (.+)$", body, flags=re.M)
    if sections[0] or sections[1::2] != HEADINGS:
        raise ValueError("invalid_form")
    version, signer, request, demands, prior, org, consent = (
        v.strip() for v in sections[2::2])
    if version != VERSION:
        raise ValueError("wrong_version")
    if consent not in ("- [x] " + CHECKS[-1], "- [X] " + CHECKS[-1]):
        raise ValueError("missing_consent")
    if signer not in OPTIONS[:2] or request not in OPTIONS[2:]:
        raise ValueError("unknown_option")
    kind, action = signer.split()[0], request.split()[0]
    if kind == "ORG":
        if not re.fullmatch(r"[^\n]+[ \t]+https://\S+", org):
            raise ValueError("missing_public_confirmation")
    elif org not in ("", "_No response_"):
        raise ValueError("ambiguous_identity")

    choices = ""
    if demands not in ("", "_No response_"):
        lines = demands.splitlines()
        if len(lines) != len(ITEMS):
            raise ValueError("invalid_boxes")
        for line, label in zip(lines, CHECKS):
            if line in ("- [x] " + label, "- [X] " + label):
                choices += label[0]
            elif line != "- [ ] " + label:
                raise ValueError("invalid_boxes")
    if bool(choices) != (action in ("ADD", "REMOVE")):
        raise ValueError("invalid_selection")
    if action in ("REMOVE", "UNFULL", "CLEAR"):
        if not re.fullmatch(r"#[1-9][0-9]{0,17}", prior):
            raise ValueError("missing_prior")
        original = int(prior[1:])
    elif prior in ("", "_No response_"):
        original = None
    else:
        raise ValueError("unexpected_prior")

    return dict(number=issue["number"], user_id=user["id"], version=version,
                kind=kind, action=action, choices=choices, prior=original,
                body_sha256=hashlib.sha256(body.encode()).hexdigest(),
                review="pending", org_id=None)


def prepare(issues):
    rows = []
    for number, issue in sorted(index(issues).items()):
        try:
            rows.append(parse(issue))
        except ValueError as error:
            rows.append(dict(number=number, excluded=str(error)))
    return rows


def count(issues, reviews):
    decisions = index(reviews)
    state = defaultdict(set)
    signings = {}
    excluded = Counter()
    accepted = 0
    for candidate in prepare(issues):
        number = candidate["number"]
        decision = decisions.pop(number, None)
        if decision and decision.get("review") in ("verified", "authorized"):
            # Never let edits to an approved withdrawal silently restore support.
            original = dict(candidate, review=decision["review"], org_id=decision.get("org_id"))
            if "excluded" in candidate or decision != original:
                raise ValueError(f"Reviewed issue #{number} changed. Reconcile its snapshot.")
        if "excluded" in candidate:
            excluded[candidate["excluded"]] += 1
            continue
        if decision is None or decision.get("review") in ("pending", "rejected"):
            excluded["pending" if decision is None else decision["review"]] += 1
            continue
        org_id = decision.get("org_id")
        review = decision.get("review")
        kind = candidate["kind"]
        if kind == "PERSONAL":
            if review != "verified" or org_id is not None:
                excluded["unverified"] += 1
                continue
            key = (kind, candidate["user_id"])
        else:
            if (review != "authorized" or not isinstance(org_id, str)
                    or not re.fullmatch(r"org-[1-9][0-9]*", org_id)):
                excluded["unauthorized"] += 1
                continue
            key = (kind, org_id)
        action = candidate["action"]
        if action in ("ADD", "FULL"):
            signings[number] = key
        elif signings.get(candidate["prior"]) != key:
            excluded["unmatched_prior"] += 1
            continue

        active = state[key]
        accepted += 1
        if action == "ADD":
            active.update(candidate["choices"])
        elif action == "FULL":
            active.update(ITEMS)
            active.add("FULL")
        elif action == "REMOVE":
            active.difference_update(candidate["choices"])
            active.discard("FULL")
        elif action == "UNFULL":
            active.discard("FULL")
        elif action == "CLEAR":
            active.clear()

    if decisions:
        raise ValueError("Review references missing issue(s). Check snapshot completeness.")

    def totals(kind):
        active = [v for (k, _), v in state.items() if k == kind and v]
        return {"any": len(active), **{i: sum(i in v for v in active)
                                       for i in (*ITEMS, "FULL")}}

    return dict(version=VERSION, status="not_open", mode="review_only",
                accounts=totals("PERSONAL"), organizations=totals("ORG"),
                accepted_requests=accepted, excluded_requests=dict(excluded))


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return result


def load(path):
    return json.loads(path.read_text(encoding="utf8"), object_pairs_hook=unique_keys)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    commands.add_parser("prepare").add_argument("issues", type=Path)
    recount = commands.add_parser("count")
    recount.add_argument("issues", type=Path)
    recount.add_argument("reviews", type=Path)
    args = cli.parse_args()
    try:
        issues = load(args.issues)
        report = (prepare(issues) if args.command == "prepare"
                  else count(issues, load(args.reviews)))
    except (OSError, ValueError) as error:
        cli.error(str(error))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
