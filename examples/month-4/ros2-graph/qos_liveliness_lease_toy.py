#!/usr/bin/env python3
"""ROS 2 QoS Liveliness and lease-duration compatibility (official Jazzy tables).

Synthetic, stdlib only. A discrete-event stand-in for publisher/subscription
connection and lease assertion; it is not an rmw / DDS / rclpy implementation
and makes no claim about bit-exact middleware behaviour. Not the Deadline /
Lifespan timing experiment earlier on this page (that toy does not model
liveliness), not reliability / durability mismatch, not composition, and not
executors. Real `ros2 topic` / rclpy liveliness event callbacks: 本页未运行.
ROS 2 Jazzy "Quality of Service settings" definitions are 以原文为准:
  Automatic: the system will consider all of the node's publishers to be alive
             for another "lease duration" when any one of its publishers has
             published a message.
  Manual by topic: the system will consider the publisher to be alive for
             another "lease duration" if it manually asserts that it is still
             alive (via a call to the publisher API).
  Default profile liveliness: "system default". Deadline, lifespan, and lease
             durations are also all set to "default".
  Compatibility of liveliness: Automatic→Manual by topic is No; the other three
             Automatic/Manual-by-topic pairs are Yes.
  Compatibility of lease duration: same request-vs-offered duration table as
             deadline (Default→x No; x→y with y<x No; …). That duration rule is
             already taught for lease at the Deadline section; this toy prints
             the official table rows and confirms them, it does not rediscover
             the rule.
  Liveliness lost: the publisher has failed to indicate its liveliness within
             the lease duration.
  Liveliness changed: the subscription has noticed that one or more publishers
             on the subscribed topic has failed to indicate their liveliness
             within the lease duration.

Arms (written before the first run):
  A_official          applies the official liveliness Yes/No matrix and the
                      official lease-duration table before any delivery.
  B_ignore_policy     treats every liveliness policy pair as Yes (a "duration
                      only" mindset). Pre-declared lose: under Automatic
                      publisher + Manual by topic subscription it still
                      connects and delivers, against the official No.
  C_default_lease_ok  treats Default lease offer + set request as compatible.
                      Pre-declared lose: confirms the already-taught Default→x
                      No row against the official lease-duration table.

Regimes (written before the first run):
  auto_vs_manual_sub     pub Automatic, sub Manual by topic, lease both 20 ms.
                         A refuses; B wrongly delivers (policy lose).
  lease_default_offer    pub lease Default, sub lease 20 ms, both Automatic.
                         A refuses; C wrongly delivers (Default→x lose).
  matching_auto          both Automatic, lease both 20 ms. A/B/C all connect.
  manual_assert_gap      both Manual by topic, lease 20 ms; publisher stops
                         asserting after tick 30. A records liveliness lost /
                         changed; connected arms see the gap.

Five seeds share a deterministic assert/publish schedule per regime (common
random numbers only where a schedule draw exists; matrix Yes/No is seed-free).
No integration step: integer-millisecond event times, no plant.
"""
from __future__ import annotations

import math

SEEDS = (0, 1, 2, 3, 4)
MS = 1  # times are already in integer milliseconds
LEASE_X = 20  # ms; arbitrary valid duration x in the official table
LEASE_Y_GT = 30  # y > x
LEASE_Y_LT = 10  # y < x
HORIZON = 80  # ticks
ASSERT_PERIOD = 10  # publisher asserts / publishes every 10 ms when alive
STOP_ASSERT_AT = 30  # manual_assert_gap stops asserting after this tick

AUTO = "Automatic"
MANUAL = "Manual by topic"
DEFAULT = "Default"
SYS_DEFAULT = "system default"

# Official Compatibility of liveliness QoS policies (Publisher, Subscription, Compatible).
LIVELINESS_MATRIX = (
    (AUTO, AUTO, True),
    (AUTO, MANUAL, False),
    (MANUAL, AUTO, True),
    (MANUAL, MANUAL, True),
)

