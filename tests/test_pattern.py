"""Stdlib unittest for the offline cookbook pattern."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
import pattern


class PatternTest(unittest.TestCase):
    def test_sample_normalization(self):
        self.assertEqual(pattern.pattern(pattern.SAMPLE), {"title":"S2A_MSIL1C_20260506T070809","acquired":"2026-05-06T07:08:09Z","platform":"sentinel-2a","cloud_pct":12.5})

    def test_output_is_json_serializable(self):
        import json
        json.dumps(pattern.pattern(pattern.SAMPLE))


if __name__ == "__main__":
    unittest.main()
