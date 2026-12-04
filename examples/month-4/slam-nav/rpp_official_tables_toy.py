#!/usr/bin/env python3
"""Official Macenski et al. Table 1 / Table 2 cells and official §5 result prose.

stdlib only. No Tiago, no Turtlebot3, no Nav2 paper-table run.
Official Table 1 Blind Turning cells, official Table 2 confined-corridor
cells, the official path-tracking 0.03m / 0.10m / 0.19m line, and the
labelled 0.24 - 0.16 = 0.08 (= official 8cm) hand calculation are paper
figures, not a robot or simulator run.
Already-taught κ / curvature and proximity heuristic ideas, the
max-vs-min disclosure, and the synthetic RPP-vs-DWA comparison are not
presented as new and are not these tables.
本页未运行. 以论文为准.
"""

from __future__ import annotations

WORK_PLAN = "30+30+40+50+30=180"

# Official first-run stamp (Asia/Shanghai). Do not retune after this run.
FIRST_RUN = "2026-12-05 02:39:12 Asia/Shanghai"

# Official Table 1 (rendered p. 8). Caption has no colon after 1.
TABLE1_CAPTION = "Table 1 Result of the Blind Turning Experiment."
TABLE1_HEADER = "PP | APP | RPP"
TABLE1_ROW = ("Avg Stopped Distance (m)", "0.15", "0.16", "0.24")

# Official Table 2 (rendered p. 8). Caption uses lowercase confined.
TABLE2_CAPTION = "Table 2 Result of the confined corridor experiment."
TABLE2_HEADER = "PP | APP | RPP"
TABLE2_ROWS = (
    ("Time (s)", "13.0", "12.7", "13.3"),
    ("Distance (m)", "9.04", "9.54", "9.63"),
    ("Collisions", "0", "0", "0"),
    ("Average Speed (m/s)", "0.679", "0.736", "0.682"),
    ("Average Distance Obstacle (m)", "0.662", "0.681", "0.683"),
    ("Average Distance to Path (m)", "0.100", "0.059", "0.052"),
)

# Official path-tracking prose (rendered p. 7), tight units.
PATH_TRACKING = "mean tracking error RPP 0.03m / APP 0.10m / PP 0.19m"

# Official Blind Turning prose numbers.
OFFICIAL_33 = "33%"
OFFICIAL_8CM = "8cm"
# Labelled hand calculation matching official 8cm. ASCII minus in the toy.
HAND_CALC = "0.24 - 0.16 = 0.08"


def main() -> None:
    print(f"work_plan {WORK_PLAN}")
    print(f"official_first_run {FIRST_RUN}")
    print(
        "paper_figures: official Table 1 / Table 2 cells and official "
        "path-tracking / Blind Turning / corridor result prose are paper "
        "figures, not a Tiago / Turtlebot3 / Nav2 reproduction"
    )
    print(
        "already_taught_not_new: official Eq. 3 curvature in house form, "
        "curvature/proximity heuristic ideas, the max-vs-min disclosure, "
        "and the synthetic RPP-vs-DWA comparison"
    )
    print(
        "setup_not_second_unit: official p.6 tight 0.8m/s / 0.2m/s² / "
        "3.2rad/s² / 0.25m / 1.2m / 1.0s may frame §5; omega_max label "
        "is maximum angular speed with unit rad/s² as printed"
    )
    print()
    print(f"official_table1 caption: {TABLE1_CAPTION}")
    print(f"official_table1 header: {TABLE1_HEADER}")
    print(
        f"official_table1 row: {TABLE1_ROW[0]} | "
        f"{TABLE1_ROW[1]} | {TABLE1_ROW[2]} | {TABLE1_ROW[3]}"
    )
    print()
    print(f"official_table2 caption: {TABLE2_CAPTION}")
    print(f"official_table2 header: {TABLE2_HEADER}")
    for name, pp, app, rpp in TABLE2_ROWS:
        print(f"official_table2 row: {name} | {pp} | {app} | {rpp}")
    print()
    print(f"official_path_tracking: {PATH_TRACKING}")
    print(
        "official_path_tracking_setup: simulation 1.0m/s; "
        "curvature-heuristic minimum radius 1.5m; from 1.0m to 1.5m "
        "decreasing mean tracking error from 0.8m to 0.3m"
    )
    print(
        f"official_blind_turning_prose: {OFFICIAL_33} increase relative "
        f"to APP; {OFFICIAL_8CM} increase"
    )
    print(
        f"hand_calc 手算: {HAND_CALC} (= official {OFFICIAL_8CM}); "
        "ASCII minus in this printout; do not replace official 33% with "
        "the elementary 50% from 0.24 vs 0.16"
    )
    print(
        "official_corridor_prose: width 1.5 meters; obstacles roughly "
        "0.7 m; each algorithm tested five times; 14% less path tracking "
        "error than APP"
    )
    print(
        "fig6_legend_as_printed: Adaptative Pure Pursuit; prose name "
        "Adaptive Pure Pursuit; do not correct either"
    )
    print(
        "code_change_after_first_run print-only: ASCII caret m/s^2 / rad/s^2 "
        "-> superscript m/s² / rad/s²; table cells and hand calc unchanged"
    )
    print("以论文为准")
    print("本页未运行")


if __name__ == "__main__":
    main()
