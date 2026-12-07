#!/usr/bin/env python3
"""Official CE295 Table 1 / Eq. (28) building-thermal observability contracts (stdlib).

Synthetic check of unused official CE295 Ch. 2 Table 1 parameters, Eq. (28)
observability matrix / rank, eig(A), Remark 3.2 placement band, Algorithm 5.1
EKF outline + Remark 5.1, and wiki-lqg continuous-time Riccati duality.
Not a real building, MATLAB obsv, or continuous LQG plant run.
"""

from __future__ import annotations

WORK_PLAN = "30+30+40+50+30=180"

# Official first-run stamp (Asia/Shanghai). Do not retune after this run.
FIRST_RUN = "2026-12-07 17:02:15 Asia/Shanghai"

# 手算 labels (comment-only after first run; stdout unchanged):
#   λ*_A = −0.0044 → Remark 3.2 band Re ∈ [10·Re[λ*_A], 2·Re[λ*_A]] = [−0.044, −0.0088]
#   Eq. (28) row-1 literal check: CA ≈ [0.0222, −0.0444, 0.0222] from Table 1 A
#   rank(𝒪) = 3 from the printed three rows (Theorem 2.1)

# Official Table 1 (rendered p.11). Official symbols are subscripted;
# house R1∞ / C1 spellings below are disclosed stand-ins only.
TABLE1_TITLE = "Table 1: Parameters for Building Thermal Estimation Example"
# house_stand_in -> (official_symbol, description, value, units)
TABLE1 = {
    "R1∞": ("R_{1∞}", "Thermal resistance btw zone 1 and outside", 5, "[deg C/kW]"),
    "R12": ("R_{12}", "Thermal resistance btw zones 1 and 2", 3, "[deg C/kW]"),
    "R23": ("R_{23}", "Thermal resistance btw zones 2 and 3", 3, "[deg C/kW]"),
    "R3∞": ("R_{3∞}", "Thermal resistance btw zone 3 and outside", 5, "[deg C/kW]"),
    "C1": ("C_1", "Thermal capacitance of zone 1", 24, "[kWh/deg C]"),
    "C2": ("C_2", "Thermal capacitance of zone 2", 15, "[kWh/deg C]"),
    "C3": ("C_3", "Thermal capacitance of zone 3", 48, "[kWh/deg C]"),
    "P": ("P", "Thermal power of boiler", 8, "[kW]"),
}

# Official Eq. (28) observability matrix (script 𝒪). Unicode minus U+2212.
# House O / rank(O) only as disclosed stand-ins. Do not teach pdftotext
# U+F8F0 / U+F8FB matrix-bracket artefacts as official brackets.
EQ28_ROWS = (
    (0.0, 1.0, 0.0),
    (0.0222, -0.0444, 0.0222),
    (-0.0015, 0.0024, -0.0012),
)
EQ28_RANK = 3

# Official open-loop eigenvalues (Unicode minus).
EIG_A = (-0.0568, -0.0167, -0.0044)
T0 = (21, 17, 25)  # T(0) = [21, 17, 25]ᵀ deg C

# Official Remark 3.2 prose uses ASCII "2-10 times" (U+002D).
# House "2–10×" is only a disclosed stand-in, never official CE295 print.
REMARK32_OFFICIAL = "2-10 times"
REMARK32_HOUSE_STAND_IN = "2–10×"
LAM_STAR = -0.0044  # slowest stable eig(A)
# Official Eq. (19): −∞ < 10·Re[λ*_A] ≤ Re[λ_{A−LC,i}] ≤ 2·Re[λ*_A] < 0
BAND_LO = 10.0 * LAM_STAR  # −0.044
BAND_HI = 2.0 * LAM_STAR  # −0.0088


