"""Maintainer check for batch-50 PR1 QoS liveliness / lease-duration toy."""
from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = Path("examples/month-4/ros2-graph/qos_liveliness_lease_toy.py")
EXP = Path("examples/month-4/expected/qos_liveliness_lease_toy.txt")


class TestQosLivelinessLeaseToy(unittest.TestCase):
    def test_stdout_matches_expected(self):
        run = subprocess.run(
            [sys.executable, str(ROOT / REL)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(run.stdout, (ROOT / EXP).read_text())

    def test_expected_contracts(self):
        out = (ROOT / EXP).read_text()
        self.assertIn("default liveliness policy = system default", out)
        self.assertIn("Automatic | Manual by topic | No", out)
        self.assertIn("Manual by topic | Automatic | Yes", out)
        self.assertIn("Default | x | No", out)
        self.assertIn("Liveliness lost:", out)
        self.assertIn("Liveliness changed:", out)
        self.assertIn("wrong_delivery 8.0000+-0.0000", out)
        self.assertIn("official Automatic->Manual by topic No", out)
        self.assertIn("official Default->x No", out)
        self.assertIn("lost_events 1.0000+-0.0000", out)
        self.assertIn("code_change_after_first_run: comment-only", out)
        self.assertIn("official_first_run 2026-12-07 19:18:19 Asia/Shanghai", out)
        self.assertIn("以原文为准", out)
        self.assertIn("本页未运行", out)
        self.assertIn("hand_calc 手算 LEASE_X = 20.0000 ms", out)
        self.assertNotIn("batch-50", out)
        self.assertNotIn("b50p1", out)

    def test_stdlib_only(self):
        src = (ROOT / REL).read_text()
        self.assertIsNone(
            re.search(
                r"^\s*(import|from)\s+(numpy|scipy|torch|pandas|control|lerobot|cv2)",
                src,
                flags=re.M,
            )
        )
        self.assertNotIn("batch-50", src)
        self.assertNotIn("b50p1", src)

    def test_check_sh_hook_with_ros2_graph_toys(self):
        hook = (ROOT / "examples/month-4/check.sh").read_text()
        self.assertIn("qos_liveliness_lease_toy", hook)
        self.assertLess(
            hook.index("qos_deadline_lifespan_toy"),
            hook.index("qos_liveliness_lease_toy"),
        )
        self.assertLess(
            hook.index("qos_liveliness_lease_toy"),
            hook.index("exit $fail"),
        )


if __name__ == "__main__":
    unittest.main()
