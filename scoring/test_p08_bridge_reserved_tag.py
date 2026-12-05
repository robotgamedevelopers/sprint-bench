"""p08 encode of a union tag past the named arms reaches the candidate's writer.

The HoldsUneven union has two arms (TAG 1 narrow, TAG 2 wide) and None (TAG 0), so its
two tag bits can also carry 3, which no arm owns, and a request can name a wider tag
still. The writer must refuse each as invalid_value; the bridge passes it through with
ARM 0 so that refusal is the candidate's own, and the reply is graded like any other.
Pure function calls: no real time, sockets or network.
"""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools"))
import line_bridge as lb  # noqa: E402

SLOT = "p08-packet-structs-unions"


def holds(union, lead="4", tail="9"):
    return {"v": 1, "slot": SLOT, "op": "encode", "params": {"layout": "HoldsUneven"},
            "input": {"lead": lead, "u": union, "tail": tail}}


class ReservedTagTest(unittest.TestCase):
    def test_tag_three_reaches_the_writer_with_arm_zero(self):
        self.assertEqual(lb.tokens(SLOT, holds({"tag": "3"})), ["encode", "HoldsUneven", "4", "3", "0", "9"])

    def test_the_writer_refusal_is_graded_as_the_candidate_names_it(self):
        r = holds({"tag": "3"})
        self.assertEqual(lb.answer(SLOT, r, "refuse invalid_value"), {"ok": False, "reason": "invalid_value"})
        self.assertEqual(lb.answer(SLOT, r, "refuse value_out_of_range"),
                         {"ok": False, "reason": "value_out_of_range"})

    def test_a_writer_that_accepts_tag_three_is_a_compared_value(self):
        self.assertEqual(lb.answer(SLOT, holds({"tag": "3"}), "ok 18 6409"),
                         {"ok": True, "value": {"bits": 18, "bytes": "6409"}})

    def test_the_named_arms_are_unchanged(self):
        self.assertEqual(lb.tokens(SLOT, holds({"tag": "0"})), ["encode", "HoldsUneven", "4", "0", "0", "9"])
        self.assertEqual(lb.tokens(SLOT, holds({"tag": "1", "narrow": {"n": "5"}})),
                         ["encode", "HoldsUneven", "4", "1", "5", "9"])
        self.assertEqual(lb.tokens(SLOT, holds({"tag": "2", "wide": {"w": "77"}})),
                         ["encode", "HoldsUneven", "4", "2", "77", "9"])

    def test_tags_wider_than_the_two_bits_reach_the_writer_with_arm_zero(self):
        # A writer that narrows TAG to a byte before checking it would read 256 as 0 and
        # 258 as 2; the refusal must be the candidate's own, so these reach it too.
        for tag in ("4", "256", "258", "511"):
            with self.subTest(tag=tag):
                self.assertEqual(lb.tokens(SLOT, holds({"tag": tag})), ["encode", "HoldsUneven", "4", tag, "0", "9"])

    def test_non_canonical_tags_are_still_untranslatable(self):
        for tag in ("03", "-1", "", "2x", " 3"):
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                lb.tokens(SLOT, holds({"tag": tag}))


if __name__ == "__main__":
    unittest.main()
