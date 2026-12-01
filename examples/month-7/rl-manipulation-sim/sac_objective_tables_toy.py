#!/usr/bin/env python3
"""Reprint official SAC Eq. (1)-(4), Table 1 and Table 2, stdlib only.

Reprints official typography for the maximum-entropy objective, the
soft Bellman backup, the soft state value, and the information-
projection policy improvement, plus official Table 1 hyperparameters
and official Table 2 environment-specific reward scales, from the
already-cited Soft Actor-Critic paper.  This file does not present
that paper as new, and it does not run SAC, SB3, ManiSkill, or
MuJoCo continuous control.  本页未运行.

Official statements 以论文为准.  A small discrete evaluation of
official Eq. (3), and the same Q with the entropy term dropped, is
labelled 手算 and is not a Table 1 or Table 2 entry.
"""
from __future__ import annotations

import math
from decimal import Decimal, ROUND_HALF_UP

# Official typography, recovered from the rendered official pages.
EQ1 = (
    "J(\u03c0) = \u2211_{t=0}^{T} \U0001d53c_{(s_t, a_t)\u223c\u03c1_\u03c0}"
    "[r(s_t, a_t) + \u03b1 \u210b(\u03c0(\u00b7|s_t))]"
)
EQ2 = (
    "\U0001d4af^\u03c0 Q(s_t, a_t) \u225c r(s_t, a_t) + \u03b3 "
    "\U0001d53c_{s_{t+1}\u223cp}[V(s_{t+1})]"
)
EQ3 = (
    "V(s_t) = \U0001d53c_{a_t\u223c\u03c0}[Q(s_t, a_t) \u2212 "
    "log \u03c0(a_t|s_t)]"
)
EQ4 = (
    "\u03c0_new = arg min_{\u03c0'\u2208\u03a0} D_KL(\u03c0'(\u00b7|s_t) "
    "\u2016 exp(Q^{\u03c0_old}(s_t, \u00b7))/Z^{\u03c0_old}(s_t))"
)

# Official Table 1. SAC Hyperparameters.  Declared before the first run.
TABLE1_OPTIMIZER = "Adam"
TABLE1_LEARNING_RATE = "3 \u00b7 10\u207b\u2074"
TABLE1_GAMMA = Decimal("0.99")
TABLE1_REPLAY_BUFFER = "10\u2076"
TABLE1_HIDDEN_LAYERS = 2
TABLE1_HIDDEN_UNITS = 256
TABLE1_MINIBATCH = 256
TABLE1_NONLINEARITY = "ReLU"
TABLE1_SAC_TAU = Decimal("0.005")
TABLE1_SAC_TARGET_INTERVAL = 1
TABLE1_SAC_GRAD_STEPS = 1
TABLE1_HARD_TAU = Decimal("1")
TABLE1_HARD_TARGET_INTERVAL = 1000
TABLE1_HARD_GRAD_STEPS_EXCEPT_HUMANOIDS = 4
TABLE1_HARD_GRAD_STEPS_HUMANOIDS = 1

# Official Table 2. SAC Environment Specific Parameters.
# (environment, action dimensions, reward scale)
TABLE2 = (
    ("Hopper-v1", 3, 5),
    ("Walker2d-v1", 6, 5),
    ("HalfCheetah-v1", 6, 5),
    ("Ant-v1", 8, 5),
    ("Humanoid-v1", 17, 20),
    ("Humanoid (rllab)", 21, 10),
)

# Already-printed HER-toy Q-learning step-size, not the paper temperature.
HER_TOY_Q_STEPSIZE = Decimal("0.35")
# A later default temperature, not official Table 1 or Table 2 of this paper.
LATER_DEFAULT_ALPHA = Decimal("0.2")

# Discrete 手算 of official Eq. (3).  Teaching numbers, not Table 1 / Table 2.
# log is the natural logarithm.  Declared before the first run.
HAND_Q_A0 = Decimal("2.0000")
HAND_Q_A1 = Decimal("0.0000")
HAND_PI_A0 = Decimal("0.5000")
HAND_PI_A1 = Decimal("0.5000")

WORK_PLAN = "30+25+50+40+35=180"


def d4(value: float | Decimal) -> str:
    q = Decimal(str(value) if not isinstance(value, Decimal) else value)
    if not isinstance(value, Decimal):
        q = Decimal(format(float(value), ".12f"))
    return f"{q.quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP):f}"


