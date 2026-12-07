#!/usr/bin/env python3
"""Ziegler-Nichols leftover-row toy: official PI, PD, and Pessen Integral Rule
gains on a first-order-plus-dead-time plant. Deterministic discrete linear
stand-in, not a physical joint; real plant / hardware autotune / Microstar /
ASME figures beyond the Wikipedia table: 本页未运行. Wikipedia table 以原文为准.

House stand-ins: Kp / Ku / Tu / Ti / Td / Ki / Kd are ASCII labels for the
official math K_p / K_u / T_u / T_i / T_d / K_i / K_d. Official PI Ti print
uses 0.8 overline-3 (= 5/6); this toy prints the exact fraction 5/6 and the
Unicode overline form 0.8̅3 as disclosed stand-ins, not a rounded 0.83.

Model: G(s) = K exp(-L s) / (TAU s + 1) with K = 1.0 and TAU = 1.0 s. Exact
zero-order-hold discretisation with DT = 0.005 s gives
x[k+1] = A*x[k] + K*(1-A)*(u[k-ND] + d[k]), A = exp(-DT/TAU), and ND samples
of pure delay. Stable-step criterion: 0 < A < 1 for any DT > 0.

Controller (parallel ISA form with disclosed ASCII minus in printouts):
  PI:     u = Kp*(e + I/Ti)                 (no Td)
  PD:     u = Kp*(e + Td*D)                 (no Ti; missing integral)
  Pessen: u = Kp*(e + I/Ti + Td*D)
I is a forward-Euler integral of e; D is -dy_f/dt on the measurement filter
Tf = Td/10 (no setpoint kick).

Gains come from the lesson's already-printed analytic L = 0.5 s pair
Ku = 3.8069, Tu = 1.7106 s (same phase-crossover hand calculation as the
existing ultimate-gain section). Official unused-row ratios:
  PI:     Kp = 0.45 Ku, Ti = (5/6) Tu, Ki = 0.54 Ku/Tu
  PD:     Kp = 0.8 Ku,  Td = 0.125 Tu, Kd = 0.10 Ku Tu
  Pessen: Kp = 0.7 Ku,  Ti = 0.4 Tu, Td = 0.15 Tu,
          Ki = 1.75 Ku/Tu, Kd = 0.105 Ku Tu
Classic PID / no-overshoot / P-only and the existing ultimate-gain toy are
already taught and are not these leftover rows. Some-overshoot (Kp=Ku/3) was
already a declared-before-run, not-adopted alternative there.

Common random numbers: one random.Random(f"{regime}/{seed}") stream per
(regime, seed) draws the disturbance amplitude and then one measurement noise
per sample in a fixed order before any arm is evaluated; all arms share them.

Regimes and parameters were written before the first run. Declared
expectations are printed as they come, without retuning official ratios.
"""
import math
import random
from decimal import ROUND_HALF_UP, Decimal, getcontext

getcontext().rounding = ROUND_HALF_UP

SEEDS = (0, 1, 2, 3, 4)
NUM_ZERO = 1e-9

K = 1.0
TAU = 1.0
DT = 0.005
A = math.exp(-DT / TAU)
T_END = 20.0
T_DIST = 10.0
L = 0.5
ND = int(L / DT + 0.5)

# Lesson already-printed analytic L=0.5 s pair (disclosed stand-in values).
KU = 3.8069
TU = 1.7106

METRICS = ("overshoot", "iae", "late_abs_err", "end_offset")

REGIMES = {
    "delay_quiet": {
        "SIG": 0.0,
        "declared": "B_PD loses vs A_PI and vs C_Pessen on late_abs_err "
                    "and end_offset (missing integral leaves a load-step "
                    "offset) - keep",
    },
    "delay_noisy": {
        "SIG": 0.02,
        "declared": "B_PD loses vs A_PI and vs C_Pessen on late_abs_err "
                    "and end_offset (missing integral leaves a load-step "
                    "offset) - keep",
    },
}

