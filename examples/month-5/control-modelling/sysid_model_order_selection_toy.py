#!/usr/bin/env python3
"""Synthetic Matrioshka model-order selection toy (De Nicolao 1997, QR97, pp. 380-382).

Standard-library only. Checks:
- Normal equations Phi'Phi theta_hat = Phi'Y and training monotonicity SSR_{k+1} <= SSR_k (p. 381).
- Equation (7) E[SSR^V] = sigma^2 * (N + q + r) under fixed-design validation (Phi_V = Phi,
  same input u, fresh independent v_train and v_val with zero-mean, uncorrelated, equal variance sigma^2).
- Complexity-penalized criteria (p. 382, where q denotes candidate model order 1 <= q < N):
    FPE = ((N + q) / (N - q)) * SSR
    AIC = (2 * q / N) + ln(SSR)
    MDL = (ln(N) * q / N) + ln(SSR)
- Matched-variance non-Gaussian sensitivity check (uniform noise, Var[v] = sigma^2).

Synthetic model only; real plant / bench identification: 本页未运行.
Official formulas: 以原文为准 (De Nicolao 1997, pp. 380-382).
"""
from __future__ import annotations

import math
import random

OFFICIAL_FIRST_RUN = "2026-12-24 23:24:05 Asia/Shanghai"
SEEDS = (101, 202, 303, 404, 505)
TRIALS_PER_SEED = 64
Q_MAX = 6  # Nested polynomial models M_1..M_6 (degrees 0..5)

# Declared regimes before first run (no retuning after first run):
# Each regime: (name, N, sigma, theta_true) where len(theta_true) = q_true.
REGIMES = (
    ("moderate_n_quadratic", 32, 0.20, (0.40, 1.20, -0.80)),
    ("small_n_weak_cubic", 16, 0.12, (0.40, 1.20, -0.80, 0.38)),
    ("large_n_quadratic", 128, 0.20, (0.40, 1.20, -0.80)),
)


def make_design_u(n: int) -> list[float]:
    """Deterministic equally spaced design points u(k) in [-1, 1]."""
    return [-1.0 + 2.0 * k / (n - 1) for k in range(n)]


def build_vandermonde(u: list[float], q: int) -> list[list[float]]:
    """N x q sensitivity matrix Phi for M_q: y = sum_{j=1}^q theta_j * u^(j-1)."""
    return [[uk ** j for j in range(q)] for uk in u]


def solve_linear_system(a_in: list[list[float]], b_in: list[float]) -> tuple[list[float], float]:
    """Gaussian elimination with partial pivoting; returns (solution, min_abs_pivot)."""
    n = len(b_in)
    a = [row[:] for row in a_in]
    b = b_in[:]
    min_pivot = float("inf")
    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(a[r][col]))
        piv = abs(a[pivot_row][col])
        if piv < min_pivot:
            min_pivot = piv
        if piv < 1e-14:
            raise ValueError(f"Rank-deficient normal matrix at col {col}: pivot={piv}")
        if pivot_row != col:
            a[col], a[pivot_row] = a[pivot_row], a[col]
            b[col], b[pivot_row] = b[pivot_row], b[col]
        diag = a[col][col]
        for r in range(col + 1, n):
            factor = a[r][col] / diag
            for c in range(col, n):
                a[r][c] -= factor * a[col][c]
            b[r] -= factor * b[col]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        s = b[r] - sum(a[r][c] * x[c] for c in range(r + 1, n))
        x[r] = s / a[r][r]
    return x, min_pivot


def fit_ols(phi: list[list[float]], y: list[float]) -> tuple[list[float], float, float]:
    """Solve normal equations Phi'Phi theta_hat = Phi'Y; return (theta_hat, ssr, min_pivot)."""
    n = len(y)
    q = len(phi[0])
    ata = [[0.0] * q for _ in range(q)]
    aty = [0.0] * q
    for k in range(n):
        row = phi[k]
        yk = y[k]
        for i in range(q):
            ri = row[i]
            aty[i] += ri * yk
            for j in range(q):
                ata[i][j] += ri * row[j]
    theta_hat, min_pivot = solve_linear_system(ata, aty)
    ssr = 0.0
    for k in range(n):
        row = phi[k]
        yhat = sum(row[j] * theta_hat[j] for j in range(q))
        err = y[k] - yhat
        ssr += err * err
    return theta_hat, ssr, min_pivot


def eval_ssr(phi: list[list[float]], theta: list[float], y: list[float]) -> float:
    """Compute SSR = sum_k (y(k) - (Phi theta)(k))^2."""
    q = len(theta)
    total = 0.0
    for k, row in enumerate(phi):
        yhat = sum(row[j] * theta[j] for j in range(q))
        err = y[k] - yhat
        total += err * err
    return total


