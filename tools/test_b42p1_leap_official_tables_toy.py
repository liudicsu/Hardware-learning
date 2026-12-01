#!/usr/bin/env python3
"""Independent contract tests for the official LEAP tables toy; stdlib only."""
from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = "examples/month-3/gripper-fingers/leap_official_tables_toy.py"
EXP = "examples/month-3/expected/leap_official_tables_toy.txt"
PROCESS = r"(?i)batch-\d+|this batch|本批|this round|本轮|sources? notes?|来源说明|来源笔记|\bPR ?\d+\b|polish|\b[bB]\d{1,2}p(?:\d|ol)\b|opencode|deepseek|\bGLM\b|\bMiMo\b|LongCat|MiniMax"


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


toy = load("leap_official_tables_toy", REL)


def d4(value) -> str:
    q = Decimal(str(value)).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
    if q == 0:
        return "0.0000"
    return f"{q:f}"


class Common(unittest.TestCase):
    def test_official_contracts_and_hand_calc(self):
        self.assertEqual(toy.WORK_PLAN, "30+30+40+50+30=180")
        self.assertEqual(toy.CUBE_ROW, "1\u201d Cube")
        self.assertNotIn('1"', toy.CUBE_ROW)
        self.assertNotIn("\u2033", toy.CUBE_ROW)
        self.assertEqual(toy.TABLE_VI_PAIRS, "{task}\u00d7{train, test}")
        self.assertNotIn("{task} \u00d7", toy.TABLE_VI_PAIRS)
        self.assertIn("\u223c 30%", toy.SIMILAR_SIZE)
        w_down = toy.manipulability(toy.J_ANG["no_abduction"]["down"])
        w_up = toy.manipulability(toy.J_ANG["no_abduction"]["up"])
        self.assertEqual(d4(w_down), "0.0000")
        self.assertEqual(d4(w_up), "0.0000")
        self.assertEqual(d4(toy.manipulability(toy.J_ANG["with_abduction"]["down"])), "0.5000")
        self.assertEqual(d4(toy.manipulability(toy.J_ANG["with_abduction"]["up"])), "0.4000")
        self.assertEqual(d4(toy.manipulability(toy.J_ANG["with_abduction"]["curled"])), "0.4600")
        term_a = toy.eq1_term(toy.EQ1_VH_A, toy.EQ1_C, toy.EQ1_VR_A)
        term_b = toy.eq1_term(toy.EQ1_VH_B, toy.EQ1_C, toy.EQ1_VR_B)
        energy = Decimal(toy.EQ1_N_A) * term_a + Decimal(toy.EQ1_N_B) * term_b
        self.assertEqual(d4(energy), "2.5000")
        src = (ROOT / REL).read_text()
        for marker in ("本页未运行", "以论文为准", "手算", "not presented as new", "stand-in"):
            self.assertIn(marker, src)
        self.assertNotRegex(src, PROCESS)
        out = (ROOT / EXP).read_text()
        self.assertNotRegex(out, PROCESS)
        self.assertIn("1\u201d Cube", out)
        self.assertIn("{task}\u00d7{train, test}", out)
        self.assertIn("in 4 hours at a cost of 2000 USD", out)
        self.assertIn("under 4 hours for 2000 USD", out)
        self.assertIn("around 4 hours", out)
        self.assertIn("anthropomorhic", out)
        self.assertIn("grasps types", out)
        self.assertIn("finetuned", out)
        self.assertIn("595g", out)
        self.assertIn("20 Hz", out)
        self.assertIn("0, 0, 0", out)
        self.assertIn("1,125,556", out)
        self.assertIn("19.5", out)
        self.assertIn("1.045", out)
        self.assertIn("0.2288", out)
        self.assertIn("2.5000", out)
        self.assertIn("not official TABLE I volumes", out)
        self.assertIn("predeclared_lose", out)
        self.assertIn("held", out)
        self.assertIn("not a reproduction of the official Allegro row", out)
        self.assertIn("code_change_after_first_run None", out)
        self.assertIn("本页未运行", out)
        self.assertNotIn("batch-42", out)
        self.assertNotIn("DexCap", out)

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

    def test_predeclared_lose_held_and_kept(self):
        out = (ROOT / EXP).read_text()
        self.assertIn("predeclared_lose:", out)
        self.assertIn("down=0.0000 up=0.0000: held", out)
        self.assertIn("stand-in_disclosure", out)
        self.assertIn("not a reproduction of the official Allegro row or of official TABLE VII", out)


if __name__ == "__main__":
    unittest.main()
