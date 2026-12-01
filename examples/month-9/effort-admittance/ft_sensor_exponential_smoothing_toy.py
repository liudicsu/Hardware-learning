#!/usr/bin/env python3
"""Official Jazzy admittance F/T exponential-smoothing contract, stdlib only.

Stand-in of official filters::exponentialSmoothing and the parameter-library
default ft_sensor.filter_coefficient 0.05, applied after gravity
compensation.  Not a six-axis C++ controller, not kinematics, and not a
retune of ft_bias_gravity_toy.py.  Real F/T hardware and the live
admittance_controller: 本页未运行.  Official statements 以文档为准.

Month 4 ros2-graph already taught the generic EMA
y <- y + alpha * (x - y) as a /raw -> /filtered graph demo (student
parameter alpha, launch default 0.2, validation (0, 1]).  That recurrence
is algebraically the same as official
y = alpha * current_raw_value + (1 - alpha) * last_smoothed_value.
This file is the official default 0.05, the official 0-1 range (which
includes 0), and the official post-gravity call order.  Do not conflate
the student launch default 0.2 or the graph node's (0, 1] rejection with
the official parameter-library default 0.05 and the official 0-1 range.

Pre-declared synthetic wrench (teaching numbers, not a datasheet, not
invented sensor specs).  Noiseless and deterministic.  Initial last
smoothed value is 0 (same role as official wrench_world_.setZero()).

Arms, same pre-declared compensated wrench:
  A_official     : alpha=0.05, official parameter-library default
  B_passthrough  : alpha=1, official range endpoint; output equals the
                   current raw (here: post-compensation) sample
  C_hold         : alpha=0, official range endpoint; output stays at the
                   last smoothed value.  Pre-declared as still following
                   the post-compensation step.  Pre-declared lose, kept.

Official processing applies this filter after gravity compensation.
A short order demo prints official (compensate, then filter) versus
reversed (filter, then compensate) on the same pre-declared raw step.
"""

from __future__ import annotations

# Declared before the first official run.
ALPHA_OFFICIAL = 0.05  # official parameter-library default
ALPHA_PASS = 1.0  # official range endpoint: pass-through
ALPHA_HOLD = 0.0  # official range endpoint: hold last smoothed value
Y0 = 0.0  # initial last smoothed value
GRAVITY_N = 2.0  # teaching subtractor in the order demo, not a datasheet
STEP_N = 10.0  # teaching post-compensation step height, not a datasheet
N_PRE = 4  # compensated-zero samples before the step
N_POST = 20  # compensated-step samples
PULSE_PRE = 2  # compensated-zero samples before the pulse
PULSE_WIDTH = 3  # samples at STEP_N
PULSE_POST = 8  # compensated-zero samples after the pulse
CLEAR_FRAC = 0.2000  # small-vs-clear factor; printed before the first official run
NUM_ZERO = 1e-9
WORK_PLAN = "30+25+50+40+35=180"

ARMS = ("A_official", "B_passthrough", "C_hold")
ALPHAS = {
    "A_official": ALPHA_OFFICIAL,
    "B_passthrough": ALPHA_PASS,
    "C_hold": ALPHA_HOLD,
}


def exponential_smoothing(
    current_raw_value: float, last_smoothed_value: float, alpha: float
) -> float:
    """Official filters::exponentialSmoothing recurrence, 以文档为准."""
    return alpha * current_raw_value + (1 - alpha) * last_smoothed_value


def filter_series(xs: list[float], alpha: float, y0: float = Y0) -> list[float]:
    y = y0
    out: list[float] = []
    for x in xs:
        y = exponential_smoothing(x, y, alpha)
        out.append(y)
    return out


def step_compensated() -> list[float]:
    return [0.0] * N_PRE + [STEP_N] * N_POST


def pulse_compensated() -> list[float]:
    return [0.0] * PULSE_PRE + [STEP_N] * PULSE_WIDTH + [0.0] * PULSE_POST


def step_raw() -> list[float]:
    return [x + GRAVITY_N for x in step_compensated()]