def fpe_score(n: int, q: int, ssr: float) -> float:
    """Official De Nicolao (1997) p. 382: FPE = ((N + q) / (N - q)) * SSR."""
    return ((n + q) / (n - q)) * ssr


def aic_score(n: int, q: int, ssr: float) -> float:
    """Official De Nicolao (1997) p. 382: AIC = (2*q / N) + ln(SSR)."""
    return (2.0 * q / n) + math.log(max(ssr, 1e-300))


def mdl_score(n: int, q: int, ssr: float) -> float:
    """Official De Nicolao (1997) p. 382: MDL = (ln(N) * q / N) + ln(SSR)."""
    return (math.log(n) * q / n) + math.log(max(ssr, 1e-300))


def mean_std(vals: list[float]) -> tuple[float, float]:
    """Sample mean and sample standard deviation (ddof=1)."""
    m = sum(vals) / len(vals)
    if len(vals) < 2:
        return m, 0.0
    var = sum((v - m) ** 2 for v in vals) / (len(vals) - 1)
    return m, math.sqrt(var)


def sign_agreement(diffs: list[float]) -> tuple[int, int]:
    """Count how many seed diffs share the sign of the mean diff (zeros excluded)."""
    m = sum(diffs) / len(diffs)
    if m == 0.0:
        return 0, len(diffs)
    pos = m > 0.0
    cnt = sum(1 for d in diffs if (d > 0.0 if pos else d < 0.0))
    return cnt, len(diffs)


def draw_noise(rng: random.Random, n: int, sigma: float, dist: str) -> list[float]:
    if dist == "gaussian":
        return [rng.gauss(0.0, sigma) for _ in range(n)]
    if dist == "uniform_matched_var":
        half_width = math.sqrt(3.0) * sigma
        return [rng.uniform(-half_width, half_width) for _ in range(n)]
    raise ValueError(f"Unknown noise dist: {dist}")


