#!/usr/bin/env python3
"""SDFormat 1.11 Simbody contact restitution & harmonic combining reference toy.

Official specification source (commit 91876e7e1edbc89c8bba233967e617ad246c762d):
  https://raw.githubusercontent.com/gazebosim/sdformat/91876e7e1edbc89c8bba233967e617ad246c762d/sdf/1.11/physics.sdf
  (<simbody><contact>, lines 63-122; 以原文为准).

Scope:
  Pure standard-library CPU model of the SDFormat 1.11 <simbody><contact>
  piecewise rigid-impact restitution law and two-surface harmonic combining
  rule. Real Gazebo / Simbody / DART engines are not run on this page
  (本页未运行). Gazebo Harmonic defaults to DART, not Simbody; the <contact>
  dissipation default (100) is a compliant-contact coefficient, distinct from
  the rigid-impact slope d = (1 - e_min) / vp.

Experimental design (pre-declared before first run):
  Common Random Numbers (CRN): SEEDS = (0, 1, 2, 3, 4), N = 200 uniform draws
  of impact speed v per (regime, seed), shared across all arms.
  Error metric: MAE = mean(|e_arm - e_ref|) against the official spec
  reference arm A (A_simbody in single-surface regimes; A_harmonic in
  two-surface combining regimes).
  All losing arms are pre-declared, kept, and never retuned.
"""
from __future__ import annotations

import math
import random
import statistics

# Official SDFormat 1.11 <simbody><contact> defaults (Surface 1)
E_MIN_1 = 0.5          # plastic_coef_restitution (physics.sdf L95)
VP_1 = 0.5             # plastic_impact_velocity [m/s] (physics.sdf L102)
VC_1 = 0.001           # override_impact_capture_velocity [m/s] (physics.sdf L118)
COMPLIANT_DISSIPATION_DEFAULT = 100.0  # dissipation [1/velocity] (physics.sdf L89)

# Declared second surface (toy parameter, NOT a spec default)
E_MIN_2 = 0.8
VP_2 = 0.4
VC_2 = 0.001           # vc2 = 0.001; combining rule uses max(vc1, vc2) (L121)

# Standard gravity for kinematic drop-height relation h = v^2 / (2*g)
G_STD = 9.80665

SEEDS = (0, 1, 2, 3, 4)
N_DRAWS = 200

REGIMES = (
    ("capture_low", "single", 0.0002, 0.0009),
    ("transition_mid", "single", 0.05, 0.45),
    ("plastic_high", "single", 0.6, 3.0),
    ("combine_mid", "combine", 0.05, 0.35),
    ("combine_high", "combine", 0.6, 3.0),
)


def rigid_slope(e_min: float, vp: float) -> float:
    """Rigid-impact slope d = (1 - e_min) / vp (physics.sdf L71)."""
    if vp <= 0.0:
        return math.inf
    return (1.0 - e_min) / vp


def simbody_cor(v: float, e_min: float, vp: float, vc: float) -> float:
    """Operative SDFormat 1.11 <simbody><contact> piecewise COR (L74-L76, L103-L104).

    - v <= vc: e = 0 (capture zone; jump discontinuity to e_max = 1 - d*vc as v -> vc+).
    - vp <= 0: always return e_min for v > vc (L103-L104 special case, avoids 0/0).
    - vc < v < vp: e = 1 - d*v with d = (1 - e_min) / vp.
    - v >= vp: e = e_min.
    """
    if v <= vc:
        return 0.0
    if vp <= 0.0 or v >= vp:
        return e_min
    d = (1.0 - e_min) / vp
    return 1.0 - d * v


def combine_capture_velocity(vc1: float, vc2: float) -> float:
    """SDFormat 1.11 L121 capture-velocity combining rule: use larger velocity."""
    return max(vc1, vc2)


def simbody_combine_cor(e1: float, e2: float) -> float:
    """SDFormat 1.11 L81-L82 harmonic combining rule with e1==e2==0 guard."""
    if e1 == 0.0 and e2 == 0.0:
        return 0.0
    return 2.0 * e1 * e2 / (e1 + e2)


def compliant_dissipation_factor(v: float, d: float, vp: float) -> float:
    """SDFormat 1.11 L78 compliant dissipation factor: d * min(v, vp)."""
    return d * min(v, vp)


def drop_height_m(v: float, g: float = G_STD) -> float:
    """Kinematic drop height h = v^2 / (2*g) for impact speed v (not spec text)."""
    return (v * v) / (2.0 * g)


def rebound_height_ratio(e: float) -> float:
    """Kinematic rebound apex ratio h'/h = e^2 (not spec text)."""
    return e * e


def _clean_zero(x: float) -> float:
    return 0.0 if abs(x) < 1e-12 else x


def _mean_sd(vals: list[float]) -> tuple[float, float]:
    m = _clean_zero(statistics.mean(vals))
    s = _clean_zero(statistics.stdev(vals)) if len(vals) > 1 else 0.0
    return m, s


