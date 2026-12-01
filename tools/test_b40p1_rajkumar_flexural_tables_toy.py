#!/usr/bin/env python3
"""Independent contract tests for the official Rajkumar Table 1 / flexural-test / Table 2 toy; stdlib only."""
from __future__ import annotations

import importlib.util
import subprocess
import sys
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = "examples/month-3/fdm-printing/rajkumar_flexural_tables_toy.py"
EXP = "examples/month-3/expected/rajkumar_flexural_tables_toy.txt"
PROCESS = r"(?i)\bbatch\b|\bPR ?\d+\b|sources? notes?\b|来源说明|来源笔记|this batch|本批|this round|本轮|polish|\b[bB]\d{1,2}p(?:\d|ol)\b|opencode|deepseek|\bGLM\b|\bMiMo\b|LongCat|MiniMax"


def load(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


toy = load("rajkumar_flexural_tables_toy", REL)


def run(rel: str) -> str:
    return subprocess.run(
        [sys.executable, str(ROOT / rel)], check=True, capture_output=True, text=True
    ).stdout


def d4(value) -> str:
    q = Decimal(str(value)).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
    return f"{q:f}"


class Common(unittest.TestCase):
    def test_official_contracts_and_hand_calc(self):
        self.assertEqual(toy.WORK_PLAN, "30+25+50+40+35=180")
        self.assertEqual(toy.L_INCH, Decimal("2.45"))
        self.assertEqual(toy.INCH_MM, Decimal("25.4"))
        self.assertEqual(toy.L_MM, Decimal("62.23"))
        self.assertEqual(toy.l_mm(), "62.23")
        self.assertEqual(toy.W_MM, Decimal("15.0"))
        self.assertEqual(toy.T_MM, Decimal("5.0"))
        self.assertEqual(toy.ASTM, "D 7264/ D 7264M")
        self.assertEqual(len(toy.TABLE1), 7)
        self.assertEqual(toy.TABLE1[4], ("Extrusion temperature", "230\u00b0 C"))
        self.assertEqual(toy.TABLE1[5], ("Build plate temperature", "60\u00b0 C"))
        self.assertEqual(toy.TABLE1[1], ("Infill density", "100 %"))
        self.assertEqual(len(toy.TABLE2), 18)
        self.assertEqual(toy.TABLE2[0], ("Zig-zag", "Flatwise", "2.756254", "87.21", "0.0961353"))
        self.assertEqual(toy.TABLE2[1], ("Zig-zag", "Edgewise", "2.185246", "89.69", "0.0934298"))
        self.assertEqual(toy.LOWEST_MODULUS, ("Zig-zag", "Edgewise", Decimal("2.185246")))
        sigma = (3 * toy.P_HAND_N * toy.L_MM) / (2 * toy.W_MM * toy.T_MM ** 2)
        eps = (6 * toy.D_HAND_MM * toy.T_MM) / (toy.L_MM ** 2)
        e_gpa = (toy.DELTA_HAND * (toy.L_MM ** 3)) / (4 * toy.W_MM * (toy.T_MM ** 3)) / Decimal("1000")
        self.assertEqual(d4(sigma), "24.8920")
        self.assertEqual(toy.d8(eps), "0.00774679")
        self.assertEqual(d4(e_gpa), "3.2132")
        src = (ROOT / REL).read_text()
        for marker in ("本页未运行", "以论文为准", "手算", "not presented as new"):
            self.assertIn(marker, src)
        self.assertNotRegex(src, PROCESS)
        self.assertNotRegex((ROOT / EXP).read_text(), PROCESS)
        # Comments may mention pdftotext garbage; printed official values must use 230° C.
        out = (ROOT / EXP).read_text()
        self.assertIn("230\u00b0 C", out)
        self.assertNotIn("2304 C", out)
        self.assertNotIn("604 C", out)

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
            "already-cited paper; not presented as new",
            "not an Instron, not ASTM, not Dremel, not a modal hammer, not a rewrite of the existing anisotropy toy; 本页未运行",
            "official statements: 以论文为准",
            "work_plan 30+25+50+40+35=180",
            "official Table 2 cells are paper figures, not toy output",
            "table1 Nozzle diameter 0.4 mm",
            "table1 Infill density 100 %",
            "table1 Layer height 0.2 mm",
            "table1 Shell thickness 0.8 mm",
            "table1 Extrusion temperature 230\u00b0 C",
            "table1 Build plate temperature 60\u00b0 C",
            "table1 Filament diameter 1.75 mm",
            "official_span L= 2.45 inch = 62.23 mm",
            "official_span_note this official span supersedes the earlier reading that the paper did not state a span; the existing L = 80 mm toy span is unchanged",
            "official_rate 0.5 inch per minute",
            "official_sampling 0.015 s",
            "official_machine Instron 5867",
            "official_method ASTM D 7264/ D 7264M",
            "official_printer Dremel 3D45",
            "official_beam 100 mm x 15 mm x 5 mm",
            "official typography: Zig-zag (hyphen) in the p. 3 list, Figure 10, and Table 2; zigzag / Zigzag in body and most captions; both official",
            "official_wording P is the applied load, w is the thickness of the specimen, t is the thickness of the specimen, and L is the length of span",
            "official Eq.(2) eps = 6dt / L^2",
            "official Eq.(3) E_f = \u0394L^3 / (4wt^3)",
            "official Eq.(6) E = PL^3 / (d4wt^3) = \u0394L^3 / (4wt^3)",
            "hand_calc official L= 2.45 inch x 25.4 = 62.23 mm",
            "hand_calc Eq.(1) P=100.0 N L=62.23 mm w=15.0 mm t=5.0 mm: sigma=3*100*62.23/(2*15*5^2)=24.8920 MPa 手算",
            "hand_calc Eq.(2) d=1.0 mm t=5.0 mm L=62.23 mm: eps=6*1.0*5.0/62.23^2=0.00774679 手算",
            "hand_calc Eq.(3)/(6) \u0394=100.0 N/mm L=62.23 mm w=15.0 mm t=5.0 mm: E=\u0394*L^3/(4*w*t^3)=3.2132 GPa 手算",
            "table2 Zig-zag  Flatwise  2.756254  87.21  0.0961353",
            "table2 Zig-zag  Edgewise  2.185246  89.69  0.0934298",
            "table2 Triangles  Upright  3.047025  62.32  0.0324295",
            "table2 Cubic  Edgewise  3.241197  107.95  0.0833454",
            "table2 Triangles  Flatwise  3.362011  94.01  0.0489108",
            "paired official_upright-flatwise_prediction max_flexural_stress: -24.8533+-11.0467: clear gap, not a tie (|m| > sd); same sign on all 6 patterns",
            "predeclared_lose isotropic_flatwise_only_reading that predicts upright strength from the flatwise column: held",
            "official_lowest_modulus Zig-zag Edgewise 2.185246 GPa (unique cell)",
            "predeclared_lose denying official lowest-modulus cell Zig-zag Edgewise 2.185246 GPa is false: held",
            "\u624b\u7b97",
        ):
            self.assertIn(token, out)


if __name__ == "__main__":
    unittest.main()
