#!/usr/bin/env python3
"""Independent unit tests for sysid_model_order_selection_toy.py (De Nicolao 1997)."""
from __future__ import annotations

import importlib.util
import math
import pathlib
import re
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
REL = "examples/month-5/control-modelling/sysid_model_order_selection_toy.py"
EXP = "examples/month-5/expected/sysid_model_order_selection_toy.txt"

spec = importlib.util.spec_from_file_location("sysid_order_toy", ROOT / REL)
assert spec and spec.loader
toy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(toy)


class TestSysidModelOrderSelectionToy(unittest.TestCase):
    def test_official_formulas(self):
        # FPE = ((N + q) / (N - q)) * SSR
        self.assertAlmostEqual(toy.fpe_score(32, 3, 1.4), (35 / 29) * 1.4, places=12)
        # AIC = (2*q / N) + ln(SSR)  (natural log of SSR, no /N inside ln)
        self.assertAlmostEqual(toy.aic_score(32, 3, 1.4), (6 / 32) + math.log(1.4), places=12)
        # MDL = (ln(N) * q / N) + ln(SSR)
        self.assertAlmostEqual(
            toy.mdl_score(32, 3, 1.4), (math.log(32) * 3 / 32) + math.log(1.4), places=12
        )
        # N = 8 crossover: ln(7) < 2 < ln(8)
        self.assertLess(math.log(7), 2.0)
        self.assertGreater(math.log(8), 2.0)

    def test_normal_equations_and_training_monotonicity(self):
        u = toy.make_design_u(32)
        theta_true = (0.4, 1.2, -0.8)
        y_clean = [sum(theta_true[j] * (uk ** j) for j in range(3)) for uk in u]
        phi3 = toy.build_vandermonde(u, 3)
        th, ssr, piv = toy.fit_ols(phi3, y_clean)
        self.assertGreater(piv, 1e-3)
        self.assertLess(ssr, 1e-24)
        for a, b in zip(th, theta_true):
            self.assertAlmostEqual(a, b, places=10)

        # Training SSR monotonicity across M_1..M_6 on noisy data
        res = toy.run_regime("check_mono", 32, 0.20, theta_true, dist="gaussian")
        self.assertEqual(res["mono_violations"], 0)
        for q in range(1, toy.Q_MAX):
            self.assertLessEqual(res["order_ssr_train"][q + 1], res["order_ssr_train"][q] + 1e-12)

    def test_eq7_fixed_design_and_nongaussian(self):
        # Eq. (7) E[SSR^V] = sigma^2 * (N + q + r) holds for both Gaussian and matched-variance uniform noise
        for dist in ("gaussian", "uniform_matched_var"):
            res = toy.run_regime("eq7_check", 32, 0.20, (0.40, 1.20, -0.80), dist=dist)
            for q in range(3, toy.Q_MAX + 1):
                r = q - 3
                eq7 = 0.04 * (32 + 3 + r)
                rel = abs(res["order_ssrv"][q] - eq7) / eq7
                self.assertLess(rel, 0.05)

    def test_deterministic_matches_expected(self):
        run = subprocess.run(
            [sys.executable, str(ROOT / REL)],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(run.stdout, (ROOT / EXP).read_text())

    def test_expected_contracts(self):
        out = (ROOT / EXP).read_text()
        self.assertIn("official_first_run 2026-12-24 23:24:05 Asia/Shanghai", out)
        self.assertIn("code_change_after_first_run: comment-only", out)
        self.assertIn("fixed_design=Phi_V_eq_Phi", out)
        self.assertIn("Gaussianity not required for BLUE/Cov/sigma2_hat/Eq.(7)", out)
        self.assertIn("symbol q = true order in Eq.(7), candidate order in FPE/AIC/MDL", out)
        self.assertIn("hand_calc 手算 Eq.(7) moderate_n_quadratic", out)
        self.assertIn("hand_calc 手算 MDL_vs_AIC_crossover: ln(7)=1.9459 < 2, ln(8)=2.0794 > 2", out)
        self.assertIn("以原文为准", out)
        self.assertIn("本页未运行", out)
        self.assertIn("regime=moderate_n_quadratic ", out)
        self.assertIn("regime=small_n_weak_cubic ", out)
        self.assertIn("regime=large_n_quadratic ", out)
        self.assertIn("regime=moderate_n_quadratic_uniform ", out)
        self.assertNotIn("batch-51", out)
        self.assertNotIn("b51p1", out)

    def test_stdlib_only(self):
        src = (ROOT / REL).read_text()
        self.assertIsNone(
            re.search(
                r"^\s*(import|from)\s+(numpy|scipy|torch|pandas|control|lerobot|cv2)",
                src,
                flags=re.M,
            )
        )
        self.assertNotIn("batch-51", src)
        self.assertNotIn("b51p1", src)

    def test_check_sh_hook_after_nyquist_before_exit(self):
        hook = (ROOT / "examples/month-5/check.sh").read_text()
        self.assertIn("sysid_model_order_selection_toy.txt", hook)
        self.assertLess(
            hook.index("nyquist_stability_criterion_toy.txt"),
            hook.index("sysid_model_order_selection_toy.txt"),
        )
        self.assertLess(
            hook.index("sysid_model_order_selection_toy.txt"),
            hook.index("exit $fail"),
        )


if __name__ == "__main__":
    unittest.main()
