#!/usr/bin/env python3
"""Independent contract tests for the official Peng Table I-III / timing / Algorithm 1 toy; stdlib only."""
from __future__ import annotations

import importlib.util
import math
import re
import subprocess
import sys
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = "examples/month-7/sim-to-real/peng_dynamics_randomization_tables_toy.py"
EXP = "examples/month-7/expected/peng_dynamics_randomization_tables_toy.txt"
PROCESS = r"(?i)\bbatch\b|\bPR ?\d+\b|sources? notes?\b|来源说明|来源笔记|this batch|本批|this round|本轮|polish|\b[bB]\d{1,2}p(?:\d|ol)\b|opencode|deepseek|\bGLM\b|\bMiMo\b|LongCat|MiniMax"


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


toy = load("peng_dynamics_randomization_tables_toy", REL)


def run(rel: str) -> str:
    return subprocess.run(
        [sys.executable, str(ROOT / rel)], check=True, capture_output=True, text=True
    ).stdout


def d4(value: float) -> str:
    q = Decimal(format(value, ".12f"))
    return f"{q.quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP):f}"


class Common(unittest.TestCase):
    def test_official_contracts_and_hand_calc(self):
        self.assertEqual(toy.WORK_PLAN, "30+25+50+40+35=180")
        self.assertEqual(toy.DT0, 0.04)
        self.assertEqual(toy.SIM_DT, 0.002)
        self.assertEqual(toy.STEPS_PER_CONTROL, 20)
        self.assertEqual(toy.N_CONTROL, 100)
        self.assertEqual(toy.GOAL_THRESH, 0.07)
        self.assertEqual(toy.PUCK_MASS_REAL, 0.2)
        self.assertEqual(toy.PUCK_RADIUS, 0.065)
        self.assertEqual(toy.OBS_NOISE_FRAC, 0.05)
        self.assertEqual(toy.EXPLORE_RAD, 0.01)
        self.assertEqual(toy.K_HER, 0.8)
        self.assertEqual(toy.ANDRY_K, 4)
        self.assertEqual(toy.LAMBDA_LO, 125.0)
        self.assertEqual(toy.LAMBDA_HI, 1000.0)
        self.assertEqual(toy.TRI, "\u25b3")
        self.assertEqual(d4(toy.STEPS_PER_CONTROL * toy.SIM_DT), "0.0400")
        self.assertEqual(d4(toy.N_CONTROL * toy.DT0), "4.0000")
        self.assertEqual(d4(1.0 / toy.LAMBDA_LO), "0.0080")
        self.assertEqual(d4(1.0 / toy.LAMBDA_HI), "0.0010")
        self.assertEqual(d4(toy.ANDRY_K / (toy.ANDRY_K + 1)), "0.8000")
        self.assertEqual(
            toy.TABLE2,
            (
                ("LSTM", "0.91 +- 0.03", "0.89 +- 0.06", 28),
                ("FF no Rand", "0.51 +- 0.05", "0.0 +- 0.0", 10),
                ("FF", "0.83 +- 0.04", "0.67 +- 0.14", 12),
                ("FF + Hist", "0.87 +- 0.03", "0.70 +- 0.10", 20),
            ),
        )
        self.assertEqual(
            toy.TABLE3[0],
            ("all", "0.89 +- 0.06", 28),
        )
        self.assertEqual(toy.TABLE3[1][0], "fixed action timestep")
        self.assertEqual(toy.TABLE3[2][0], "no observation noise")
        src = (ROOT / REL).read_text()
        for marker in ("本页未运行", "以论文为准", "手算", "not presented as new"):
            self.assertIn(marker, src)
        self.assertNotRegex(src, PROCESS)
        self.assertNotRegex((ROOT / EXP).read_text(), PROCESS)
        self.assertIn("\u25b3", src)
        self.assertNotIn("4t", (ROOT / EXP).read_text().replace("△t", ""))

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
            "official_objective ",
            "table1 Link Mass [0.25, 4]\u00d7 default mass of each link; log",
            "table1 Action Timestep lambda [125, 1000] s\u207b\u00b9; uniform",
            "hand_calc 20 x 0.0020s = 0.0400s = \u25b3t_0",
            "hand_calc 100 x 0.0400s = 4.0000s",
            "official_action_timestep \u25b3t ~ \u25b3t_0 + Exp(lambda) with \u25b3t_0 = 0.04s",
            "official_observation_noise 5%",
            "official Algorithm 1. Dynamics Randomization with HER and RDPG",
            "official section V states k = 0.8000",
            "official ADAM stepsize 5 \u00d7 10\u207b\u2074; batches of 128 episodes",
            "table2 LSTM  0.91 +- 0.03  0.89 +- 0.06  28",
            "table2 FF no Rand  0.51 +- 0.05  0.0 +- 0.0  10",
            "table3 fixed action timestep  0.29 +- 0.11  17",
            "table3 no observation noise  0.25 +- 0.12  12",
            "work_plan 30+25+50+40+35=180",
            "\u624b\u7b97",
            "predeclared_lose B_no_rand against A_full_dr (Table II direction): held",
            "0.3500+-0.1132: clear gap, not a tie (|m| > sd); same sign on all 5 seeds",
            "predeclared_lose treating_official_Peng_k_0.8000_as_Andrychowicz_k_4_or_inventing_some_other_k is false: held",
            "not a Fetch, MuJoCo, PhaseSpace, RDPG, or LSTM run",
            "stand_in rates are not official Table II or Table III figures",
        ):
            self.assertIn(token, out)
        self.assertIn("official_gamma_interval [0, 1]; no invented numeric gamma", out)
        self.assertIn("hand_calc Andrychowicz k=4 relabel share 4/(4+1)=0.8000", out)


if __name__ == "__main__":
    unittest.main()
