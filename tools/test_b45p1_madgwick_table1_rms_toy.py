#!/usr/bin/env python3
"""Independent checks for the official Madgwick Table 1 RMS toy."""

from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = Path("examples/month-2/first-robots/madgwick_table1_rms_toy.py")
EXP = Path("examples/month-2/expected/madgwick_table1_rms_toy.txt")


class MadgwickTable1RmsToyTests(unittest.TestCase):
    def test_prints_official_cells_and_hand_calc(self):
        run = subprocess.run(
            [sys.executable, str(ROOT / REL)],
            check=True,
            capture_output=True,
            text=True,
        )
        out = run.stdout
        self.assertIn("work_plan 30+30+40+50+30=180", out)
        self.assertIn(
            "official_table1 caption: Table 1: Static and dynamic RMS error of "
            "Kalman-based algorithm and proposed filter IMU and MARG implementations",
            out,
        )
        self.assertIn(
            "official_table1 header: Euler parameter | Kalman-based algorithm | "
            "Proposed filter (MARG) | Proposed filter (IMU)",
            out,
        )
        self.assertIn("RMS[\u03c6\u03b5] static | 0.789\u00b0 | 0.581\u00b0 | 0.594\u00b0", out)
        self.assertIn("RMS[\u03c6\u03b5] dynamic | 0.769\u00b0 | 0.625\u00b0 | 0.623\u00b0", out)
        self.assertIn("RMS[\u03b8\u03b5] static | 0.819\u00b0 | 0.502\u00b0 | 0.497\u00b0", out)
        self.assertIn("RMS[\u03b8\u03b5] dynamic | 0.847\u00b0 | 0.668\u00b0 | 0.668\u00b0", out)
        self.assertIn("RMS[\u03c8\u03b5] static | 1.150\u00b0 | 1.073\u00b0 | N/A", out)
        self.assertIn("RMS[\u03c8\u03b5] dynamic | 1.344\u00b0 | 1.110\u00b0 | N/A", out)
        self.assertIn("< 5\u00b0/s static; \u2265 5\u00b0/s dynamic", out)
        self.assertNotIn("5\u00b0 /s", out)
        self.assertNotIn("\u25e6", out)
        self.assertIn("Each value, represents the mean of all 8 experiments.", out)
        self.assertIn("The manufacturer of orientation sensor specify", out)
        self.assertIn("table 1.", out)
        self.assertIn("0.789\u00b0 - 0.594\u00b0 = 0.195\u00b0", out)
        self.assertNotIn("0.789\u00b0 \u2212 0.594\u00b0", out)
        self.assertIn("summary_bounds_not_table1", out)
        self.assertIn("code_change_after_first_run: None", out)
        self.assertIn("以报告为准", out)
        self.assertIn("本页未运行", out)
        self.assertNotIn("batch-45", out)
        self.assertNotIn("b45p1", out)
        self.assertNotIn("GraspVLA", out)
        self.assertNotIn("PointVLA Figure 6", out)
        self.assertNotIn("DexCap", out)

    def test_stdlib_only(self):
        src = (ROOT / REL).read_text()
        self.assertIsNone(
            re.search(
                r"^\s*(import|from)\s+(numpy|scipy|torch|pandas|control|lerobot)",
                src,
                flags=re.M,
            )
        )

    def test_stdout_matches_expected(self):
        run = subprocess.run(
            [sys.executable, str(ROOT / REL)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(run.stdout, (ROOT / EXP).read_text())


if __name__ == "__main__":
    unittest.main()
