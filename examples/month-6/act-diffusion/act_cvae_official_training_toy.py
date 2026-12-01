#!/usr/bin/env python3
"""Official Algorithm 1 CVAE losses on a synthetic low-dimensional stand-in.

stdlib only. No transformer, no ALOHA, no MuJoCo, no GPU. Official TABLES I-II
cells are paper figures, not toy output. Already-taught Algorithm 2 and
k = 100 are not presented as new. Official m is not stated in the paper body
and is not invented here. 本页未运行. 以论文为准.
"""

from __future__ import annotations

import math
import random
from decimal import Decimal, ROUND_HALF_UP

WORK_PLAN = "30+30+40+50+30=180"

# Official TABLE III (ASCII labels from the rendered page).
OFFICIAL_BETA = 10  # row label is ASCII beta, value 10
OFFICIAL_LR = "1e-5"  # ASCII hyphen
OFFICIAL_CHUNK = 100  # already-taught k; cross-reference only
OFFICIAL_DROPOUT = "0.1"
OFFICIAL_BATCH = 8
OFFICIAL_ENC_LAYERS = 4
OFFICIAL_DEC_LAYERS = 7
OFFICIAL_FF = 3200
OFFICIAL_HIDDEN = 512
OFFICIAL_HEADS = 8
OFFICIAL_PARAMS = "around 80M"

# Toy stand-in dimensions (not official k, not a transformer width).
K = 2
MODE = 1.0
BAR_O = 0.0
N_TRAIN = 40
SEEDS = (0, 1, 2, 3, 4)
STEPS = 400
LR = 0.05
N_EVAL = 200
MODE_RADIUS = 0.5
# Declared encoder/decoder init: mu = alpha * mean(a), log-variance lv,
# ahat = MODE * tanh(gamma * z), broadcast across the toy chunk.
INIT_ALPHA = 0.5
INIT_LV = 0.0
INIT_GAMMA = 2.0
LV_MIN, LV_MAX = -4.0, 2.0
ALPHA_LIM, GAMMA_LIM = 8.0, 16.0

# Official hand-calculation tensors, declared, not from training.
HAND_AHAT = (Decimal("0.8000"), Decimal("0.6000"))
HAND_A = (Decimal("1.0000"), Decimal("1.0000"))
HAND_MU = Decimal("0.5000")
HAND_VAR = Decimal("1.0000")

TABLE1_ACT = (
    ("Cube Transfer (sim)", ("97 | 82", "90 | 60", "86 | 50")),
    ("Bimanual Insertion (sim)", ("93 | 76", "90 | 66", "32 | 20")),
    ("Slide Ziploc (real)", ("92", "96", "88")),
    ("Slot Battery (real)", ("100", "100", "96")),
)
TABLE2_ACT = (
    ("Open Cup (real)", ("100", "96", "84")),
    ("Thread Velcro (real)", ("92", "40", "20")),
    ("Prep Tape (real)", ("96", "92", "72", "64")),
    ("Put On Shoe (real)", ("100", "92", "92", "92")),
)


def d4(value: Decimal | float | str) -> str:
    q = Decimal(str(value)).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
    if q == 0:
        return "0.0000"
    return f"{q:f}"


def tanh(x: float) -> float:
    if x > 20.0:
        return 1.0
    if x < -20.0:
        return -1.0
    e = math.exp(2.0 * x)
    return (e - 1.0) / (e + 1.0)


def mse_dec(ahat: tuple[Decimal, ...], a: tuple[Decimal, ...]) -> Decimal:
    return sum((x - y) ** 2 for x, y in zip(ahat, a)) / Decimal(len(a))


def kl_scalar_dec(mu: Decimal, var: Decimal) -> Decimal:
    return (mu * mu + var - Decimal("1") - var.ln()) / Decimal("2")


def mean_sd(values: list[Decimal]) -> tuple[Decimal, Decimal]:
    n = len(values)
    m = sum(values) / Decimal(n)
    if n < 2:
        return m, Decimal("0")
    var = sum((x - m) ** 2 for x in values) / Decimal(n - 1)
    return m, var.sqrt()


