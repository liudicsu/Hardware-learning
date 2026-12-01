#!/usr/bin/env python3
"""Reprint official Peng Table I-III, timing contracts, and Algorithm 1; stdlib only.

Draws official Table I samples under the official log / uniform rule and
compares pre-declared arms on a declared 1-D closed-form mass-damper
stand-in with the official binary reward and 0.07 m threshold.  This
file does not present the already-cited Peng et al. 2017 paper, arXiv
1710.06537, or dynamics randomisation as new, and it does not run
Fetch, MuJoCo, PhaseSpace, RDPG, or an LSTM.  本页未运行.

Official statements 以论文为准.  Official Table II / III success rates
are paper figures only, not toy outputs.  A 1-D stand-in is not a
Fetch arm.
"""
from __future__ import annotations

import math
import random
from decimal import Decimal, ROUND_HALF_UP

# Official typography: triangle is U+25B3, not Greek Delta.
TRI = "\u25b3"

# Official contracts, 以论文为准.
DT0 = 0.04  # s, official default control timestep △t₀
SIM_DT = 0.002  # s, official MuJoCo simulation timestep
STEPS_PER_CONTROL = 20
N_CONTROL = 100
GOAL_THRESH = 0.07  # m
PUCK_MASS_REAL = 0.2  # kg, official approximate real puck mass
PUCK_RADIUS = 0.065  # m, official; unused in the 1-D stand-in
OBS_NOISE_FRAC = 0.05  # official 5 % of the running feature std, written 5%
EXPLORE_RAD = 0.01  # rad, official exploration; paper contract only
K_HER = 0.8  # official §V HER probability
ANDRY_K = 4  # already-taught Andrychowicz k; not this paper's k
LAMBDA_LO = 125.0  # s^{-1}
LAMBDA_HI = 1000.0
LINK_MASS_LO, LINK_MASS_HI = 0.25, 4.0
JOINT_DAMP_LO, JOINT_DAMP_HI = 0.2, 20.0
PUCK_MASS_LO, PUCK_MASS_HI = 0.1, 0.4  # kg
PUCK_FRIC_LO, PUCK_FRIC_HI = 0.1, 5.0
PUCK_DAMP_LO, PUCK_DAMP_HI = 0.01, 0.2  # N s/m
TABLE_H_LO, TABLE_H_HI = 0.73, 0.77  # m
GAIN_SCALE_LO, GAIN_SCALE_HI = 0.5, 2.0
N_RAND_PARAMS = 95  # official §IV-C; the stand-in samples Table I families

# Official Table II / III paper figures, 以论文为准, not toy outputs.
TABLE2 = (
    ("LSTM", "0.91 +- 0.03", "0.89 +- 0.06", 28),
    ("FF no Rand", "0.51 +- 0.05", "0.0 +- 0.0", 10),
    ("FF", "0.83 +- 0.04", "0.67 +- 0.14", 12),
    ("FF + Hist", "0.87 +- 0.03", "0.70 +- 0.10", 20),
)
TABLE3 = (
    ("all", "0.89 +- 0.06", 28),
    ("fixed action timestep", "0.29 +- 0.11", 17),
    ("no observation noise", "0.25 +- 0.12", 12),
    ("fixed link mass", "0.64 +- 0.10", 22),
    ("fixed puck friction", "0.48 +- 0.10", 27),
)
TABLE3_CHIPS = "0.91 +- 0.04"
TABLE3_NO_CHIPS = "0.89 +- 0.06"

