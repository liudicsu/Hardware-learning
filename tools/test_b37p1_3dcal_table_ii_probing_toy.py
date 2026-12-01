#!/usr/bin/env python3
"""Independent contract tests for the official 3D Cal Table II toy; stdlib only."""
from __future__ import annotations

import importlib.util
import subprocess
import sys
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = "examples/month-11/tactile-sensing/3dcal_table_ii_probing_toy.py"
EXP = "examples/month-11/expected/3dcal_table_ii_probing_toy.txt"
PROCESS = r"(?i)\bbatch\b|\bPR ?\d+\b|sources? notes?\b|来源说明|来源笔记|this batch|本批|this round|本轮|polish|\b[bB]\d{1,2}p(?:\d|ol)\b|opencode|deepseek|\bGLM\b|\bMiMo\b|LongCat|MiniMax"


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


toy = load("3dcal_table_ii_probing_toy", REL)


def run(rel: str) -> str:
    return subprocess.run(
        [sys.executable, str(ROOT / rel)], check=True, capture_output=True, text=True
    ).stdout


class Common(unittest.TestCase):
    def test_official_cells_and_means(self):
        self.assertEqual(toy.WORK_PLAN, "30+25+50+40+35=180")
        self.assertEqual(toy.ABSTRACT_DIGIT, 156)
        self.assertEqual(toy.ABSTRACT_MINI, 205)
        self.assertEqual(toy.OFFICIAL_APPROX_COORDINATES, 240)
        self.assertEqual(toy.OFFICIAL_GRID_MM, Decimal("0.5"))
        self.assertEqual(toy.OFFICIAL_PROBE_FRACTION, Decimal("0.20"))
        t2d_sum, t2d_mean = toy.mean3(toy.TYPE2_DIGIT)
        t2m_sum, t2m_mean = toy.mean3(toy.TYPE2_MINI)
        self.assertEqual(t2d_sum, Decimal("468.782"))
        self.assertEqual(t2d_mean, Decimal("156.261"))
        self.assertEqual(t2m_sum, Decimal("614.465"))
        self.assertEqual(t2m_mean, Decimal("204.822"))
        self.assertEqual(
            int(t2d_mean.to_integral_value(rounding=ROUND_HALF_UP)), 156
        )
        self.assertEqual(
            int(t2m_mean.to_integral_value(rounding=ROUND_HALF_UP)), 205
        )
        self.assertFalse(
            toy.in_closed(156, toy.OFFICIAL_OVERALL_DIGIT_LO, toy.OFFICIAL_OVERALL_DIGIT_HI)
        )
        self.assertFalse(
            toy.in_closed(205, toy.OFFICIAL_OVERALL_MINI_LO, toy.OFFICIAL_OVERALL_MINI_HI)
        )
        self.assertTrue(all(v < Decimal("20") for v in toy.TYPE1_DIGIT + toy.TYPE1_MINI))
        self.assertEqual(toy.fmt3(Decimal("16.274")), "16.274")
        src = (ROOT / REL).read_text()
        for marker in ("本页未运行", "以论文为准", "手算", "not a 3D Cal probing"):
            self.assertIn(marker, src)
        self.assertNotRegex(src, PROCESS)
        self.assertNotRegex((ROOT / EXP).read_text(), PROCESS)

    def test_stdlib_only(self):
        src = (ROOT / REL).read_text()
        self.assertNotRegex(
            src, r"^\s*(import|from)\s+(numpy|scipy|torch|pandas|control|lerobot)"
        )

    def test_stdout_matches_expected_and_prints_official_cells(self):
        out = run(REL)
        expected = (ROOT / EXP).read_text()
        self.assertEqual(out, expected)
        for token in (
            "16.984",
            "22.413",
            "5.641",
            "5.143",
            "107.127",
            "171.605",
            "16.274",
            "23.641",
            "8.807",
            "7.557",
            "65.274",
            "152.846",
            "52.211",
            "48.821",
            "18.788",
            "17.360",
            "296.381",
            "290.014",
            "468.782",
            "156.261",
            "614.465",
            "204.822",
            "abstract_integers 156 205",
            "16.274-52.211",
            "22.413-48.821",
            "65.274-296.381",
            "152.846-290.014",
            "official_guideline_probe_at_least 20%",
            "official_guideline_approx_coordinates 240",
            "official_guideline_grid_mm 0.5",
            "work_plan 30+25+50+40+35=180",
            "手算",
            "predeclared_lose treating_abstract_156_205_as_overall_mae is false: held",
            "not a 3D Cal probing, training, or TouchNet run",
        ):
            self.assertIn(token, out)
        self.assertIn("not an official Table II entry", out)
        self.assertIn("abstract_156_in_official_overall_digit_range false", out)
        self.assertIn("abstract_205_in_official_overall_mini_range false", out)


if __name__ == "__main__":
    unittest.main()