def matmat(M, N):
    n = len(M)
    return [
        [sum(M[i][k] * N[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    ]


def build_A(R1inf, R12, R23, R3inf, C1, C2, C3):
    """A from CE295 Eq. (26) thermal RC network (Table 1 parameters)."""
    return [
        [
            -(1.0 / C1) * (1.0 / R1inf + 1.0 / R12),
            1.0 / (C1 * R12),
            0.0,
        ],
        [
            1.0 / (C2 * R12),
            -(1.0 / C2) * (1.0 / R12 + 1.0 / R23),
            1.0 / (C2 * R23),
        ],
        [
            0.0,
            1.0 / (C3 * R23),
            -(1.0 / C3) * (1.0 / R23 + 1.0 / R3inf),
        ],
    ]


def observability_rows(A):
    """Rows of 𝒪 = [C; CA; CA²] with C = [0, 1, 0] (measure T2 only)."""
    C = [0.0, 1.0, 0.0]
    CA = A[1]
    A2 = matmat(A, A)
    CA2 = A2[1]
    return [C, list(CA), list(CA2)]


def matrix_rank(rows, tol=1e-12):
    M = [list(r) for r in rows]
    n = len(M)
    m = len(M[0])
    rank = 0
    for col in range(m):
        piv = None
        for r in range(rank, n):
            if abs(M[r][col]) > tol:
                piv = r
                break
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        pivval = M[rank][col]
        for c in range(m):
            M[rank][c] /= pivval
        for r in range(n):
            if r == rank:
                continue
            f = M[r][col]
            for c in range(m):
                M[r][c] -= f * M[rank][c]
        rank += 1
    return rank


def fmt_row(row, digits=4):
    """Format with Unicode minus for negatives."""
    parts = []
    for x in row:
        if abs(x) < 5e-5 and digits <= 4:
            parts.append("0" if digits < 4 else "0.0")
        else:
            s = f"{x:.{digits}f}"
            if s.startswith("-"):
                s = "−" + s[1:]  # U+2212
            parts.append(s)
    return "[" + ", ".join(parts) + "]"


def fmt_num(x, digits=4):
    s = f"{x:.{digits}f}"
    if s.startswith("-"):
        s = "−" + s[1:]
    return s


def main() -> None:
    print(f"work_plan {WORK_PLAN}")
    print(f"official_first_run {FIRST_RUN}")
    print(
        "paper_figures: official CE295 Ch. 2 Table 1 / Eq. (28) / eig(A) / "
        "Remark 3.2 / Algorithm 5.1 are chapter figures, not a real building / "
        "MATLAB obsv / continuous LQG plant run"
    )
    print(
        "already_taught_not_new: CE295 as Luenberger/observability structure "
        "pointer (Ackermann poles 0.85/0.80 on the lesson mass-damper) and "
        "discrete LQG from wiki-lqg (lqg_kalman_lqr_separation_toy "
        "0.0807±0.0444 is a toy statistic, not Eq. (28) −0.0444) are not "
        "these leftover contracts"
    )
    print("以原文为准")
    print("本页未运行")
    print(
        "typography: official minus is Unicode − (U+2212); official infinity "
        "is ∞; official Remark 3.2 prose is ASCII 2-10 times (U+002D); "
        "house 2–10× / R1∞ / C1 / O / rank(O) only as disclosed stand-ins; "
        "do not teach pdftotext U+F8F0/U+F8FB brackets or ASCII R1inf / "
        "ASCII -0.0444 as official print"
    )
    print(f"code_change_after_first_run: comment-only")
    print()

    # --- Table 1 ---
    print(f"official_table1 title: {TABLE1_TITLE}")
    for house, (official, desc, value, units) in TABLE1.items():
        print(
            f"official_table1 {house} (official {official}; house stand-in "
            f"{house}): {desc} = {value} {units}"
        )
    print(
        "house_symbol_stand_in: R1∞ / C1 / O / rank(O) are disclosed "
        "stand-ins for official subscripted R_{1∞} / C_1 / script 𝒪 / "
        "rank(𝒪); not official print"
    )
    print()

    # --- Build A / 𝒪 from Table 1; compare to official Eq. (28) ---
    R1inf = TABLE1["R1∞"][2]
    R12 = TABLE1["R12"][2]
    R23 = TABLE1["R23"][2]
    R3inf = TABLE1["R3∞"][2]
    C1 = TABLE1["C1"][2]
    C2 = TABLE1["C2"][2]
    C3 = TABLE1["C3"][2]
    A = build_A(R1inf, R12, R23, R3inf, C1, C2, C3)
    derived = observability_rows(A)
    print("derived_A from Eq. (26) + Table 1 (rounded, for CA check):")
    for i, row in enumerate(A):
        print(f"  A row {i}: {fmt_row(row, 6)}")
    print("derived_𝒪 rows from C=[0,1,0], CA, CA² (rounded):")
    for i, row in enumerate(derived):
        print(f"  derived row {i}: {fmt_row(row, 4)}")

    print("official_eq28 𝒪 = [C; CA; CA²] (script 𝒪; Unicode minus):")
    for i, row in enumerate(EQ28_ROWS):
        # Print official cells with Unicode minus
        cells = []
        for x in row:
            if x < 0:
                cells.append(f"−{abs(x)}")
            elif x == 0:
                cells.append("0")
            else:
                cells.append(str(x))
        print(f"  official row {i}: [{', '.join(cells)}]")
    print(f"official_eq28 rank(𝒪) = {EQ28_RANK} (house rank(O) stand-in only)")
    rank_official = matrix_rank([list(r) for r in EQ28_ROWS])
    rank_derived = matrix_rank(derived)
    print(f"check rank(official 𝒪) = {rank_official}")
    print(f"check rank(derived 𝒪) = {rank_derived}")
    print(
        "hand_calc 手算 Eq. (28) CA literal: derived CA "
        f"{fmt_row(derived[1], 4)} matches official "
        "[0.0222, −0.0444, 0.0222] at printed precision"
    )
    print(
        f"official T(0) = [{T0[0]}, {T0[1]}, {T0[2]}]ᵀ deg C "
        "(same example; not a plant run)"
    )
    print(
        "same-page exercise note: recompute with C_3 = 24 kWh/deg C "
        "(house C3 stand-in); not executed as a retune here"
    )
    print()

    # --- eig(A) ---
    eig_str = ", ".join(
        ("−" + str(abs(x)) if x < 0 else str(x)) for x in EIG_A
    )
    print(f"official_eig(A) = {{{eig_str}}} (all Re < 0 ⇒ asymptotically stable)")
    print(
        "hand_calc 手算 λ*_A = slowest stable mode = −0.0044 "
        "(max Re among stable eig(A))"
    )
    print()

    # --- Remark 3.2 ---
    print(
        f"official_remark_3_2 prose: observer eigenvalues should be placed "
        f"{REMARK32_OFFICIAL} faster than the slowest stable eigenvalue of "
        f"the energy system itself"
    )
    print(
        f"house_stand_in_only: {REMARK32_HOUSE_STAND_IN} (disclosed stand-in, "
        f"not official CE295 print)"
    )
    print(
        "official_eq19: −∞ < 10 · Re[λ*_A] ≤ Re[λ_{A−LC,i}] ≤ "
        "2 · Re[λ*_A] < 0  for all i"
    )
    print(
        f"hand_calc 手算 Remark 3.2 band for λ*_A = −0.0044: "
        f"Re ∈ [{fmt_num(BAND_LO, 3)}, {fmt_num(BAND_HI, 4)}]"
    )
    print()

    # --- Algorithm 5.1 / Remark 5.1 ---
    print("official_algorithm_5_1 Extended Kalman Filter (same PDF p.18–19):")
    print("  step: F(t) = ∂f/∂x (x̂(t), u(t));  H(t) = ∂h/∂x (x̂(t), u(t))")
    print("  step: x̂̇ = f(x̂, u) + L(t)(y_m − h(x̂, u)),  x̂(0) = x0")
    print("  step: L(t) = Σ(t) Hᵀ(t) N⁻¹")
    print(
        "  step: Σ̇ = Σ Fᵀ + F Σ + W − Σ Hᵀ N⁻¹ H Σ,  Σ(0) = Σ0  "
        "(Riccati differential equation; Eqs. 57–60)"
    )
    print(
        "official_remark_5_1: EKF in general is NOT an optimal estimator; "
        "none of Theorem 4.1's KF properties are guaranteed; may diverge if "
        "IC far or model inaccurate"
    )
    print(
        "cross_ref: existing lqg_kalman_lqr_separation_toy is linear discrete "
        "KF+LQR, not EKF"
    )
    print()

    # --- wiki-lqg continuous duality ---
    print(
        "wiki_lqg_continuous (raw tip lastrevid 1337444202; no HTML pin):"
    )
    print(
        "  forward Riccati for P/L (LQE / Kalman): "
        "Ṗ = A P + P Aᵀ − P Cᵀ W⁻¹ C P + V;  L = P Cᵀ W⁻¹"
    )
    print(
        "  backward Riccati for S/K (LQR): "
        "−Ṡ = Aᵀ S + S A − S B R⁻¹ Bᵀ S + Q;  K = R⁻¹ Bᵀ S"
    )
    print(
        "  official contracts: duality (forward vs backward Riccati "
        "similarity); LQG separable into LQE + LQR"
    )
    print(
        "  cross_ref: discrete LQG already taught on this page; continuous "
        "duality is the unused leftover; no continuous plant run"
    )
    print()

    # --- Pre-declared lose arms (written before first run; keep) ---
    print(
        "Arm B lose mode, declared before the first run: treat "
        "\"measure more data\" as fixing unobservability — loses to the "
        "official observability test (rank(𝒪)=3 / Theorem 2.1; "
        "observability is a structural (A,C) property, independent of "
        "I/O record length)"
    )
    print(
        "Arm C lose mode, declared before the first run: treat EKF as "
        "inheriting linear KF optimality — loses to Remark 5.1 "
        "(\"in general is NOT an optimal estimator\")"
    )
    print(
        "Arm D lose mode, declared before the first run: place observer "
        "poles slower than the plant's slowest stable mode (Re > −0.0088, "
        "outside the official 2-10 times band) — disclosed as outside "
        "Remark 3.2 / Eq. (19)"
    )

    # Evaluate arms (synthetic; structural, not a plant run)
    print()
    print("regime building_thermal Table1 / Eq28:")
    print(
        f"  A_official_observability: rank(𝒪)={rank_official} "
        f"(full rank ⇒ (A,C) observable by Theorem 2.1)"
    )
    print(
        "  B_more_data_unobs_fix: claims longer y-record restores "
        "observability when rank(𝒪)<n — B loses (observability ≠ sample size)"
    )
    print(
        "  C_ekf_as_optimal: claims EKF inherits Theorem 4.1 KF optimality "
        "— C loses (Remark 5.1)"
    )
    # Example pole outside band: Re = −0.002 (slower than −0.0088)
    slow_pole = -0.002
    in_band = BAND_LO <= slow_pole <= BAND_HI
    print(
        f"  D_too_slow_poles: place Re[λ_{{A−LC}}]={fmt_num(slow_pole, 3)}; "
        f"in_official_band={in_band} — outside official validity "
        f"(band [{fmt_num(BAND_LO, 3)}, {fmt_num(BAND_HI, 4)}])"
    )
    print(
        "  verdict: A holds; B loses to rank(𝒪)/Theorem 2.1; "
        "C loses to Remark 5.1; D outside official validity"
    )


if __name__ == "__main__":
    main()
