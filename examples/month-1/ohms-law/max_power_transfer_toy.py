#!/usr/bin/env python3
"""Synthetic maximum power transfer model: resistive proof, bridging, and AC conjugate matching.

Stdlib only. Real positive resistances and linear-circuit phasor reactances.
Official source: Wikipedia "Maximum power transfer theorem" (oldid=1351746892), 以原文为准.
Real bench supply / RF generator / VNA measurement: 本页未运行.

Voltage conventions (separated explicitly):
  DC:              P_L = V_S^2 * R_L / (R_S + R_L)^2              (no 1/2 factor; V_S = 100 V DC)
  AC peak phasor:  P_L = (1/2) * |V_S|^2 * R_L / ((R_S + R_L)^2 + (X_S + X_L)^2)
                   (V_rms = |V_S| / sqrt(2); |V_S| = 10 V peak, matching Wikipedia oldid=1351746892)

Arms (4 arms, Common Random Numbers across 5 seeds x 64 trials per regime):
  A_conjugate      nominal R_L = R_S, capacitive X_L(f_0) = -X_S0
                   (scales with frequency as -X_S0 * (f_0 / f), while inductive X_S(f) = X_S0 * (f / f_0))
  B_naive_rs       nominal R_L = R_S, X_L = 0
                   (pre-declared LOSE on P_L in reactive regimes; kept after first run, never retuned)
  C_mag_resistive  nominal R_L = |Z_S| = sqrt(R_S^2 + X_S0^2), X_L = 0
                   (derived optimal purely resistive load; reactance-free load, NOT freq-independent P_L(f))
  D_bridging_10x   nominal R_L = 10 * R_S, X_L = 0
                   (pre-declared LOSE on P_L in fixed-R_S regimes; pre-declared WIN on eta and low P_S)

Regimes (3 regimes declared before the first run; no universal winner):
  dc_resistive_fixed_rs         V_S = 100 V DC, R_S = 10 ohm, X_S = 0, +-5% tolerance
  ac_reactive_narrowband        |V_S| = 10 V peak, Z_S = 30 + j40 ohm at f_0, +-5% tol, +-2% freq jitter
  ac_reactive_detuned_wideband  |V_S| = 10 V peak, Z_S = 30 + j40 ohm at f_0, +-5% tol, f/f_0 ~ U(0.5, 1.5)
"""
from __future__ import annotations

import math
import random

SEEDS = (0, 1, 2, 3, 4)
TRIALS = 64
TOL_FRAC = 0.05
NUM_ZERO = 1e-12
CLEAR_FRAC = 0.10

# DC nominal parameters (Wikipedia 100 V / 10 ohm worked example)
DC_VS = 100.0
DC_RS = 10.0

# AC nominal parameters (3-4-5 reactive triple, |V_S| = 10 V peak)
AC_VS_PEAK = 10.0
AC_RS = 30.0
AC_XS0 = 40.0

ARMS = ("A_conjugate", "B_naive_rs", "C_mag_resistive", "D_bridging_10x")
REGIMES = (
    "dc_resistive_fixed_rs",
    "ac_reactive_narrowband",
    "ac_reactive_detuned_wideband",
)


def power_dc(vs: float, rs: float, rl: float) -> tuple[float, float, float, float]:
    """Return (I, P_L, P_S, eta) for DC circuit: P_L = V_S^2 * R_L / (R_S + R_L)^2 (no 1/2 factor)."""
    i_curr = vs / (rs + rl)
    p_l = (i_curr * i_curr) * rl
    p_s = (i_curr * i_curr) * rs
    eta = rl / (rs + rl)
    return i_curr, p_l, p_s, eta