# Official Compatibility of lease duration QoS policies (same shape as deadline).
# Assume x and y are arbitrary valid duration values.
LEASE_MATRIX = (
    (DEFAULT, DEFAULT, True),
    (DEFAULT, "x", False),
    ("x", DEFAULT, True),
    ("x", "x", True),
    ("x", "y (where y > x)", True),
    ("x", "y (where y < x)", False),
)


def liveliness_compatible(offered: str, requested: str) -> bool:
    for o, r, ok in LIVELINESS_MATRIX:
        if o == offered and r == requested:
            return ok
    raise ValueError(f"unknown liveliness pair {offered!r}/{requested!r}")


def lease_compatible(offered, requested) -> bool:
    """Official lease-duration table on Default / numeric durations."""
    if offered == DEFAULT and requested == DEFAULT:
        return True
    if offered == DEFAULT and requested != DEFAULT:
        return False
    if offered != DEFAULT and requested == DEFAULT:
        return True
    # both set: connect iff requested >= offered
    return int(requested) >= int(offered)


def mean_sd(xs):
    if all(x == xs[0] for x in xs):
        return float(xs[0]), 0.0
    mu = sum(xs) / len(xs)
    return mu, math.sqrt(sum((x - mu) ** 2 for x in xs) / (len(xs) - 1))


def fmt4(x: float) -> str:
    return f"{x:.4f}"


def paired_label(diff_mean: float, diff_sd: float, signs: list[int]) -> str:
    if abs(diff_mean) < 1e-9 and diff_sd < 1e-9:
        return "tie: identical on every seed"
    if abs(diff_mean) <= diff_sd:
        return "near-tie / small gap, within seed noise"
    same = all(s == signs[0] for s in signs) and signs[0] != 0
    kind = "clear gap, not a tie (|m| > sd)"
    if same:
        return f"{kind}; same sign on all {len(signs)} seeds"
    return kind


def run_arm(arm: str, regime: str, seed: int):
    """Return metrics dict for one (arm, regime, seed)."""
    # Policy offered/requested per regime (seed-free).
    if regime == "auto_vs_manual_sub":
        live_o, live_r = AUTO, MANUAL
        lease_o, lease_r = LEASE_X, LEASE_X
    elif regime == "lease_default_offer":
        live_o, live_r = AUTO, AUTO
        lease_o, lease_r = DEFAULT, LEASE_X
    elif regime == "matching_auto":
        live_o, live_r = AUTO, AUTO
        lease_o, lease_r = LEASE_X, LEASE_X
    elif regime == "manual_assert_gap":
        live_o, live_r = MANUAL, MANUAL
        lease_o, lease_r = LEASE_X, LEASE_X
    else:
        raise ValueError(regime)

    # Connection decision.
    live_ok = liveliness_compatible(live_o, live_r)
    lease_ok = lease_compatible(lease_o, lease_r)
    if arm == "A_official":
        connected = live_ok and lease_ok
    elif arm == "B_ignore_policy":
        # duration-only mindset: ignore Automatic vs Manual by topic
        connected = lease_ok
    elif arm == "C_default_lease_ok":
        # wrongly treat Default offer + set request as compatible
        if lease_o == DEFAULT and lease_r != DEFAULT:
            lease_ok_wrong = True
        else:
            lease_ok_wrong = lease_ok
        connected = live_ok and lease_ok_wrong
    else:
        raise ValueError(arm)

    deliveries = 0
    lost_events = 0
    changed_events = 0
    last_assert = None
    alive = False

    # Deterministic schedule; seed only shifts the first assert phase by 0..4 ms.
    phase = seed % 5
    assert_ticks = []
    for t in range(phase, HORIZON, ASSERT_PERIOD):
        if regime == "manual_assert_gap" and t >= STOP_ASSERT_AT:
            break
        assert_ticks.append(t)

    if not connected:
        return {
            "connected": 0.0,
            "deliveries": 0.0,
            "lost_events": 0.0,
            "changed_events": 0.0,
            "wrong_delivery": 0.0,
        }

    alive = False
    last_assert = None
    for t in range(HORIZON):
        if t in assert_ticks:
            last_assert = t
            alive = True
            deliveries += 1
        # lease check at every tick after an assert has happened
        if last_assert is not None and lease_o != DEFAULT:
            if t - last_assert > int(lease_o if lease_o != DEFAULT else LEASE_X):
                if alive:
                    lost_events += 1
                    changed_events += 1
                    alive = False
        elif last_assert is not None and lease_o == DEFAULT:
            # Default lease: middleware usually infinite; no loss in this stand-in
            pass

    # After stop-assert, drain the lease once more at the end if still marked alive
    if (
        regime == "manual_assert_gap"
        and last_assert is not None
        and alive
        and (HORIZON - 1 - last_assert) > LEASE_X
    ):
        # already counted inside the loop when crossing the lease bound
        pass

    official_should_connect = live_ok and lease_ok
    wrong_delivery = 0.0
    if (not official_should_connect) and deliveries > 0:
        wrong_delivery = float(deliveries)

    return {
        "connected": 1.0,
        "deliveries": float(deliveries),
        "lost_events": float(lost_events),
        "changed_events": float(changed_events),
        "wrong_delivery": wrong_delivery,
    }


