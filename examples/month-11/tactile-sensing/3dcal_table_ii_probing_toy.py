#!/usr/bin/env python3
"""Official 3D Cal Table II cells and Type 2 three-object means, stdlib only.

Reprints official Table II (TouchNet, unseen objects, um) from
arXiv 2511.03078 and independently recomputes the Type 2
three-object means that match the already-quoted abstract integers
156 and 205.  This file does not run 3D Cal probing, training,
TouchNet, or real capture.  本页未运行.

Official statements 以论文为准.  Teaching averages of Overall or
Type 1 cells are labelled 手算 and are not official Table II entries.
"""
from __future__ import annotations

from decimal import ROUND_HALF_UP, Decimal

# Official Table II (TouchNet, um).  Declared before the first run.
OBJECTS = ("hemispheres", "pill", "pawn")
OVERALL_DIGIT = (Decimal("16.984"), Decimal("16.274"), Decimal("52.211"))
OVERALL_MINI = (Decimal("22.413"), Decimal("23.641"), Decimal("48.821"))
TYPE1_DIGIT = (Decimal("5.641"), Decimal("8.807"), Decimal("18.788"))
TYPE1_MINI = (Decimal("5.143"), Decimal("7.557"), Decimal("17.360"))
TYPE2_DIGIT = (Decimal("107.127"), Decimal("65.274"), Decimal("296.381"))
TYPE2_MINI = (Decimal("171.605"), Decimal("152.846"), Decimal("290.014"))
OFFICIAL_OVERALL_DIGIT_LO = Decimal("16.274")
OFFICIAL_OVERALL_DIGIT_HI = Decimal("52.211")
OFFICIAL_OVERALL_MINI_LO = Decimal("22.413")
OFFICIAL_OVERALL_MINI_HI = Decimal("48.821")
OFFICIAL_TYPE2_DIGIT_LO = Decimal("65.274")
OFFICIAL_TYPE2_DIGIT_HI = Decimal("296.381")
OFFICIAL_TYPE2_MINI_LO = Decimal("152.846")
OFFICIAL_TYPE2_MINI_HI = Decimal("290.014")
OFFICIAL_TYPE1_BELOW_UM = Decimal("20")
ABSTRACT_DIGIT = 156
ABSTRACT_MINI = 205
OFFICIAL_PROBE_FRACTION = Decimal("0.20")
OFFICIAL_APPROX_COORDINATES = 240
OFFICIAL_GRID_MM = Decimal("0.5")
WORK_PLAN = "30+25+50+40+35=180"


def d3(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)


def fmt3(value: Decimal) -> str:
    return f"{d3(value):f}"


def joined(values: tuple[Decimal, ...]) -> str:
    return "+".join(fmt3(v) for v in values)


def in_closed(value: Decimal | int, lo: Decimal, hi: Decimal) -> bool:
    x = Decimal(value)
    return lo <= x <= hi


def mean3(values: tuple[Decimal, ...]) -> tuple[Decimal, Decimal]:
    total = sum(values, start=Decimal("0"))
    return total, d3(total / Decimal(3))


