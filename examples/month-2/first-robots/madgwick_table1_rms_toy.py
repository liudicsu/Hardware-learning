#!/usr/bin/env python3
"""Official Madgwick 2010 Table 1 static / dynamic RMS cells and §5.2 framing.

stdlib only. No real IMU, no optical reference, no manufacturer Kalman unit.
Official Table 1 cells (Kalman / Proposed MARG / Proposed IMU, including IMU
psi N/A), the official < 5°/s / ≥ 5°/s threshold, and the labelled
0.789 - 0.594 = 0.195 hand calculation are report figures, not a sensor run.
Already-taught beta = 0.033 / 0.041, eqs 42-44, summary < 0.6° / < 0.8°, and
the synthetic madgwick_vs_complementary_balancer_toy are not presented as new
and are not these Table 1 cells.
本页未运行. 以报告为准.
"""

from __future__ import annotations

WORK_PLAN = "30+30+40+50+30=180"

# Official first-run stamp (Asia/Shanghai). Do not retune after this run.
FIRST_RUN = "2026-12-05 05:30:41 Asia/Shanghai"

# Official Table 1 (rendered p. 21). Caption has a colon after Table 1; no trailing period.
TABLE1_CAPTION = (
    "Table 1: Static and dynamic RMS error of Kalman-based algorithm and "
    "proposed filter IMU and MARG implementations"
)
# Headers left -> right: Euler parameter | Kalman-based | Proposed (MARG) | Proposed (IMU)
TABLE1_HEADER = (
    "Euler parameter | Kalman-based algorithm | Proposed filter (MARG) | "
    "Proposed filter (IMU)"
)
# Degree sign U+00B0 as rendered. Do not teach text-layer U+25E6.
DEG = "\u00b0"
TABLE1_ROWS = (
    (f"RMS[φε] static", f"0.789{DEG}", f"0.581{DEG}", f"0.594{DEG}"),
    (f"RMS[φε] dynamic", f"0.769{DEG}", f"0.625{DEG}", f"0.623{DEG}"),
    (f"RMS[θε] static", f"0.819{DEG}", f"0.502{DEG}", f"0.497{DEG}"),
    (f"RMS[θε] dynamic", f"0.847{DEG}", f"0.668{DEG}", f"0.668{DEG}"),
    (f"RMS[ψε] static", f"1.150{DEG}", f"1.073{DEG}", "N/A"),
    (f"RMS[ψε] dynamic", f"1.344{DEG}", f"1.110{DEG}", "N/A"),
)

# Official §5.2 threshold, tight rendered form (no space between ° and /s).
THRESHOLD = f"< 5{DEG}/s static; ≥ 5{DEG}/s dynamic"

# Labelled hand calculation: Kalman-based minus Proposed filter (IMU), RMS[φε] static.
# ASCII minus in this printout; lesson prose may use U+2212.
HAND_CALC = f"0.789{DEG} - 0.594{DEG} = 0.195{DEG}"


def main() -> None:
    print(f"work_plan {WORK_PLAN}")
    print(f"official_first_run {FIRST_RUN}")
    print(
        "paper_figures: official Table 1 static / dynamic RMS cells and "
        "official §5.2 framing are report figures, not a real IMU / optical "
        "reference / manufacturer Kalman reproduction"
    )
    print(
        "already_taught_not_new: beta = 0.033 / 0.041, eqs 42-44, summary "
        f"< 0.6{DEG} static / < 0.8{DEG} dynamic, and the synthetic "
        "madgwick_vs_complementary_balancer_toy"
    )
    print(
        "summary_bounds_not_table1: already-taught summary "
        f"< 0.6{DEG} / < 0.8{DEG} are not Table 1 cells and must not replace "
        "the cells"
    )
    print()
    print(f"official_table1 caption: {TABLE1_CAPTION}")
    print(f"official_table1 header: {TABLE1_HEADER}")
    for name, kalman, marg, imu in TABLE1_ROWS:
        print(f"official_table1 row: {name} | {kalman} | {marg} | {imu}")
    print()
    print(f"official_section_5_2_threshold: {THRESHOLD}")
    print(
        "official_section_5_2_mean: Each value, represents the mean of all "
        "8 experiments.; IMU psi N/A because the filter cannot, nor is "
        "intended to, compensate for an accumulating error in that parameter"
    )
    print(
        "official_manufacturer_framing: The manufacturer of orientation "
        "sensor specify ...; These values do not conform with those listed "
        "in table 1."
    )
    print(
        f"hand_calc 手算: {HAND_CALC} (Kalman-based minus Proposed filter "
        "(IMU), RMS[φε] static); ASCII minus in this printout"
    )
    print("code_change_after_first_run: None")
    print("以报告为准")
    print("本页未运行")


if __name__ == "__main__":
    main()
