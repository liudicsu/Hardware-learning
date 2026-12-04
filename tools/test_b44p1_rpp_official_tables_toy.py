#!/usr/bin/env python3
"""Independent checks for the official RPP Table 1 / Table 2 toy."""

from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = Path("examples/month-4/slam-nav/rpp_official_tables_toy.py")
EXP = Path("examples/month-4/expected/rpp_official_tables_toy.txt")


class RppOfficialTablesToyTests(unittest.TestCase):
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
            "official_table1 caption: Table 1 Result of the Blind Turning Experiment.",
            out,
        )
        self.assertIn("official_table1 header: PP | APP | RPP", out)
        self.assertIn(
            "official_table1 row: Avg Stopped Distance (m) | 0.15 | 0.16 | 0.24",
            out,
        )
        self.assertIn(
            "official_table2 caption: Table 2 Result of the confined corridor experiment.",
            out,
        )
        self.assertIn(
            "official_table2 row: Average Distance to Path (m) | 0.100 | 0.059 | 0.052",
            out,
        )
        self.assertIn(
            "official_path_tracking: mean tracking error RPP 0.03m / APP 0.10m / PP 0.19m",
            out,
        )
        self.assertIn("33%", out)
        self.assertIn("8cm", out)
        self.assertIn("14%", out)
        self.assertIn("1.5 meters", out)
        self.assertIn("0.7 m", out)
        self.assertIn("Adaptative Pure Pursuit", out)
        self.assertIn("0.2m/s²", out)
        self.assertIn("3.2rad/s²", out)
        self.assertNotIn("unit rad/s^2 as printed", out)
        self.assertIn("Adaptive Pure Pursuit", out)
        self.assertIn("0.24 - 0.16 = 0.08", out)
        self.assertNotIn("0.24 \u2212 0.16", out)
        self.assertIn("code_change_after_first_run print-only: ASCII caret m/s^2 / rad/s^2 -> superscript m/s² / rad/s²; table cells and hand calc unchanged", out)
        self.assertIn("以论文为准", out)
        self.assertIn("本页未运行", out)
        self.assertNotIn("batch-44", out)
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