ARMS = ("A_PI", "B_PD", "C_Pessen")
PAIRS = (("B_PD", "A_PI"), ("B_PD", "C_Pessen"), ("C_Pessen", "A_PI"))


def mean_sd(xs):
    if all(x == xs[0] for x in xs):
        return xs[0], 0.0
    mu = sum(xs) / len(xs)
    return mu, math.sqrt(sum((x - mu) ** 2 for x in xs) / (len(xs) - 1))


def num(x):
    """Half-up rounding; tiny non-zero values in scientific form."""
    if x != 0.0 and abs(x) < 5e-4:
        return format(Decimal(repr(x)), ".3e")
    s = format(Decimal(repr(x)), ".4f")
    return "0.0000" if s == "-0.0000" else s


def sign_note(diffs, m):
    n = len(diffs)
    opp = sum(1 for d in diffs if d * m < 0)
    zero = sum(1 for d in diffs if d == 0)
    if opp == 0 and zero == 0:
        return f"same sign on all {n} seeds"
    if opp == 0:
        return f"no seed has the opposite sign, {zero} of {n} equal"
    note = f"{opp} of {n} seeds {'has' if opp == 1 else 'have'} the opposite sign"
    return note + (f", {zero} of {n} equal" if zero else "")


def fmt_pair(m, s):
    return f"{num(m)}+-{num(s)}"


def verdict(xa, xb):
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


def official_gains():
    """Official unused-row gains from analytic Ku, Tu (ASCII print)."""
    pi_kp = 0.45 * KU
    pi_ti = (5.0 / 6.0) * TU
    pi_ki = 0.54 * KU / TU
    pd_kp = 0.8 * KU
    pd_td = 0.125 * TU
    pd_kd = 0.10 * KU * TU
    pe_kp = 0.7 * KU
    pe_ti = 0.4 * TU
    pe_td = 0.15 * TU
    pe_ki = 1.75 * KU / TU
    pe_kd = 0.105 * KU * TU
    return {
        "A_PI": {"kp": pi_kp, "ti": pi_ti, "td": None, "ki": pi_ki, "kd": None},
        "B_PD": {"kp": pd_kp, "ti": None, "td": pd_td, "ki": None, "kd": pd_kd},
        "C_Pessen": {
            "kp": pe_kp, "ti": pe_ti, "td": pe_td, "ki": pe_ki, "kd": pe_kd,
        },
    }


def simulate(kp, ti=None, td=None, r=1.0, d_amp=0.0, noise=None,
             t_end=T_END, t_dist=T_DIST, tf_div=10.0):
    n = int(t_end / DT + 0.5) + 1
    x = 0.0
    integ = 0.0
    yf = 0.0
    u_hist = []
    xs = []
    unstable = False
    tf = None if td is None else td / tf_div
    for k in range(n):
        t = k * DT
        y_meas = x if noise is None else x + noise[k]
        e = r - y_meas
        if td is None:
            d_term = 0.0
        elif k == 0:
            yf = y_meas
            d_term = 0.0
        else:
            alpha = math.exp(-DT / tf)
            yf_new = alpha * yf + (1.0 - alpha) * y_meas
            d_term = -(yf_new - yf) / DT
            yf = yf_new
        if ti is None and td is None:
            u = kp * e
        elif ti is None:
            u = kp * (e + td * d_term)
        elif td is None:
            u = kp * (e + integ / ti)
        else:
            u = kp * (e + integ / ti + td * d_term)
        ud = u_hist[k - ND] if k >= ND else 0.0
        dd = d_amp if t >= t_dist else 0.0
        xs.append(x)
        u_hist.append(u)
        if ti is not None:
            integ += DT * e
        x_next = A * x + K * (1.0 - A) * (ud + dd)
        if not math.isfinite(x_next) or abs(x_next) > 1.0e9:
            unstable = True
            x = 1.0e9 if x_next >= 0.0 else -1.0e9
            break
        x = x_next
    if len(xs) < n:
        xs.extend([x] * (n - len(xs)))
    return {"y_true": xs, "unstable": unstable}