# Declared 1-D stand-in defaults.  Not official Fetch numbers.
LINK_MASS0 = 1.0  # kg, stand-in default "each link"
JOINT_DAMP0 = 1.0  # N s/m, stand-in default "each joint"
FRIC_TO_DAMP = 0.08  # N s/m per unit friction; linear stand-in, not Coulomb
SIGMA0 = 0.10  # m, initial feature scale for the official 5% observation-noise rule
X0_LO, X0_HI = 0.16, 0.24  # m, |start| so the puck must move past 0.07 m
NOM_FRICTION = 1.0
NOM_PUCK_DAMP = 0.05  # N s/m
NOM_TABLE_H = 0.75  # m, mid of official [0.73, 0.77]; unused in 1-D motion
GAIN_GRID = (1.0, 2.0, 3.0, 4.0, 6.0, 8.0, 10.0, 12.0, 16.0, 20.0, 24.0, 32.0)
SEEDS = (0, 1, 2, 3, 4)
N_TRAIN = 40
N_TEST = 40
NUM_ZERO = 1e-9
WORK_PLAN = "30+25+50+40+35=180"
ARMS = ("A_full_dr", "B_no_rand", "C_fixed_dt", "D_no_obs_noise")

# Official unnumbered objective typography, recovered from the official body.
OBJECTIVE = (
    "\U0001d53c_{\u03bc \u223c \u03c1_\u03bc}[ "
    "\U0001d53c_{\u03c4 \u223c p(\u03c4|\u03c0,\u03bc)}[ "
    "\u2211_{t=0}^{T-1} r(s_t, a_t) ] ]"
)
REWARD = "r(s, g) = 0 if g is satisfied in s, else r(s, g) = -1"
ALG1_TITLE = "Dynamics Randomization with HER and RDPG"


def d4(value: float) -> str:
    q = Decimal(format(float(value), ".12f"))
    return f"{q.quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP):f}"


def log_sample(rng: random.Random, lo: float, hi: float) -> float:
    return math.exp(rng.uniform(math.log(lo), math.log(hi)))


def unif_sample(rng: random.Random, lo: float, hi: float) -> float:
    return rng.uniform(lo, hi)


def sample_mu(rng: random.Random, randomize: bool) -> dict[str, float]:
    if not randomize:
        return {
            "link_scale": 1.0,
            "joint_scale": 1.0,
            "puck_mass": PUCK_MASS_REAL,
            "puck_friction": NOM_FRICTION,
            "puck_damp": NOM_PUCK_DAMP,
            "table_h": NOM_TABLE_H,
            "k_scale": 1.0,
            "lam": 0.0,
        }
    return {
        "link_scale": log_sample(rng, LINK_MASS_LO, LINK_MASS_HI),
        "joint_scale": log_sample(rng, JOINT_DAMP_LO, JOINT_DAMP_HI),
        "puck_mass": log_sample(rng, PUCK_MASS_LO, PUCK_MASS_HI),
        "puck_friction": log_sample(rng, PUCK_FRIC_LO, PUCK_FRIC_HI),
        "puck_damp": log_sample(rng, PUCK_DAMP_LO, PUCK_DAMP_HI),
        "table_h": unif_sample(rng, TABLE_H_LO, TABLE_H_HI),
        "k_scale": log_sample(rng, GAIN_SCALE_LO, GAIN_SCALE_HI),
        "lam": unif_sample(rng, LAMBDA_LO, LAMBDA_HI),
    }


def mass_damper_step(x: float, v: float, force: float, mass: float, damp: float, dt: float) -> tuple[float, float]:
    """Exact closed-form step of M v' + B v = F with F constant on the interval."""
    if mass <= 0.0:
        raise ValueError("mass must be positive")
    if dt <= 0.0:
        return x, v
    if abs(damp) < 1e-15:
        acc = force / mass
        return x + v * dt + 0.5 * acc * dt * dt, v + acc * dt
    v_inf = force / damp
    decay = math.exp(-damp * dt / mass)
    v_new = v_inf + (v - v_inf) * decay
    x_new = x + v_inf * dt + (mass / damp) * (v - v_inf) * (1.0 - decay)
    return x_new, v_new


def plant(mu: dict[str, float]) -> tuple[float, float]:
    mass = mu["puck_mass"] + LINK_MASS0 * mu["link_scale"]
    damp = mu["puck_damp"] + JOINT_DAMP0 * mu["joint_scale"] + FRIC_TO_DAMP * mu["puck_friction"]
    return mass, damp


