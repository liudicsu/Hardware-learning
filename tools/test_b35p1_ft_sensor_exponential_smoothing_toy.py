#!/usr/bin/env python3
"""Independent contract tests for the F/T exponential-smoothing toy; stdlib only."""
from __future__ import annotations

import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = "examples/month-9/effort-admittance/ft_sensor_exponential_smoothing_toy.py"
EXP = "examples/month-9/expected/ft_sensor_exponential_smoothing_toy.txt"
PROCESS = r"(?i)\bbatch\b|\bPR ?\d+\b|sources? notes?\b|来源说明|来源笔记|this batch|本批|this round|本轮|polish|\b[bB]\d{1,2}p(?:\d|ol)\b|opencode|deepseek|\bGLM\b|\bMiMo\b|LongCat|MiniMax"


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


toy = load("ft_sensor_exponential_smoothing_toy", REL)


def run(rel: str) -> str:
    return subprocess.run(
        [sys.executable, str(ROOT / rel)], check=True, capture_output=True, text=True
    ).stdout


class Common(unittest.TestCase):
    def test_labels_and_rounding(self):
        self.assertEqual(toy.NUM_ZERO, 1e-9)
        self.assertAlmostEqual(toy.CLEAR_FRAC, 0.2000)
        self.assertAlmostEqual(toy.ALPHA_OFFICIAL, 0.05)
        self.assertAlmostEqual(toy.ALPHA_PASS, 1.0)
        self.assertAlmostEqual(toy.ALPHA_HOLD, 0.0)
        self.assertAlmostEqual(toy.Y0, 0.0)
        self.assertAlmostEqual(toy.STEP_N, 10.0)
        self.assertAlmostEqual(toy.GRAVITY_N, 2.0)
        self.assertEqual(toy.N_PRE, 4)
        self.assertEqual(toy.N_POST, 20)
        self.assertEqual(toy.PULSE_WIDTH, 3)
        self.assertEqual(toy.WORK_PLAN, "30+25+50+40+35=180")
        self.assertIn("tie: identical on every sample", toy.verdict([1.0] * 3, [1.0] * 3))
        v = toy.verdict([1e-16, -2e-16, 3e-16, 0.0, 1e-16], [0.0] * 5)
        self.assertIn("numerically zero (floating-point residue), effectively a tie", v)
        self.assertIn("near-tie", toy.verdict([1.0, 3.0, 2.0, 1.5, 2.5], [2.0] * 5))
        self.assertIn("clear gap", toy.verdict([5.0, 5.1, 4.9, 5.2, 5.0], [1.0] * 5))
        self.assertIn("small but consistent", toy.verdict([10.5, 10.6, 10.4, 10.5, 10.5], [10.0] * 5))
        self.assertIn("1 of 5 seeds has the opposite sign", toy.verdict([5.0, 5.0, 5.0, 5.0, -0.5], [0.0] * 5))
        self.assertEqual(toy.num(0.12345), "0.1235")
        self.assertEqual(toy.num(0.0), "0.0000")
        src = (ROOT / REL).read_text()
        for marker in ("本页未运行", "declared before the first run", "以文档为准"):
            self.assertIn(marker, src)
        order_src = src[src.index("def verdict") : src.index("def first_post")]
        self.assertLess(order_src.index("all(d == 0.0 for d in diffs)"), order_src.index("abs(m) < NUM_ZERO"))
        self.assertLess(order_src.index("abs(m) < NUM_ZERO"), order_src.index("if abs(m) <= s:"))
        self.assertLess(order_src.index("if abs(m) <= s:"), order_src.index("CLEAR_FRAC"))
        self.assertIn("abs(m) < CLEAR_FRAC", order_src)
        self.assertNotRegex(src, PROCESS)
        self.assertNotRegex((ROOT / EXP).read_text(), PROCESS)

    def test_stdlib_only(self):
        src = (ROOT / REL).read_text()
        self.assertNotRegex(src, r"^\s*(import|from)\s+(numpy|scipy|torch|pandas|control)")

    def test_official_recurrence_and_endpoints(self):
        self.assertEqual(toy.exponential_smoothing(10.0, 0.0, 0.05), 0.5)
        self.assertEqual(toy.exponential_smoothing(10.0, 3.0, 1.0), 10.0)
        self.assertEqual(toy.exponential_smoothing(10.0, 3.0, 0.0), 3.0)
        comp = toy.step_compensated()
        official = toy.filter_series(comp, 0.05, 0.0)
        passthrough = toy.filter_series(comp, 1.0, 0.0)
        hold = toy.filter_series(comp, 0.0, 0.0)
        self.assertEqual(passthrough, comp)
        self.assertTrue(all(y == 0.0 for y in hold))
        self.assertAlmostEqual(official[toy.N_PRE], 0.5)
        terminal = toy.STEP_N * (1 - (1 - toy.ALPHA_OFFICIAL) ** toy.N_POST)
        self.assertAlmostEqual(official[-1], terminal)
        raws = toy.step_raw()
        official_order = toy.official_order(raws, 0.05)
        self.assertEqual(official_order, official)
        reversed_order = toy.reversed_order(raws, 0.05)
        self.assertAlmostEqual(reversed_order[0], -1.9)
        self.assertNotEqual(reversed_order[toy.N_PRE], official_order[toy.N_PRE])

    def test_expected_output(self):
        out = run(REL)
        expected = (ROOT / EXP).read_text()
        self.assertEqual(out, expected)
        self.assertIn("ft_sensor.filter_coefficient default_value=0.05", out)
        self.assertIn("y = alpha * current_raw_value + (1 - alpha) * last_smoothed_value", out)
        self.assertIn("Alpha is between 0 and 1.", out)
        self.assertIn("gravity compensation, then exponentialSmoothing", out)
        self.assertIn("work_plan 30+25+50+40+35=180", out)
        self.assertIn("clear_frac=0.2000", out)
        self.assertIn("hand_calc first official post-step: 0.0500*10.0000+(1-0.0500)*0.0000=0.5000", out)
        self.assertIn("hand_calc official terminal after 20 step samples: 10.0000*(1-(1-0.0500)^20)=6.4151", out)
        self.assertIn("A_official 0.0500 0.5000 6.4151 no no", out)
        self.assertIn("B_passthrough 1.0000 10.0000 10.0000 yes no", out)
        self.assertIn("C_hold 0.0000 0.0000 0.0000 no yes", out)
        self.assertIn("paired B-compensated step series: 0.0000+-0.0000: tie: identical on every sample", out)
        self.assertIn(
            "paired A last_y vs hand_calc terminal: -5.329e-15+-0.0000: numerically zero (floating-point residue), effectively a tie",
            out,
        )
        self.assertIn(
            "paired C-A last_y: -6.4151+-0.0000: clear gap, not a tie (|m| > sd); same sign on all 1 samples",
            out,
        )
        self.assertIn("hand_calc official pulse samples: 0.5000, 0.9750, 1.4263", out)
        self.assertIn("hand_calc reversed first sample: 0.0500*2.0000+(1-0.0500)*0.0000-2.0000=-1.9000", out)
        self.assertIn(
            "Arm C lose mode, declared before the first run: alpha=0 is pre-declared as still following the post-compensation step",
            out,
        )
        self.assertIn("example test_params.yaml filter_coefficient=0.005 is an example override, not the official default", out)
        self.assertIn("本页未运行", out)
        self.assertIn("以文档为准", out)
        self.assertNotIn("0.2 is the official default", out)

    def test_hook_before_exit(self):
        hook = (ROOT / "examples/month-9/check.sh").read_text()
        self.assertIn("ft_sensor_exponential_smoothing_toy.txt", hook)
        self.assertLess(hook.index("chatvla2_reasoning_following_toy"), hook.index("ft_sensor_exponential_smoothing_toy"))
        self.assertLess(hook.index("ft_sensor_exponential_smoothing_toy"), hook.index("exit $fail"))
        self.assertGreater(hook.index("exit $fail"), hook.rindex("ft_sensor_exponential_smoothing_toy"))
        after_new = hook[hook.rindex("ft_sensor_exponential_smoothing_toy") :]
        self.assertIn("exit $fail", after_new)
        self.assertNotRegex(after_new.split("exit $fail")[0], r"python3 \"\$M9/")


if __name__ == "__main__":
    unittest.main()
