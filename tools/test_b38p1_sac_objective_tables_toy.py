#!/usr/bin/env python3
"""Independent contract tests for the official SAC Eq. 1-4 / Tables 1-2 toy; stdlib only."""
from __future__ import annotations

import importlib.util
import math
import subprocess
import sys
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = "examples/month-7/rl-manipulation-sim/sac_objective_tables_toy.py"
EXP = "examples/month-7/expected/sac_objective_tables_toy.txt"
PROCESS = r"(?i)\bbatch\b|\bPR ?\d+\b|sources? notes?\b|来源说明|来源笔记|this batch|本批|this round|本轮|polish|\b[bB]\d{1,2}p(?:\d|ol)\b|opencode|deepseek|\bGLM\b|\bMiMo\b|LongCat|MiniMax"


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


toy = load("sac_objective_tables_toy", REL)


def run(rel: str) -> str:
    return subprocess.run(
        [sys.executable, str(ROOT / rel)], check=True, capture_output=True, text=True
    ).stdout


def d4(value: float) -> str:
    q = Decimal(format(value, ".12f"))
    return f"{q.quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP):f}"


class Common(unittest.TestCase):
    def test_official_tables_and_hand_calc(self):
        self.assertEqual(toy.WORK_PLAN, "30+25+50+40+35=180")
        self.assertEqual(toy.TABLE1_OPTIMIZER, "Adam")
        self.assertEqual(toy.TABLE1_LEARNING_RATE, "3 \u00b7 10\u207b\u2074")
        self.assertEqual(toy.TABLE1_GAMMA, Decimal("0.99"))
        self.assertEqual(toy.TABLE1_REPLAY_BUFFER, "10\u2076")
        self.assertEqual(toy.TABLE1_HIDDEN_LAYERS, 2)
        self.assertEqual(toy.TABLE1_HIDDEN_UNITS, 256)
        self.assertEqual(toy.TABLE1_MINIBATCH, 256)
        self.assertEqual(toy.TABLE1_NONLINEARITY, "ReLU")
        self.assertEqual(toy.TABLE1_SAC_TAU, Decimal("0.005"))
        self.assertEqual(toy.TABLE1_SAC_TARGET_INTERVAL, 1)
        self.assertEqual(toy.TABLE1_SAC_GRAD_STEPS, 1)
        self.assertEqual(toy.TABLE1_HARD_TAU, Decimal("1"))
        self.assertEqual(toy.TABLE1_HARD_TARGET_INTERVAL, 1000)
        self.assertEqual(toy.TABLE1_HARD_GRAD_STEPS_EXCEPT_HUMANOIDS, 4)
        self.assertEqual(toy.TABLE1_HARD_GRAD_STEPS_HUMANOIDS, 1)
        self.assertEqual(
            toy.TABLE2,
            (
                ("Hopper-v1", 3, 5),
                ("Walker2d-v1", 6, 5),
                ("HalfCheetah-v1", 6, 5),
                ("Ant-v1", 8, 5),
                ("Humanoid-v1", 17, 20),
                ("Humanoid (rllab)", 21, 10),
            ),
        )
        scales = {row[2] for row in toy.TABLE2}
        self.assertEqual(scales, {5, 10, 20})
        self.assertEqual(toy.HER_TOY_Q_STEPSIZE, Decimal("0.35"))
        self.assertEqual(toy.LATER_DEFAULT_ALPHA, Decimal("0.2"))
        v = 0.5 * (2.0 - math.log(0.5)) + 0.5 * (0.0 - math.log(0.5))
        dropped = 0.5 * 2.0 + 0.5 * 0.0
        self.assertEqual(d4(v), "1.6931")
        self.assertEqual(d4(dropped), "1.0000")
        self.assertNotEqual(d4(v), d4(dropped))
        src = (ROOT / REL).read_text()
        for marker in ("本页未运行", "以论文为准", "手算", "not presented as new"):
            self.assertIn(marker, src)
        self.assertNotRegex(src, PROCESS)
        self.assertNotRegex((ROOT / EXP).read_text(), PROCESS)
        self.assertNotIn("1812.05905", src)
        self.assertNotIn("1812.05905", (ROOT / EXP).read_text())

    def test_stdlib_only(self):
        src = (ROOT / REL).read_text()
        self.assertNotRegex(
            src, r"^\s*(import|from)\s+(numpy|scipy|torch|pandas|control|lerobot)"
        )

    def test_stdout_matches_expected_and_prints_official_rows(self):
        out = run(REL)
        expected = (ROOT / EXP).read_text()
        self.assertEqual(out, expected)
        for token in (
            "official_eq1 ",
            "official_eq2 ",
            "official_eq3 ",
            "official_eq4 ",
            "\u225c",
            "official_eq3_has_visible_alpha false",
            "table1 optimizer Adam",
            "table1 learning_rate 3 \u00b7 10\u207b\u2074",
            "table1 discount_gamma 0.99",
            "table1 replay_buffer 10\u2076",
            "table1 SAC tau 0.005",
            "table1 SAC_hard_target_update interval 1000",
            "table1 SAC_hard_target_update gradient_steps_except_humanoids 4",
            "table1 SAC_hard_target_update gradient_steps_humanoids 1",
            "table2 Hopper-v1  3  5",
            "table2 Walker2d-v1  6  5",
            "table2 HalfCheetah-v1  6  5",
            "table2 Ant-v1  8  5",
            "table2 Humanoid-v1  17  20",
            "table2 Humanoid (rllab)  21  10",
            "table2 distinct_reward_scales 5 10 20",
            "hand_calc official_soft_V=",
            "1.6931",
            "hand_calc dropped_entropy_V=",
            "1.0000",
            "work_plan 30+25+50+40+35=180",
            "手算",
            "predeclared_lose treating_her_toy_q_learning_step_size_alpha_0.35_as_paper_temperature_alpha is false: held",
            "predeclared_lose treating_later_default_alpha_0.2_or_uncited_automatic_temperature_as_official_table_1_or_2 is false: held",
            "predeclared_lose dropping_entropy_term_and_calling_V_official_eq3_soft_value is false: held",
            "predeclared_lose treating_table2_reward_scale_5_as_universal is false: held",
            "not a SAC, SB3, ManiSkill, or MuJoCo run",
        ):
            self.assertIn(token, out)
        self.assertIn("not a Table 1 or Table 2 entry", out)
        self.assertIn("hand_calc dropped_entropy_V_equals_official_soft_V false", out)


if __name__ == "__main__":
    unittest.main()