def official_order(raws: list[float], alpha: float) -> list[float]:
    """Gravity compensation first, then the official recurrence."""
    compensated = [x - GRAVITY_N for x in raws]
    return filter_series(compensated, alpha, Y0)


def reversed_order(raws: list[float], alpha: float) -> list[float]:
    """Filter the raw samples, then subtract gravity (not the official order)."""
    return [y - GRAVITY_N for y in filter_series(raws, alpha, Y0)]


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


def first_post(ys: list[float], n_pre: int) -> float:
    return ys[n_pre]


def last_of(ys: list[float]) -> float:
    return ys[-1]


def main() -> None:
    print("official contract, 以文档为准")
    print("ft_sensor.filter_coefficient default_value=0.05")
    print("description: Specifies the filter coefficient for the sensor's exponential filter.")
    print(
        "filters::exponentialSmoothing: "
        "y = alpha * current_raw_value + (1 - alpha) * last_smoothed_value"
    )
    print(
        "Alpha is between 0 and 1. "
        "Values closer to 0 weight the last smoothed value more heavily."
    )
    print("official process_wrench_measurements: gravity compensation, then exponentialSmoothing")
    print("official range includes 0; do not conflate with ros2-graph launch default 0.2 or (0, 1]")
    print(f"work_plan {WORK_PLAN}")
    print(f"clear_frac={num(CLEAR_FRAC)}")
    print(
        f"teaching numbers, not a datasheet: "
        f"gravity_N={num(GRAVITY_N)} step_N={num(STEP_N)} y0={num(Y0)} "
        f"n_pre={N_PRE} n_post={N_POST} pulse_pre={PULSE_PRE} "
        f"pulse_width={PULSE_WIDTH} pulse_post={PULSE_POST}"
    )
    print(
        "Arm C lose mode, declared before the first run: alpha=0 is pre-declared "
        "as still following the post-compensation step; official range endpoint "
        "stays at the last smoothed value. Pre-declared lose, kept."
    )
    print("stdlib stand-in of the official recurrence and official default; not a six-axis controller")
    print("real F/T hardware and live admittance_controller: 本页未运行")

    first_hand = ALPHA_OFFICIAL * STEP_N + (1 - ALPHA_OFFICIAL) * Y0
    terminal_hand = STEP_N * (1 - (1 - ALPHA_OFFICIAL) ** N_POST)
    print(
        f"hand_calc first official post-step: "
        f"{num(ALPHA_OFFICIAL)}*{num(STEP_N)}+(1-{num(ALPHA_OFFICIAL)})*{num(Y0)}={num(first_hand)}"
    )
    print(
        f"hand_calc official terminal after {N_POST} step samples: "
        f"{num(STEP_N)}*(1-(1-{num(ALPHA_OFFICIAL)})^{N_POST})={num(terminal_hand)}"
    )

    comp = step_compensated()
    step_ys = {name: filter_series(comp, ALPHAS[name], Y0) for name in ARMS}

    print("step regime, post-compensation input (teaching step)")
    print("arm alpha first_post_step last_y equals_input stays_at_y0")
    for name in ARMS:
        ys = step_ys[name]
        first = first_post(ys, N_PRE)
        last = last_of(ys)
        equals = "yes" if ys == comp else "no"
        stays = "yes" if all(y == Y0 for y in ys) else "no"
        print(
            f"{name} {num(ALPHAS[name])} {num(first)} {num(last)} {equals} {stays}"
        )

    print(
        "paired B-compensated step series: "
        + verdict(step_ys["B_passthrough"], comp)
    )
    print(
        "paired C-Y0 step series: "
        + verdict(step_ys["C_hold"], [Y0] * len(comp))
    )
    print(
        "paired A first_post vs hand_calc: "
        + verdict([first_post(step_ys["A_official"], N_PRE)], [first_hand])
    )
    print(
        "paired A last_y vs hand_calc terminal: "
        + verdict([last_of(step_ys["A_official"])], [terminal_hand])
    )
    print(
        "paired C-A last_y: "
        + verdict([last_of(step_ys["C_hold"])], [last_of(step_ys["A_official"])])
    )
    print(
        "paired B-A last_y: "
        + verdict([last_of(step_ys["B_passthrough"])], [last_of(step_ys["A_official"])])
    )
    print(
        "paired C-A first_post_step: "
        + verdict(
            [first_post(step_ys["C_hold"], N_PRE)],
            [first_post(step_ys["A_official"], N_PRE)],
        )
    )
    print(
        "paired B-A first_post_step: "
        + verdict(
            [first_post(step_ys["B_passthrough"], N_PRE)],
            [first_post(step_ys["A_official"], N_PRE)],
        )
    )

    pulse = pulse_compensated()
    pulse_ys = {name: filter_series(pulse, ALPHAS[name], Y0) for name in ARMS}
    pulse_end = PULSE_PRE + PULSE_WIDTH - 1
    print("pulse regime, post-compensation input (teaching pulse)")
    print("arm alpha y_at_first_pulse y_at_last_pulse y_after_pulse equals_input stays_at_y0")
    for name in ARMS:
        ys = pulse_ys[name]
        y0p = ys[PULSE_PRE]
        y1p = ys[pulse_end]
        y2p = ys[pulse_end + 1]
        equals = "yes" if ys == pulse else "no"
        stays = "yes" if all(y == Y0 for y in ys) else "no"
        print(
            f"{name} {num(ALPHAS[name])} {num(y0p)} {num(y1p)} {num(y2p)} {equals} {stays}"
        )
    pulse_y1_hand = first_hand  # same first-sample 手算 as the step
    pulse_y2_hand = ALPHA_OFFICIAL * STEP_N + (1 - ALPHA_OFFICIAL) * pulse_y1_hand
    pulse_y3_hand = ALPHA_OFFICIAL * STEP_N + (1 - ALPHA_OFFICIAL) * pulse_y2_hand
    print(
        f"hand_calc official pulse samples: "
        f"{num(pulse_y1_hand)}, {num(pulse_y2_hand)}, {num(pulse_y3_hand)}"
    )
    print(
        "paired A pulse y_at_last_pulse vs hand_calc: "
        + verdict([pulse_ys["A_official"][pulse_end]], [pulse_y3_hand])
    )
    print(
        "paired C-A pulse y_at_last_pulse: "
        + verdict([pulse_ys["C_hold"][pulse_end]], [pulse_ys["A_official"][pulse_end]])
    )
    print(
        "paired B-pulse pulse series: "
        + verdict(pulse_ys["B_passthrough"], pulse)
    )

    raws = step_raw()
    official_ys = official_order(raws, ALPHA_OFFICIAL)
    reversed_ys = reversed_order(raws, ALPHA_OFFICIAL)
    print("order demo, official default alpha=0.05 on the same pre-declared raw step")
    print(
        "official order: compensate then filter; "
        f"first_post={num(first_post(official_ys, N_PRE))} last_y={num(last_of(official_ys))}"
    )
    print(
        "reversed order: filter then compensate; "
        f"first_sample={num(reversed_ys[0])} first_post={num(first_post(reversed_ys, N_PRE))} "
        f"last_y={num(last_of(reversed_ys))}"
    )
    reversed_first_hand = ALPHA_OFFICIAL * GRAVITY_N + (1 - ALPHA_OFFICIAL) * Y0 - GRAVITY_N
    print(
        f"hand_calc reversed first sample: "
        f"{num(ALPHA_OFFICIAL)}*{num(GRAVITY_N)}+(1-{num(ALPHA_OFFICIAL)})*{num(Y0)}-"
        f"{num(GRAVITY_N)}={num(reversed_first_hand)}"
    )
    print(
        "paired official-order vs compensated-then-filter (must match): "
        + verdict(official_ys, step_ys["A_official"])
    )
    print(
        "paired reversed-official first_post: "
        + verdict([first_post(reversed_ys, N_PRE)], [first_post(official_ys, N_PRE)])
    )
    print(
        "paired reversed-official first_sample: "
        + verdict([reversed_ys[0]], [official_ys[0]])
    )
    print("example test_params.yaml filter_coefficient=0.005 is an example override, not the official default")
    print("Live F/T hardware / live admittance_controller: 本页未运行; official statements 以文档为准")


if __name__ == "__main__":
    main()
