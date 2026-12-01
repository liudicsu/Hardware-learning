#!/usr/bin/env python3
"""Official SARM progress and RA-BC weight formulas, stdlib only.

Stand-in of the official LeRobot SARM docs formulas and official
defaults: progress_t = P_{k-1} + a_bar_k * tau_t, r_i = phi(o_{t+Delta})
- phi(o_t) with official phi = that progress_t, and Equations 8-9

    soft  w_tilde_i = clip((r_i - (mu - 2*sigma)) / (4*sigma + eps), 0, 1)
    final w_i       = 1{r_i > kappa} + 1{0 <= r_i <= kappa} * w_tilde_i

with official --sample_weighting.kappa default 0.01 and official
--sample_weighting.epsilon default 1e-6.  mu and sigma are the mean and
population standard deviation (ddof=0) of the declared r_i list.  The
declared corpora already have mean >= 0.  This file prints the official
raw w_i from Equations 8-9, not a later rescaling that forces the weights to sum to the sample count.

Not a LeRobot training run, not a VLM annotator, and not a retune of
advantage_filter_toy.py or cal_conrft_offline_toy.py.  GPU training,
compute_rabc_weights, lerobot-train, and real SARM models: 本页未运行.
Official statements 以文档为准.

The host page already states the three-regime kappa rule in prose
(full weight above kappa, a soft weight between 0 and kappa, and zero
weight when progress goes backwards).  This file does not reteach that
rule as new.  It is the official formulas and the official numeric
defaults the page had not stated.

Teaching numbers, not official dataset values or paper measurements.
Teaching Delta is a declared stand-in for the policy chunk_size that
the official body names in r_i; it is not an official SARM default
chunk_size.

Arms / contrasts, declared before the first run:
  official progress_t on two demos of the same stage sequence but
      different lengths, versus a duration-linear stand-in t/T
  official default kappa=0.01 on a declared large-delta corpus
      (teaching deltas in the same spirit as the official tuning
      example delta_mean ~= 0.03, so official default kappa sits
      below almost every positive r_i)
  official default kappa=0.01 on a declared mid-band corpus where
      some r_i lie in [0, kappa]
  mid-band treated as 1, or as 0, instead of official w_tilde_i
  uniform / vanilla BC weights (all ones) as the official warning's
      comparison, not a new theory

Pre-declared lose, kept: on the large-delta corpus, official default
kappa=0.01 is expected to yield a mean official weight at or near 1.0
on the positive samples, so official RA-BC coincides with uniform
weighting.  That is the official "kappa too low / RA-BC becomes
equivalent to vanilla BC" warning.  Do not silently raise kappa.
The duration-linear arm is pre-declared to lose the same-tau / same
progress check across the two demos.
"""

from __future__ import annotations

# Declared before the first official run.
KAPPA = 0.01  # official --sample_weighting.kappa default
EPSILON = 1e-6  # official --sample_weighting.epsilon default
TEACHING_DELTA = 5  # declared teaching Delta; not an official SARM default
# Teaching temporal proportions, sum to 1, not equal to duration shares.
ALPHAS = (0.20, 0.50, 0.30)
# Progress-formula demos: same three-stage sequence, different lengths.
PROGRESS_SHORT = (40, 40, 40)  # T=120; duration shares all 1/3
PROGRESS_LONG = (20, 80, 60)  # T=160; duration shares 1/8, 1/2, 3/8
# Large-delta demos (teaching numbers in the spirit of delta_mean ~= 0.03).
LARGE_DEMOS = (
    ("L1", (50, 80, 50)),
    ("L2", (40, 100, 60)),
    ("L3", (30, 70, 40)),
)
LARGE_REWIND = -0.008  # declared teaching rewind delta
# Mid-band demos: some official within-stage r_i lie in [0, kappa].
MID_DEMOS = (
    ("M1", (250, 80, 100)),
    ("M2", (125, 200, 200)),
    ("M3", (100, 80, 150)),
)
MID_STUTTER = 0.0  # declared teaching stutter delta
MID_REWIND = -0.006  # declared teaching rewind delta
# Mid-stage (stage k 1-indexed, tau) checkpoints for the progress contrast.
# Endpoints t=0 and t=T are omitted: t/T also matches there.
CHECKPOINTS = (
    (1, 0.25),
    (1, 0.75),
    (2, 0.25),
    (2, 0.50),
    (3, 0.00),
    (3, 0.50),
)
CLEAR_FRAC = 0.2000  # small-vs-clear factor; printed before the first official run
NUM_ZERO = 1e-9
WORK_PLAN = "30+25+50+40+35=180"