def main() -> None:
    print("official 3D Cal Table II (TouchNet, unseen objects, um)")
    print("not a 3D Cal probing, training, or TouchNet run; 本页未运行")
    print("official statements: 以论文为准")
    print("work_plan " + WORK_PLAN)
    print(
        "setup official_grid_mm=0.5"
        " official_probe_fraction="
        + f"{OFFICIAL_PROBE_FRACTION:.2f}"
        + " official_approx_coordinates="
        + str(OFFICIAL_APPROX_COORDINATES)
    )
    print(
        "object  overall_digit  overall_mini  type1_digit  type1_mini  "
        "type2_digit  type2_mini"
    )
    for name, o_d, o_m, t1_d, t1_m, t2_d, t2_m in zip(
        OBJECTS,
        OVERALL_DIGIT,
        OVERALL_MINI,
        TYPE1_DIGIT,
        TYPE1_MINI,
        TYPE2_DIGIT,
        TYPE2_MINI,
    ):
        print(
            f"{name}  {fmt3(o_d)}  {fmt3(o_m)}  {fmt3(t1_d)}  {fmt3(t1_m)}  "
            f"{fmt3(t2_d)}  {fmt3(t2_m)}"
        )
    print(
        "official_overall_range_digit_um "
        + fmt3(OFFICIAL_OVERALL_DIGIT_LO)
        + "-"
        + fmt3(OFFICIAL_OVERALL_DIGIT_HI)
    )
    print(
        "official_overall_range_mini_um "
        + fmt3(OFFICIAL_OVERALL_MINI_LO)
        + "-"
        + fmt3(OFFICIAL_OVERALL_MINI_HI)
    )
    print(
        "official_type2_range_digit_um "
        + fmt3(OFFICIAL_TYPE2_DIGIT_LO)
        + "-"
        + fmt3(OFFICIAL_TYPE2_DIGIT_HI)
    )
    print(
        "official_type2_range_mini_um "
        + fmt3(OFFICIAL_TYPE2_MINI_LO)
        + "-"
        + fmt3(OFFICIAL_TYPE2_MINI_HI)
    )
    print("official_guideline_probe_at_least 20%")
    print("official_guideline_approx_coordinates 240")
    print("official_guideline_grid_mm 0.5")

    t2d_sum, t2d_mean = mean3(TYPE2_DIGIT)
    t2m_sum, t2m_mean = mean3(TYPE2_MINI)
    print(
        "hand_calc type2_digit_sum "
        + joined(TYPE2_DIGIT)
        + "="
        + fmt3(t2d_sum)
    )
    print(
        "hand_calc type2_digit_mean_3dp "
        + fmt3(t2d_sum)
        + "/3="
        + fmt3(t2d_mean)
    )
    print(
        "hand_calc type2_mini_sum "
        + joined(TYPE2_MINI)
        + "="
        + fmt3(t2m_sum)
    )
    print(
        "hand_calc type2_mini_mean_3dp "
        + fmt3(t2m_sum)
        + "/3="
        + fmt3(t2m_mean)
    )
    print(
        "abstract_integers "
        + str(ABSTRACT_DIGIT)
        + " "
        + str(ABSTRACT_MINI)
    )
    print(
        "type2_means_round_to_abstract_integers "
        + str(int(t2d_mean.to_integral_value(rounding=ROUND_HALF_UP)))
        + " "
        + str(int(t2m_mean.to_integral_value(rounding=ROUND_HALF_UP)))
    )

    o_d_sum, o_d_mean = mean3(OVERALL_DIGIT)
    o_m_sum, o_m_mean = mean3(OVERALL_MINI)
    print(
        "hand_calc overall_digit_three_object_mean_3dp 手算 "
        +  "(" + joined(OVERALL_DIGIT) + ")/3="
        + fmt3(o_d_mean)
        + " (sum="
        + fmt3(o_d_sum)
        + "; not an official Table II entry)"
    )
    print(
        "hand_calc overall_mini_three_object_mean_3dp 手算 "
        +  "(" + joined(OVERALL_MINI) + ")/3="
        + fmt3(o_m_mean)
        + " (sum="
        + fmt3(o_m_sum)
        + "; not an official Table II entry)"
    )

    t1_d_sum, t1_d_mean = mean3(TYPE1_DIGIT)
    t1_m_sum, t1_m_mean = mean3(TYPE1_MINI)
    print(
        "hand_calc type1_digit_three_object_mean_3dp 手算 "
        +  "(" + joined(TYPE1_DIGIT) + ")/3="
        + fmt3(t1_d_mean)
        + " (sum="
        + fmt3(t1_d_sum)
        + "; not an official Table II entry)"
    )
    print(
        "hand_calc type1_mini_three_object_mean_3dp 手算 "
        +  "(" + joined(TYPE1_MINI) + ")/3="
        + fmt3(t1_m_mean)
        + " (sum="
        + fmt3(t1_m_sum)
        + "; not an official Table II entry)"
    )
    type1_all = TYPE1_DIGIT + TYPE1_MINI
    type1_below = all(v < OFFICIAL_TYPE1_BELOW_UM for v in type1_all)
    print(
        "hand_calc type1_all_cells_below_20_um "
        + ("true" if type1_below else "false")
    )

    digit_in = in_closed(
        ABSTRACT_DIGIT, OFFICIAL_OVERALL_DIGIT_LO, OFFICIAL_OVERALL_DIGIT_HI
    )
    mini_in = in_closed(
        ABSTRACT_MINI, OFFICIAL_OVERALL_MINI_LO, OFFICIAL_OVERALL_MINI_HI
    )
    print(
        "abstract_156_in_official_overall_digit_range "
        + ("true" if digit_in else "false")
    )
    print(
        "abstract_205_in_official_overall_mini_range "
        + ("true" if mini_in else "false")
    )
    lose_held = (not digit_in) and (not mini_in)
    print(
        "predeclared_lose treating_abstract_156_205_as_overall_mae is false: "
        + ("held" if lose_held else "BROKEN")
    )
    print(
        "reason 156 and 205 are Type 2 three-object means and do not lie "
        "in official Overall ranges 16.274-52.211 / 22.413-48.821"
    )


if __name__ == "__main__":
    main()