def classify(mean: Decimal, sd: Decimal, diffs: list[Decimal], smaller_abs_mean: Decimal) -> str:
    """House labels in order: exact tie, numerically zero, near-tie, small, clear.

    The small bucket uses strict |m| < 20% of the smaller-arm mean.
    """
    n = len(diffs)
    if all(d == 0 for d in diffs):
        return "tie: identical on every seed"
    if abs(mean) < Decimal("1e-9") and sd < Decimal("1e-9"):
        return "numerically zero (floating-point residue), effectively a tie"
    signs = [d > 0 for d in diffs if d != 0]
    same = bool(signs) and all(s == signs[0] for s in signs)
    zero_n = sum(1 for d in diffs if d == 0)
    if abs(mean) <= sd:
        if not signs:
            extra = f"{zero_n} of {n} equal"
        elif same:
            extra = (
                f"no seed has the opposite sign, {zero_n} of {n} equal"
                if zero_n
                else "same sign on all 5 seeds"
            )
        else:
            opp = sum(1 for d in diffs if d * mean < 0)
            extra = f"{opp} of {n} seeds have the opposite sign"
        return f"near-tie / small gap, within seed scatter (|m| <= sd); {extra}"
    if same and zero_n == 0:
        sign_bit = "same sign on all 5 seeds"
    elif same:
        sign_bit = f"same sign on the non-zero seeds, {zero_n} of {n} equal"
    else:
        sign_bit = "signs are mixed"
    threshold = Decimal("0.20") * smaller_abs_mean
    if abs(mean) < threshold:
        return f"small but consistent gap, not a tie (|m| > sd); {sign_bit}"
    return f"clear gap, not a tie (|m| > sd); {sign_bit}"


def fmt_pm(mean: Decimal, sd: Decimal) -> str:
    return f"{d4(mean)}+-{d4(sd)}"


def dataset() -> list[tuple[float, float]]:
    rows: list[tuple[float, float]] = []
    for i in range(N_TRAIN):
        sign = 1.0 if i % 2 == 0 else -1.0
        rows.append((sign * MODE, sign * MODE))
    return rows


def clamp_params(alpha: float, lv: float, gamma: float) -> tuple[float, float, float]:
    alpha = min(ALPHA_LIM, max(-ALPHA_LIM, alpha))
    lv = min(LV_MAX, max(LV_MIN, lv))
    gamma = min(GAMMA_LIM, max(-GAMMA_LIM, gamma))
    return alpha, lv, gamma


def train_arm(beta: float, seed: int, init: tuple[float, float, float]) -> tuple[float, float, float, float, float, float]:
    """Full-batch gradient descent on the official L = L_reconst + betaL_reg."""
    rng = random.Random(100 + seed)
    batch = dataset()
    alpha, lv, gamma = init
    n = float(len(batch))
    k = float(K)
    rec_acc = reg_acc = 0.0
    for _ in range(STEPS):
        g_alpha = g_lv = g_gamma = 0.0
        rec_acc = reg_acc = 0.0
        for a in batch:
            eps = rng.gauss(0.0, 1.0)
            a_mean = 0.5 * (a[0] + a[1])
            mu = alpha * a_mean
            var = math.exp(lv)
            std = math.sqrt(var)
            z = mu + std * eps
            th = tanh(gamma * z)
            ahat0 = MODE * th
            rec = ((ahat0 - a[0]) ** 2 + (ahat0 - a[1]) ** 2) / k
            reg = 0.5 * (mu * mu + var - 1.0 - lv)
            rec_acc += rec
            reg_acc += reg
            # d rec / d ahat0 = (2/k) * ((ahat0-a0) + (ahat0-a1))
            d_ahat0 = (2.0 / k) * ((ahat0 - a[0]) + (ahat0 - a[1]))
            d_th = d_ahat0 * MODE
            sech2 = 1.0 - th * th
            d_pre = d_th * sech2  # d rec / d (gamma*z)
            d_gamma = d_pre * z
            d_z = d_pre * gamma
            d_mu = d_z + beta * mu
            d_lv = d_z * 0.5 * std * eps + beta * 0.5 * (var - 1.0)
            g_alpha += d_mu * a_mean
            g_lv += d_lv
            g_gamma += d_gamma
        alpha -= LR * (g_alpha / n)
        lv -= LR * (g_lv / n)
        gamma -= LR * (g_gamma / n)
        alpha, lv, gamma = clamp_params(alpha, lv, gamma)
    rec_acc /= n
    reg_acc /= n
    loss = rec_acc + beta * reg_acc
    return loss, rec_acc, reg_acc, alpha, lv, gamma


