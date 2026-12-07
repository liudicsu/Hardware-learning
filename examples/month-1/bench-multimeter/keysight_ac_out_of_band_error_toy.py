#!/usr/bin/env python3
"""Official Keysight AN 5988-5513 Table 1 out-of-band crest-factor errors.

stdlib only. Synthetic CPU toy: prints official Table 1 cells, the displayed
crest-factor identity, f1 = 1/t_p and f1 = (CF^2)(prf), the official CF=3 /
111 us / 1000 Hz worked example, the CF<=10 / 300 kHz / 10 kHz validity note,
and sibling Table 2 input-resistance rows. Not a real Keysight 34461A /
Truevolt bench run. Official figures 以原文为准. Real DMM: 本页未运行.

Already-taught AC-coupled vs AC+DC true-RMS (with Fluke) and the synthetic
true_rms_vs_average_responding_toy (CF_CAP=3.0, duty 0.0625 crest factor 4,
FS=10000) are declared toy / already-taught parameters, not Keysight Table 1
lookups or the official current-bandwidth validity limit. Do not present them
as these leftover contracts.

Arms (declared before the first run; keep the lose):
  A_table1_lookup : official Table 1 cell at (waveform, prf)
  B_crest_only    : treats crest factor alone as enough (ignores prf) — loses
  C_cf_gt_10      : applies a Table 1-style lookup at CF > 10 — outside validity
"""

from __future__ import annotations

WORK_PLAN = "30+30+40+50+30=180"

# Official first-run stamp (Asia/Shanghai). Do not retune after this run.
FIRST_RUN = "2026-12-07 13:07:48 Asia/Shanghai"

# 手算 labels (comment-only after first run; stdout unchanged):
#   prf = 1/(CF² × t_p) at CF=3, t_p=111 μs → follow official 1000 Hz
#   f1 = (CF²)(prf) = 9 × 1000 = 9000 Hz
#   Table 1 CF=3 @ 1000 → cell -0.18%; CF=5 @ 2000 → -0.88%; square @ 10000 → -0.68%

# Official displayed crest-factor identity (rendered p.5 equality).
# House CF ≈ 1/√d is a disclosed stand-in only; not official print.
CF_IDENTITY = "CF = 1/√d = 1/√(t_p/T) = 1/√(prf × t_p)"
CF_PROSE_APPROX = (
    "crest factor is approximately equal to the square root of the inverse "
    "of the duty cycle"
)

# Official f1 identities. Do not teach pdftotext's CF2 artefact as official print.
F1_FROM_TP = "f1 = 1/t_p"
F1_FROM_CF_PRF = "f1 = (CF²)(prf)"

# Official Table 1. Typical error for various pulse waveforms as a function
# of input pulse frequency. Cells are tight percents (official Keysight print).
TABLE1_TITLE = (
    "Table 1. Typical error for various pulse waveforms as a function of "
    "input pulse frequency."
)
PRF_HZ = (200, 1000, 2000, 5000, 10000, 20000, 50000, 100000)
# Row key -> tuple of tight percent strings matching official cells.
TABLE1 = {
    "square": (
        "-0.02%",
        "-0.07%",
        "-0.14%",
        "-0.34%",
        "-0.68%",
        "-1.28%",
        "-3.41%",
        "-5.10%",
    ),
    "triangle": (
        "0.00%",
        "0.00%",
        "0.00%",
        "0.00%",
        "0.00%",
        "0.00%",
        "-0.04%",
        "-0.12%",
    ),
    "CF=3": (
        "-0.04%",
        "-0.18%",
        "-0.34%",
        "-0.84%",
        "-1.75%",
        "-3.07%",
        "-6.75%",
        "-21.8%",
    ),
    "CF=5": (
        "-0.09%",
        "-0.44%",
        "-0.88%",
        "-2.29%",
        "-4.94%",
        "-8.20%",
        "-32.0%",
        "-50.6%",
    ),
    "CF=10": (
        "-0.34%",
        "-1.71%",
        "-3.52%",
        "-8.34%",
        "-26.0%",
        "-45.7%",
        "-65.3%",
        "-75.4%",
    ),
}

# Official worked example (rendered p.5). Follow official prf = 1000 Hz;
# do not "correct" to exact 1/(9 × 111e-6) ≈ 1001.001 Hz.
WORKED_CF = 3
WORKED_TP_US = 111  # μs
WORKED_TP_S = 111e-6
WORKED_PRF_OFFICIAL_HZ = 1000
WORKED_CELL = "-0.18%"  # Table 1 CF=3 @ 1000 Hz
WORKED_PROSE_ADDITIONAL = "0.18%"  # prose "0.18% additional error" (tight)
# House-spaced stand-in for the same magnitude when not quoting official print.
WORKED_HOUSE_MAG = "0.18 %"

