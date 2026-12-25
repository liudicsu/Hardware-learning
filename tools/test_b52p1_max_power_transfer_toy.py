#!/usr/bin/env python3
"""Independent unit tests for examples/month-1/ohms-law/max_power_transfer_toy.py."""
from __future__ import annotations

import importlib.util
import math
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOY_PATH = ROOT / "examples/month-1/ohms-law/max_power_transfer_toy.py"
EXP_PATH = ROOT / "examples/month-1/expected/max_power_transfer_toy.txt"

spec = importlib.util.spec_from_file_location("max_power_transfer_toy", TOY_PATH)
assert spec is not None and spec.loader is not None
toy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(toy)


class TestMaxPowerTransferToy(unittest.TestCase):
    def test_dc_formulas_no_half_factor(self) -> None:
        # Matched: V_S=100 V, R_S=10, R_L=10 -> I=5 A, P_L=250 W, P_S=250 W, eta=50%
        i_m, pl_m, ps_m, eta_m = toy.power_dc(100.0, 10.0, 10.0)
        self.assertAlmostEqual(i_m, 5.0, places=12)
        self.assertAlmostEqual(pl_m, 250.0, places=12)
        self.assertAlmostEqual(ps_m, 250.0, places=12)
        self.assertAlmostEqual(eta_m, 0.5, places=12)

        # Variable R_S -> 0: P_L = 1000 W, eta = 100%
        i_v, pl_v, ps_v, eta_v = toy.power_dc(100.0, 0.0, 10.0)
        self.assertAlmostEqual(i_v, 10.0, places=12)
        self.assertAlmostEqual(pl_v, 1000.0, places=12)
        self.assertAlmostEqual(ps_v, 0.0, places=12)
        self.assertAlmostEqual(eta_v, 1.0, places=12)

        # Bridging 10x: R_L=100 -> P_L=10000/121, P_S=1000/121, eta=10/11
        i_b, pl_b, ps_b, eta_b = toy.power_dc(100.0, 10.0, 100.0)
        self.assertAlmostEqual(i_b, 10.0 / 11.0, places=12)
        self.assertAlmostEqual(pl_b, 10000.0 / 121.0, places=12)
        self.assertAlmostEqual(ps_b, 1000.0 / 121.0, places=12)
        self.assertAlmostEqual(eta_b, 10.0 / 11.0, places=12)

    def test_ac_peak_phasor_345_triple(self) -> None:
        # |V_S| = 10 V peak -> |V_S|^2 / 2 = 50 V^2; Z_S = 30 + j40
        _, pl_a, ps_a, eta_a = toy.power_ac_peak(10.0, 30.0, 40.0, 30.0, -40.0)
        _, pl_b, _, eta_b = toy.power_ac_peak(10.0, 30.0, 40.0, 30.0, 0.0)
        _, pl_c, _, eta_c = toy.power_ac_peak(10.0, 30.0, 40.0, 50.0, 0.0)
        _, pl_d, ps_d, eta_d = toy.power_ac_peak(10.0, 30.0, 40.0, 300.0, 0.0)
        self.assertAlmostEqual(pl_a, 5.0 / 12.0, places=12)
        self.assertAlmostEqual(ps_a, 5.0 / 12.0, places=12)
        self.assertAlmostEqual(eta_a, 0.5, places=12)
        self.assertAlmostEqual(pl_b, 15.0 / 52.0, places=12)
        self.assertAlmostEqual(eta_b, 0.5, places=12)
        self.assertAlmostEqual(pl_c, 5.0 / 16.0, places=12)
        self.assertAlmostEqual(eta_c, 0.625, places=12)
        self.assertAlmostEqual(pl_d, 30.0 / 221.0, places=12)
        self.assertAlmostEqual(ps_d, 3.0 / 221.0, places=12)
        self.assertAlmostEqual(eta_d, 10.0 / 11.0, places=12)
        # Strict power ranking A > C > B > D
        self.assertGreater(pl_a, pl_c)
        self.assertGreater(pl_c, pl_b)
        self.assertGreater(pl_b, pl_d)

    def test_regime3_r05_crossover_and_c_freq_dependence(self) -> None:
        # At r = f/f_0 = 0.5: X_S = 20, X_L(A) = -80 -> X_S + X_L = -60
        _, pl_a, _, _ = toy.power_ac_peak(10.0, 30.0, 20.0, 30.0, -80.0)
        _, pl_b, _, _ = toy.power_ac_peak(10.0, 30.0, 20.0, 30.0, 0.0)
        _, pl_c_lo, _, _ = toy.power_ac_peak(10.0, 30.0, 20.0, 50.0, 0.0)
        _, pl_c_hi, _, _ = toy.power_ac_peak(10.0, 30.0, 60.0, 50.0, 0.0)
        self.assertAlmostEqual(pl_a, 5.0 / 24.0, places=12)
        self.assertAlmostEqual(pl_c_lo, 25.0 / 68.0, places=12)
        self.assertAlmostEqual(pl_b, 3.0 / 8.0, places=12)
        self.assertAlmostEqual(pl_c_hi, 0.25, places=12)
        # Deterministic low-frequency crossover: A < C < B
        self.assertLess(pl_a, pl_c_lo)
        self.assertLess(pl_c_lo, pl_b)
        # C_mag_resistive has reactance-free load X_L=0, NOT frequency-independent P_L(f)
        self.assertGreater(pl_c_lo, pl_c_hi)

    def test_dc_regime_abc_exact_tie_and_crn(self) -> None:
        res = toy.run_regime("dc_resistive_fixed_rs")
        for a, b, c in zip(
            res["A_conjugate"]["p_l"],
            res["B_naive_rs"]["p_l"],
            res["C_mag_resistive"]["p_l"],
        ):
            self.assertEqual(a, b)
            self.assertEqual(a, c)
        self.assertGreater(
            sum(res["D_bridging_10x"]["eta"]),
            sum(res["A_conjugate"]["eta"]),
        )

    def test_expected_output_byte_identical_and_invariants(self) -> None:
        out = subprocess.check_output([sys.executable, str(TOY_PATH)], text=True)
        expected = EXP_PATH.read_text(encoding="utf-8")
        self.assertEqual(out, expected)
        self.assertNotIn("±", out)
        self.assertNotIn("−", out)
        self.assertIn("convention_dc:", out)
        self.assertIn("convention_ac:", out)
        self.assertIn("r=0.5 crossover:", out)
        self.assertIn("official_first_run: true", out)
        self.assertIn("code_change_after_first_run: none", out)
        # Verify mean A > C in Regime 3
        res3 = toy.run_regime("ac_reactive_detuned_wideband")
        mean_a = sum(res3["A_conjugate"]["p_l"]) / len(res3["A_conjugate"]["p_l"])
        mean_c = sum(res3["C_mag_resistive"]["p_l"]) / len(res3["C_mag_resistive"]["p_l"])
        self.assertGreater(mean_a, mean_c)
        self.assertFalse(math.isnan(mean_a))


if __name__ == "__main__":
    unittest.main()