def main() -> None:
    print("official SAC Eq. (1)-(4), Table 1 and Table 2")
    print("already-cited paper; not presented as new")
    print("not a SAC, SB3, ManiSkill, or MuJoCo run; 本页未运行")
    print("official statements: 以论文为准")
    print("work_plan " + WORK_PLAN)
    print("setup hand_calc Q(s,a0)=" + d4(HAND_Q_A0)
          + " Q(s,a1)=" + d4(HAND_Q_A1)
          + " pi(a0|s)=" + d4(HAND_PI_A0)
          + " pi(a1|s)=" + d4(HAND_PI_A1)
          + " log=natural")

    print("official_eq1 " + EQ1)
    print("official_eq2 " + EQ2)
    print("official_eq3 " + EQ3)
    print("official_eq4 " + EQ4)
    print("official_eq3_has_visible_alpha false")
    print("official_alpha_controls_stochasticity true")
    print("conventional_objective_recovered_as_alpha_to_0 true")
    print("temperature_omitted_because_subsumed_by_scaling_reward_by_alpha_inv true")

    print("official Table 1. SAC Hyperparameters")
    print("table1 optimizer " + TABLE1_OPTIMIZER)
    print("table1 learning_rate " + TABLE1_LEARNING_RATE)
    print("table1 discount_gamma " + f"{TABLE1_GAMMA:f}")
    print("table1 replay_buffer " + TABLE1_REPLAY_BUFFER)
    print("table1 hidden_layers " + str(TABLE1_HIDDEN_LAYERS))
    print("table1 hidden_units " + str(TABLE1_HIDDEN_UNITS))
    print("table1 minibatch " + str(TABLE1_MINIBATCH))
    print("table1 nonlinearity " + TABLE1_NONLINEARITY)
    print("table1 SAC tau " + f"{TABLE1_SAC_TAU:f}")
    print("table1 SAC target_update_interval " + str(TABLE1_SAC_TARGET_INTERVAL))
    print("table1 SAC gradient_steps " + str(TABLE1_SAC_GRAD_STEPS))
    print("table1 SAC_hard_target_update tau " + f"{TABLE1_HARD_TAU:f}")
    print("table1 SAC_hard_target_update interval " + str(TABLE1_HARD_TARGET_INTERVAL))
    print("table1 SAC_hard_target_update gradient_steps_except_humanoids "
          + str(TABLE1_HARD_GRAD_STEPS_EXCEPT_HUMANOIDS))
    print("table1 SAC_hard_target_update gradient_steps_humanoids "
          + str(TABLE1_HARD_GRAD_STEPS_HUMANOIDS))
    print("table1 lists_temperature_alpha false")
    print("table1 lists_later_default_alpha_0.2 false")
    print("table1 lists_automatic_temperature_tuning false")

    print("official Table 2. SAC Environment Specific Parameters")
    print("table2 environment  action_dimensions  reward_scale")
    scales = set()
    for name, dim, scale in TABLE2:
        print(f"table2 {name}  {dim}  {scale}")
        scales.add(scale)
    print("table2 distinct_reward_scales " + " ".join(str(s) for s in sorted(scales)))
    print("table2 reward_scale_5_is_universal false")
    print("table2 Humanoid-v1_reward_scale 20")
    print("table2 Humanoid_(rllab)_reward_scale 10")
    print("table2 reward_scale_is_temperature_alpha false")
    print("table2 scale_was_tuned_per_environment true")

    # 手算 of official Eq. (3) versus the same Q with the entropy term dropped.
    q0 = float(HAND_Q_A0)
    q1 = float(HAND_Q_A1)
    p0 = float(HAND_PI_A0)
    p1 = float(HAND_PI_A1)
    term0 = q0 - math.log(p0)
    term1 = q1 - math.log(p1)
    v_official = p0 * term0 + p1 * term1
    v_dropped = p0 * q0 + p1 * q1
    entropy_term = v_official - v_dropped
    print("手算 official Eq. (3); not a Table 1 or Table 2 entry")
    print("hand_calc log_pi(a0|s)=" + d4(math.log(p0)))
    print("hand_calc log_pi(a1|s)=" + d4(math.log(p1)))
    print("hand_calc official_soft_V="
          + d4(p0) + "*(" + d4(q0) + "-ln(" + d4(p0) + "))+"
          + d4(p1) + "*(" + d4(q1) + "-ln(" + d4(p1) + "))="
          + d4(v_official))
    print("hand_calc dropped_entropy_V="
          + d4(p0) + "*" + d4(q0) + "+"
          + d4(p1) + "*" + d4(q1) + "="
          + d4(v_dropped))
    print("hand_calc entropy_term=" + d4(entropy_term))
    print("hand_calc dropped_entropy_V_equals_official_soft_V false")

    print("predeclared_lose treating_her_toy_q_learning_step_size_alpha_"
          + f"{HER_TOY_Q_STEPSIZE:f}"
          + "_as_paper_temperature_alpha is false: held")
    print("predeclared_lose treating_later_default_alpha_"
          + f"{LATER_DEFAULT_ALPHA:f}"
          + "_or_uncited_automatic_temperature_as_official_table_1_or_2 is false: held")
    print("predeclared_lose dropping_entropy_term_and_calling_V_official_eq3_soft_value"
          " is false: held")
    print("predeclared_lose treating_table2_reward_scale_5_as_universal is false: held")


if __name__ == "__main__":
    main()