# Validity note (rendered p.5).
VALIDITY = (
    "specs valid for CF ≤ 10 when insignificant energy above 300 kHz "
    "(voltage) or 10 kHz (current); not specified for CF > 10 or significant "
    "out-of-band content"
)

# Official Table 2 input-resistance rows (rendered p.6). Cells use a W-like
# ohm glyph (1 MW, 850 kW, …); meaning is ohm, not watt. House MΩ/kΩ below
# are disclosed stand-ins.
TABLE2_TITLE = "Table 2. Input resistance"
TABLE2_RENDERED = (
    ("100 Hz", "1 MW", "1 MΩ"),
    ("1 kHz", "850 kW", "850 kΩ"),
    ("10 kHz", "160 kW", "160 kΩ"),
    ("100 kHz", "16 kW", "16 kΩ"),
)

# Low-frequency Error(%) formula on the same page prints 1MΩ (typographic ohm).
AC_LOADING_LOW_F = "Error(%) = -100 × Rs / (Rs + 1MΩ)"


def table1_lookup(row: str, prf_hz: int) -> str:
    """Official Table 1 cell at (row, prf). Raises if prf is not a table column."""
    idx = PRF_HZ.index(prf_hz)
    return TABLE1[row][idx]


def pct_to_float(cell: str) -> float:
    """Parse a tight official percent cell to a float (ASCII minus)."""
    return float(cell.replace("%", ""))


