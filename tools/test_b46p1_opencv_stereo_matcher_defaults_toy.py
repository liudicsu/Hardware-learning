#!/usr/bin/env python3
"""Independent checks for the official OpenCV stereo matcher defaults toy."""

from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = Path("examples/month-5/camera-calibration/opencv_stereo_matcher_defaults_toy.py")
EXP = Path("examples/month-5/expected/opencv_stereo_matcher_defaults_toy.txt")


class OpencvStereoMatcherDefaultsToyTests(unittest.TestCase):
    def test_prints_official_contracts_and_hand_calc(self):
        run = subprocess.run(
            [sys.executable, str(ROOT / REL)],
            check=True,
            capture_output=True,
            text=True,
        )
        out = run.stdout
        self.assertIn("work_plan 30+30+40+50+30=180", out)
        self.assertIn(
            "cv.StereoBM.create(numDisparities=112, blockSize=15)", out
        )
        self.assertIn("about 106 for the Aloe pair", out)
        self.assertIn("setSpeckleRange(32) allows a difference of 2 pixels", out)
        self.assertIn("block = 5", out)
        self.assertIn("P1=8 * block**2, P2=32 * block**2", out)
        self.assertIn("uniquenessRatio=10", out)
        self.assertIn("speckleRange=2", out)
        self.assertIn("8 * cn * blockSize**2", out)
        self.assertIn("32 * cn * blockSize**2", out)
        self.assertIn("STEREO_SGBM_MODE_SGBM", out)
        self.assertIn("STEREO_SGBM_MODE_HH", out)
        self.assertIn("STEREO_SGBM_MODE_SGBM_3WAY", out)
        self.assertIn("roughly ten times slower", out)
        self.assertIn("16-bit with 4 fractional bits", out)
        self.assertIn("f = 3740", out)
        self.assertIn("B = 0.160", out)
        self.assertIn("d_{offs} = 270", out)
        self.assertIn("doffs = 270 / 2 = 135", out)
        self.assertIn("P1 = 8 x 5^2 = 200", out)
        self.assertIn("P2 = 32 x 5^2 = 800", out)
        self.assertIn("32 / 16 = 2", out)
        self.assertIn("already_taught_not_matcher_contracts", out)
        self.assertIn("code_change_after_first_run: None", out)
        self.assertIn("以原文为准", out)
        self.assertIn("本页未运行", out)
        self.assertIn("under_fails_on_every_seed=5/5", out)
        self.assertNotIn("batch-46", out)
        self.assertNotIn("b46p1", out)
        self.assertNotIn("GraspVLA", out)
        self.assertNotIn("PointVLA Figure 6", out)
        self.assertNotIn("numDisparities=16, blockSize=15", out)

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
