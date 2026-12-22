"""Synthetic cases only. Run from the repository root with unittest discovery."""
import unittest

from tools import endorsements as app


def issue(number, uid, action="ADD", items="", original=None, org=False):
    signer = app.OPTIONS[int(org)]
    request = next(s for s in app.OPTIONS if s.split()[0] == action)
    boxes = "\n".join(f"- [{'x' if s[0] in items else ' '}] {s}" for s in app.CHECKS[:-1])
    values = ["FTR-01-v3", signer, request, boxes,
              f"#{original}" if original else "_No response_",
              "Example https://example.invalid/statement" if org else "_No response_",
              "- [x] " + app.CHECKS[-1]]
    body = "\n\n".join(f"### {h}\n\n{v}" for h, v in zip(app.HEADINGS, values))
    return dict(number=number, user=dict(id=uid, type="User"), body=body)


def reviewed(issues, org_id="org-1"):
    reviews = app.prepare(issues)
    for row in reviews:
        if row.get("kind") == "PERSONAL":
            row["review"] = "verified"
        elif row.get("kind") == "ORG":
            row.update(review="authorized", org_id=org_id)
    return reviews


def tally(issues):
    return app.count(issues, reviewed(issues))["accounts"]


class TestEndorsements(unittest.TestCase):
    def test_template_contract(self):
        self.assertEqual(app.HEADINGS, ["Letter version / 公开信版本", "Signing as / 署名身份",
                                        "Request / 本次操作", "Demands / 诉求", "Prior issue / 此前联署帖",
                                        "Organization only / 仅机构填写", "Consent / 确认"])
        self.assertIn("id: reference", app.FORM)
        self.assertNotIn("default:", app.FORM)
        self.assertNotIn("multiple: true", app.FORM)
        self.assertIn("I have authority", app.CHECKS[-1])
        self.assertIn("required: true", app.FORM.split(app.CHECKS[-1])[-1])

    def test_no_implied_consent(self):
        self.assertEqual(app.count([], [])["status"], "not_open")
        raw = issue(1, 4, "FULL")
        raw.update(review="verified", org_id="org-1", labels=["verified"])
        rows = app.prepare([raw])
        self.assertEqual(rows[0]["review"], "pending")
        self.assertEqual(app.count([raw], rows)["status"], "not_open")
        self.assertEqual(app.count([raw], [])["excluded_requests"], {"pending": 1})
        rows[0]["review"] = "rejected"
        self.assertEqual(app.count([raw], rows)["accounts"]["any"], 0)

    def test_accumulate_deduplicate_and_rename(self):
        raw = [issue(3, 7, items="ABCDE"), issue(1, 7, items="AC"), issue(2, 7, items="BD")]
        raw[1]["user"]["login"] = "example-old"
        raw[2]["user"]["login"] = "example-new"
        self.assertEqual(tally(raw), dict(any=1, FULL=0, A=1, B=1, C=1, D=1, E=1))
        self.assertEqual(tally(raw[1:]), dict(any=1, FULL=0, A=1, B=1, C=1, D=1, E=0))

    def test_full_and_incremental_changes(self):
        raw = [issue(1, 7, "FULL")]
        self.assertEqual(tally(raw), dict(any=1, FULL=1, A=1, B=1, C=1, D=1, E=1))
        raw.insert(0, issue(2, 7, "REMOVE", "AC", 1))
        self.assertEqual(tally(raw), dict(any=1, FULL=0, A=0, B=1, C=0, D=1, E=1))
        raw.append(issue(3, 7, "ADD", "AC"))
        self.assertEqual(tally(raw)["FULL"], 0)
        raw.append(issue(4, 7, "FULL"))
        raw.append(issue(5, 7, "UNFULL", original=4))
        self.assertEqual(tally(raw), dict(any=1, FULL=0, A=1, B=1, C=1, D=1, E=1))
        raw.append(issue(6, 7, "CLEAR", original=1))
        self.assertEqual(app.count(raw, reviewed(raw))["status"], "not_open")
        raw.append(issue(7, 7, "ADD", "E"))
        self.assertEqual(tally(raw), dict(any=1, FULL=0, A=0, B=0, C=0, D=0, E=1))

    def test_own_earlier_verified_signature_required(self):
        raw = [issue(1, 7, "FULL"), issue(2, 8, "CLEAR", original=1),
               issue(3, 7, "CLEAR", original=4), issue(4, 7, items="A"),
               issue(5, 7, "CLEAR", original=2), issue(6, 7, "CLEAR", original=4),
               issue(7, 7, "CLEAR", original=1, org=True)]
        rows = reviewed(raw)
        rows[3]["review"] = "pending"
        report = app.count(raw, rows)
        self.assertEqual(report["accounts"]["FULL"], 1)
        self.assertEqual(report["excluded_requests"], dict(unmatched_prior=5, pending=1))

    def test_separate_capacity_and_authority_per_request(self):
        raw = [issue(1, 7, items="D"), issue(2, 7, "FULL", org=True),
               issue(3, 9, items="C", org=True), issue(4, 7, "CLEAR", original=2, org=True)]
        rows = reviewed(raw)
        rows[-1]["review"] = "verified"
        report = app.count(raw, rows)
        self.assertEqual(report["accounts"]["any"], 1)
        self.assertEqual(report["organizations"]["FULL"], 1)
        self.assertEqual(report["organizations"]["any"], 1)
        self.assertEqual(report["excluded_requests"], {"unauthorized": 1})
        for bad_id in (None, "org-01", "org-2", True):
            rows[-1].update(review="authorized", org_id=bad_id)
            self.assertEqual(app.count(raw, rows)["organizations"]["FULL"], 1)
        self.assertEqual(app.count(raw, reviewed(raw))["organizations"]["any"], 0)

    def test_bad_form_inputs(self):
        for raw in [issue(1, 1), issue(1, 1, "FULL", "A"), issue(1, 1, "CLEAR"),
                    issue(1, 1, "REMOVE", original=2), issue(1, 1, "UNFULL", "A", 2),
                    issue(1, 1, "ADD", "B", 2), issue(1, True, "FULL"),
                    dict(issue(1, 1, "FULL"), pull_request={})]:
            self.assertIn("excluded", app.prepare([raw])[0])
        for old, new in [("FTR-01-v3", "FTR-01-v2"), ("- [x] I", "- [ ] I"),
                         ("- [ ] B", "- [x] Z"), ("ADD ·", "FULL ·"),
                         ("### Consent", "### Extra\n\n### Consent"), ("https://", "")]:
            raw = issue(1, 1, "ADD", "A", org=True)
            raw["body"] = raw["body"].replace(old, new)
            self.assertIn("excluded", app.prepare([raw])[0], old)

    def test_stale_or_tampered_review(self):
        raw = [issue(1, 1, "FULL", org=True)]
        rows = reviewed(raw)
        raw[0]["body"] = raw[0]["body"].replace("Example ", "Changed ")
        with self.assertRaises(ValueError):
            app.count(raw, rows)
        rows = reviewed(raw)
        rows[0]["action"] = "ADD"
        with self.assertRaises(ValueError):
            app.count(raw, rows)
        with self.assertRaises(ValueError):
            app.count([], rows)

    def test_changed_withdrawal_stops_recount(self):
        raw = [issue(1, 1, "FULL"), issue(2, 1, "REMOVE", "D", 1)]
        rows = reviewed(raw)
        for replacement in ("", issue(2, 1, "REMOVE", "E", 1)["body"]):
            raw[1]["body"] = replacement
            with self.assertRaisesRegex(ValueError, "issue #2 changed"):
                app.count(raw, rows)

    def test_separate_demands_at_scale(self):
        for n in (1000, 10000):
            raw = [issue(i, i, items="BD" if i % 2 else "CD") for i in range(1, n+1)]
            report = app.count(raw, reviewed(raw))
            self.assertEqual((report["status"], report["mode"]), ("not_open", "review_only"))
            self.assertEqual(report["accounts"],
                             dict(any=n, FULL=0, A=0, B=n//2, C=n//2, D=n, E=0))

    def test_invalid_batches(self):
        raw = issue(1, 1, "FULL")
        for batch in ({}, [None], [dict(number=True)], [raw, raw]):
            with self.assertRaises(ValueError):
                app.prepare(batch)
        with self.assertRaises(ValueError):
            app.unique_keys([("number", 1), ("number", 2)])

    def test_windows_line_endings_and_unchecked_block(self):
        full = issue(1, 1, "FULL")
        lines = full["body"].splitlines()
        full["body"] = "\r\n".join(line for line in lines if not line.startswith("- [ ]"))
        self.assertEqual(tally([full])["FULL"], 1)

    def test_10000_issues(self):
        raw = [issue(i, i, "FULL") for i in range(1, 5001)]
        raw.extend(issue(5000+i, i, "REMOVE", "BE", i) for i in range(1, 5001))
        report = app.count(raw[::-1], reviewed(raw))
        self.assertEqual(report["accepted_requests"], 10000)
        self.assertEqual(report["accounts"], dict(any=5000, FULL=0, A=5000, B=0, C=5000, D=5000, E=0))
