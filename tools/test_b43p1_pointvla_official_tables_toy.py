#!/usr/bin/env python3
"""Independent tests for pointvla_official_tables_toy.py (batch-43 PR1)."""

from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = Path("examples/month-7/depth-pointcloud/pointvla_official_tables_toy.py")
EXP = Path("examples/month-7/expected/pointvla_official_tables_toy.txt")


class PointVLAOfficialTablesToy(unittest.TestCase):
    def test_printed_official_cells_and_typography(self):
        out = (ROOT / EXP).read_text()
        self.assertIn("work_plan 30+30+40+50+30=180", out)
        self.assertIn("paper figures, not a RoboTwin or UR5e reproduction", out)
        self.assertIn("Table 1. Experimental results for long-horizon task on bimanual UR5e.", out)
        self.assertIn("OpenVLA [24]", out)
        self.assertIn("OpenVLA [25]", out)
        self.assertIn("official_table1 Octo [34]: 1/11 | 1/11 | 0 | 0 | 0 | 0.27", out)
        self.assertIn("official_table1 PointVLA: 3/11 | 1/11 | 1/11 | 2/11 | 2/11 | 2.36", out)
        self.assertIn("lone official 0, not 0/11", out)
        self.assertIn("by 0.64", out)
        self.assertIn("hand_calc official Avg. Len. margin: 2.36 - 1.72 = 0.64 手算", out)
        self.assertIn("Success Rate | 0/3 | 0/3 | 0/3 | 0/3 | 3/3", out)
        self.assertIn("Figure 8. Height adaptability for PointVLA.", out)
        self.assertIn("Table Height/ Model", out)
        self.assertIn("official_figure8 row: 52mm | 0/5 | 0/5 | 0/5 | 0/5 | 5/5", out)
        self.assertIn("no printed Success Rate row label", out)
        self.assertIn("no official training-height 3mm table row", out)
        self.assertIn("this foam layer was 3mm thick", out)
        self.assertIn("52mm", out)
        self.assertIn("AglieX arms resembling the Aloha platform.", out)
        self.assertIn("Bimanual AgileX", out)
        self.assertIn("6-DoF AgileX", out)
        self.assertIn("tight 15Hz", out)
        self.assertIn("tight 30Hz", out)
        self.assertIn("320 \u00d7 180", out)
        self.assertIn("(0, 1, 2)", out)
        self.assertIn("tested 100 times", out)
        self.assertIn("47.7 \u00b1 7.4", out)
        self.assertIn("61.2 \u00b1 4.8", out)
        self.assertIn("96.1 \u00b1 1.9", out)
        self.assertIn("code_change_after_first_run None", out)
        self.assertIn("以论文为准", out)
        self.assertIn("本页未运行", out)
        self.assertNotIn("official_figure8 row: Success Rate", out)
        self.assertNotIn("official_figure8 row: 3mm", out)
        self.assertNotIn("0/11 | 0 | 0 | 0.27", out)
        self.assertNotIn("batch-43", out)
        self.assertNotIn("Figure 6", out)
        self.assertNotIn("GraspVLA", out)
        self.assertNotIn("QuickGrasp", out)
        self.assertNotIn("DexCap", out)
        self.assertIn("2.36 - 1.72 = 0.64", out)
        self.assertNotIn("2.36 \u2212 1.72", out)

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