def eval_prior(gamma: float, seed: int) -> tuple[float, float, float, float]:
    rng = random.Random(4000 + seed)
    hits = 0
    gap = 0
    dist_sum = 0.0
    for _ in range(N_EVAL):
        z = rng.gauss(0.0, 1.0)
        a0 = MODE * tanh(gamma * z)
        dpos = math.sqrt(2.0 * (a0 - MODE) ** 2)
        dneg = math.sqrt(2.0 * (a0 + MODE) ** 2)
        d0 = math.sqrt(2.0 * a0 * a0)
        dmode = min(dpos, dneg)
        dist_sum += dmode
        if dmode <= MODE_RADIUS:
            hits += 1
        if d0 <= MODE_RADIUS and dmode > MODE_RADIUS:
            gap += 1
    z0 = MODE * tanh(gamma * 0.0)
    n = float(N_EVAL)
    return hits / n, gap / n, dist_sum / n, z0


def paired(label: str, a_vals: list[Decimal], b_vals: list[Decimal], a_name: str, b_name: str) -> tuple[Decimal, Decimal, str]:
    diffs = [a - b for a, b in zip(a_vals, b_vals)]
    m, sd = mean_sd(diffs)
    a_mean, _ = mean_sd(a_vals)
    b_mean, _ = mean_sd(b_vals)
    smaller = min(abs(a_mean), abs(b_mean))
    lab = classify(m, sd, diffs, smaller)
    print(f"paired {a_name}-{b_name} {label}: {fmt_pm(m, sd)}: {lab}")
    return m, sd, lab


def hand_calc() -> None:
    rec = mse_dec(HAND_AHAT, HAND_A)
    reg = kl_scalar_dec(HAND_MU, HAND_VAR)
    beta = Decimal(OFFICIAL_BETA)
    loss10 = rec + beta * reg
    loss0 = rec + Decimal("0") * reg
    print(
        "hand_calc declared tensors ahat=(0.8000, 0.6000) a=(1.0000, 1.0000) "
        "mu=0.5000 var=1.0000 手算"
    )
    print(
        "hand_calc L_reconst = MSE(ahat, a) = ((0.8000-1.0000)^2 + "
        f"(0.6000-1.0000)^2)/2 = {d4(rec)} 手算"
    )
    print(
        "hand_calc L_reg = 0.5*(mu^2 + var - 1 - log(var)) = "
        f"0.5*(0.2500 + 1.0000 - 1 - 0) = {d4(reg)} 手算"
    )
    print(
        "hand_calc official beta=10: L = L_reconst + betaL_reg = "
        f"{d4(rec)} + 10*{d4(reg)} = {d4(rec)} + {d4(beta * reg)} = {d4(loss10)} 手算"
    )
    print(
        f"hand_calc beta=0 (drop L_reg, keep Algorithm 1 MSE+beta KL): "
        f"L = {d4(loss0)} 手算"
    )