def main() -> None:
    print(f"work_plan {WORK_PLAN}")
    print(f"official_first_run {FIRST_RUN}")
    print(
        "paper_figures: official Keysight AN 5988-5513 Table 1 / f1 / worked "
        "example / CF–bandwidth validity / Table 2 are application-note "
        "figures, not a real Keysight 34461A / Truevolt bench run"
    )
    print(
        "already_taught_not_new: AC-coupled vs AC+DC true-RMS (keysight-ac-errors "
        "+ Fluke) and true_rms_vs_average_responding_toy "
        "(CF_CAP=3.0, duty 0.0625 crest factor 4, FS=10000) are not these "
        "Table 1 leftover contracts"
    )
    print(f"official_displayed_CF_identity: {CF_IDENTITY}")
    print(f"official_surrounding_prose: {CF_PROSE_APPROX}")
    print("house_stand_in_only: CF ≈ 1/√d (disclosed stand-in, not official print)")
    print(f"official_f1: {F1_FROM_TP}; {F1_FROM_CF_PRF}")
    print("do_not_teach: pdftotext artefact f1=(CF2)(prf) as official print")
    print()
    print(f"official_table1 title: {TABLE1_TITLE}")
    print("official_table1 header: prf | square wave | triangle | CF=3 | CF=5 | CF=10")
    for i, prf in enumerate(PRF_HZ):
        print(
            f"official_table1 row prf={prf}: "
            f"{TABLE1['square'][i]} | {TABLE1['triangle'][i]} | "
            f"{TABLE1['CF=3'][i]} | {TABLE1['CF=5'][i]} | {TABLE1['CF=10'][i]}"
        )
    print(
        "house_percent_stand_in: prose may space the percent sign (0.18 %) only "
        "as a disclosed stand-in; do not present a house-spaced percent as "
        "official Keysight print"
    )
    print()
    # Worked example hand calcs (手算 labels).
    exact_prf = 1.0 / (WORKED_CF ** 2 * WORKED_TP_S)
    f1_from_tp = 1.0 / WORKED_TP_S
    f1_from_cf_prf = (WORKED_CF ** 2) * WORKED_PRF_OFFICIAL_HZ
    cell = table1_lookup("CF=3", WORKED_PRF_OFFICIAL_HZ)
    assert cell == WORKED_CELL
    print(
        f"hand_calc 手算 worked_example: CF={WORKED_CF}, t_p={WORKED_TP_US} μs, "
        f"prf = 1/(CF² × t_p) = 1/({WORKED_CF ** 2} × {WORKED_TP_US}e-6) = "
        f"{exact_prf:.6f} Hz ≈ {exact_prf:.3f} Hz; follow official "
        f"prf = {WORKED_PRF_OFFICIAL_HZ} Hz (do not correct the note)"
    )
    print(
        f"hand_calc 手算 f1 = (CF²)(prf) = ({WORKED_CF ** 2})"
        f"({WORKED_PRF_OFFICIAL_HZ}) = {f1_from_cf_prf:.0f} Hz; "
        f"f1 = 1/t_p = 1/({WORKED_TP_US}e-6) = {f1_from_tp:.6f} Hz"
    )
    print(
        f"hand_calc 手算 Table1 CF=3 @ prf={WORKED_PRF_OFFICIAL_HZ}: "
        f"cell {cell}; prose additional error {WORKED_PROSE_ADDITIONAL}; "
        f"sign disclosed: negative cell = reading low / magnitude "
        f"{WORKED_HOUSE_MAG} (house-spaced stand-in)"
    )
    # At least one other Table 1 cell check.
    other_cell = table1_lookup("CF=5", 2000)
    print(
        f"hand_calc 手算 Table1 CF=5 @ prf=2000: cell {other_cell} "
        f"(other-cell check; not the worked example)"
    )
    other2 = table1_lookup("square", 10000)
    print(
        f"hand_calc 手算 Table1 square @ prf=10000: cell {other2} "
        f"(other-cell check)"
    )
    print(f"official_validity: {VALIDITY}")
    print()
    print(f"official_table2 title: {TABLE2_TITLE}")
    print(
        "official_table2 note: rendered cells use a W-like ohm glyph "
        "(1 MW, 850 kW, 160 kW, 16 kW); meaning is ohm, not watt; "
        "house MΩ/kΩ are disclosed stand-ins; low-frequency Error(%) "
        "formula on the same page prints 1MΩ"
    )
    for freq, rendered, house in TABLE2_RENDERED:
        print(
            f"official_table2 row: {freq} → rendered {rendered} "
            f"(house stand-in {house})"
        )
    print(f"official_ac_loading_low_f: {AC_LOADING_LOW_F}")
    print()
    # Pre-declared lose arms (written before the first run; keep).
    print(
        "Arm B lose mode, declared before the first run: treat crest factor "
        "alone as sufficient to read out-of-band error (no prf) — loses to "
        "the official Table 1 lookup / f1=(CF²)(prf) path"
    )
    print(
        "Arm C lose mode, declared before the first run: apply Table 1 at "
        "CF > 10 — disclosed as outside the official validity note "
        "(CF ≤ 10 / 300 kHz V / 10 kHz I)"
    )
    # Worked-example regime: A vs B.
    a_err = pct_to_float(cell)  # -0.18
    # Crest-only: pick the CF=3 cell at the lowest tabulated prf (200 Hz),
    # ignoring the actual prf — declared wrong path.
    b_err = pct_to_float(table1_lookup("CF=3", 200))  # -0.04
    print(
        f"regime worked_example CF={WORKED_CF} prf={WORKED_PRF_OFFICIAL_HZ}: "
        f"A_table1_lookup error_pct={a_err:.2f} "
        f"(cell {cell}); "
        f"B_crest_only error_pct={b_err:.2f} "
        f"(CF=3 @ prf=200 cell, prf ignored)"
    )
    print(
        f"paired A-B error_pct: {a_err - b_err:+.2f} "
        f"(B loses: crest factor alone is not enough; official note)"
    )
    # Same CF=3 at a different prf shows crest-only cannot track Table 1.
    a_hi = pct_to_float(table1_lookup("CF=3", 100000))  # -21.8
    print(
        f"regime same_CF_high_prf CF=3 prf=100000: "
        f"A_table1_lookup error_pct={a_hi:.1f} (cell -21.8%); "
        f"B_crest_only still error_pct={b_err:.2f} (unchanged, prf ignored)"
    )
    print(
        f"paired A-B error_pct at prf=100000: {a_hi - b_err:+.2f} "
        f"(B loses harder; crest-only cannot track Table 1 across prf)"
    )
    # CF > 10 validity arm.
    print(
        "regime cf_gt_10: CF=20 requested; Table 1 has no CF=20 row; "
        "C_cf_gt_10 is outside official validity (CF ≤ 10); "
        "no Table 1 cell is applied"
    )
    print(
        "C_cf_gt_10 disclosure: DMM performance is not specified for CF > 10, "
        "or when significant out-of-band signal content is present"
    )
    print(
        "Truevolt_context_only: Truevolt Series note that crest-factor "
        "derating tables are unnecessary for its algorithm is cross-referenced "
        "as context, not a second headline contract"
    )
    print("code_change_after_first_run: comment-only")
    print("以原文为准")
    print("本页未运行")


if __name__ == "__main__":
    main()
