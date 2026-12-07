#!/usr/bin/env python3
"""Maintainer check for batch-47 PR1 leftover-row Ziegler–Nichols toy."""
from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = Path("examples/month-3/pid-control/ziegler_nichols_pi_pd_pessen_toy.py")
EXP = Path("examples/month-3/expected/ziegler_nichols_pi_pd_pessen_toy.txt")


class ZieglerNicholsPiPdPessenToyTests(unittest.TestCase):
    def test_prints_official_literals_and_hand_calcs(self):
        out = (ROOT / EXP).read_text()
        self.assertIn("Kp=0.45 Ku", out)
        self.assertIn("Ti=(5/6) Tu", out)
        self.assertIn("Ki=0.54 Ku/Tu", out)
        self.assertIn("Kp=0.8 Ku", out)
        self.assertIn("Td=0.125 Tu", out)
        self.assertIn("Kd=0.10 Ku Tu", out)
        self.assertIn("Kp=0.7 Ku", out)
        self.assertIn("Ti=0.4 Tu", out)
        self.assertIn("Td=0.15 Tu", out)
        self.assertIn("Ki=1.75 Ku/Tu", out)
        self.assertIn("Kd=0.105 Ku Tu", out)
        self.assertIn("hand_calc PI: Kp=0.45*3.8069=1.713105", out)
        self.assertIn("Ti=(5/6)*1.7106=1.4255", out)
        self.assertIn("Ki=0.54*3.8069/1.7106=1.201757", out)
        self.assertIn("hand_calc PD: Kp=0.8*3.8069=3.04552", out)
        self.assertIn("Td=0.125*1.7106=0.213825", out)
        self.assertIn("Kd=0.10*3.8069*1.7106=0.651208", out)
        self.assertIn("hand_calc Pessen: Kp=0.7*3.8069=2.66483", out)
        self.assertIn("Ti=0.4*1.7106=0.68424", out)
        self.assertIn("Td=0.15*1.7106=0.25659", out)
        self.assertIn("Ki=1.75*3.8069/1.7106=3.894584", out)
        self.assertIn("Kd=0.105*3.8069*1.7106=0.683769", out)
        self.assertIn("already_taught_not_these_leftover_rows", out)
        self.assertIn("cross_ref_some_overshoot", out)
        self.assertIn("B_PD loses vs A_PI and vs C_Pessen on late_abs_err", out)
        self.assertIn("paired B_PD-A_PI late_abs_err: 0.1631+-0.0153", out)
        self.assertIn("code_change_after_first_run: comment-only", out)
        self.assertIn("以原文为准", out)
        self.assertIn("本页未运行", out)
        self.assertNotIn("batch-47", out)
        self.assertNotIn("b47p1", out)
        self.assertNotIn("GraspVLA", out)
        self.assertNotIn("0.83 Tu", out)

    def test_stdlib_only(self):
        src = (ROOT / REL).read_text()
        self.assertIsNone(
            re.search(
                r"^\s*(import|from)\s+(numpy|scipy|torch|pandas|control|lerobot|cv2)",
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
