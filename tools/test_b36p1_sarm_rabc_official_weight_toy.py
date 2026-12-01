#!/usr/bin/env python3
"""Independent contract tests for the official SARM / RA-BC weight toy; stdlib only."""
from __future__ import annotations

import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = "examples/month-10/vla-rl-finetune/sarm_rabc_official_weight_toy.py"
EXP = "examples/month-10/expected/sarm_rabc_official_weight_toy.txt"
PROCESS = r"(?i)\bbatch\b|\bPR ?\d+\b|sources? notes?\b|来源说明|来源笔记|this batch|本批|this round|本轮|polish|\b[bB]\d{1,2}p(?:\d|ol)\b|opencode|deepseek|\bGLM\b|\bMiMo\b|LongCat|MiniMax"


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


toy = load("sarm_rabc_official_weight_toy", REL)


def run(rel: str) -> str:
    return subprocess.run(
        [sys.executable, str(ROOT / rel)], check=True, capture_output=True, text=True
    ).stdout


class Common(unittest.TestCase):
    def test_labels_and_rounding(self):
        self.assertEqual(toy.NUM_ZERO, 1e-9)
        self.assertAlmostEqual(toy.CLEAR_FRAC, 0.2000)
        self.assertAlmostEqual(toy.KAPPA, 0.01)
        self.assertAlmostEqual(toy.EPSILON, 1e-6)
        self.assertEqual(toy.TEACHING_DELTA, 5)
        self.assertEqual(toy.ALPHAS, (0.20, 0.50, 0.30))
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
        order_src = src[src.index("def verdict") : src.index("def mean(")]
        self.assertLess(order_src.index("all(d == 0.0 for d in diffs)"), order_src.index("abs(m) < NUM_ZERO"))
        self.assertLess(order_src.index("abs(m) < NUM_ZERO"), order_src.index("if abs(m) <= s:"))
        self.assertLess(order_src.index("if abs(m) <= s:"), order_src.index("CLEAR_FRAC"))
        self.assertIn("abs(m) < CLEAR_FRAC", order_src)
        self.assertNotRegex(src, PROCESS)
        self.assertNotRegex((ROOT / EXP).read_text(), PROCESS)

    def test_stdlib_only(self):
        src = (ROOT / REL).read_text()
        self.assertNotRegex(src, r"^\s*(import|from)\s+(numpy|scipy|torch|pandas|control)")

    def test_official_formulas_and_defaults(self):
        self.assertAlmostEqual(
            toy.official_progress(toy.PROGRESS_SHORT, 60.0), 0.45
        )
        self.assertAlmostEqual(
            toy.official_progress(toy.PROGRESS_LONG, 60.0), 0.45
        )
        self.assertNotAlmostEqual(
            toy.duration_linear(toy.PROGRESS_SHORT, 60.0),
            toy.duration_linear(toy.PROGRESS_LONG, 60.0),
        )
        self.assertAlmostEqual(toy.in_stage_delta((40, 40, 40), 1), 0.0625)
        self.assertAlmostEqual(sum(toy.ALPHAS), 1.0)
        # Official Eq. 8-9: high-quality sample gets 1; backward gets 0.
        mu, sd = 0.02, 0.01
        self.assertEqual(toy.official_weight(0.05, mu, sd), 1.0)
        self.assertEqual(toy.official_weight(-0.01, mu, sd), 0.0)
        mid = toy.official_weight(0.005, mu, sd)
        self.assertGreater(mid, 0.0)
        self.assertLess(mid, 1.0)
        self.assertEqual(mid, toy.soft_weight(0.005, mu, sd))

    def test_expected_output(self):
        out = run(REL)
        expected = (ROOT / EXP).read_text()
        self.assertEqual(out, expected)
        self.assertIn("official --sample_weighting.kappa default=0.0100", out)
        self.assertIn("official --sample_weighting.epsilon default=1e-06", out)
        self.assertIn("teaching Delta=5, not an official SARM default chunk_size", out)
        self.assertIn("work_plan 30+25+50+40+35=180", out)
        self.assertIn("clear_frac=0.2000", out)
        self.assertIn("hand_calc official progress at stage 2 tau=0.50: 0.2000+0.5000*0.5000=0.4500", out)
        self.assertIn(
            "paired official short-long progress at same tau: 0.0000+-0.0000: tie: identical on every sample",
            out,
        )
        self.assertIn(
            "paired duration-linear short-long progress at same tau: 0.0938+-0.0632: clear gap, not a tie (|m| > sd); same sign on all 6 samples",
            out,
        )
        self.assertIn("large_delta mean official weight on positive samples=1.0000", out)
        self.assertIn(
            "paired official-uniform weights on positive large-delta samples: 0.0000+-0.0000: tie: identical on every sample",
            out,
        )
        self.assertIn("Pre-declared lose, kept. Do not silently raise kappa.", out)
        self.assertIn("mid_band count in [0, kappa]=6", out)
        self.assertIn("mid_band mean official_w=0.5786", out)
        self.assertIn("mid M1_s1 0.0040 mid 0.3351 0.3351 1.0000 0.0000", out)
        self.assertIn("本页未运行", out)
        self.assertIn("以文档为准", out)
        self.assertNotIn("official SARM default chunk_size=50", out)
        self.assertNotIn("max(mu, 0)", out)

    def test_hook_before_exit(self):
        hook = (ROOT / "examples/month-10/check.sh").read_text()
        self.assertIn("sarm_rabc_official_weight_toy.txt", hook)
        self.assertLess(hook.index("thinkact_visual_latent_toy"), hook.index("sarm_rabc_official_weight_toy"))
        self.assertLess(hook.index("sarm_rabc_official_weight_toy"), hook.index("exit $fail"))
        self.assertGreater(hook.index("exit $fail"), hook.rindex("sarm_rabc_official_weight_toy"))
        after_new = hook[hook.rindex("sarm_rabc_official_weight_toy") :]
        self.assertIn("exit $fail", after_new)
        self.assertNotRegex(after_new.split("exit $fail")[0], r"python3 \"\$M10/")


if __name__ == "__main__":
    unittest.main()
