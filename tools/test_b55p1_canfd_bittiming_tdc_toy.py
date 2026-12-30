#!/usr/bin/env python3
"""Unit tests for examples/month-12/canfd-bittiming-tdc/canfd_bittiming_tdc_toy.py."""

import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOY_DIR = ROOT / "examples" / "month-12" / "canfd-bittiming-tdc"
TOY_PATH = TOY_DIR / "canfd_bittiming_tdc_toy.py"
EXP_PATH = ROOT / "examples" / "month-12" / "expected" / "canfd_bittiming_tdc_toy.txt"

sys.path.insert(0, str(TOY_DIR))
import canfd_bittiming_tdc_toy as mod  # noqa: E402


class TestCanfdBittimingTdcToy(unittest.TestCase):
    def setUp(self) -> None:
        self.es582_arb = mod.BitTimingConst(2, 256, 2, 128, 128, 1, 512, 1)
        self.es582_data = mod.BitTimingConst(2, 32, 1, 16, 8, 1, 32, 1)
        self.es582_tdc = mod.TdcConst(0, 127, 0, 127, 0, 127)

    def test_arb_500k_checkpoint(self) -> None:
        bt = mod.can_calc_bittiming(500_000, 80_000_000, self.es582_arb)
        self.assertEqual(
            (bt.brp, mod.can_bit_time(bt), bt.tq, bt.prop_seg, bt.phase_seg1, bt.phase_seg2, bt.sjw, bt.sample_point),
            (1, 160, 12, 69, 70, 20, 10, 875),
        )

    def test_data_4m_checkpoint_and_clock_period_distinction(self) -> None:
        dbt = mod.can_calc_bittiming(4_000_000, 80_000_000, self.es582_data)
        self.assertEqual(
            (dbt.brp, mod.can_bit_time(dbt), dbt.tq, dbt.prop_seg, dbt.phase_seg1, dbt.phase_seg2, dbt.sjw, dbt.sample_point),
            (1, 20, 12, 7, 7, 5, 2, 750),
        )
        en, tdco, sp_tc, rel = mod.can_calc_tdco(dbt, self.es582_tdc)
        self.assertEqual((en, tdco, sp_tc, rel), (1, 15, 15, 0))
        self.assertAlmostEqual(tdco * mod.T_CLK_NS, 187.5, places=6)
        self.assertNotAlmostEqual(tdco * dbt.tq, tdco * mod.T_CLK_NS, places=6)

    def test_data_500k_dbrp5_tdc_off(self) -> None:
        dbt = mod.can_calc_bittiming(500_000, 80_000_000, self.es582_data)
        self.assertEqual(
            (dbt.brp, mod.can_bit_time(dbt), dbt.tq, dbt.prop_seg, dbt.phase_seg1, dbt.phase_seg2, dbt.sjw, dbt.sample_point),
            (5, 32, 62, 13, 14, 4, 2, 875),
        )
        en, tdco, sp_tc, rel = mod.can_calc_tdco(dbt, self.es582_tdc)
        self.assertEqual((en, tdco, sp_tc, rel), (0, 0, 140, -140))

    def test_tdco_preconditions_and_clamping(self) -> None:
        dbt_1m = mod.can_calc_bittiming(1_000_000, 80_000_000, self.es582_data)
        self.assertEqual((dbt_1m.brp, mod.can_bit_time(dbt_1m), dbt_1m.sample_point), (2, 40, 750))
        clamp_tdc = mod.TdcConst(0, 127, 0, 40, 0, 127)
        en, tdco, sp_tc, rel = mod.can_calc_tdco(dbt_1m, clamp_tdc)
        self.assertEqual((en, tdco, sp_tc, rel), (1, 40, 60, -20))

        dbt_4m = mod.can_calc_bittiming(4_000_000, 80_000_000, self.es582_data)
        # Missing tdc_const or unsupported TDC_AUTO returns without enabling
        self.assertEqual(mod.can_calc_tdco(dbt_4m, None)[0], 0)
        self.assertEqual(mod.can_calc_tdco(dbt_4m, self.es582_tdc, ctrlmode_supported=0)[0], 0)
        # sample_point_in_tc < tdco_min returns without enabling
        min_guard = mod.TdcConst(0, 127, 20, 127, 0, 127)
        self.assertEqual(mod.can_calc_tdco(dbt_4m, min_guard), (0, 0, 15, -15))

    def test_sjw_uses_phase_seg1_before_phase_seg2_halving(self) -> None:
        btc = mod.BitTimingConst(2, 4, 1, 16, 8, 1, 512, 1)
        bt = mod.can_calc_bittiming(150_000, 80_000_000, btc)
        self.assertLess(bt.phase_seg1, bt.phase_seg2 // 2)
        self.assertEqual(bt.sjw, bt.phase_seg1)
        self.assertEqual(bt.sjw, 2)
        self.assertNotEqual(bt.sjw, bt.phase_seg2 // 2)

    def test_sjw_over_sjw_max_raises_instead_of_clamping(self) -> None:
        btc = mod.BitTimingConst(2, 256, 2, 128, 1, 1, 512, 1)
        with self.assertRaisesRegex(ValueError, r"sjw.*max sjw"):
            mod.can_calc_bittiming(500_000, 80_000_000, btc)

    def test_regimes_ordering_and_lose_regime(self) -> None:
        r1 = mod.eval_regime("R1_nominal_4mbps", 200.0, 15.0, 0.0, 4.0, 15, 15)
        self.assertGreater(r1["A_tdc_auto"][0], 0.99)
        self.assertGreater(r1["C_tdc_manual_fixed"][0], 0.95)
        self.assertLess(r1["B_no_tdc"][0], 0.05)

        r2 = mod.eval_regime("R2_thermal_part_drift", 310.0, 15.0, 0.0, 4.0, 15, 15)
        self.assertGreater(r2["A_tdc_auto"][0], 0.99)
        self.assertLess(r2["C_tdc_manual_fixed"][0], 0.15)
        self.assertLess(r2["B_no_tdc"][0], 0.05)

        # Pre-declared lose regime: A_tdc_auto loses to C_tdc_manual_fixed
        r3 = mod.eval_regime("R3_noisy_tdcv_ringing_lose", 200.0, 15.0, 45.0, 35.0, 15, 15)
        self.assertLess(r3["A_tdc_auto"][0], 0.55)
        self.assertGreater(r3["C_tdc_manual_fixed"][0], 0.95)
        self.assertLess(r3["A_tdc_auto"][0], r3["C_tdc_manual_fixed"][0])

    def test_stdout_matches_expected_byte_for_byte(self) -> None:
        out = subprocess.check_output([sys.executable, str(TOY_PATH)], text=True)
        self.assertEqual(out, EXP_PATH.read_text(encoding="utf-8"))
        self.assertIn("official_first_run: true | code_change_after_first_run: none", out)


if __name__ == "__main__":
    unittest.main()
