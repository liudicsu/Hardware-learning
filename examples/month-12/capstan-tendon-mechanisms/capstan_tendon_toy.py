#!/usr/bin/env python3
"""Capstan drives and tendon-driven mechanisms toy model (stdlib only).

Computes Euler-Eytelwein capstan and guide-routing checkpoints (C1-C6) and
runs a deterministic 5-seed CRN Monte Carlo comparison of three antagonistic
tendon pretension arms across three load/creep regimes.

All numbers are simulated toy outputs, not measurements on physical hardware.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
import random
import statistics

SEEDS = (0, 1, 2, 3, 4)
N_PER_SEED = 400

R_JOINT = 0.012          # m (12.0 mm synthetic joint radius)
R_DRUM = 0.006           # m (6.0 mm synthetic motor capstan drum radius)
L_TENDON = 0.45          # m (synthetic tendon free length)
EA_TENDON = 12000.0      # N (synthetic axial rigidity EA)
J_LINK = 0.0015          # kg*m^2 (synthetic link inertia)
N_GUIDES = 3
PHI_GUIDE = math.pi / 2.0
MU_GUIDE = 0.12
MU_DRUM = 0.20
G_ROUTE = N_GUIDES * MU_GUIDE * PHI_GUIDE
HYST_COEFF = 0.05        # synthetic declared hysteresis constant
CREEP_RETENTION = 0.70   # synthetic declared creep pretension retention
ETA_C2_SYNTH = 0.9       # synthetic declared efficiency for C2


def capstan_ratio(mu: float, phi: float) -> float:
    return math.exp(mu * phi)


def routing_efficiency(n_guides: int, mu_guide: float, phi_guide: float) -> float:
    return math.exp(-n_guides * mu_guide * phi_guide)


def compute_checkpoints() -> dict[str, float]:
    c1_half = capstan_ratio(MU_DRUM, math.pi)
    c1_one = capstan_ratio(MU_DRUM, 2.0 * math.pi)
    c1_two = capstan_ratio(MU_DRUM, 4.0 * math.pi)
    c1_inv_half = capstan_ratio(MU_DRUM, -math.pi)
    c2_r6 = 0.30 * ETA_C2_SYNTH / R_DRUM
    c2_r12 = 0.30 * ETA_C2_SYNTH / R_JOINT
    c3_delta_t = 0.40 / R_JOINT
    c3_t_pre_min = 0.5 * c3_delta_t
    c4_k_t = EA_TENDON / L_TENDON
    c4_k_theta = 2.0 * c4_k_t * (R_JOINT ** 2)
    c5_omega_n = math.sqrt(c4_k_theta / J_LINK)
    c5_f_n = c5_omega_n / (2.0 * math.pi)
    c6_eta_route = routing_efficiency(N_GUIDES, MU_GUIDE, PHI_GUIDE)
    return {
        "c1_half": c1_half,
        "c1_one": c1_one,
        "c1_two": c1_two,
        "c1_inv_half": c1_inv_half,
        "c2_r6": c2_r6,
        "c2_r12": c2_r12,
        "c3_delta_t": c3_delta_t,
        "c3_t_pre_min": c3_t_pre_min,
        "c4_k_t": c4_k_t,
        "c4_k_theta": c4_k_theta,
        "c5_omega_n": c5_omega_n,
        "c5_f_n": c5_f_n,
        "c6_eta_route": c6_eta_route,
    }


@dataclass(frozen=True)
class Arm:
    name: str
    t_pre: float
    drum_turns: float


ARMS = (
    Arm("A_balanced_pretension_2turn", 30.0, 2.0),
    Arm("B_under_pretensioned_2turn", 12.0, 2.0),
    Arm("C_high_pretension", 60.0, 0.5),
)

REGIMES = (
    ("R1_nominal", 0.30, 0.05, 1.00),
    ("R2_high_load", 0.55, 0.06, 1.00),
    ("R3_creep_relaxation_lose", 0.55, 0.06, CREEP_RETENTION),
)


def joint_error_deg(tau: float, arm: Arm, retention: float, k_t: float) -> tuple[float, bool]:
    delta_t = abs(tau) / R_JOINT
    t_pre_eff = arm.t_pre * retention
    if delta_t <= 2.0 * t_pre_eff:
        elastic_rad = delta_t / (2.0 * k_t * R_JOINT)
        t_high = t_pre_eff + 0.5 * delta_t
        is_slack = False
    else:
        elastic_rad = (delta_t - t_pre_eff) / (k_t * R_JOINT)
        t_high = delta_t
        is_slack = True
    hyst_rad = HYST_COEFF * G_ROUTE * t_high / (k_t * R_JOINT)
    return math.degrees(elastic_rad + hyst_rad), is_slack


def eval_regime(
    tau_mean: float, tau_sd: float, retention: float, k_t: float
) -> dict[str, tuple[float, float, float, list[float]]]:
    err_totals = {arm.name: 0.0 for arm in ARMS}
    slack_totals = {arm.name: 0 for arm in ARMS}
    seed_means = {arm.name: [] for arm in ARMS}

    for seed in SEEDS:
        rng = random.Random(seed)
        torques = [rng.gauss(tau_mean, tau_sd) for _ in range(N_PER_SEED)]
        for arm in ARMS:
            seed_err_sum = 0.0
            seed_slack = 0
            for tau in torques:
                err_deg, is_slack = joint_error_deg(tau, arm, retention, k_t)
                seed_err_sum += err_deg
                if is_slack:
                    seed_slack += 1
            seed_mean = seed_err_sum / N_PER_SEED
            seed_means[arm.name].append(seed_mean)
            err_totals[arm.name] += seed_err_sum
            slack_totals[arm.name] += seed_slack

    total_samples = len(SEEDS) * N_PER_SEED
    out: dict[str, tuple[float, float, float, list[float]]] = {}
    for arm in ARMS:
        overall_mean = err_totals[arm.name] / total_samples
        seed_sd = statistics.stdev(seed_means[arm.name])
        slack_frac = slack_totals[arm.name] / total_samples
        out[arm.name] = (overall_mean, seed_sd, slack_frac, seed_means[arm.name])
    return out


def main() -> None:
    ckpt = compute_checkpoints()

    print("official_first_run: true | code_change_after_first_run: none")
    print(
        f"protocol: SEEDS={SEEDS} N_PER_SEED={N_PER_SEED} "
        f"r={R_JOINT * 1000.0:.1f}mm r_drum={R_DRUM * 1000.0:.1f}mm "
        f"L={L_TENDON}m EA={EA_TENDON:.0f}N J={J_LINK}kg*m^2 "
        f"guides={N_GUIDES}*pi/2 mu_guide={MU_GUIDE} mu_drum={MU_DRUM} "
        f"hyst_coeff={HYST_COEFF}(synthetic)"
    )
    print(
        "termination_note: fixed cable termination; drum holding ratios "
        "(0.5turn=1.8745, 2turn=12.3453) are checkpoints only, "
        "not an arm error mechanism"
    )

    print(
        f"C1 capstan_ratio: half={ckpt['c1_half']:.4f} "
        f"one={ckpt['c1_one']:.4f} two={ckpt['c1_two']:.4f} "
        f"inv_half={ckpt['c1_inv_half']:.4f}"
    )
    print(
        f"C2 torque_per_unit: synthetic_eta={ETA_C2_SYNTH:.1f} "
        f"r6={ckpt['c2_r6']:.4f} r12={ckpt['c2_r12']:.4f}"
    )
    print(
        f"C3 pretension_window: delta_t={ckpt['c3_delta_t']:.4f} "
        f"t_pre_min={ckpt['c3_t_pre_min']:.4f}"
    )
    print(
        f"C4 stiffness: k_t={ckpt['c4_k_t']:.4f} "
        f"k_theta={ckpt['c4_k_theta']:.4f}"
    )
    print(
        f"C5 dynamics: omega_n={ckpt['c5_omega_n']:.4f} "
        f"f_n={ckpt['c5_f_n']:.4f}"
    )
    print(f"C6 routing_efficiency: eta_route={ckpt['c6_eta_route']:.4f}")

    for name, tau_mean, tau_sd, retention in REGIMES:
        res = eval_regime(tau_mean, tau_sd, retention, ckpt["c4_k_t"])
        print(
            f"regime {name}: tau_mean={tau_mean:.2f} tau_sd={tau_sd:.2f} "
            f"retention={retention:.2f}"
        )
        for arm in ARMS:
            mean_deg, seed_sd_deg, slack_frac, per_seed = res[arm.name]
            seeds_text = ", ".join(f"{value:.4f}" for value in per_seed)
            print(
                f"  {arm.name} mean_deg={mean_deg:.4f} "
                f"seed_sd_deg={seed_sd_deg:.4f} slack_frac={slack_frac:.4f} "
                f"seed_means=[{seeds_text}]"
            )
        lowest_arm = min(ARMS, key=lambda arm: res[arm.name][0])
        print(f"  lowest_error_arm={lowest_arm.name}")


if __name__ == "__main__":
    main()