def official_progress(durs: tuple[int, ...], t: float) -> float:
    """progress_t = P_{k-1} + alpha_bar_k * tau_t on half-open stages [s, e)."""
    start = 0
    prior = 0.0
    last = len(durs) - 1
    for k, dur in enumerate(durs):
        end = start + dur
        if t < end or (k == last and t == end):
            tau = 1.0 if t >= end else (t - start) / dur
            return prior + ALPHAS[k] * tau
        prior += ALPHAS[k]
        start = end
    raise ValueError("t is outside the declared demo")


def duration_linear(durs: tuple[int, ...], t: float) -> float:
    return t / sum(durs)


def time_at(durs: tuple[int, ...], stage: int, tau: float) -> float:
    """Absolute time at the given 1-indexed stage and within-stage tau."""
    start = sum(durs[: stage - 1])
    return start + tau * durs[stage - 1]


def in_stage_delta(durs: tuple[int, ...], stage_index: int) -> float:
    """Official r = alpha_k * Delta / duration_k when t and t+Delta stay in stage k."""
    return ALPHAS[stage_index] * TEACHING_DELTA / durs[stage_index]


def window_rs(demos: tuple[tuple[str, tuple[int, ...]], ...]) -> list[tuple[str, int, float]]:
    rows: list[tuple[str, int, float]] = []
    for name, durs in demos:
        start = 0
        for k, dur in enumerate(durs):
            if TEACHING_DELTA >= dur:
                raise ValueError("teaching Delta must sit inside the stage")
            t = start
            r_from_phi = official_progress(durs, t + TEACHING_DELTA) - official_progress(
                durs, t
            )
            r_formula = in_stage_delta(durs, k)
            if abs(r_from_phi - r_formula) > 1e-15:
                raise AssertionError("official phi delta must match alpha*Delta/dur")
            rows.append((name, k + 1, r_formula))
            start += dur
    return rows


def pop_mean_std(xs: list[float]) -> tuple[float, float]:
    mu = sum(xs) / len(xs)
    var = sum((x - mu) ** 2 for x in xs) / len(xs)
    return mu, var**0.5


def clip01(x: float) -> float:
    if x < 0.0:
        return 0.0
    if x > 1.0:
        return 1.0
    return x


def soft_weight(r: float, mu: float, sigma: float) -> float:
    return clip01((r - (mu - 2.0 * sigma)) / (4.0 * sigma + EPSILON))


def official_weight(r: float, mu: float, sigma: float) -> float:
    w_tilde = soft_weight(r, mu, sigma)
    if r > KAPPA:
        return 1.0
    if 0.0 <= r <= KAPPA:
        return w_tilde
    return 0.0


def midband_as_one(r: float) -> float:
    return 1.0 if r >= 0.0 else 0.0


def midband_as_zero(r: float) -> float:
    return 1.0 if r > KAPPA else 0.0


