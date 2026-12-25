#!/usr/bin/env python3
"""Independent unit tests for examples/month-4/gazebo-sim/simbody_contact_restitution_toy.py."""
from __future__ import annotations

import importlib.util
import math
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOY_PATH = ROOT / "examples/month-4/gazebo-sim/simbody_contact_restitution_toy.py"
EXP_PATH = ROOT / "examples/month-4/expected/simbody_contact_restitution_toy.txt"

spec = importlib.util.spec_from_file_location("simbody_contact_restitution_toy", TOY_PATH)
assert spec is not None and spec.loader is not None
toy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(toy)


class TestSimbodyContactRestitutionToy(unittest.TestCase):
    def test_piecewise_cor_and_vc_jump(self) -> None:
        # Surface 1 defaults: e_min=0.5, vp=0.5, vc=0.001 -> d=1.0, e_max(vc+)=0.999
        self.assertAlmostEqual(toy.rigid_slope(0.5, 0.5), 1.0, places=12)
        self.assertEqual(toy.simbody_cor(0.0005, 0.5, 0.5, 0.001), 0.0)
        self.assertEqual(toy.simbody_cor(0.001, 0.5, 0.5, 0.001), 0.0)
        # Right-hand limit as v -> vc+ approaches e_max = 1 - d*vc = 0.999
        self.assertAlmostEqual(toy.simbody_cor(0.001 + 1e-12, 0.5, 0.5, 0.001), 0.999, places=9)
        self.assertAlmostEqual(toy.simbody_cor(0.1, 0.5, 0.5, 0.001), 0.9, places=12)
        self.assertAlmostEqual(toy.simbody_cor(0.25, 0.5, 0.5, 0.001), 0.75, places=12)
        self.assertAlmostEqual(toy.simbody_cor(0.45, 0.5, 0.5, 0.001), 0.55, places=12)
        # Continuous join at vp
        self.assertAlmostEqual(toy.simbody_cor(0.5, 0.5, 0.5, 0.001), 0.5, places=12)
        self.assertAlmostEqual(toy.simbody_cor(1.0, 0.5, 0.5, 0.001), 0.5, places=12)

    def test_vp_zero_special_case_no_div_by_zero(self) -> None:
        self.assertEqual(toy.simbody_cor(0.0005, 0.5, 0.0, 0.001), 0.0)
        self.assertAlmostEqual(toy.simbody_cor(0.25, 0.5, 0.0, 0.001), 0.5, places=12)
        self.assertAlmostEqual(toy.simbody_cor(1.0, 0.5, 0.0, 0.001), 0.5, places=12)
        self.assertTrue(math.isinf(toy.rigid_slope(0.5, 0.0)))

    def test_harmonic_combining_and_capture_velocity(self) -> None:
        self.assertEqual(toy.simbody_combine_cor(0.0, 0.0), 0.0)
        self.assertAlmostEqual(toy.simbody_combine_cor(0.9, 0.95), 2.0 * 0.9 * 0.95 / 1.85, places=12)
        self.assertAlmostEqual(toy.simbody_combine_cor(0.8, 0.9), 2.0 * 0.8 * 0.9 / 1.7, places=12)
        self.assertAlmostEqual(toy.simbody_combine_cor(0.7, 0.85), 2.0 * 0.7 * 0.85 / 1.55, places=12)
        # L121 capture-velocity combining rule: use larger velocity
        self.assertEqual(toy.combine_capture_velocity(0.001, 0.001), 0.001)
        self.assertEqual(toy.combine_capture_velocity(0.001, 0.005), 0.005)

    def test_kinematic_and_compliant_relations(self) -> None:
        self.assertAlmostEqual(toy.drop_height_m(0.5), 0.25 / (2.0 * 9.80665), places=12)
        self.assertAlmostEqual(toy.drop_height_m(0.001), 1e-6 / (2.0 * 9.80665), places=15)
        self.assertAlmostEqual(toy.rebound_height_ratio(0.75), 0.5625, places=12)
        self.assertAlmostEqual(toy.compliant_dissipation_factor(0.25, 100.0, 0.5), 25.0, places=12)
        self.assertAlmostEqual(toy.compliant_dissipation_factor(1.0, 100.0, 0.5), 50.0, places=12)

    def test_five_crn_regimes_invariants(self) -> None:
        cap = toy.run_regime("capture_low")
        self.assertEqual(cap["A_simbody"]["mae"], [0.0] * 5)
        self.assertTrue(all(abs(x - 0.5) < 1e-12 for x in cap["B_const_emin"]["mae"]))
        self.assertTrue(all(abs(x - 1.0) < 1e-12 for x in cap["C_const_elastic"]["mae"]))

        tr = toy.run_regime("transition_mid")
        self.assertEqual(tr["A_simbody"]["mae"], [0.0] * 5)
        self.assertTrue(all(x > 0.2 for x in tr["B_const_emin"]["mae"]))
        self.assertTrue(all(x > 0.2 for x in tr["C_const_elastic"]["mae"]))

        pl = toy.run_regime("plastic_high")
        # A_simbody and B_const_emin tie identically on every seed
        self.assertEqual(pl["A_simbody"]["mean_e"], pl["B_const_emin"]["mean_e"])
        self.assertEqual(pl["B_const_emin"]["mae"], [0.0] * 5)
        self.assertTrue(all(abs(x - 0.5) < 1e-12 for x in pl["C_const_elastic"]["mae"]))

        cm = toy.run_regime("combine_mid")
        self.assertEqual(cm["A_harmonic"]["mae"], [0.0] * 5)
        self.assertTrue(all(x > 0.04 for x in cm["B_min_rule"]["mae"]))
        self.assertTrue(all(x > 0.002 for x in cm["C_arith_mean"]["mae"]))

        ch = toy.run_regime("combine_high")
        self.assertEqual(ch["A_harmonic"]["mae"], [0.0] * 5)
        self.assertTrue(all(abs(x - (8.0 / 13.0 - 0.5)) < 1e-12 for x in ch["B_min_rule"]["mae"]))
        self.assertTrue(all(abs(x - (0.65 - 8.0 / 13.0)) < 1e-12 for x in ch["C_arith_mean"]["mae"]))

    def test_expected_output_byte_identical_and_ascii(self) -> None:
        out = subprocess.check_output([sys.executable, str(TOY_PATH)], text=True)
        expected = EXP_PATH.read_text(encoding="utf-8")
        self.assertEqual(out, expected)
        self.assertNotIn("±", out)
        self.assertNotIn("−", out)
        self.assertIn("official_first_run: true | code_change_after_first_run: none", out)
        self.assertIn("A_simbody", out)
        self.assertIn("B_const_emin", out)
        self.assertIn("C_const_elastic", out)
        self.assertIn("A_harmonic", out)
        self.assertIn("B_min_rule", out)
        self.assertIn("C_arith_mean", out)
        self.assertIn("vc2=0.001", out)


if __name__ == "__main__":
    unittest.main()
