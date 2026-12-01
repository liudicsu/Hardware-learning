#!/usr/bin/env python3
"""Independent contract tests for the official ACT Algorithm 1 CVAE-training toy; stdlib only."""
from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = "examples/month-6/act-diffusion/act_cvae_official_training_toy.py"
EXP = "examples/month-6/expected/act_cvae_official_training_toy.txt"
PROCESS = r"(?i)batch-\d+|this batch|本批|this round|本轮|sources? notes?|来源说明|来源笔记|\bPR ?\d+\b|polish|\b[bB]\d{1,2}p(?:\d|ol)\b|opencode|deepseek|\bGLM\b|\bMiMo\b|LongCat|MiniMax"


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


toy = load("act_cvae_official_training_toy", REL)


def d4(value) -> str:
    q = Decimal(str(value)).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
    if q == 0:
        return "0.0000"
    return f"{q:f}"


class Common(unittest.TestCase):
    def test_official_contracts_and_hand_calc(self):
        self.assertEqual(toy.WORK_PLAN, "30+30+40+50+30=180")
        self.assertEqual(toy.OFFICIAL_BETA, 10)
        self.assertEqual(toy.OFFICIAL_LR, "1e-5")
        self.assertEqual(toy.OFFICIAL_CHUNK, 100)
        self.assertEqual(toy.K, 2)
        rec = toy.mse_dec(toy.HAND_AHAT, toy.HAND_A)
        reg = toy.kl_scalar_dec(toy.HAND_MU, toy.HAND_VAR)
        self.assertEqual(d4(rec), "0.1000")
        self.assertEqual(d4(reg), "0.1250")
        self.assertEqual(d4(rec + Decimal(10) * reg), "1.3500")
        self.assertEqual(toy.TABLE1_ACT[0][1][0], "97 | 82")
        self.assertEqual(toy.TABLE1_ACT[3][1], ("100", "100", "96"))
        self.assertEqual(toy.TABLE2_ACT[3][1], ("100", "92", "92", "92"))
        src = (ROOT / REL).read_text()
        for marker in ("本页未运行", "以论文为准", "手算", "not presented as new", "stand-in"):
            self.assertIn(marker, src)
        self.assertNotRegex(src, PROCESS)
        out = (ROOT / EXP).read_text()
        self.assertNotRegex(out, PROCESS)
        self.assertIn("table3 beta 10", out)
        self.assertIn("table3 learning rate 1e-5", out)
        self.assertIn("97 | 82", out)
        self.assertIn("hand_calc official beta=10", out)
        self.assertIn("1.3500", out)
        self.assertIn("did not hold", out)
        self.assertIn("code_change_after_first_run None", out)
        self.assertIn("stand-in_disclosure", out)
        self.assertIn("No CVAE", out)
        self.assertNotIn("batch-41", out)
        # Official TABLE III row is ASCII beta, not the Greek letter.
        self.assertIn("table3 beta 10", out)

    def test_stdlib_only(self):
        src = (ROOT / REL).read_text()
        self.assertIsNone(
            re.search(r"^\s*(import|from)\s+(numpy|scipy|torch|pandas|control|lerobot)", src, flags=re.M)
        )

    def test_stdout_matches_expected(self):
        run = subprocess.run(
            [sys.executable, str(ROOT / REL)], check=True, capture_output=True, text=True
        )
        self.assertEqual(run.stdout, (ROOT / EXP).read_text())

    def test_predeclared_lose_kept_even_when_it_fails(self):
        out = (ROOT / EXP).read_text()
        self.assertIn("predeclared_lose:", out)
        self.assertIn("did not hold", out)
        self.assertIn("kept, not retuned", out)
        self.assertIn("paired beta10-beta0 mode_hit: -0.6890+-0.0488", out)


if __name__ == "__main__":
    unittest.main()
