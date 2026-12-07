#!/usr/bin/env python3
"""Maintainer check for batch-48 PR1 Keysight Table 1 out-of-band error toy."""
from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = Path("examples/month-1/bench-multimeter/keysight_ac_out_of_band_error_toy.py")
EXP = Path("examples/month-1/expected/keysight_ac_out_of_band_error_toy.txt")


class KeysightAcOutOfBandErrorToyTests(unittest.TestCase):
    def test_prints_official_literals_and_hand_calcs(self):
        out = (ROOT / EXP).read_text()
        self.assertIn("CF = 1/√d = 1/√(t_p/T) = 1/√(prf × t_p)", out)
        self.assertIn("f1 = 1/t_p", out)
        self.assertIn("f1 = (CF²)(prf)", out)
        self.assertIn("Table 1. Typical error for various pulse waveforms as a function of input pulse frequency.", out)
        self.assertIn("-0.18%", out)
        self.assertIn("follow official prf = 1000 Hz", out)
        self.assertIn("hand_calc 手算 f1 = (CF²)(prf) = (9)(1000) = 9000 Hz", out)
        self.assertIn("hand_calc 手算 Table1 CF=5 @ prf=2000: cell -0.88%", out)
        self.assertIn("CF ≤ 10", out)
        self.assertIn("300 kHz", out)
        self.assertIn("10 kHz", out)
        self.assertIn("1 MW", out)
        self.assertIn("850 kW", out)
        self.assertIn("160 kW", out)
        self.assertIn("16 kW", out)
        self.assertIn("1 MΩ", out)
        self.assertIn("B_crest_only", out)
        self.assertIn("C_cf_gt_10", out)
        self.assertIn("B loses", out)
        self.assertIn("outside official validity", out)
        self.assertIn("code_change_after_first_run: comment-only", out)
        self.assertIn("official_first_run 2026-12-07 13:07:48 Asia/Shanghai", out)
        self.assertIn("以原文为准", out)
        self.assertIn("本页未运行", out)
        self.assertIn("already_taught_not_new", out)
        self.assertNotIn("batch-48", out)
        self.assertNotIn("b48p1", out)
        self.assertNotIn("GraspVLA", out)
        self.assertIn("do_not_teach: pdftotext artefact f1=(CF2)(prf) as official print", out)
        self.assertNotIn("official_f1: f1=(CF2)(prf)", out)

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

    def test_check_sh_hook_with_bench_toys(self):
        hook = (ROOT / "examples/month-1/check.sh").read_text()
        self.assertIn("keysight_ac_out_of_band_error_toy", hook)
        self.assertLess(
            hook.index("true_rms_vs_average_responding_toy"),
            hook.index("keysight_ac_out_of_band_error_toy"),
        )
        self.assertLess(
            hook.index("keysight_ac_out_of_band_error_toy"),
            hook.index("exit $fail"),
        )


if __name__ == "__main__":
    unittest.main()