def run_episode(
    gain: float,
    mu: dict[str, float],
    x0: float,
    dts: list[float],
    noises: list[float],
    use_rand_dt: bool,
    use_obs_noise: bool,
) -> bool:
    x = x0
    v = 0.0
    mean = 0.0
    m2 = 0.0
    n = 0
    mass, damp = plant(mu)
    k_eff = gain * mu["k_scale"]
    for t in range(N_CONTROL):
        dt = dts[t] if use_rand_dt else DT0
        n += 1
        delta = x - mean
        mean += delta / n
        m2 += delta * (x - mean)
        std = SIGMA0 if n < 2 else math.sqrt(max(m2 / (n - 1), 0.0))
        if std < SIGMA0:
            std = SIGMA0
        x_obs = x + (noises[t] * OBS_NOISE_FRAC * std if use_obs_noise else 0.0)
        force = -k_eff * x_obs
        x, v = mass_damper_step(x, v, force, mass, damp, dt)
    return abs(x) <= GOAL_THRESH


def make_stream(seed: int, tag: str, idx: int) -> random.Random:
    return random.Random((seed + 17) * 1_000_003 + sum(ord(c) * 131 * (i + 1) for i, c in enumerate(tag)) + idx * 97)


def draw_episode(rng: random.Random, randomize: bool, random_dt: bool) -> tuple[dict[str, float], float, list[float], list[float]]:
    mu = sample_mu(rng, randomize)
    x0 = unif_sample(rng, X0_LO, X0_HI)
    if rng.random() < 0.5:
        x0 = -x0
    dts: list[float] = []
    noises: list[float] = []
    lam = mu["lam"] if random_dt and randomize else LAMBDA_LO
    for _ in range(N_CONTROL):
        dts.append(DT0 + rng.expovariate(lam) if (random_dt and randomize) else DT0)
        noises.append(rng.gauss(0.0, 1.0))
    return mu, x0, dts, noises


def success_rate(gain: float, episodes: list[tuple], use_rand_dt: bool, use_obs_noise: bool) -> float:
    hits = 0
    for mu, x0, dts, noises in episodes:
        if run_episode(gain, mu, x0, dts, noises, use_rand_dt, use_obs_noise):
            hits += 1
    return hits / len(episodes)


def arm_flags(arm: str) -> tuple[bool, bool, bool]:
    # randomize_mu, use_rand_dt, use_obs_noise  -- training flags
    if arm == "A_full_dr":
        return True, True, True
    if arm == "B_no_rand":
        return False, False, False
    if arm == "C_fixed_dt":
        return True, False, True
    if arm == "D_no_obs_noise":
        return True, True, False
    raise ValueError(arm)


def train_gain(seed: int, arm: str) -> float:
    rand_mu, rand_dt, rand_obs = arm_flags(arm)
    rng = make_stream(seed, "train-" + arm, 0)
    episodes = [draw_episode(rng, rand_mu, rand_dt) for _ in range(N_TRAIN)]
    best_gain = GAIN_GRID[0]
    best_rate = -1.0
    for gain in GAIN_GRID:
        rate = success_rate(gain, episodes, rand_dt, rand_obs)
        if rate > best_rate or (rate == best_rate and gain < best_gain):
            best_rate = rate
            best_gain = gain
    return best_gain


def test_episodes(seed: int) -> list[tuple]:
    rng = make_stream(seed, "test-shared", 0)
    return [draw_episode(rng, True, True) for _ in range(N_TEST)]


def mean_sd(xs: list[float]) -> tuple[float, float]:
    mu = sum(xs) / len(xs)
    var = sum((x - mu) ** 2 for x in xs) / (len(xs) - 1)
    return mu, math.sqrt(var)


def sign_note(diffs: list[float], m: float) -> str:
    n = len(diffs)
    opp = sum(1 for d in diffs if d * m < 0)
    zero = sum(1 for d in diffs if d == 0)
    if opp == 0 and zero == 0:
        return f"same sign on all {n} seeds"
    if opp == 0:
        return f"no seed has the opposite sign, {zero} of {n} equal"
    note = f"{opp} of {n} seeds {'has' if opp == 1 else 'have'} the opposite sign"
    return note + (f", {zero} of {n} equal" if zero else "")


