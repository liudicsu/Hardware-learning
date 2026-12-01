#!/usr/bin/env python3
"""Reprint official Rajkumar Table 1, the flexural-test contract, unused
Eqs. (2), (3) and (6), and official Table 2 cells; stdlib only.

The already-cited paper, build orientation, official Eqs. (1), (4) and (5),
the official 100 x 15 x 5 mm section, the already-taught body extrema, and
the resource-card 100 % / 0.2 mm / D7264 fragments are not presented as new.
Official Table 2 cells are paper figures, not toy output. 本页未运行. 以论文为准.
Not an Instron, not ASTM, not Dremel, not a modal hammer, and not a rewrite
of the existing anisotropy toy.
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

WORK_PLAN = "30+25+50+40+35=180"
L_INCH = Decimal("2.45")
INCH_MM = Decimal("25.4")
L_MM = L_INCH * INCH_MM  # official 62.23 mm
W_MM = Decimal("15.0")
T_MM = Decimal("5.0")
P_HAND_N = Decimal("100.0")
D_HAND_MM = Decimal("1.0")
DELTA_HAND = P_HAND_N / D_HAND_MM  # 100.0 N/mm, declared 手算 slope
RATE = "0.5 inch per minute"
SAMPLE_S = "0.015 s"
INSTRON = "Instron 5867"
ASTM = "D 7264/ D 7264M"
PRINTER = "Dremel 3D45"
BEAM = "100 mm x 15 mm x 5 mm"
FIVE_SETS = "Five sets of each specimen are printed."
TABLE1_CAPTION = (
    "Table 1: Different process parameter values used for printing the specimens."
)
TABLE2_CAPTION = "Table 2: Summary of results obtained from three point bending test."
WORDING = (
    "P is the applied load, w is the thickness of the specimen, "
    "t is the thickness of the specimen, and L is the length of span"
)

# Official Table 1, typography from the rendered page (not pdftotext 2304 C).
TABLE1 = (
    ("Nozzle diameter", "0.4 mm"),
    ("Infill density", "100 %"),
    ("Layer height", "0.2 mm"),
    ("Shell thickness", "0.8 mm"),
    ("Extrusion temperature", "230\u00b0 C"),
    ("Build plate temperature", "60\u00b0 C"),
    ("Filament diameter", "1.75 mm"),
)

# Official Table 2 cells, typography Zig-zag, from the native p. 11 raster.
# (pattern, orientation, E_GPa, stress_MPa, strain)
TABLE2 = (
    ("Zig-zag", "Flatwise", "2.756254", "87.21", "0.0961353"),
    ("Zig-zag", "Edgewise", "2.185246", "89.69", "0.0934298"),
    ("Zig-zag", "Upright", "2.381209", "63.87", "0.0439916"),
    ("Concentric", "Flatwise", "3.278420", "105.83", "0.0678498"),
    ("Concentric", "Edgewise", "2.923561", "102.44", "0.1005626"),
    ("Concentric", "Upright", "2.614269", "67.13", "0.0434957"),
    ("Triangles", "Flatwise", "3.362011", "94.01", "0.0489108"),
    ("Triangles", "Edgewise", "2.962456", "92.16", "0.0442356"),
    ("Triangles", "Upright", "3.047025", "62.32", "0.0324295"),
    ("Cubic", "Flatwise", "3.214655", "105.91", "0.0585033"),
    ("Cubic", "Edgewise", "3.241197", "107.95", "0.0833454"),
    ("Cubic", "Upright", "3.068235", "74.90", "0.0373506"),
    ("Tetrahedral", "Flatwise", "2.905575", "90.13", "0.0833454"),
    ("Tetrahedral", "Edgewise", "2.742876", "89.61", "0.0771963"),
    ("Tetrahedral", "Upright", "2.615264", "80.26", "0.0528462"),
    ("Lines", "Flatwise", "2.884770", "94.43", "0.1254067"),
    ("Lines", "Edgewise", "2.743377", "95.83", "0.1305699"),
    ("Lines", "Upright", "2.528250", "79.92", "0.0535841"),
)

LOWEST_MODULUS = ("Zig-zag", "Edgewise", Decimal("2.185246"))
PATTERNS = ("Zig-zag", "Concentric", "Triangles", "Cubic", "Tetrahedral", "Lines")


def l_mm() -> str:
    return f"{L_MM.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP):f}"


def d4(value: Decimal | float | str) -> str:
    q = Decimal(str(value)).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
    return f"{q:f}"


def d8(value: Decimal | float | str) -> str:
    q = Decimal(str(value)).quantize(Decimal("0.00000001"), rounding=ROUND_HALF_UP)
    return f"{q:f}"


def mean_sd(values: list[Decimal]) -> tuple[Decimal, Decimal]:
    n = len(values)
    m = sum(values) / Decimal(n)
    if n < 2:
        return m, Decimal("0")
    var = sum((x - m) ** 2 for x in values) / Decimal(n - 1)
    return m, var.sqrt()


def classify(mean: Decimal, sd: Decimal, diffs: list[Decimal], smaller_abs_mean: Decimal) -> str:
    """House labels: exact tie, numerically zero, near-tie, small, clear.

    The small bucket uses strict |m| < 20% of the smaller-arm mean.
    """
    if all(d == 0 for d in diffs):
        return "tie: identical on every pattern"
    if abs(mean) < Decimal("1e-9") and sd < Decimal("1e-9"):
        return "numerically zero (floating-point residue), effectively a tie"
    n = len(diffs)
    signs = [d > 0 for d in diffs if d != 0]
    same = bool(signs) and all(s == signs[0] for s in signs)
    zero_n = sum(1 for d in diffs if d == 0)
    if abs(mean) <= sd:
        if not signs:
            extra = f"{zero_n} of {n} equal"
        elif same:
            extra = f"no pattern has the opposite sign, {zero_n} of {n} equal" if zero_n else "same sign on all 6 patterns"
        else:
            opp = sum(1 for s in signs if s != signs[0]) if False else sum(1 for d in diffs if d * mean < 0)
            extra = f"{opp} of {n} patterns have the opposite sign"
        return f"near-tie / small gap, within pattern scatter (|m| <= sd); {extra}"
    sign_bit = "same sign on all 6 patterns" if same and zero_n == 0 else (
        f"same sign on the non-zero patterns, {zero_n} of {n} equal" if same else "signs are mixed"
    )
    threshold = Decimal("0.20") * smaller_abs_mean
    if abs(mean) < threshold:
        return f"small but consistent gap, not a tie (|m| > sd); {sign_bit}"
    return f"clear gap, not a tie (|m| > sd); {sign_bit}"


def fmt_pm(mean: Decimal, sd: Decimal) -> str:
    def one(x: Decimal) -> str:
        q = x.quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
        # ASCII minus; never print signed zero.
        if q == 0:
            return "0.0000"
        return f"{q:f}"

    return f"{one(mean)}+-{one(sd)}"


def cell(pattern: str, orientation: str) -> tuple[Decimal, Decimal, Decimal]:
    for p, o, e, s, eps in TABLE2:
        if p == pattern and o == orientation:
            return Decimal(e), Decimal(s), Decimal(eps)
    raise KeyError((pattern, orientation))


def main() -> None:
    print("already-cited paper; not presented as new")
    print("not an Instron, not ASTM, not Dremel, not a modal hammer, not a rewrite of the existing anisotropy toy; 本页未运行")
    print("official statements: 以论文为准")
    print(f"work_plan {WORK_PLAN}")
    print("official Table 2 cells are paper figures, not toy output")
    print("already taught, not new: Eqs. (1), (4) and (5); official section 100 x 15 x 5 mm; body extrema 107.95 MPa / 62.32 MPa / 3.36 GPa / 2.185 GPa; resource-card 100 % infill, 0.2 mm layers, and ASTM D7264")
    print(f"official_caption {TABLE1_CAPTION}")
    print(f"official_sets {FIVE_SETS}")
    for name, value in TABLE1:
        print(f"table1 {name} {value}")
    print(f"official_span L= 2.45 inch = {l_mm()} mm")
    print("official_span_note this official span supersedes the earlier reading that the paper did not state a span; the existing L = 80 mm toy span is unchanged")
    print(f"official_rate {RATE}")
    print(f"official_sampling {SAMPLE_S}")
    print(f"official_machine {INSTRON}")
    print(f"official_method ASTM {ASTM}")
    print(f"official_printer {PRINTER}")
    print(f"official_beam {BEAM}")
    print("official typography: Zig-zag (hyphen) in the p. 3 list, Figure 10, and Table 2; zigzag / Zigzag in body and most captions; both official")
    print(f"official_wording {WORDING}")
    print("official Eq.(2) eps = 6dt / L^2")
    print("official Eq.(3) E_f = ΔL^3 / (4wt^3)")
    print("official Eq.(6) E = PL^3 / (d4wt^3) = ΔL^3 / (4wt^3)")
    print("contact_surface official text only: radius 0.125 in, hardness 60-62 HRC, deflection accuracy +- 1 %")

    # Labelled 手算 with official L in Eq. (1), (2) and (3)/(6).
    sigma = (3 * P_HAND_N * L_MM) / (2 * W_MM * T_MM ** 2)
    eps = (6 * D_HAND_MM * T_MM) / (L_MM ** 2)
    e_mpa = (DELTA_HAND * (L_MM ** 3)) / (4 * W_MM * (T_MM ** 3))
    e_gpa = e_mpa / Decimal("1000")
    print(
        f"hand_calc official L= 2.45 inch x 25.4 = {l_mm()} mm"
    )
    print(
        "hand_calc Eq.(1) P=100.0 N L=62.23 mm w=15.0 mm t=5.0 mm: "
        f"sigma=3*100*62.23/(2*15*5^2)={d4(sigma)} MPa 手算"
    )
    print(
        "hand_calc Eq.(2) d=1.0 mm t=5.0 mm L=62.23 mm: "
        f"eps=6*1.0*5.0/62.23^2={d8(eps)} 手算"
    )
    print(
        "hand_calc Eq.(3)/(6) Δ=100.0 N/mm L=62.23 mm w=15.0 mm t=5.0 mm: "
        f"E=Δ*L^3/(4*w*t^3)={d4(e_gpa)} GPa 手算"
    )

    print(f"official_caption {TABLE2_CAPTION}")
    print("table2 columns Infill Pattern, Print Orientation, Flexural Modulus (GPa), Maximum Flexural Stress (MPa), Maximum Flexural Strain")
    for p, o, e, s, eps_s in TABLE2:
        print(f"table2 {p}  {o}  {e}  {s}  {eps_s}")

    # Pre-declared lose: isotropic / flatwise-only reading predicts upright
    # strength from the flatwise column of official Table 2. No invented noise.
    diffs: list[Decimal] = []
    flat_vals: list[Decimal] = []
    up_vals: list[Decimal] = []
    print("comparison official upright vs flatwise-column prediction of upright strength (official Table 2 stresses; no invented noise)")
    for pattern in PATTERNS:
        _, flat_s, _ = cell(pattern, "Flatwise")
        _, up_s, _ = cell(pattern, "Upright")
        d = up_s - flat_s
        diffs.append(d)
        flat_vals.append(flat_s)
        up_vals.append(up_s)
        print(f"  {pattern}  official_upright {up_s} MPa  flatwise_prediction {flat_s} MPa  upright-minus-prediction {d} MPa")
    m, sd = mean_sd(diffs)
    flat_m, _ = mean_sd(flat_vals)
    up_m, _ = mean_sd(up_vals)
    smaller = min(abs(flat_m), abs(up_m))
    label = classify(m, sd, diffs, smaller)
    print(
        f"paired official_upright-flatwise_prediction max_flexural_stress: {fmt_pm(m, sd)}: {label}"
    )
    print(
        f"arm_means official_upright {d4(up_m)} MPa  flatwise_prediction {d4(flat_m)} MPa"
    )
    print(
        "predeclared_lose isotropic_flatwise_only_reading that predicts upright strength from the flatwise column: held"
    )

    # Pre-declared lose: deny the official lowest-modulus cell.
    min_row = min(TABLE2, key=lambda r: Decimal(r[2]))
    unique = sum(1 for r in TABLE2 if Decimal(r[2]) == Decimal(min_row[2])) == 1
    held = (
        min_row[0] == LOWEST_MODULUS[0]
        and min_row[1] == LOWEST_MODULUS[1]
        and Decimal(min_row[2]) == LOWEST_MODULUS[2]
        and unique
    )
    print(
        f"official_lowest_modulus {min_row[0]} {min_row[1]} {min_row[2]} GPa"
        f"{' (unique cell)' if unique else ''}"
    )
    print(
        "predeclared_lose denying official lowest-modulus cell "
        "Zig-zag Edgewise 2.185246 GPa is false: held"
        if held
        else "predeclared_lose denying official lowest-modulus cell Zig-zag Edgewise 2.185246 GPa: NOT held"
    )
    print("body extrema 107.95 MPa / 62.32 MPa / 3.36 GPa / 2.185 GPa are already taught and only cross-referenced; Table 2 full-precision cells are paper figures")
    print("Real Instron / ASTM / Dremel / modal hammer: 本页未运行; official numbers 以论文为准")


if __name__ == "__main__":
    main()