def print_contracts():
    print("Official ROS 2 Jazzy QoS Liveliness / lease-duration contracts (RST typography)")
    print(f"default liveliness policy = {SYS_DEFAULT}")
    print("default deadline / lifespan / lease duration = default (usually infinitely long)")
    print(f"hand_calc 手算 LEASE_X = {LEASE_X}.0000 ms (arbitrary valid duration x)")
    print(f"hand_calc 手算 LEASE_Y_GT = {LEASE_Y_GT}.0000 ms (y > x)")
    print(f"hand_calc 手算 LEASE_Y_LT = {LEASE_Y_LT}.0000 ms (y < x)")
    print(f"hand_calc 手算 HORIZON = {HORIZON}.0000 ticks")
    print(f"hand_calc 手算 ASSERT_PERIOD = {ASSERT_PERIOD}.0000 ms")
    print(f"hand_calc 手算 STOP_ASSERT_AT = {STOP_ASSERT_AT}.0000 (manual_assert_gap)")
    print("Liveliness Automatic: any one publisher on the node publishing renews lease for all of that node's publishers")
    print("Liveliness Manual by topic: publisher must manually assert liveliness via the publisher API")
    print("Compatibility of liveliness QoS policies:")
    print("  Publisher | Subscription | Compatible")
    for o, r, ok in LIVELINESS_MATRIX:
        print(f"  {o} | {r} | {'Yes' if ok else 'No'}")
    print("Compatibility of lease duration QoS policies (official table rows; duration rule already taught for lease):")
    print("  Publisher | Subscription | Compatible")
    for o, r, ok in LEASE_MATRIX:
        print(f"  {o} | {r} | {'Yes' if ok else 'No'}")
    # Confirm numeric evaluations of the lease table against LEASE_X / Y
    print("lease table numeric checks (confirm already-taught request-vs-offered rule):")
    checks = [
        (DEFAULT, DEFAULT, True),
        (DEFAULT, LEASE_X, False),
        (LEASE_X, DEFAULT, True),
        (LEASE_X, LEASE_X, True),
        (LEASE_X, LEASE_Y_GT, True),
        (LEASE_X, LEASE_Y_LT, False),
    ]
    for o, r, expect in checks:
        got = lease_compatible(o, r)
        print(
            f"  offered {o} / requested {r} -> {got} (official {'Yes' if expect else 'No'})"
        )
        if got != expect:
            raise AssertionError(f"lease table mismatch {o}/{r}")
    print("Liveliness lost: The publisher has failed to indicate its liveliness within the lease duration.")
    print(
        "Liveliness changed: The subscription has noticed that one or more publishers "
        "on the subscribed topic has failed to indicate their liveliness within the lease duration."
    )
    print("Assumptions: synthetic stdlib stand-in; not rmw / DDS / rclpy; no integration step")
    print("Cross-ref: Deadline/Lifespan section already states the lease duration request-vs-offered rule (including Default offer + set request -> No)")
    print("Real ros2 / rclpy liveliness event callbacks: 本页未运行")
    print("Statements 以原文为准")
    print("Regimes and arms were written before the first run")
    print(f"seeds={','.join(str(s) for s in SEEDS)}")