def power_ac_peak(
    vs_peak: float, rs: float, xs: float, rl: float, xl: float
) -> tuple[float, float, float, float]:
    """Return (I_rms, P_L, P_S, eta) for AC peak-phasor |V_S|: P_L = (1/2) * |V_S|^2 * R_L / |Z_S + Z_L|^2."""
    denom = (rs + rl) ** 2 + (xs + xl) ** 2
    i_peak = vs_peak / math.sqrt(denom)
    i_rms = i_peak / math.sqrt(2.0)
    p_l = 0.5 * (vs_peak * vs_peak) * rl / denom
    p_s = 0.5 * (vs_peak * vs_peak) * rs / denom
    eta = rl / (rs + rl)
    return i_rms, p_l, p_s, eta


def mean_sd(vals: list[float]) -> tuple[float, float]:
    m = sum(vals) / len(vals)
    var = sum((x - m) ** 2 for x in vals) / max(1, len(vals) - 1)
    return m, math.sqrt(var)


def classify_paired(diffs: list[float], ref_scale: float) -> str:
    m, s = mean_sd(diffs)
    if all(d == 0.0 for d in diffs):
        return "tie: identical on every seed"
    if abs(m) < NUM_ZERO and s < NUM_ZERO:
        return "tie: numerically zero"
    if abs(m) <= s:
        opp = sum(1 for d in diffs if (d * m) < 0.0)
        return f"near-tie / small gap, within seed noise (|m| <= sd; {opp} of {len(diffs)} seeds opposite sign)"
    same = all((d > 0.0) == (m > 0.0) for d in diffs)
    sign_txt = f"same sign on all {len(diffs)} seeds" if same else "mixed signs across seeds"
    if abs(m) >= CLEAR_FRAC * max(abs(ref_scale), NUM_ZERO):
        return f"clear gap, not a tie (|m| > sd; {sign_txt})"
    return f"small but consistent gap, not a tie (|m| > sd; {sign_txt})"


def eval_arm_trial(
    regime: str,
    arm: str,
    tol_rs: float,
    tol_xs: float,
    tol_rl: float,
    tol_xl: float,
    freq_ratio: float,
) -> tuple[float, float, float]:
    """Return (P_L, P_S, eta) for one CRN trial."""
    if regime == "dc_resistive_fixed_rs":
        rs = DC_RS * tol_rs
        if arm in ("A_conjugate", "B_naive_rs", "C_mag_resistive"):
            rl = DC_RS * tol_rl
        else:
            rl = (10.0 * DC_RS) * tol_rl
        _, p_l, p_s, eta = power_dc(DC_VS, rs, rl)
        return p_l, p_s, eta

    # AC reactive regimes (Z_S = 30 + j40 ohm at f_0; inductive source X_S(f) = X_S0 * (f / f_0))
    rs = AC_RS * tol_rs
    xs = (AC_XS0 * tol_xs) * freq_ratio
    z_mag = math.hypot(AC_RS, AC_XS0)
    if arm == "A_conjugate":
        rl = AC_RS * tol_rl
        # Single-frequency capacitive match at f_0: X_L(f) = -X_S0 / (f / f_0)
        xl = -(AC_XS0 * tol_xl) / freq_ratio
    elif arm == "B_naive_rs":
        rl = AC_RS * tol_rl
        xl = 0.0
    elif arm == "C_mag_resistive":
        rl = z_mag * tol_rl
        xl = 0.0
    else:
        rl = (10.0 * AC_RS) * tol_rl
        xl = 0.0
    _, p_l, p_s, eta = power_ac_peak(AC_VS_PEAK, rs, xs, rl, xl)
    return p_l, p_s, eta


