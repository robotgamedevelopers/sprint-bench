"""goose2 p07 caller-owned output: the "goose_append" transport of tools/line_bridge.py.

Rows carrying "goose_append" ask the goose2 driver to call p07_encode / p07_decode with an
output array that already holds elements and to report the returned status and the whole
array afterwards, on success and on refusal alike. Rows without it are translated exactly as
before: every public ledger row is checked here against the token grammar and reply shapes
it had. Pure function calls: no real time, sockets or network.
"""
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
import line_bridge as lb  # noqa: E402

P07 = "p07-packet-arrays"


def req(op, params, data):
    return {"v": 1, "slot": P07, "op": op, "params": params, "input": data}


def buffer_params(**bounds):
    return {"element": {"kind": "uint16"}, **bounds, "goose_append": True}


def public_rows():
    for path in sorted((ROOT / "cases").glob("*.jsonl")):
        for line in path.read_text().splitlines():
            if line.strip():
                yield path.name, json.loads(line)


class BufferTokens(unittest.TestCase):
    def test_encode_and_decode_route_to_the_buffer_calls(self):
        enc = req("encode", buffer_params(min="1", max="5"), {"values": ["513", "8", "65535"]})
        self.assertEqual(lb.tokens(P07, enc), ["encode-buffer", "counted", "1", "5", "513,8,65535"])
        dec = req("decode", buffer_params(count="3"), {"bytes": "0900409c0100"})
        self.assertEqual(lb.tokens(P07, dec), ["decode-buffer", "fixed", "3", "3", "0900409c0100"])

    def test_empty_list_and_empty_packet_are_dashes(self):
        enc = req("encode", buffer_params(min="0", max="3"), {"values": []})
        self.assertEqual(lb.tokens(P07, enc), ["encode-buffer", "counted", "0", "3", "-"])
        dec = req("decode", buffer_params(count="1"), {"bytes": ""})
        self.assertEqual(lb.tokens(P07, dec), ["decode-buffer", "fixed", "1", "1", "-"])

    def test_an_element_past_uint16_still_reaches_the_solver(self):
        enc = req("encode", buffer_params(min="0", max="4"), {"values": ["12", "34", "65536"]})
        self.assertEqual(lb.tokens(P07, enc)[-1], "12,34,65536")

    def test_requests_the_driver_cannot_carry_are_refused(self):
        bad = [
            req("encode", buffer_params(count="1"), {"values": [str(1 << 64)]}),
            req("encode", buffer_params(count="1"), {"values": ["01"]}),
            req("decode", buffer_params(count="1"), {"bytes": "0g00"}),
            req("decode", {**buffer_params(count="1"), "native_reason": True}, {"bytes": "0100"}),
            req("decode", {**buffer_params(count="1"), "surface": "template"}, {"bytes": "0100"}),
        ]
        for r in bad:
            with self.subTest(r=r), self.assertRaises(ValueError):
                lb.tokens(P07, r)


class BufferAnswers(unittest.TestCase):
    ENC = req("encode", buffer_params(count="2"), {"values": ["4242", "61166"]})
    DEC = req("decode", buffer_params(min="1", max="6"), {"bytes": "06"})

    def test_success_carries_status_bits_and_the_whole_array(self):
        self.assertEqual(lb.answer(P07, self.ENC, "observed 0 32 174 57 146 16 238 238"), {
            "ok": True, "value": {"status": "0", "output": ["174", "57", "146", "16", "238", "238"], "bits": 32}})

    def test_refusal_carries_status_and_the_whole_array_without_bits(self):
        self.assertEqual(lb.answer(P07, self.DEC, "observed 4 - 701 9901"), {
            "ok": True, "value": {"status": "4", "output": ["701", "9901"]}})

    def test_a_complete_wrong_array_reaches_the_parent(self):
        # an emptied array, an appended-on-refusal array and a negative status are all compared, not dropped
        self.assertEqual(lb.answer(P07, self.ENC, "observed 0 32")["value"]["output"], [])
        self.assertEqual(lb.answer(P07, self.DEC, "observed 4 - 701 9901 5")["value"]["output"],
                         ["701", "9901", "5"])
        self.assertEqual(lb.answer(P07, self.DEC, "observed -1 - 701 9901")["value"]["status"], "-1")

    def test_malformed_replies_are_refused(self):
        for line in ("ok 32 9210eeee", "refuse invalid_value", "observed 0 - 174", "observed 5 32 174",
                     "observed 0 32 174 x", "observed", "observed 0", "observed 01 - 1"):
            with self.subTest(line=line), self.assertRaises(ValueError):
                lb.answer(P07, self.ENC, line)


def reply_for(row):
    """The reply line a correct pre-existing p07 driver sends for this row's expected value."""
    op, exp = row["request"]["op"], row["expected"]
    if exp["ok"]:
        v = exp["value"]
        if op == "encode":
            return f"ok {v['bits']} {v['bytes'] or '-'}"
        return f"ok {v['bits']} {','.join(v['values']) or '-'}"
    native = {"wire": "past_end", "count_out_of_range": "value_out_of_range", "range": "invalid_value"}
    return "refuse " + native.get(exp["reason"], exp["reason"])


class OtherRowsUnchanged(unittest.TestCase):
    def test_no_public_row_carries_the_buffer_field(self):
        for name, row in public_rows():
            with self.subTest(ledger=name, case=row.get("case")):
                self.assertNotIn("goose_append", row["request"]["params"])

    def test_every_public_p07_row_keeps_its_token_line_and_reply(self):
        rows = [row for name, row in public_rows() if name == P07 + ".jsonl"]
        self.assertEqual(len(rows), 21)
        for row in rows:
            r, p = row["request"], row["request"]["params"]
            with self.subTest(case=row["case"]):
                bounds = ["fixed", p["count"], p["count"]] if "count" in p else ["counted", p["min"], p["max"]]
                payload = ",".join(r["input"]["values"]) if r["op"] == "encode" else r["input"]["bytes"]
                self.assertEqual(lb.tokens(P07, r), [r["op"], *bounds, payload or "-"])
                self.assertEqual(lb.answer(P07, r, reply_for(row)), row["expected"])


if __name__ == "__main__":
    unittest.main()
