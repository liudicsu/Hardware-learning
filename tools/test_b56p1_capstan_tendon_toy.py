#!/usr/bin/env python3
"""Unit tests for examples/month-12/capstan-tendon-mechanisms/capstan_tendon_toy.py."""

import ast
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOY_DIR = ROOT / "examples" / "month-12" / "capstan-tendon-mechanisms"
TOY_PATH = TOY_DIR / "capstan_tendon_toy.py"
EXP_PATH = ROOT / "examples" / "month-12" / "expected" / "capstan_tendon_toy.txt"
CHECK_SH = ROOT / "examples" / "month-12" / "check.sh"
ALLOWED_IMPORTS = {"__future__", "dataclasses", "math", "random", "statistics"}

sys.path.insert(0, str(TOY_DIR))
import capstan_tendon_toy as mod  # noqa: E402


class TestCapstanTendonToy(unittest.TestCase):
    def test_stdlib_only_imports(self) -> None:
        tree = ast.parse(TOY_PATH.read_text(encoding="utf-8"))
        imports = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.add(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.level == 0 and node.module:
                    imports.add(node.module.split(".")[0])
        self.assertTrue(imports.issubset(ALLOWED_IMPORTS), imports - ALLOWED_IMPORTS)

    def test_checkpoints_c1_to_c6(self) -> None:
        ckpt = mod.compute_checkpoints()
        expected = {
            "c1_half": 1.8745,
            "c1_one": 3.5136,
            "c1_two": 12.3453,
            "c1_inv_half": 0.5335,
            "c2_r6": 45.0,
            "c2_r12": 22.5,
            "c3_delta_t": 33.3333,
            "c3_t_pre_min": 16.6667,
            "c4_k_t": 26666.6667,
            "c4_k_theta": 7.6800,
            "c5_omega_n": 71.5542,
            "c5_f_n": 11.3882,
            "c6_eta_route": 0.5681,
        }
        for key, value in expected.items():
            self.assertAlmostEqual(ckpt[key], value, delta=1e-4, msg=key)

    def test_crn_protocol_and_arm_names(self) -> None:
        self.assertEqual(mod.SEEDS, (0, 1, 2, 3, 4))
        self.assertEqual(mod.N_PER_SEED, 400)
        self.assertEqual(
            tuple(arm.name for arm in mod.ARMS),
            (
                "A_balanced_pretension_2turn",
                "B_under_pretensioned_2turn",
                "C_high_pretension",
            ),
        )

    def test_physical_slack_branch_model(self) -> None:
        k_t = 26666.6667
        r = mod.R_JOINT
        hyst = mod.HYST_COEFF * mod.G_ROUTE

        # Taut: delta_t <= 2 * t_pre
        taut_arm = mod.Arm("taut", 30.0, 2.0)
        tau = 0.30
        delta_t = tau / r
        expected_taut = (
            delta_t / (2.0 * k_t * r)
            + hyst * (taut_arm.t_pre + 0.5 * delta_t) / (k_t * r)
        )
        err, is_slack = mod.joint_error_deg(tau, taut_arm, 1.0, k_t)
        self.assertFalse(is_slack)
        self.assertAlmostEqual(err, mod.math.degrees(expected_taut), delta=1e-9)

        # Slack: delta_t > 2 * t_pre, no extra take-up term added
        slack_arm = mod.Arm("slack", 12.0, 2.0)
        delta_t = tau / r
        self.assertGreater(delta_t, 2.0 * slack_arm.t_pre)
        expected_slack = (
            (delta_t - slack_arm.t_pre) / (k_t * r)
            + hyst * delta_t / (k_t * r)
        )
        err, is_slack = mod.joint_error_deg(tau, slack_arm, 1.0, k_t)
        self.assertTrue(is_slack)
        self.assertAlmostEqual(err, mod.math.degrees(expected_slack), delta=1e-9)

        # Boundary delta_t == 2 * t_pre stays on the taut branch
        boundary_arm = mod.Arm("boundary", 10.0, 2.0)
        boundary_tau = 0.24
        self.assertAlmostEqual(boundary_tau / r, 2.0 * boundary_arm.t_pre, delta=1e-12)
        _, is_slack = mod.joint_error_deg(boundary_tau, boundary_arm, 1.0, k_t)
        self.assertFalse(is_slack)

    def test_regime_winners_and_creep_lose(self) -> None:
        expected_winner = {
            "R1_nominal": "A_balanced_pretension_2turn",
            "R2_high_load": "A_balanced_pretension_2turn",
            "R3_creep_relaxation_lose": "C_high_pretension",
        }
        results = {}
        for name, tau_mean, tau_sd, retention in mod.REGIMES:
            res = mod.eval_regime(tau_mean, tau_sd, retention, 26666.6667)
            results[name] = res
            winner = min(mod.ARMS, key=lambda arm: res[arm.name][0]).name
            self.assertEqual(winner, expected_winner[name], msg=name)

        r3 = results["R3_creep_relaxation_lose"]
        a_mean = r3["A_balanced_pretension_2turn"][0]
        c_mean = r3["C_high_pretension"][0]
        self.assertGreater(a_mean, c_mean)
        self.assertAlmostEqual(a_mean, 4.7356, delta=1e-4)
        self.assertAlmostEqual(c_mean, 4.4317, delta=1e-4)

    def test_script_is_deterministic_and_matches_expected(self) -> None:
        first = subprocess.check_output([sys.executable, str(TOY_PATH)], text=True)
        second = subprocess.check_output([sys.executable, str(TOY_PATH)], text=True)
        self.assertEqual(first, second)
        self.assertEqual(first, EXP_PATH.read_text(encoding="utf-8"))
        self.assertIn("official_first_run: true | code_change_after_first_run: none", first)

    def test_check_sh_runs_capstan_toy(self) -> None:
        self.assertIn("run_diff capstan_tendon_toy", CHECK_SH.read_text(encoding="utf-8"))

    def test_zero_process_labels(self) -> None:
        labels = ("b56p1", "batch 56", "batch-56", "第 56 批", "按批")
        for path in (TOY_PATH, EXP_PATH):
            text = path.read_text(encoding="utf-8").lower()
            for label in labels:
                self.assertNotIn(label, text, msg=f"{label} in {path}")


if __name__ == "__main__":
    unittest.main()