def run_regime(regime: str) -> dict[str, dict[str, list[float]]]:
    """Run 5 seeds x 64 CRN trials and return per-seed means for P_L, P_S, and eta."""
    out: dict[str, dict[str, list[float]]] = {
        arm: {"p_l": [], "p_s": [], "eta": []} for arm in ARMS
    }
    for seed in SEEDS:
        rng = random.Random(1000 * (REGIMES.index(regime) + 1) + seed)
        acc: dict[str, dict[str, float]] = {
            arm: {"p_l": 0.0, "p_s": 0.0, "eta": 0.0} for arm in ARMS
        }
        for _ in range(TRIALS):
            tol_rs = 1.0 + rng.uniform(-TOL_FRAC, TOL_FRAC)
            tol_xs = 1.0 + rng.uniform(-TOL_FRAC, TOL_FRAC)
            tol_rl = 1.0 + rng.uniform(-TOL_FRAC, TOL_FRAC)
            tol_xl = 1.0 + rng.uniform(-TOL_FRAC, TOL_FRAC)
            if regime == "dc_resistive_fixed_rs":
                freq_ratio = 1.0
            elif regime == "ac_reactive_narrowband":
                freq_ratio = 1.0 + rng.uniform(-0.02, 0.02)
            else:
                freq_ratio = rng.uniform(0.5, 1.5)
            for arm in ARMS:
                p_l, p_s, eta = eval_arm_trial(
                    regime, arm, tol_rs, tol_xs, tol_rl, tol_xl, freq_ratio
                )
                acc[arm]["p_l"] += p_l
                acc[arm]["p_s"] += p_s
                acc[arm]["eta"] += eta
        for arm in ARMS:
            out[arm]["p_l"].append(acc[arm]["p_l"] / TRIALS)
            out[arm]["p_s"].append(acc[arm]["p_s"] / TRIALS)
            out[arm]["eta"].append(acc[arm]["eta"] / TRIALS)
    return out