def run_regime(
    name: str,
    n: int,
    sigma: float,
    theta_true: tuple[float, ...],
    dist: str = "gaussian",
) -> dict:
    q_true = len(theta_true)
    u = make_design_u(n)
    phis = {q: build_vandermonde(u, q) for q in range(1, Q_MAX + 1)}
    y_clean = [sum(theta_true[j] * (uk ** j) for j in range(q_true)) for uk in u]

    arm_names = ("A_ssr_train", "B_fpe", "C_aic", "D_mdl", "E_val_ssr")
    seed_arm_q = {a: [] for a in arm_names}
    seed_arm_exact = {a: [] for a in arm_names}
    seed_arm_under = {a: [] for a in arm_names}
    seed_arm_over = {a: [] for a in arm_names}
    seed_arm_ssrv = {a: [] for a in arm_names}

    # Per-order Eq. (7) tracking across all trials (5 * 64 = 320 trials)
    order_ssr_train_sum = {q: 0.0 for q in range(1, Q_MAX + 1)}
    order_ssrv_sum = {q: 0.0 for q in range(1, Q_MAX + 1)}
    mono_violations = 0
    min_pivot_seen = float("inf")
    total_trials = len(SEEDS) * TRIALS_PER_SEED

    for seed in SEEDS:
        rng = random.Random(seed)
        arm_q_sum = {a: 0.0 for a in arm_names}
        arm_exact_sum = {a: 0.0 for a in arm_names}
        arm_under_sum = {a: 0.0 for a in arm_names}
        arm_over_sum = {a: 0.0 for a in arm_names}
        arm_ssrv_sum = {a: 0.0 for a in arm_names}

        for _ in range(TRIALS_PER_SEED):
            # Fixed-design validation (Phi_V = Phi): same u, fresh independent v_train & v_val
            v_train = draw_noise(rng, n, sigma, dist)
            v_val = draw_noise(rng, n, sigma, dist)
            y_train = [yc + vt for yc, vt in zip(y_clean, v_train)]
            y_val = [yc + vv for yc, vv in zip(y_clean, v_val)]

            ssr_train_by_q: dict[int, float] = {}
            ssrv_by_q: dict[int, float] = {}
            fpe_by_q: dict[int, float] = {}
            aic_by_q: dict[int, float] = {}
            mdl_by_q: dict[int, float] = {}

            for q in range(1, Q_MAX + 1):
                theta_hat, ssr_tr, piv = fit_ols(phis[q], y_train)
                if piv < min_pivot_seen:
                    min_pivot_seen = piv
                ssr_v = eval_ssr(phis[q], theta_hat, y_val)
                ssr_train_by_q[q] = ssr_tr
                ssrv_by_q[q] = ssr_v
                fpe_by_q[q] = fpe_score(n, q, ssr_tr)
                aic_by_q[q] = aic_score(n, q, ssr_tr)
                mdl_by_q[q] = mdl_score(n, q, ssr_tr)

                order_ssr_train_sum[q] += ssr_tr
                order_ssrv_sum[q] += ssr_v

            for q in range(1, Q_MAX):
                if ssr_train_by_q[q + 1] > ssr_train_by_q[q] + 1e-12:
                    mono_violations += 1

            picks = {
                "A_ssr_train": min(range(1, Q_MAX + 1), key=lambda q: ssr_train_by_q[q]),
                "B_fpe": min(range(1, Q_MAX + 1), key=lambda q: fpe_by_q[q]),
                "C_aic": min(range(1, Q_MAX + 1), key=lambda q: aic_by_q[q]),
                "D_mdl": min(range(1, Q_MAX + 1), key=lambda q: mdl_by_q[q]),
                "E_val_ssr": min(range(1, Q_MAX + 1), key=lambda q: ssrv_by_q[q]),
            }
            for a, qp in picks.items():
                arm_q_sum[a] += qp
                arm_exact_sum[a] += 1.0 if qp == q_true else 0.0
                arm_under_sum[a] += 1.0 if qp < q_true else 0.0
                arm_over_sum[a] += 1.0 if qp > q_true else 0.0
                arm_ssrv_sum[a] += ssrv_by_q[qp]

        for a in arm_names:
            seed_arm_q[a].append(arm_q_sum[a] / TRIALS_PER_SEED)
            seed_arm_exact[a].append(arm_exact_sum[a] / TRIALS_PER_SEED)
            seed_arm_under[a].append(arm_under_sum[a] / TRIALS_PER_SEED)
            seed_arm_over[a].append(arm_over_sum[a] / TRIALS_PER_SEED)
            seed_arm_ssrv[a].append(arm_ssrv_sum[a] / TRIALS_PER_SEED)

    return {
        "name": name,
        "n": n,
        "sigma": sigma,
        "q_true": q_true,
        "theta_true": theta_true,
        "dist": dist,
        "mono_violations": mono_violations,
        "min_pivot": min_pivot_seen,
        "order_ssr_train": {q: order_ssr_train_sum[q] / total_trials for q in range(1, Q_MAX + 1)},
        "order_ssrv": {q: order_ssrv_sum[q] / total_trials for q in range(1, Q_MAX + 1)},
        "seed_arm_q": seed_arm_q,
        "seed_arm_exact": seed_arm_exact,
        "seed_arm_under": seed_arm_under,
        "seed_arm_over": seed_arm_over,
        "seed_arm_ssrv": seed_arm_ssrv,
    }


