"""Lobster t04: the seven public conformance checks join the case list after the ledger and hook cases
(no real time, sockets or network)."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
import compare_cases
import hook_cases
import run_card

T04 = "t04-table-strings-bytes"
PARAMS = {"unit": "t04pilot", "root": "Note", "lobster_return_bits": True}


ACCEPT = {"ok": True, "value": {"title": "", "payload": "", "seq": 7, "bits": 80}}


def row(wire, expected):
    request = {"v": 1, "slot": T04, "op": "decode", "params": PARAMS, "input": {"bytes": wire}}
    return json.dumps({"slot": T04, "request": request, "expected": expected, "score_ready": True}) + "\n"


class PublicConformance(unittest.TestCase):
    def ledger(self, text):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = Path(tmp.name) / "ledger.jsonl"
        path.write_text(text, encoding="utf-8")
        return path

    def test_seven_named_checks_follow_the_ledger_and_hooks(self):
        path = self.ledger(row("01", {"ok": False, "reason": "wire_damaged"}) + row("01000000000000000000", ACCEPT))
        cases = hook_cases.case_list("lobster2", T04, path)
        public = [c for c in cases if c.source == "public"]
        self.assertEqual([c.id for c in public], [f"case-public-{i}" for i in range(7)])
        self.assertEqual(cases[0].id, "case-0000")
        self.assertEqual(cases[-7:], public)
        first = json.loads(public[0].payload)
        self.assertEqual(first["params"], PARAMS)
        self.assertEqual(public[0].expected, {"ok": False, "reason": "wire_damaged"})
        self.assertEqual(public[-1].expected, ACCEPT)

    def test_other_cards_get_no_public_checks(self):
        path = self.ledger(row("01", {"ok": False, "reason": "wire_damaged"}) + row("01000000000000000000", ACCEPT))
        for lang in ("rust2", "c2"):
            with self.subTest(lang=lang):
                self.assertFalse([c for c in hook_cases.case_list(lang, T04, path) if c.source == "public"])

    def test_a_ledger_row_naming_a_public_id_is_refused(self):
        path = self.ledger(row("01", {"ok": False, "reason": "case-public-0"}) + row("01000000000000000000", ACCEPT))
        with self.assertRaises(compare_cases.InfrastructureError):
            hook_cases.case_list("lobster2", T04, path)

    def test_the_case_list_digest_binds_the_public_checks(self):
        path = self.ledger(row("01", {"ok": False, "reason": "wire_damaged"}) + row("01000000000000000000", ACCEPT))
        with_public = hook_cases.case_list("lobster2", T04, path)
        without = [c for c in with_public if c.source != "public"]
        self.assertNotEqual(hook_cases.case_list_sha256(with_public), hook_cases.case_list_sha256(without))

    def test_a_named_public_red_is_a_mismatch(self):
        self.assertEqual(run_card.red_kind("case-public-3: mismatch"), "mismatch")
        self.assertEqual(run_card.red_kind("case-public-3: mismatch", ["case-0000", "case-public-3"]), "mismatch")
        self.assertEqual(run_card.red_kind("case-public-x: mismatch"), "unknown")


if __name__ == "__main__":
    unittest.main()