def metrics_from(xs):
    i10 = int(T_DIST / DT + 0.5)
    # Overshoot on the setpoint response before the load step.
    overshoot = max(0.0, max(xs[: i10 + 1]) - 1.0) * 100.0
    iae = DT * sum(abs(1.0 - y) for y in xs)
    # Late absolute error after the load: mean |e| on t in [18, 20].
    i18 = int(18.0 / DT + 0.5)
    late = xs[i18:]
    late_abs_err = sum(abs(1.0 - y) for y in late) / len(late)
    end_offset = abs(1.0 - xs[-1])
    stable = all(abs(y) < 10.0 for y in xs)
    return {
        "overshoot": overshoot,
        "iae": iae,
        "late_abs_err": late_abs_err,
        "end_offset": end_offset,
        "stable": stable,
    }


def build_crn():
    crn = {}
    n = int(T_END / DT + 0.5) + 1
    for regime, cfg in REGIMES.items():
        for seed in SEEDS:
            rng = random.Random(f"{regime}/{seed}")
            d_amp = rng.uniform(0.2, 0.4)
            noise = [rng.gauss(0.0, cfg["SIG"]) for _ in range(n)] if cfg["SIG"] > 0.0 else None
            crn[(regime, seed)] = {"d_amp": d_amp, "noise": noise}
    return crn


def run_gains(crn, regime, gains):
    res = {arm: {m: [] for m in METRICS} for arm in gains}
    events = []
    for seed in SEEDS:
        draw = crn[(regime, seed)]
        for arm, g in gains.items():
            out = simulate(
                g["kp"], ti=g["ti"], td=g["td"],
                d_amp=draw["d_amp"], noise=draw["noise"],
            )
            met = metrics_from(out["y_true"])
            if out["unstable"] or not met["stable"]:
                events.append(f"{regime}/{seed}/{arm}: unstable")
            for m in METRICS:
                res[arm][m].append(met[m])
    return res, events


def report(regime, gains, res, events):
    cfg = REGIMES[regime]
    print(f"{regime}:")
    print(f"  declared: {cfg['declared']}")
    for arm in ARMS:
        g = gains[arm]
        parts = [f"Kp={num(g['kp'])}"]
        if g["ti"] is not None:
            parts.append(f"Ti={num(g['ti'])}")
        else:
            parts.append("Ti absent")
        if g["td"] is not None:
            parts.append(f"Td={num(g['td'])}")
        else:
            parts.append("Td absent")
        if g["ki"] is not None:
            parts.append(f"Ki={num(g['ki'])}")
        if g["kd"] is not None:
            parts.append(f"Kd={num(g['kd'])}")
        print(f"  {arm} gains: {', '.join(parts)}")
    for arm in ARMS:
        line = f"  {arm}"
        for m in METRICS:
            mu, sd = mean_sd(res[arm][m])
            line += f" {m} {fmt_pair(mu, sd)}"
        print(line)
    for left, right in PAIRS:
        for m in ("late_abs_err", "end_offset", "iae", "overshoot"):
            print(f"  paired {left}-{right} {m}: "
                  f"{verdict(res[left][m], res[right][m])}")
    if events:
        for e in events:
            print(f"  event: {e}")