def main():
    print_contracts()
    arms = ("A_official", "B_ignore_policy", "C_default_lease_ok")
    regimes = (
        "auto_vs_manual_sub",
        "lease_default_offer",
        "matching_auto",
        "manual_assert_gap",
    )
    metrics = ("connected", "deliveries", "lost_events", "changed_events", "wrong_delivery")

    # Pre-declared expectations (keep after first run).
    print("Pre-declared expectations (written before the first run):")
    print("  auto_vs_manual_sub: A connected=0; B wrong_delivery > 0 (policy lose); C connected=0")
    print("  lease_default_offer: A connected=0; C wrong_delivery > 0 (Default->x lose, confirming L1040 rule); B connected=0")
    print("  matching_auto: A/B/C exact-tie on deliveries")
    print("  manual_assert_gap: A lost_events >= 1 and changed_events >= 1; B matches A (both Manual by topic Yes)")

    results = {
        regime: {arm: {m: [] for m in metrics} for arm in arms} for regime in regimes
    }
    for regime in regimes:
        for seed in SEEDS:
            for arm in arms:
                out = run_arm(arm, regime, seed)
                for m in metrics:
                    results[regime][arm][m].append(out[m])

    for regime in regimes:
        print(f"regime {regime}:")
        for arm in arms:
            parts = []
            for m in metrics:
                mu, sd = mean_sd(results[regime][arm][m])
                parts.append(f"{m} {fmt4(mu)}+-{fmt4(sd)}")
            print(f"  {arm}: " + "; ".join(parts))
        # paired B-A and C-A on wrong_delivery / deliveries
        for other in ("B_ignore_policy", "C_default_lease_ok"):
            for m in ("wrong_delivery", "deliveries", "connected", "lost_events"):
                diffs = [
                    results[regime][other][m][i] - results[regime]["A_official"][m][i]
                    for i in range(len(SEEDS))
                ]
                mu, sd = mean_sd(diffs)
                signs = [0 if abs(d) < 1e-9 else (1 if d > 0 else -1) for d in diffs]
                print(
                    f"  paired {other}-A_official {m}: {fmt4(mu)}+-{fmt4(sd)}: "
                    f"{paired_label(mu, sd, signs)}"
                )

    # Explicit lose disclosures
    print("Declared loses:")
    b_wrong = mean_sd(results["auto_vs_manual_sub"]["B_ignore_policy"]["wrong_delivery"])[0]
    c_wrong = mean_sd(results["lease_default_offer"]["C_default_lease_ok"]["wrong_delivery"])[0]
    a_lost = mean_sd(results["manual_assert_gap"]["A_official"]["lost_events"])[0]
    print(
        f"  B_ignore_policy loses on auto_vs_manual_sub wrong_delivery "
        f"{fmt4(b_wrong)} (official Automatic->Manual by topic No)"
    )
    print(
        f"  C_default_lease_ok loses on lease_default_offer wrong_delivery "
        f"{fmt4(c_wrong)} (official Default->x No; confirms already-taught lease duration rule)"
    )
    print(
        f"  A_official manual_assert_gap lost_events {fmt4(a_lost)} "
        f"(Liveliness lost / Liveliness changed after assert gap > lease)"
    )
    print("No winner declared")
    print("no integration step: integer-millisecond event times, no plant, no step-size criterion")
    print("code_change_after_first_run: comment-only")
    print("official_first_run 2026-12-07 19:18:19 Asia/Shanghai")


if __name__ == "__main__":
    main()