def main() -> None:
    print("Synthetic maximum power transfer theorem model (stdlib only; real bench/RF 本页未运行)")
    print("official_source: Wikipedia Maximum_power_transfer_theorem oldid=1351746892 (以原文为准)")
    print("official_first_run: true | code_change_after_first_run: none")
    print(f"protocol: seeds={len(SEEDS)} trials_per_seed={TRIALS} CRN=shared_draws tol=+-{int(TOL_FRAC * 100)}%")
    print("convention_dc: P_L = V_S^2 * R_L / (R_S + R_L)^2 (no 1/2 factor; V_S = 100 V DC)")
    print("convention_ac: P_L = (1/2) * |V_S|^2 * R_L / ((R_S + R_L)^2 + (X_S + X_L)^2) (|V_S| = 10 V peak, V_rms = |V_S|/sqrt(2))")
    print("pre_declared_lose: B_naive_rs on P_L in reactive regimes; D_bridging_10x on P_L in fixed-R_S regimes (kept, never retuned)")
    print("")

    # 1. Deterministic DC hand-check
    print("[hand_dc] V_S=100 V DC (no 1/2 factor):")
    i_m, pl_m, ps_m, eta_m = power_dc(DC_VS, DC_RS, DC_RS)
    i_v, pl_v, ps_v, eta_v = power_dc(DC_VS, 0.0, DC_RS)
    i_b, pl_b, ps_b, eta_b = power_dc(DC_VS, DC_RS, 10.0 * DC_RS)
    print(f"  matched     R_S=10 ohm R_L=10 ohm:  I={i_m:.4f} A  P_L={pl_m:.4f} W  P_S={ps_m:.4f} W  eta={eta_m * 100:.2f}%")
    print(f"  variable_rs R_S=0 ohm  R_L=10 ohm:  I={i_v:.4f} A  P_L={pl_v:.4f} W  P_S={ps_v:.4f} W  eta={eta_v * 100:.2f}%")
    print(
        f"  bridging10x R_S=10 ohm R_L=100 ohm: I={i_b:.4f} A  P_L={pl_b:.4f} W ({pl_b / pl_m * 100:.2f}% P_max)  "
        f"P_S={ps_b:.4f} W  eta={eta_b * 100:.2f}%"
    )
    print("")

    # 2. Deterministic AC reactive 3-4-5 hand-check at f_0 (r = 1.0)
    print("[hand_ac_f0] |V_S|=10 V peak (|V_S|^2/2=50 V^2), Z_S=30+j40 ohm (|Z_S|=50 ohm) at f/f_0=1.0:")
    _, pl_a0, ps_a0, eta_a0 = power_ac_peak(AC_VS_PEAK, AC_RS, AC_XS0, AC_RS, -AC_XS0)
    _, pl_b0, ps_b0, eta_b0 = power_ac_peak(AC_VS_PEAK, AC_RS, AC_XS0, AC_RS, 0.0)
    _, pl_c0, ps_c0, eta_c0 = power_ac_peak(AC_VS_PEAK, AC_RS, AC_XS0, 50.0, 0.0)
    _, pl_d0, ps_d0, eta_d0 = power_ac_peak(AC_VS_PEAK, AC_RS, AC_XS0, 300.0, 0.0)
    print(f"  A_conjugate     Z_L=30-j40 ohm: P_L={pl_a0:.6f} W (5/12)   P_S={ps_a0:.6f} W  eta={eta_a0 * 100:.2f}%")
    print(f"  B_naive_rs      Z_L=30+j0 ohm:  P_L={pl_b0:.6f} W (15/52)  P_S={ps_b0:.6f} W  eta={eta_b0 * 100:.2f}% ({pl_b0 / pl_a0 * 100:.2f}% P_max)")
    print(f"  C_mag_resistive Z_L=50+j0 ohm:  P_L={pl_c0:.6f} W (5/16)   P_S={ps_c0:.6f} W  eta={eta_c0 * 100:.2f}% ({pl_c0 / pl_a0 * 100:.2f}% P_max)")
    print(f"  D_bridging_10x  Z_L=300+j0 ohm: P_L={pl_d0:.6f} W (30/221) P_S={ps_d0:.6f} W  eta={eta_d0 * 100:.2f}% ({pl_d0 / pl_a0 * 100:.2f}% P_max)")
    print("")

    # 3. Deterministic detuned crossover hand-check at r = f/f_0 = 0.5 and r = 1.5
    _, pl_a_lo, _, _ = power_ac_peak(AC_VS_PEAK, AC_RS, AC_XS0 * 0.5, AC_RS, -AC_XS0 / 0.5)
    _, pl_b_lo, _, _ = power_ac_peak(AC_VS_PEAK, AC_RS, AC_XS0 * 0.5, AC_RS, 0.0)
    _, pl_c_lo, _, _ = power_ac_peak(AC_VS_PEAK, AC_RS, AC_XS0 * 0.5, 50.0, 0.0)
    _, pl_d_lo, _, _ = power_ac_peak(AC_VS_PEAK, AC_RS, AC_XS0 * 0.5, 300.0, 0.0)
    _, pl_c_hi, _, _ = power_ac_peak(AC_VS_PEAK, AC_RS, AC_XS0 * 1.5, 50.0, 0.0)
    print("[hand_ac_detuned] deterministic frequency-drift endpoints (X_S(r)=40*r; C/D have X_L=0, NOT freq-independent P_L):")
    print(
        f"  r=0.5 crossover: A_conjugate={pl_a_lo:.4f} W < C_mag_resistive={pl_c_lo:.4f} W < B_naive_rs={pl_b_lo:.4f} W "
        f"(D_bridging_10x={pl_d_lo:.4f} W)"
    )
    print(f"  C_mag_resistive span across r in [0.5, 1.5]: P_L(0.5)={pl_c_lo:.4f} W -> P_L(1.5)={pl_c_hi:.4f} W")
    print("")

    # 4. Three CRN regimes
    for regime in REGIMES:
        res = run_regime(regime)
        print(f"[regime:{regime}]")
        for arm in ARMS:
            pl_m_v, pl_s_v = mean_sd(res[arm]["p_l"])
            ps_m_v, ps_s_v = mean_sd(res[arm]["p_s"])
            et_m_v, et_s_v = mean_sd([e * 100.0 for e in res[arm]["eta"]])
            print(
                f"  {arm:16s} P_L={pl_m_v:8.4f}+-{pl_s_v:.4f} W  "
                f"P_S={ps_m_v:8.4f}+-{ps_s_v:.4f} W  eta={et_m_v:6.2f}+-{et_s_v:.2f}%"
            )

        # Paired seed-level comparisons
        if regime == "dc_resistive_fixed_rs":
            d_ab = [a - b for a, b in zip(res["A_conjugate"]["p_l"], res["B_naive_rs"]["p_l"])]
            d_ac = [a - c for a, c in zip(res["A_conjugate"]["p_l"], res["C_mag_resistive"]["p_l"])]
            d_ad = [a - d for a, d in zip(res["A_conjugate"]["p_l"], res["D_bridging_10x"]["p_l"])]
            d_eta_da = [(d - a) * 100.0 for d, a in zip(res["D_bridging_10x"]["eta"], res["A_conjugate"]["eta"])]
            m_ab, s_ab = mean_sd(d_ab)
            m_ac, s_ac = mean_sd(d_ac)
            m_ad, s_ad = mean_sd(d_ad)
            m_ed, s_ed = mean_sd(d_eta_da)
            print(f"  paired A-B P_L: {m_ab:.4f}+-{s_ab:.4f} W -> {classify_paired(d_ab, 250.0)}")
            print(f"  paired A-C P_L: {m_ac:.4f}+-{s_ac:.4f} W -> {classify_paired(d_ac, 250.0)}")
            print(f"  paired A-D P_L: {m_ad:.4f}+-{s_ad:.4f} W -> {classify_paired(d_ad, 82.6446)}")
            print(f"  paired D-A eta: {m_ed:.2f}+-{s_ed:.2f} pp -> {classify_paired(d_eta_da, 50.0)}")
        elif regime == "ac_reactive_narrowband":
            d_ac = [a - c for a, c in zip(res["A_conjugate"]["p_l"], res["C_mag_resistive"]["p_l"])]
            d_cb = [c - b for c, b in zip(res["C_mag_resistive"]["p_l"], res["B_naive_rs"]["p_l"])]
            d_bd = [b - d for b, d in zip(res["B_naive_rs"]["p_l"], res["D_bridging_10x"]["p_l"])]
            d_eta_dc = [(d - c) * 100.0 for d, c in zip(res["D_bridging_10x"]["eta"], res["C_mag_resistive"]["eta"])]
            m_ac, s_ac = mean_sd(d_ac)
            m_cb, s_cb = mean_sd(d_cb)
            m_bd, s_bd = mean_sd(d_bd)
            m_ed, s_ed = mean_sd(d_eta_dc)
            print(f"  paired A-C P_L: {m_ac:.4f}+-{s_ac:.4f} W -> {classify_paired(d_ac, 0.3125)}")
            print(f"  paired C-B P_L: {m_cb:.4f}+-{s_cb:.4f} W -> {classify_paired(d_cb, 0.2885)}")
            print(f"  paired B-D P_L: {m_bd:.4f}+-{s_bd:.4f} W -> {classify_paired(d_bd, 0.1357)}")
            print(f"  paired D-C eta: {m_ed:.2f}+-{s_ed:.2f} pp -> {classify_paired(d_eta_dc, 62.5)}")
        else:
            d_ac = [a - c for a, c in zip(res["A_conjugate"]["p_l"], res["C_mag_resistive"]["p_l"])]
            d_cb = [c - b for c, b in zip(res["C_mag_resistive"]["p_l"], res["B_naive_rs"]["p_l"])]
            m_ac, s_ac = mean_sd(d_ac)
            m_cb, s_cb = mean_sd(d_cb)
            print(f"  paired A-C P_L (mean across U(0.5,1.5)): {m_ac:.4f}+-{s_ac:.4f} W -> {classify_paired(d_ac, 0.3113)}")
            print(f"  paired C-B P_L (mean across U(0.5,1.5)): {m_cb:.4f}+-{s_cb:.4f} W -> {classify_paired(d_cb, 0.2900)}")
        print("")

    print("No universal winner declared: conjugate matching wins P_L at resonance, bridging wins eta and source heating, and low-frequency detuning flips A < C < B at r=0.5.")


if __name__ == "__main__":
    main()
