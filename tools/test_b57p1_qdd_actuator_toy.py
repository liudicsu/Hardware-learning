#!/usr/bin/env python3
"""Unit and contract tests for Month 12 Lesson 12.3 qdd_actuator_toy.py."""

from __future__ import annotations

import math
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent.parent
TOY_DIR = ROOT / "examples" / "month-12" / "qdd-actuator-sizing"
TOY_PATH = TOY_DIR / "qdd_actuator_toy.py"
EXP_PATH = ROOT / "examples" / "month-12" / "expected" / "qdd_actuator_toy.txt"

sys.path.insert(0, str(TOY_DIR))
import qdd_actuator_toy as toy  # noqa: E402


class TestQddActuatorToy(unittest.TestCase):
    def test_checkpoints_match_closed_form(self) -> None:
        # C1: U8 scaling at N = 6
        self.assertAlmostEqual(6.0 * toy.KT_U8, 0.84, places=6)
        self.assertAlmostEqual(6.0 * toy.KM0_U8, 1.38, places=6)
        self.assertAlmostEqual((6.0 ** 2) * 1.20e-4 * 1000.0, 4.32, places=6)
        self.assertAlmostEqual((6.0 ** 2) * toy.JM_REF * 1000.0, 2.16, places=6)

        # C2: General vs ideal K_M for RI50
        km_gen = math.sqrt(0.105 * 0.094 / 0.705)
        km_ideal = 0.105 / math.sqrt(0.705)
        self.assertAlmostEqual(km_gen, 0.1183216, places=4)
        self.assertAlmostEqual(km_ideal, 0.1250525, places=4)

        # C4: 1-DOF Impact Mitigation Factor
        for n, exp_imf in ((1, 0.996016), (6, 0.874126), (50, 0.090909)):
            ja = (n ** 2) * toy.JM_REF
            imf = toy.J_LINK / (toy.J_LINK + ja)
            self.assertAlmostEqual(imf, exp_imf, places=5)

        # C5: Hot-copper continuous torque envelope
        p_max = (toy.T_MAX - toy.T_AMB) / toy.R_TH
        hot_factor = 1.0 + toy.ALPHA_CU * (toy.T_MAX - toy.T_REF_CU)
        p_cu0_max = p_max / hot_factor
        self.assertAlmostEqual(p_max, 65.04065, places=4)
        self.assertAlmostEqual(hot_factor, 1.33405, places=5)
        self.assertAlmostEqual(p_cu0_max, 48.75428, places=4)
        expected_tau = {
            "A_qdd_6to1": 8.8649,
            "B_direct_drive_1to1": 1.6060,
            "C_high_ratio_50to1": 62.6324,
        }
        for arm in toy.ARMS:
            tau_c = arm.eta * arm.gear_ratio * toy.KM0_U8 * math.sqrt(p_cu0_max)
            self.assertAlmostEqual(tau_c, expected_tau[arm.name], places=4)

        # C6: SVPWM no-load speed ceiling
        self.assertAlmostEqual(toy.no_load_speed_ceiling(6.0, 24.0), 16.4957, places=4)
        self.assertAlmostEqual(toy.no_load_speed_ceiling(6.0, 48.0), 32.9914, places=4)
        self.assertAlmostEqual(toy.no_load_speed_ceiling(50.0, 48.0), 3.9590, places=4)

    def test_copper_loss_includes_output_friction_and_hot_copper(self) -> None:
        arm_a = toy.ARMS[0]
        p20 = toy.copper_loss_w(arm_a, tau_out=8.0, duty=1.0, temp_c=20.0)
        p105 = toy.copper_loss_w(arm_a, tau_out=8.0, duty=1.0, temp_c=105.0)
        expected_p20 = ((8.0 + arm_a.tau_f) / (arm_a.eta * arm_a.gear_ratio * toy.KM0_U8)) ** 2
        self.assertAlmostEqual(p20, expected_p20, places=8)
        self.assertAlmostEqual(p105 / p20, 1.33405, places=6)

    def test_burnout_clamp_triggers_on_direct_drive_heavy_hold(self) -> None:
        arm_b = toy.ARMS[1]
        peak_t = toy.integrate_thermal_peak(arm_b, tau_out=11.5, duty=1.0, duration_s=60.0)
        self.assertEqual(peak_t, toy.T_CLAMP)

    def test_determinism_and_expected_byte_match(self) -> None:
        r1 = subprocess.check_output([sys.executable, str(TOY_PATH)], text=True)
        r2 = subprocess.check_output([sys.executable, str(TOY_PATH)], text=True)
        self.assertEqual(r1, r2)
        self.assertEqual(r1, EXP_PATH.read_text(encoding="utf-8"))
        self.assertIn("official_first_run: true | code_change_after_first_run: none", r1)

    def test_regime_winner_ordering(self) -> None:
        text = EXP_PATH.read_text(encoding="utf-8")
        blocks = text.split("regime ")[1:]
        self.assertEqual(len(blocks), 3)
        self.assertTrue(blocks[0].startswith("R1_dynamic_trot:"))
        self.assertIn("lowest_cost_arm=A_qdd_6to1", blocks[0])
        self.assertTrue(blocks[1].startswith("R2_impact_compliance:"))
        self.assertIn("lowest_cost_arm=A_qdd_6to1", blocks[1])
        self.assertTrue(blocks[2].startswith("R3_static_hold_heavy_lose:"))
        self.assertIn("lowest_cost_arm=C_high_ratio_50to1", blocks[2])


if __name__ == "__main__":
    unittest.main()
