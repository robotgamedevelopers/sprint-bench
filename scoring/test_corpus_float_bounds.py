"""The native Corpus judge must respect a card's explicitly absolute error budget."""
from pathlib import Path
import runpy
import unittest

values_equal = runpy.run_path(str(Path(__file__).parent / "corpus" / "check.py"))["values_equal"]


class CorpusFloatBounds(unittest.TestCase):
    def test_absolute_opt_in(self):
        base = {"returns": "float", "compare": "float", "tolerance": 0.001}
        absolute = dict(base, tolerance_kind="absolute")
        self.assertTrue(values_equal(absolute, 99.0, 99.0005))
        self.assertFalse(values_equal(absolute, 99.0, 99.01))
        self.assertFalse(values_equal(absolute, 99.0, "99"))
        self.assertTrue(values_equal(base, 99.0, 99.01))