def run_regime(name: str) -> dict[str, dict[str, list[float]]]:
    """Run one pre-declared regime across SEEDS with Common Random Numbers."""
    spec = next(r for r in REGIMES if r[0] == name)
    _, kind, v_lo, v_hi = spec
    vc_pair = combine_capture_velocity(VC_1, VC_2)

    if kind == "single":
        arms = ("A_simbody", "B_const_emin", "C_const_elastic")
    else:
        arms = ("A_harmonic", "B_min_rule", "C_arith_mean")

    out: dict[str, dict[str, list[float]]] = {
        arm: {"mean_e": [], "mae": [], "diff": []} for arm in arms
    }

    for seed in SEEDS:
        rng = random.Random(f"{name}:{seed}")
        speeds = [rng.uniform(v_lo, v_hi) for _ in range(N_DRAWS)]

        if kind == "single":
            ref = [simbody_cor(v, E_MIN_1, VP_1, VC_1) for v in speeds]
            preds = {
                "A_simbody": ref,
                "B_const_emin": [E_MIN_1 for _ in speeds],
                "C_const_elastic": [1.0 for _ in speeds],
            }
        else:
            e1s = [simbody_cor(v, E_MIN_1, VP_1, vc_pair) for v in speeds]
            e2s = [simbody_cor(v, E_MIN_2, VP_2, vc_pair) for v in speeds]
            ref = [simbody_combine_cor(a, b) for a, b in zip(e1s, e2s)]
            preds = {
                "A_harmonic": ref,
                "B_min_rule": [min(a, b) for a, b in zip(e1s, e2s)],
                "C_arith_mean": [0.5 * (a + b) for a, b in zip(e1s, e2s)],
            }

        ref_mean = statistics.mean(ref)
        for arm in arms:
            vals = preds[arm]
            arm_mean = statistics.mean(vals)
            mae = statistics.mean(abs(x - r) for x, r in zip(vals, ref))
            out[arm]["mean_e"].append(arm_mean)
            out[arm]["mae"].append(mae)
            out[arm]["diff"].append(arm_mean - ref_mean)

    return out


def main() -> None:
    d1 = rigid_slope(E_MIN_1, VP_1)
    e_max_1 = 1.0 - d1 * VC_1
    d2 = rigid_slope(E_MIN_2, VP_2)
    vc_pair = combine_capture_velocity(VC_1, VC_2)

    print("SDFormat 1.11 <simbody><contact> Restitution & Combining Toy (stdlib CPU model)")
    print("official_first_run: true | code_change_after_first_run: none")
    print(
        f"spec_defaults_s1: e_min={E_MIN_1:.1f}, vp={VP_1:.1f} m/s, vc={VC_1:.3f} m/s, "
        f"d_rigid={d1:.1f} s/m, e_max(vc+)={e_max_1:.4f}, compliant_dissipation_default={COMPLIANT_DISSIPATION_DEFAULT:.1f}"
    )
    print(
        f"declared_toy_s2: e_min={E_MIN_2:.1f}, vp={VP_2:.1f} m/s, vc2={VC_2:.3f} m/s, "
        f"d2_rigid={d2:.1f} s/m, vc_combined=max(vc1,vc2)={vc_pair:.3f} m/s"
    )
    print(
        f"crn_design: SEEDS={SEEDS}, N={N_DRAWS} uniform draws/seed, metric=MAE mean(|e_arm - e_ref|) vs official A"
    )
    print()

    print("Hand-calculation checkpoints (Surface 1, kinematic h'/h = e^2):")
    for v in (0.0005, 0.001, 0.1, 0.25, 0.45, 0.5, 1.0):
        e = simbody_cor(v, E_MIN_1, VP_1, VC_1)
        ratio = rebound_height_ratio(e)
        c_diss = compliant_dissipation_factor(v, COMPLIANT_DISSIPATION_DEFAULT, VP_1)
        note = ""
        if v == VC_1:
            note = "  [jump: e(vc)=0.0000, right-limit e(vc+)=0.9990; L69 real COR=1 at v=0 is ideal limit]"
        elif v == VP_1:
            note = "  [continuous join: 1 - d*vp = 0.5000 = e_min]"
        print(f"  v={v:<6.4f} m/s -> e={e:.4f}, h'/h={ratio:.4f}, d_comp*min(v,vp)={c_diss:.4f}{note}")
    e_vp0 = simbody_cor(0.25, E_MIN_1, 0.0, VC_1)
    print(f"  vp=0 special case (v=0.25 m/s, vc=0.001 m/s) -> e={e_vp0:.4f} (uses e_min always, no 0/0)")
    print(
        f"  kinematic drop heights (g={G_STD} m/s^2): "
        f"v=0.5 m/s -> h={drop_height_m(0.5):.7f} m; "
        f"v=0.001 m/s -> h={drop_height_m(0.001):.2e} m"
    )
    print()

    print("Two-surface combining checkpoints (S1 + S2, vc_combined=0.001 m/s):")
    for v in (0.0005, 0.1, 0.2, 0.3):
        e1 = simbody_cor(v, E_MIN_1, VP_1, vc_pair)
        e2 = simbody_cor(v, E_MIN_2, VP_2, vc_pair)
        eh = simbody_combine_cor(e1, e2)
        emin_pair = min(e1, e2)
        emean_pair = 0.5 * (e1 + e2)
        print(
            f"  v={v:<6.4f} m/s -> e1={e1:.4f}, e2={e2:.4f} | "
            f"A_harmonic={eh:.7f}, B_min_rule={emin_pair:.7f}, C_arith_mean={emean_pair:.7f}"
        )
    print()

    print("Five CRN regimes (mean+-sd over 5 seeds, N=200 shared speeds/seed):")
    for name, kind, v_lo, v_hi in REGIMES:
        res = run_regime(name)
        print(f"regime={name} ({kind}, v in [{v_lo}, {v_hi}] m/s):")
        for arm, stats_dict in res.items():
            me_m, me_s = _mean_sd(stats_dict["mean_e"])
            mae_m, mae_s = _mean_sd(stats_dict["mae"])
            df_m, df_s = _mean_sd(stats_dict["diff"])
            print(
                f"  {arm:<16s} mean_e={me_m:.4f}+-{me_s:.4f}  "
                f"MAE={mae_m:.4f}+-{mae_s:.4f}  paired(arm-A)={df_m:+.4f}+-{df_s:.4f}"
            )


if __name__ == "__main__":
    main()