def main() -> None:
    print("already-cited Zhao et al. 2304.13705 v1; Algorithm 2 and k = 100 not presented as new")
    print("synthetic low-dimensional CVAE stand-in; no transformer, no ALOHA, no MuJoCo, no GPU; 本页未运行")
    print("official statements, official table success rates, and around 80M parameters: 以论文为准")
    print(f"work_plan {WORK_PLAN}")
    print("official m for Algorithm 2 is not stated in the rematched body and is not invented here")
    print(
        f"declared_header K={K} N_TRAIN={N_TRAIN} STEPS={STEPS} LR={d4(LR)} "
        f"N_EVAL={N_EVAL} MODE={d4(MODE)} BAR_O={d4(BAR_O)} "
        f"MODE_RADIUS={d4(MODE_RADIUS)} SEEDS={list(SEEDS)}"
    )
    print(
        f"declared_init alpha={d4(INIT_ALPHA)} lv={d4(INIT_LV)} gamma={d4(INIT_GAMMA)} "
        "mu=alpha*mean(a); ahat=MODE*tanh(gamma*z) broadcast on the toy chunk"
    )
    print("official test-time protocol uses z = 0 (mean of the prior); this toy also reports prior-sample mode hits")
    print(
        "predeclared_lose: on the synthetic multimodal stand-in, beta=0 "
        "(drop L_reg, keep Algorithm 1 MSE+beta KL) has a lower prior-sample "
        "mode_hit than official beta=10"
    )
    print(
        'stand-in_disclosure: this beta=0 arm is a stand-in for official Fig. 8(c) "No CVAE" '
        "and official VI-B \"ACT without the CVAE objective ... trained with L1 loss\" "
        "(human-data drop 35.3% -> 2%), not a rerun of that official L1 / no-CVAE-encoder "
        "experiment (Algorithm 1 reconstruction is MSE; the full ACT write-up on p. 6 uses L1)"
    )

    print("official_caption TABLE III: Hyperparameters of ACT.")
    print(f"table3 learning rate {OFFICIAL_LR}")
    print(f"table3 batch size {OFFICIAL_BATCH}")
    print(f"table3 # encoder layers {OFFICIAL_ENC_LAYERS}")
    print(f"table3 # decoder layers {OFFICIAL_DEC_LAYERS}")
    print(f"table3 feedforward dimension {OFFICIAL_FF}")
    print(f"table3 hidden dimension {OFFICIAL_HIDDEN}")
    print(f"table3 # heads {OFFICIAL_HEADS}")
    print(f"table3 chunk size {OFFICIAL_CHUNK}  # already-taught k, cross-reference only")
    print("table3 beta 10")
    print(f"table3 dropout {OFFICIAL_DROPOUT}")
    print(f"official_parameters {OFFICIAL_PARAMS} 以论文为准")

    print(
        "official_caption TABLE I: Success rate (%) for 2 simulated and 2 real-world tasks, "
        "comparing our method with 4 baselines. For the two simulated tasks, we report "
        "[training with scripted data | training with human data], with 3 seeds and 50 "
        "policy evaluations each. For the real-world tasks, we report training with human "
        "data, with 1 seed and 25 evaluations. Overall, ACT significantly outperforms previous methods."
    )
    print("official TABLE I simulated cells use spaced bars, typography 97 | 82")
    print("official_table1_ACT_Ours paper figures, not toy output, not wrapped in 5-seed noise")
    for name, cells in TABLE1_ACT:
        print(f"table1 ACT (Ours) {name} " + " ".join(cells))

    print(
        "official_caption TABLE II: Success rate (%) for the remaining 3 real-world tasks. "
        "We only compare with the best performing baseline BeT."
    )
    print(
        "official TABLE II header has four task groups: Open Cup (real), Thread Velcro (real), "
        "Prep Tape (real), Put On Shoe (real); the official caption says 3; both official, not corrected"
    )
    print("official_table2_ACT_Ours paper figures, not toy output, not wrapped in 5-seed noise")
    for name, cells in TABLE2_ACT:
        print(f"table2 ACT (Ours) {name} " + " ".join(cells))

    hand_calc()

    init = (INIT_ALPHA, INIT_LV, INIT_GAMMA)
    hits10: list[Decimal] = []
    hits0: list[Decimal] = []
    reg10: list[Decimal] = []
    reg0: list[Decimal] = []
    rec10: list[Decimal] = []
    rec0: list[Decimal] = []
    for seed in SEEDS:
        r10 = train_arm(float(OFFICIAL_BETA), seed, init)
        r0 = train_arm(0.0, seed, init)
        e10 = eval_prior(r10[5], seed)
        e0 = eval_prior(r0[5], seed)
        hits10.append(Decimal(str(e10[0])))
        hits0.append(Decimal(str(e0[0])))
        rec10.append(Decimal(str(r10[1])))
        rec0.append(Decimal(str(r0[1])))
        reg10.append(Decimal(str(r10[2])))
        reg0.append(Decimal(str(r0[2])))
        print(
            f"seed {seed} beta10 loss={d4(r10[0])} rec={d4(r10[1])} reg={d4(r10[2])} "
            f"alpha={d4(r10[3])} lv={d4(r10[4])} gamma={d4(r10[5])} "
            f"mode_hit={d4(e10[0])} gap_hit={d4(e10[1])} mean_mode_d={d4(e10[2])} z0_decode={d4(e10[3])}"
        )
        print(
            f"seed {seed} beta0 loss={d4(r0[0])} rec={d4(r0[1])} reg={d4(r0[2])} "
            f"alpha={d4(r0[3])} lv={d4(r0[4])} gamma={d4(r0[5])} "
            f"mode_hit={d4(e0[0])} gap_hit={d4(e0[1])} mean_mode_d={d4(e0[2])} z0_decode={d4(e0[3])}"
        )

    m10, sd10 = mean_sd(hits10)
    m0, sd0 = mean_sd(hits0)
    print(f"arm official beta=10 prior-sample mode_hit: {fmt_pm(m10, sd10)}")
    print(f"arm beta=0 prior-sample mode_hit: {fmt_pm(m0, sd0)}")
    pm, psd, plab = paired("mode_hit", hits10, hits0, "beta10", "beta0")
    paired("L_reg", reg10, reg0, "beta10", "beta0")
    paired("L_reconst", rec10, rec0, "beta10", "beta0")

    print("alternative toy beta=1 (not official TABLE III beta 10), same seeds and init, not adopted")
    alt_hits: list[Decimal] = []
    for seed in SEEDS:
        r1 = train_arm(1.0, seed, init)
        e1 = eval_prior(r1[5], seed)
        alt_hits.append(Decimal(str(e1[0])))
        print(
            f"alternative seed {seed} beta1 loss={d4(r1[0])} rec={d4(r1[1])} reg={d4(r1[2])} "
            f"alpha={d4(r1[3])} lv={d4(r1[4])} gamma={d4(r1[5])} mode_hit={d4(e1[0])}"
        )
    paired("mode_hit", alt_hits, hits0, "beta1", "beta0")

    held = pm > 0 and "tie" not in plab.split(":")[0] and "near-tie" not in plab
    # Declaration: beta=0 has lower mode_hit, i.e. beta10-beta0 > 0 and not a tie/near-tie.
    if all(d == 0 for d in [a - b for a, b in zip(hits10, hits0)]):
        held_s = "did not hold (identical on every seed)"
    elif held:
        held_s = "held"
    else:
        held_s = (
            "did not hold; official beta=10 prior-sample mode_hit is not higher "
            "than beta=0 in this stand-in; kept, not retuned"
        )
    print(
        f"predeclared_lose mode_hit beta=0 vs official beta=10: {held_s}; "
        f"paired beta10-beta0 mode_hit {fmt_pm(pm, psd)}: {plab}"
    )
    print("code_change_after_first_run None")
    print("real ACT / ALOHA / GPU training: 本页未运行")
    print("official TABLES I-II success rates and around 80M parameters: 以论文为准")


if __name__ == "__main__":
    main()