def print_regime(res: dict) -> None:
    n = res["n"]
    sigma = res["sigma"]
    q_true = res["q_true"]
    sig2 = sigma * sigma
    theta_str = ", ".join(f"{t:.2f}" for t in res["theta_true"])
    print(
        f"regime={res['name']} dist={res['dist']} N={n} sigma={sigma:.2f} "
        f"sigma2={sig2:.4f} q_true={q_true} theta_true=({theta_str}) "
        f"mono_violations={res['mono_violations']} min_pivot={res['min_pivot']:.4e}"
    )
    print("  order_sweep (fixed-design Phi_V=Phi; Eq. (7) applies for q_id = q_true + r, r >= 0):")
    for q in range(1, Q_MAX + 1):
        tr_m = res["order_ssr_train"][q]
        va_m = res["order_ssrv"][q]
        if q >= q_true:
            r = q - q_true
            eq7 = sig2 * (n + q_true + r)
            rel_err = (va_m - eq7) / eq7
            print(
                f"    M_{q} (q_id={q}, r={r}): mean_SSR_train={tr_m:.4f} "
                f"mean_SSR_val={va_m:.4f} eq7_sigma2_N_q_r={eq7:.4f} rel_err={rel_err:+.4f}"
            )
        else:
            print(
                f"    M_{q} (q_id={q}, underfit): mean_SSR_train={tr_m:.4f} "
                f"mean_SSR_val={va_m:.4f} eq7=NA(bias)"
            )

    print("  arms (mean+-std across 5 CRN seeds):")
    for a in ("A_ssr_train", "B_fpe", "C_aic", "D_mdl", "E_val_ssr"):
        qm, qs = mean_std(res["seed_arm_q"][a])
        em, es = mean_std(res["seed_arm_exact"][a])
        um, us = mean_std(res["seed_arm_under"][a])
        om, os_ = mean_std(res["seed_arm_over"][a])
        vm, vs = mean_std(res["seed_arm_ssrv"][a])
        print(
            f"    {a:11s} q={qm:.4f}+-{qs:.4f} exact={em:.4f}+-{es:.4f} "
            f"under={um:.4f}+-{us:.4f} over={om:.4f}+-{os_:.4f} SSR_V={vm:.4f}+-{vs:.4f}"
        )

    pairs = (
        ("D_mdl-A_ssr_train", "D_mdl", "A_ssr_train"),
        ("B_fpe-A_ssr_train", "B_fpe", "A_ssr_train"),
        ("D_mdl-B_fpe", "D_mdl", "B_fpe"),
        ("C_aic-B_fpe", "C_aic", "B_fpe"),
        ("D_mdl-C_aic", "D_mdl", "C_aic"),
    )
    print("  paired_diffs (5 CRN seeds, same-sign count):")
    for label, lhs, rhs in pairs:
        dq = [l - r for l, r in zip(res["seed_arm_q"][lhs], res["seed_arm_q"][rhs])]
        de = [l - r for l, r in zip(res["seed_arm_exact"][lhs], res["seed_arm_exact"][rhs])]
        dv = [l - r for l, r in zip(res["seed_arm_ssrv"][lhs], res["seed_arm_ssrv"][rhs])]
        dqm, dqs = mean_std(dq)
        dem, des = mean_std(de)
        dvm, dvs = mean_std(dv)
        cq, nq = sign_agreement(dq)
        ce, ne = sign_agreement(de)
        cv, nv = sign_agreement(dv)
        print(
            f"    {label:18s} dq={dqm:+.4f}+-{dqs:.4f} ({cq}/{nq}) "
            f"d_exact={dem:+.4f}+-{des:.4f} ({ce}/{ne}) "
            f"d_SSR_V={dvm:+.4f}+-{dvs:.4f} ({cv}/{nv})"
        )


def main() -> None:
    print("sysid_model_order_selection_toy (De Nicolao 1997, QR97, pp. 380-382; 以原文为准)")
    print("synthetic fixed-design polynomial identification model; real plant / bench 本页未运行")
    print(f"official_first_run {OFFICIAL_FIRST_RUN}")
    print("code_change_after_first_run: comment-only")
    print(
        f"setup: seeds={list(SEEDS)} trials_per_seed={TRIALS_PER_SEED} "
        f"total_trials_per_regime={len(SEEDS) * TRIALS_PER_SEED} Q_MAX={Q_MAX} "
        f"fixed_design=Phi_V_eq_Phi u_grid=[-1,1]"
    )
    print(
        "assumptions: Eq.(6) Y = Phi theta0 + V, N > q, zero-mean uncorrelated equal-variance sigma^2 != 0 "
        "(Gaussianity not required for BLUE/Cov/sigma2_hat/Eq.(7)); "
        "symbol q = true order in Eq.(7), candidate order in FPE/AIC/MDL"
    )
    print("declared_lose: A_ssr_train (always picks q=Q_MAX=6 due to SSR_{k+1} <= SSR_k; kept, never retuned)")
    print(
        "hand_calc 手算 Eq.(7) moderate_n_quadratic (N=32, sigma=0.20, sigma2=0.0400, q_true=3): "
        "r=0 -> 1.4000, r=1 -> 1.4400, r=2 -> 1.4800, r=3 -> 1.5200"
    )
    print(
        f"hand_calc 手算 MDL_vs_AIC_crossover: ln(7)={math.log(7):.4f} < 2, "
        f"ln(8)={math.log(8):.4f} > 2 (N >= 8 => MDL penalizes q more than AIC; "
        f"ln(16)={math.log(16):.4f}, ln(32)={math.log(32):.4f}, ln(128)={math.log(128):.4f})"
    )
    print()

    for name, n, sigma, theta_true in REGIMES:
        res = run_regime(name, n, sigma, theta_true, dist="gaussian")
        print_regime(res)
        print()

    print("sensitivity_alternative (not adopted as official; matched-variance non-Gaussian uniform noise):")
    sens = run_regime(
        "moderate_n_quadratic_uniform",
        32,
        0.20,
        (0.40, 1.20, -0.80),
        dist="uniform_matched_var",
    )
    print_regime(sens)


if __name__ == "__main__":
    main()
# First-run expected sha256: 09d7a74962b277116fdc4919de4a1a13207df6d4c051f83f0f764451a1021770