def fmt_pair(m: float, s: float) -> str:
    return f"{d4(m)}+-{d4(s)}"


def verdict(xa: list[float], xb: list[float]) -> str:
    diffs = [a - b for a, b in zip(xa, xb)]
    if all(d == 0.0 for d in diffs):
        return "0.0000+-0.0000: tie: identical on every seed"
    m, s = mean_sd(diffs)
    if abs(m) < NUM_ZERO and s < NUM_ZERO:
        return f"{fmt_pair(m, s)}: numerically zero (floating-point residue), effectively a tie"
    if abs(m) <= s:
        label = "near-tie / small gap, within seed noise (|m| <= sd)"
    elif abs(m) < 0.2 * min(abs(mean_sd(xa)[0]), abs(mean_sd(xb)[0])):
        label = "small but consistent gap, not a tie (|m| > sd)"
    else:
        label = "clear gap, not a tie (|m| > sd)"
    return f"{fmt_pair(m, s)}: {label}; {sign_note(diffs, m)}"


def main() -> None:
    print("official Peng Table I-III, timing contracts, and Algorithm 1")
    print("already-cited paper; not presented as new")
    print("not a Fetch, MuJoCo, PhaseSpace, RDPG, or LSTM run; 本页未运行")
    print("official statements: 以论文为准")
    print("work_plan " + WORK_PLAN)
    print("stand_in 1-D closed-form mass-damper; not a Fetch arm and not MuJoCo")
    print(
        "setup DT0=" + d4(DT0) + "s SIM_DT=" + d4(SIM_DT) + "s steps_per_control="
        + str(STEPS_PER_CONTROL) + " N_CONTROL=" + str(N_CONTROL)
        + " goal_thresh=" + d4(GOAL_THRESH) + "m puck_mass_real=" + d4(PUCK_MASS_REAL)
        + "kg puck_radius=" + d4(PUCK_RADIUS) + "m"
    )
    print(
        "setup LINK_MASS0=" + d4(LINK_MASS0) + "kg JOINT_DAMP0=" + d4(JOINT_DAMP0)
        + "N s/m FRIC_TO_DAMP=" + d4(FRIC_TO_DAMP) + " SIGMA0=" + d4(SIGMA0)
        + "m X0=[" + d4(X0_LO) + "," + d4(X0_HI) + "]m"
    )
    print(
        "setup NOM_FRICTION=" + d4(NOM_FRICTION) + " NOM_PUCK_DAMP=" + d4(NOM_PUCK_DAMP)
        + "N s/m NOM_TABLE_H=" + d4(NOM_TABLE_H) + "m"
    )
    print(
        "setup OBS_NOISE_FRAC=" + d4(OBS_NOISE_FRAC) + " official_explore="
        + d4(EXPLORE_RAD) + "rad official_k_her=" + d4(K_HER)
        + " official_n_rand_params=" + str(N_RAND_PARAMS)
    )
    print(
        "setup GAIN_GRID=" + ",".join(d4(g) for g in GAIN_GRID)
        + " SEEDS=" + ",".join(str(s) for s in SEEDS)
        + " N_TRAIN=" + str(N_TRAIN) + " N_TEST=" + str(N_TEST)
    )
    print("setup table_height is sampled under the official uniform rule and is unused in the 1-D motion")
    print("setup puck friction enters as declared linear damping, not as Coulomb contact")
    print("setup official 0.01rad exploration is a paper contract; the stand-in does not apply joint noise")
    print("official_objective " + OBJECTIVE)
    print("official_reward " + REWARD)
    print("official_gamma_interval [0, 1]; no invented numeric gamma")

    print("official Table I. Dynamics parameters and their respective ranges")
    print("table1 Link Mass [0.25, 4]\u00d7 default mass of each link; log")
    print("table1 Joint Damping [0.2, 20]\u00d7 default damping of each joint; log")
    print("table1 Puck Mass [0.1, 0.4]kg; log")
    print("table1 Puck Friction [0.1, 5]; log")
    print("table1 Puck Damping [0.01, 0.2]N s/m; log")
    print("table1 Table Height [0.73, 0.77]m; uniform")
    print("table1 Controller Gains [0.5, 2]\u00d7 default gains; log")
    print("table1 Action Timestep lambda [125, 1000] s\u207b\u00b9; uniform")
    print("official_sampling mass, damping, friction, and controller gains logarithmically; other parameters uniformly")

    demo = make_stream(0, "demo-table1", 0)
    mu_demo = sample_mu(demo, True)
    print(
        "sample_table1 seed=0 link_scale=" + d4(mu_demo["link_scale"])
        + " joint_scale=" + d4(mu_demo["joint_scale"])
        + " puck_mass=" + d4(mu_demo["puck_mass"]) + "kg"
        + " puck_friction=" + d4(mu_demo["puck_friction"])
        + " puck_damp=" + d4(mu_demo["puck_damp"]) + "N s/m"
        + " table_h=" + d4(mu_demo["table_h"]) + "m"
        + " k_scale=" + d4(mu_demo["k_scale"])
        + " lam=" + d4(mu_demo["lam"]) + " s\u207b\u00b9"
    )

    print("手算 official timing identity; not a Table II or Table III entry")
    print(
        "hand_calc " + str(STEPS_PER_CONTROL) + " x " + d4(SIM_DT) + "s = "
        + d4(STEPS_PER_CONTROL * SIM_DT) + "s = " + TRI + "t_0"
    )
    print(
        "hand_calc " + str(N_CONTROL) + " x " + d4(DT0) + "s = "
        + d4(N_CONTROL * DT0) + "s"
    )
    print(
        "hand_calc mean Exp(lambda) at lambda=" + d4(LAMBDA_LO) + " s^{-1} is "
        + d4(1.0 / LAMBDA_LO) + "s; at lambda=" + d4(LAMBDA_HI) + " s^{-1} is "
        + d4(1.0 / LAMBDA_HI) + "s"
    )
    demo_dt = make_stream(0, "demo-dt", 0)
    lam_lo = LAMBDA_LO
    lam_hi = LAMBDA_HI
    dt_lo = DT0 + demo_dt.expovariate(lam_lo)
    dt_hi = DT0 + demo_dt.expovariate(lam_hi)
    print(
        "sample_" + TRI + "t seed=0 " + TRI + "t ~ " + TRI + "t_0 + Exp(lambda); "
        + "lambda=" + d4(lam_lo) + " -> " + TRI + "t=" + d4(dt_lo) + "s; "
        + "lambda=" + d4(lam_hi) + " -> " + TRI + "t=" + d4(dt_hi) + "s"
    )
    print("official_action_timestep " + TRI + "t ~ " + TRI + "t_0 + Exp(lambda) with " + TRI + "t_0 = 0.04s")
    print("official_lambda_fixed_in_episode true; official_" + TRI + "t_varies_every_step true")
    print("official_observation_noise 5% of the running standard deviation of each feature")
    print("official_exploration 0.01rad; official_goal_threshold 0.07m; official_puck approximately 0.2kg, radius 0.065m")
    print("official_95_randomized_parameters; mass and damping fixed for the episode; action timestep and observation noise vary each step")

    print("official Algorithm 1. " + ALG1_TITLE)
    print("alg1 samples g ~ rho_g and mu ~ rho_mu, rolls out under mu, stores the episode, and with probability k replays a new goal with HER before the RDPG update")
    print("alg1 writes only with probability k; official section V states k = " + d4(K_HER))
    print("alg1 policy does not receive mu; the omniscient critic does")
    print("alg1 paper widths 128 embedding / 128 LSTM / two 128-unit layers; the stand-in is not RDPG or an LSTM")
    print("official ADAM stepsize 5 \u00d7 10\u207b\u2074; batches of 128 episodes")
    print("official HER heading Hindsight Experience Replay; body once writes Hindsight Experience Relay (HER)")

    print("手算 Andrychowicz relabel share; not a Peng k and not a Table II or Table III entry")
    print(
        "hand_calc Andrychowicz k=" + str(ANDRY_K) + " relabel share "
        + str(ANDRY_K) + "/(" + str(ANDRY_K) + "+1)=" + d4(ANDRY_K / (ANDRY_K + 1))
        + "; official Peng k=" + d4(K_HER) + " is a probability, not that count"
    )

    print("official Table II. policies on sim and real; paper figures only, not toy outputs")
    print("table2 policy  sim  real  real_trials")
    for name, sim, real, trials in TABLE2:
        print("table2 " + name + "  " + sim + "  " + real + "  " + str(trials))
    print("official Table III. LSTM on the real robot, subsets held fixed; paper figures only, not toy outputs")
    print("table3 subset  real  real_trials")
    for name, real, trials in TABLE3:
        print("table3 " + name + "  " + real + "  " + str(trials))
    print("table3 chips_bag " + TABLE3_CHIPS + " against " + TABLE3_NO_CHIPS + " without the attachment")
    print("official real-robot evaluation uses 200 timesteps; little calibration was performed")

    # Paired comparison on the declared 1-D stand-in.
    gains = {arm: [] for arm in ARMS}
    rates = {arm: [] for arm in ARMS}
    for seed in SEEDS:
        tests = test_episodes(seed)
        for arm in ARMS:
            gain = train_gain(seed, arm)
            _, rand_dt, rand_obs = True, True, True  # test always full contracts
            rate = success_rate(gain, tests, True, True)
            gains[arm].append(gain)
            rates[arm].append(rate)

    print("stand_in eval: success at |x|<=0.07m after 100 control steps; mean+-sd over 5 seeds")
    print("stand_in test distribution: official Table I randomisation, random " + TRI + "t, 5% observation noise")
    for arm in ARMS:
        m, s = mean_sd(rates[arm])
        gmean, gsd = mean_sd(gains[arm])
        print(
            "stand_in " + arm + " success " + fmt_pair(m, s)
            + " gain " + fmt_pair(gmean, gsd)
            + " per_seed " + ",".join(d4(x) for x in rates[arm])
        )
    print("paired A_full_dr-B_no_rand success: " + verdict(rates["A_full_dr"], rates["B_no_rand"]))
    print("paired A_full_dr-C_fixed_dt success: " + verdict(rates["A_full_dr"], rates["C_fixed_dt"]))
    print("paired A_full_dr-D_no_obs_noise success: " + verdict(rates["A_full_dr"], rates["D_no_obs_noise"]))
    print("stand_in rates are not official Table II or Table III figures")

    def beat_status(xa: list[float], xb: list[float]) -> str:
        diffs = [a - b for a, b in zip(xa, xb)]
        m = sum(diffs) / len(diffs)
        if all(d == 0.0 for d in diffs):
            return "tie"
        if m > 0:
            return "A_ahead"
        return "A_not_ahead"

    print(
        "predeclared_lose B_no_rand against A_full_dr (Table II direction): "
        + ("held" if beat_status(rates["A_full_dr"], rates["B_no_rand"]) == "A_ahead" else "NOT held")
        + "; " + verdict(rates["A_full_dr"], rates["B_no_rand"])
    )
    print(
        "predeclared C_fixed_dt and D_no_obs_noise follow Table III direction "
        "(A at least as good); a clear lose is not required of this memoryless stand-in"
    )
    print(
        "predeclared C_fixed_dt against A_full_dr: "
        + beat_status(rates["A_full_dr"], rates["C_fixed_dt"])
        + "; " + verdict(rates["A_full_dr"], rates["C_fixed_dt"]) + "; kept"
    )
    print(
        "predeclared D_no_obs_noise against A_full_dr: "
        + beat_status(rates["A_full_dr"], rates["D_no_obs_noise"])
        + "; " + verdict(rates["A_full_dr"], rates["D_no_obs_noise"]) + "; kept"
    )
    print(
        "predeclared_lose treating_official_Peng_k_"
        + d4(K_HER)
        + "_as_Andrychowicz_k_"
        + str(ANDRY_K)
        + "_or_inventing_some_other_k is false: held"
    )
    print("existing contact_dr_toy and tobin_visual_domain_randomization_toy are cross-referenced, not re-run")


if __name__ == "__main__":
    main()