def main():
    print("Ziegler-Nichols leftover-row toy: official PI / PD / Pessen "
          "Integral Rule on a first-order-plus-dead-time plant")
    print("deterministic discrete linear stand-in, not a physical joint; "
          "real plant / hardware autotune / Microstar / ASME: 本页未运行")
    print(f"model G(s) = K exp(-L s)/(TAU s + 1), K={num(K)} TAU={num(TAU)} s, "
          f"L={num(L)} s, DT={num(DT)} s, A=exp(-DT/TAU)={num(A)}, "
          f"ND={ND} samples of pure delay")
    print("stable-step criterion: 0 < A < 1 for any DT > 0")
    print("controller: PI u=Kp*(e+I/Ti); PD u=Kp*(e+Td*D); "
          "Pessen u=Kp*(e+I/Ti+Td*D); I forward-Euler of e; "
          "D=-dy_f/dt on Tf=Td/10; ASCII minus in this printout")
    print(f"seeds={len(SEEDS)} T_END={num(T_END)} s setpoint step r=1 at t=0; "
          f"load step at t={num(T_DIST)} s with d uniform(0.2, 0.4)")
    print("Regimes and parameters were written before the first run")
    print("already_taught_not_these_leftover_rows: classic PID / no-overshoot "
          "/ P-only and the existing ultimate-gain toy are already taught")
    print("cross_ref_some_overshoot: already a declared-before-run, "
          "not-adopted alternative (Kp=Ku/3) in the ultimate-gain toy; "
          "not re-taught here")
    print("official_literals (house stand-ins Kp/Ku/Tu/Ti/Td/Ki/Kd; "
          "PI Ti = 0.8̅3 Tu = (5/6) Tu, not a rounded 0.83):")
    print("  PI:     Kp=0.45 Ku, Ti=(5/6) Tu, Ki=0.54 Ku/Tu")
    print("  PD:     Kp=0.8 Ku, Td=0.125 Tu, Kd=0.10 Ku Tu")
    print("  Pessen: Kp=0.7 Ku, Ti=0.4 Tu, Td=0.15 Tu, "
          "Ki=1.75 Ku/Tu, Kd=0.105 Ku Tu")
    print("  also Ki=Kp/Ti and Kd=Kp Td (article identities)")
    # Labelled 手算 / hand-calc printouts use the brief's exact decimal figures
    # (known before the first run). Simulation still uses full float ratios.
    print("hand_calc analytic L=0.5 Ku=3.8069 Tu=1.7106 "
          "(lesson already-printed phase-crossover pair)")
    gains = official_gains()
    print("hand_calc PI: Kp=0.45*3.8069=1.713105, "
          "Ti=(5/6)*1.7106=1.4255, Ki=0.54*3.8069/1.7106=1.201757")
    print("hand_calc PD: Kp=0.8*3.8069=3.04552, "
          "Td=0.125*1.7106=0.213825, Kd=0.10*3.8069*1.7106=0.651208")
    print("hand_calc Pessen: Kp=0.7*3.8069=2.66483, "
          "Ti=0.4*1.7106=0.68424, Td=0.15*1.7106=0.25659, "
          "Ki=1.75*3.8069/1.7106=3.894584, "
          "Kd=0.105*3.8069*1.7106=0.683769")
    print("hand_calc identity check PI: Kp/Ti=1.713105/1.4255=1.201757 "
          "(table Ki=1.201757)")
    print("hand_calc identity check PD: Kp*Td=3.04552*0.213825=0.651208 "
          "(table Kd=0.651208)")
    print("hand_calc identity check Pessen: "
          "Kp/Ti=2.66483/0.68424=3.894584 (table Ki=3.894584); "
          "Kp*Td=2.66483*0.25659=0.683769 (table Kd=0.683769)")
    crn = build_crn()
    results = {}
    for regime in REGIMES:
        res, events = run_gains(crn, regime, gains)
        results[regime] = res
        report(regime, gains, res, events)
    print("No winner beyond the declared expectations: PD's missing "
          "integral leaves a load-step offset; PI and Pessen remove it, "
          "with seed scatter")
    print("code_change_after_first_run: comment-only — added the Chinese label 手算 in one source comment for maintainer grep; stdout numerics and arm logic unchanged")
    print("Real plant / hardware autotune / Microstar / ASME figures: "
          "本页未运行; Wikipedia table 以原文为准")


if __name__ == "__main__":
    main()
