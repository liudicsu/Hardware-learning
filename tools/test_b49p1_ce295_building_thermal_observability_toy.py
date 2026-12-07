#!/usr/bin/env python3
"""Maintainer check for batch-49 PR1 CE295 building-thermal observability toy."""
from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = Path("examples/month-5/state-space-lqr/ce295_building_thermal_observability_toy.py")
EXP = Path("examples/month-5/expected/ce295_building_thermal_observability_toy.txt")


class Ce295BuildingThermalObservabilityToyTests(unittest.TestCase):
    def test_prints_official_literals_and_hand_calcs(self):
        out = (ROOT / EXP).read_text()
        self.assertIn("Table 1: Parameters for Building Thermal Estimation Example", out)
        self.assertIn("R_{1∞}", out)
        self.assertIn("C_1", out)
        self.assertIn("rank(𝒪) = 3", out)
        self.assertIn("−0.0444", out)
        self.assertIn("−0.0568", out)
        self.assertIn("−0.0167", out)
        self.assertIn("−0.0044", out)
        self.assertIn("2-10 times", out)
        self.assertIn("2–10×", out)
        self.assertIn("Re ∈ [−0.044, −0.0088]", out)
        self.assertIn("NOT an optimal estimator", out)
        self.assertIn("duality", out)
        self.assertIn("separable", out)
        self.assertIn("B loses", out)
        self.assertIn("C loses", out)
        self.assertIn("outside official validity", out)
        self.assertIn("hand_calc 手算 Eq. (28) CA literal", out)
        self.assertIn("hand_calc 手算 Remark 3.2 band", out)
        self.assertIn("code_change_after_first_run: comment-only", out)
        self.assertIn("official_first_run 2026-12-07 17:02:15 Asia/Shanghai", out)
        self.assertIn("以原文为准", out)
        self.assertIn("本页未运行", out)
        self.assertIn("already_taught_not_new", out)
        self.assertIn("0.0807±0.0444 is a toy statistic", out)
        self.assertNotIn("batch-49", out)
        self.assertNotIn("b49p1", out)
        self.assertNotIn("GraspVLA", out)
        self.assertIn("do not teach pdftotext U+F8F0/U+F8FB", out)
        self.assertIn("do not teach pdftotext U+F8F0/U+F8FB brackets or ASCII R1inf", out)
        self.assertNotIn("official_table1 R1inf", out)

    def test_stdlib_only(self):
        src = (ROOT / REL).read_text()
        self.assertIsNone(
            re.search(
                r"^\s*(import|from)\s+(numpy|scipy|torch|pandas|control|lerobot|cv2)",
                src,
                flags=re.M,
            )
        )
        self.assertNotIn("batch-49", src)
        self.assertNotIn("b49p1", src)

    def test_stdout_matches_expected(self):
        run = subprocess.run(
            [sys.executable, str(ROOT / REL)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(run.stdout, (ROOT / EXP).read_text())

    def test_check_sh_hook_with_state_space_toys(self):
        hook = (ROOT / "examples/month-5/check.sh").read_text()
        self.assertIn("ce295_building_thermal_observability_toy", hook)
        self.assertLess(
            hook.index("lqg_kalman_lqr_separation_toy"),
            hook.index("ce295_building_thermal_observability_toy"),
        )
        self.assertLess(
            hook.index("ce295_building_thermal_observability_toy"),
            hook.index("exit $fail"),
        )


if __name__ == "__main__":
    unittest.main()
