import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import maturity  # noqa: E402


class TagTests(unittest.TestCase):
    def test_count(self):
        text = "a `[V 2026-12-23: x]` b `[S 2026-12-23: y]` c `[U]` d `[U]` e [U] not in backticks"
        self.assertEqual(maturity.count_tags(text), {"V": 1, "S": 1, "U": 2})

    def test_band(self):
        self.assertEqual(maturity.band(85), "Mature")
        self.assertEqual(maturity.band(60), "Usable with checks")
        self.assertEqual(maturity.band(45), "Developing")
        self.assertEqual(maturity.band(10), "Early")


class ScoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        s = Path(self.tmp.name)
        for d in ("references", "checklists", "templates", "scripts/tests"):
            (s / d).mkdir(parents=True)
        (s / "references/a.md").write_text("`[V 2026-01-01: x]` `[U]`")
        (s / "checklists/c.md").write_text("x")
        (s / "scripts/calc.py").write_text("x")
        (s / "scripts/tests/test_calc.py").write_text("import calc")
        self.skill = s

    def tearDown(self):
        self.tmp.cleanup()

    def test_weights_and_na(self):
        area = {"name": "A", "references": ["a.md"], "checklists": ["c.md"], "templates": None,
                "scripts": ["calc.py"], "coverage": 50, "forms_current": None}
        r = maturity.score_area(area, self.skill)
        # verification 50; weights used: coverage 25, verification 30, checklists 15, scripts 10 = 80
        expected = (25 * 50 + 30 * 50 + 15 * 100 + 10 * 100) / 80
        self.assertEqual(r["score"], round(expected))
        self.assertIsNone(r["parts"]["templates"])

    def test_empty_list_scores_zero(self):
        area = {"name": "B", "references": ["a.md"], "checklists": [], "templates": [],
                "scripts": [], "coverage": 0, "forms_current": 0}
        r = maturity.score_area(area, self.skill)
        self.assertEqual(r["parts"]["checklists"], 0.0)
        self.assertEqual(r["score"], round(30 * 50 / 100))

    def test_missing_reference_raises(self):
        with self.assertRaises(FileNotFoundError):
            maturity.score_area({"name": "C", "references": ["nope.md"], "coverage": 0}, self.skill)


class RepoConfigTests(unittest.TestCase):
    def test_repo_areas_score(self):
        cfg = json.loads((maturity.ROOT / "tools" / "maturity-areas.json").read_text())
        results = [maturity.score_area(a) for a in cfg["areas"]]
        self.assertTrue(all(0 <= r["score"] <= 100 for r in results))


if __name__ == "__main__":
    unittest.main()