def mean_sd(xs: list[float]) -> tuple[float, float]:
    mu = sum(xs) / len(xs)
    if len(xs) == 1:
        return mu, 0.0
    return mu, (sum((x - mu) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5


def num(x: float) -> str:
    if x != 0.0 and abs(x) < 5e-5:
        return f"{x:.3e}"
    return f"{x:.4f}"


def sign_note(diffs: list[float], m: float) -> str:
    n, opp, zero = len(diffs), sum(1 for d in diffs if d * m < 0), sum(1 for d in diffs if d == 0)
    unit = "sample" if n != 5 else "seed"
    units = "samples" if n != 5 else "seeds"
    if opp == 0 and zero == 0:
        return f"same sign on all {n} {units}"
    if opp == 0:
        return f"no {unit} has the opposite sign, {zero} of {n} equal"
    note = f"{opp} of {n} {units} {'has' if opp == 1 else 'have'} the opposite sign"
    return note + (f", {zero} of {n} equal" if zero else "")


def fmt_pair(m: float, s: float) -> str:
    return f"{num(m)}+-{num(s)}"


def verdict(xa: list[float], xb: list[float]) -> str:
    diffs = [a - b for a, b in zip(xa, xb)]
    n = len(diffs)
    unit = "sample" if n != 5 else "seed"
    units = "samples" if n != 5 else "seeds"
    if all(d == 0.0 for d in diffs):
        return "0.0000+-0.0000: tie: identical on every " + unit
    m, s = mean_sd(diffs)
    if abs(m) < NUM_ZERO and s < NUM_ZERO:
        return f"{fmt_pair(m, s)}: numerically zero (floating-point residue), effectively a tie"
    if abs(m) <= s:
        return f"{fmt_pair(m, s)}: near-tie (|m| <= sd)"
    smaller = min(abs(sum(xa) / n), abs(sum(xb) / n))
    if abs(m) < CLEAR_FRAC * smaller:
        return (
            f"{fmt_pair(m, s)}: small but consistent gap, not a tie "
            f"(|m| > sd and |m| < 20 % of the smaller-arm mean); {sign_note(diffs, m)}"
        )
    return f"{fmt_pair(m, s)}: clear gap, not a tie (|m| > sd); {sign_note(diffs, m)}"


def mean(xs: list[float]) -> float:
    return sum(xs) / len(xs)


def main() -> None:
    print("official contract, 以文档为准")
    print("Formula (2): progress_t = P_{k-1} + alpha_bar_k * tau_t")
    print("r_i = phi(o_{t+Delta}) - phi(o_t); phi = official progress_t")
    print("Eq. 8 soft: w_tilde = clip((r - (mu - 2*sigma)) / (4*sigma + eps), 0, 1)")
    print("Eq. 9 final: w = 1{r > kappa} + 1{0 <= r <= kappa} * w_tilde")
    print(f"official --sample_weighting.kappa default={num(KAPPA)}")
    print(f"official --sample_weighting.epsilon default={EPSILON}")
    print(
        f"teaching Delta={TEACHING_DELTA}, not an official SARM default chunk_size"
    )
    print(
        "teaching numbers, not official dataset values or paper measurements: "
        f"alpha_bar={','.join(num(a) for a in ALPHAS)}"
    )
    print(
        "mu, sigma = mean and population std (ddof=0) of the declared r_i list; "
        "declared corpus means are already >= 0"
    )
    print("printed w_i are official raw Equation 8-9 weights, not rescaled to the sample count")
    print(
        "three-regime kappa rule already taught on the host page; "
        "this file is the official formulas and official numeric defaults"
    )
    print(f"work_plan {WORK_PLAN}")
    print(f"clear_frac={num(CLEAR_FRAC)}")
    print(
        "stdlib stand-in of the official formulas and official defaults; "
        "not a LeRobot training run and not a VLM annotator"
    )
    print("compute_rabc_weights / lerobot-train / GPU / real SARM models: 本页未运行")

    print("progress formula contrast, two demos of the same stages, different lengths")
    print(
        f"short durations={PROGRESS_SHORT} T={sum(PROGRESS_SHORT)} "
        f"(shares all 1/3, not equal to alpha_bar)"
    )
    print(
        f"long durations={PROGRESS_LONG} T={sum(PROGRESS_LONG)} "
        f"(shares 1/8, 1/2, 3/8, not equal to alpha_bar)"
    )
    print("checkpoint stage tau t_short t_long official_short official_long linear_short linear_long")
    official_short: list[float] = []
    official_long: list[float] = []
    linear_short: list[float] = []
    linear_long: list[float] = []
    for stage, tau in CHECKPOINTS:
        ts = time_at(PROGRESS_SHORT, stage, tau)
        tl = time_at(PROGRESS_LONG, stage, tau)
        os_ = official_progress(PROGRESS_SHORT, ts)
        ol_ = official_progress(PROGRESS_LONG, tl)
        ls_ = duration_linear(PROGRESS_SHORT, ts)
        ll_ = duration_linear(PROGRESS_LONG, tl)
        official_short.append(os_)
        official_long.append(ol_)
        linear_short.append(ls_)
        linear_long.append(ll_)
        print(
            f"checkpoint {stage} {num(tau)} {num(ts)} {num(tl)} "
            f"{num(os_)} {num(ol_)} {num(ls_)} {num(ll_)}"
        )
    hand = ALPHAS[0] + ALPHAS[1] * 0.50
    print(
        f"hand_calc official progress at stage 2 tau=0.50: "
        f"{num(ALPHAS[0])}+{num(ALPHAS[1])}*0.5000={num(hand)}"
    )
    print(
        "paired official short-long progress at same tau: "
        + verdict(official_short, official_long)
    )
    print(
        "paired duration-linear short-long progress at same tau: "
        + verdict(linear_short, linear_long)
    )
    print(
        "Duration-linear lose mode, declared before the first run: "
        "t/T need not match across the two demos at the same tau in stage k, "
        "while official progress_t does. Pre-declared lose, kept."
    )
    # Official vs duration-linear r_i on one in-stage window of each demo.
    print("in-stage official-phi vs duration-linear r at first frame of stage 2, teaching Delta")
    for name, durs in (("short", PROGRESS_SHORT), ("long", PROGRESS_LONG)):
        start = durs[0]
        t = start
        r_off = official_progress(durs, t + TEACHING_DELTA) - official_progress(durs, t)
        r_lin = duration_linear(durs, t + TEACHING_DELTA) - duration_linear(durs, t)
        print(
            f"stage2_window {name} official_r={num(r_off)} linear_r={num(r_lin)}"
        )
        if name == "short":
            hand_r = ALPHAS[1] * TEACHING_DELTA / durs[1]
            print(
                f"hand_calc official r short stage 2: "
                f"{num(ALPHAS[1])}*{TEACHING_DELTA}/{durs[1]}={num(hand_r)}"
            )

    large_rows = window_rs(LARGE_DEMOS)
    large_rs = [r for _, _, r in large_rows] + [LARGE_REWIND]
    large_labels = [f"{name}_s{stage}" for name, stage, _ in large_rows] + ["rewind"]
    large_mu, large_sd = pop_mean_std(large_rs)
    if large_mu < 0.0:
        raise AssertionError("declared large-delta mean must already be >= 0")
    print("large-delta corpus, official default kappa=0.01")
    print(
        f"large_delta mu={num(large_mu)} population_sd={num(large_sd)} "
        f"n={len(large_rs)} mean_already_nonneg=yes"
    )
    print("sample id r soft official_w")
    large_official: list[float] = []
    large_soft: list[float] = []
    for lab, r in zip(large_labels, large_rs):
        w_t = soft_weight(r, large_mu, large_sd)
        w = official_weight(r, large_mu, large_sd)
        large_soft.append(w_t)
        large_official.append(w)
        print(f"large {lab} {num(r)} {num(w_t)} {num(w)}")
    pos_official = [w for r, w in zip(large_rs, large_official) if r > 0.0]
    pos_uniform = [1.0] * len(pos_official)
    all_uniform = [1.0] * len(large_official)
    print(
        f"large_delta mean official weight on positive samples={num(mean(pos_official))}"
    )
    print(
        f"large_delta mean official weight on all samples={num(mean(large_official))}"
    )
    print(
        "paired official-uniform weights on positive large-delta samples: "
        + verdict(pos_official, pos_uniform)
    )
    print(
        "paired official-uniform weights on all large-delta samples: "
        + verdict(large_official, all_uniform)
    )
    print(
        "Large-delta lose mode, declared before the first run: official default "
        "kappa=0.01 yields a mean official weight at or near 1.0 on the "
        "positive samples, so official RA-BC coincides with uniform weighting "
        "(official kappa too low / RA-BC becomes equivalent to vanilla BC). "
        "Pre-declared lose, kept. Do not silently raise kappa."
    )
    print(
        f"hand_calc L1 stage 1 official r: "
        f"{num(ALPHAS[0])}*{TEACHING_DELTA}/{LARGE_DEMOS[0][1][0]}="
        f"{num(in_stage_delta(LARGE_DEMOS[0][1], 0))}"
    )

    mid_rows = window_rs(MID_DEMOS)
    mid_rs = [r for _, _, r in mid_rows] + [MID_STUTTER, MID_REWIND]
    mid_labels = [f"{name}_s{stage}" for name, stage, _ in mid_rows] + [
        "stutter",
        "rewind",
    ]
    mid_mu, mid_sd = pop_mean_std(mid_rs)
    if mid_mu < 0.0:
        raise AssertionError("declared mid-band mean must already be >= 0")
    print("mid-band corpus, official default kappa=0.01")
    print(
        f"mid_band mu={num(mid_mu)} population_sd={num(mid_sd)} "
        f"n={len(mid_rs)} mean_already_nonneg=yes"
    )
    print("sample id r band soft official_w as1 as0")
    mid_official: list[float] = []
    mid_soft: list[float] = []
    mid_as1: list[float] = []
    mid_as0: list[float] = []
    n_mid = 0
    for lab, r in zip(mid_labels, mid_rs):
        if r < 0.0:
            band = "backward"
        elif r <= KAPPA:
            band = "mid"
            n_mid += 1
        else:
            band = "high"
        w_t = soft_weight(r, mid_mu, mid_sd)
        w = official_weight(r, mid_mu, mid_sd)
        a1 = midband_as_one(r)
        a0 = midband_as_zero(r)
        mid_soft.append(w_t)
        mid_official.append(w)
        mid_as1.append(a1)
        mid_as0.append(a0)
        print(
            f"mid {lab} {num(r)} {band} {num(w_t)} {num(w)} {num(a1)} {num(a0)}"
        )
    mid_uniform = [1.0] * len(mid_official)
    print(f"mid_band count in [0, kappa]={n_mid}")
    print(f"mid_band mean official_w={num(mean(mid_official))}")
    print(f"mid_band mean as1={num(mean(mid_as1))}")
    print(f"mid_band mean as0={num(mean(mid_as0))}")
    print(f"mid_band mean uniform={num(mean(mid_uniform))}")
    print("paired official-as1 mid-band weights: " + verdict(mid_official, mid_as1))
    print("paired official-as0 mid-band weights: " + verdict(mid_official, mid_as0))
    print(
        "paired official-uniform mid-band weights: "
        + verdict(mid_official, mid_uniform)
    )
    # One auditable mid-band soft-weight hand calc using the same floats.
    r_hand = mid_rs[0]
    w_hand = soft_weight(r_hand, mid_mu, mid_sd)
    lower = mid_mu - 2.0 * mid_sd
    denom = 4.0 * mid_sd + EPSILON
    raw = (r_hand - lower) / denom
    print(
        f"hand_calc mid M1_s1 soft: clip(({num(r_hand)}-({num(mid_mu)}-2*{num(mid_sd)}))/"
        f"(4*{num(mid_sd)}+{EPSILON}),0,1) raw={num(raw)} clipped={num(w_hand)}"
    )
    print(
        "Mid-band-as-1/0 is a contrast against official w_tilde, not a retune of kappa. "
        "Any gap versus official weights is kept."
    )
    print(
        "official default kappa=0.01 was tuned for the paper's T-shirt folding task "
        "(~90s episodes at 30fps) and should be retuned from logged "
        "sample_weighting/delta_mean and sample_weighting/delta_std; "
        "if sample_weight_mean_weight ~= 1.0, kappa is too low and RA-BC becomes "
        "equivalent to vanilla BC"
    )
    print("compute_rabc_weights / lerobot-train / GPU / real SARM models: 本页未运行; official statements 以文档为准")


if __name__ == "__main__":
    main()
