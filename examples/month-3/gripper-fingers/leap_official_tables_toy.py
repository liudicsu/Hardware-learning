#!/usr/bin/env python3
"""Official LEAP cost / assembly wordings, 595g, 20 Hz, Eq. (1), and TABLES I-VII.

stdlib only. No LEAP URDF, no Isaac Gym, no Dynamixel, no GPU, no mocap.
Official TABLES I-VII cells, official 2000 USD / 595g, official pullout
newtons, official success rates, and official angular velocities are paper
figures, not toy output. Already-taught 16 DoF is not presented as new.
Official table numbers and the declared toy w / Eq. (1) hand calculation
are kept apart: the toy numbers are not official TABLE I volumes.
本页未运行. 以论文为准.
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

WORK_PLAN = "30+30+40+50+30=180"

TIMES = "\u00d7"  # official U+00D7
CUBE_ROW = "1\u201d Cube"  # official TABLE V: digit 1 + U+201D + space + Cube
TABLE_VI_PAIRS = "{task}" + TIMES + "{train, test}"  # tight official caption
SIMILAR_SIZE = "LEAP Hand is similar in size to Allegro and \u223c 30% larger than a human hand."
DMANUS = "D\u2019Manus"  # official U+2019

# Declared toy Jacobians (2 x 2). Synthetic angular stand-in, not a LEAP URDF
# and not official TABLE I / TABLE VII cells.
J_ANG = {
    "with_abduction": {
        "down": ((Decimal("1.0"), Decimal("0.0")), (Decimal("0.0"), Decimal("0.5"))),
        "up": ((Decimal("1.0"), Decimal("0.0")), (Decimal("0.0"), Decimal("0.4"))),
        "curled": ((Decimal("0.8"), Decimal("0.2")), (Decimal("0.1"), Decimal("0.6"))),
    },
    "no_abduction": {
        "down": ((Decimal("1.0"), Decimal("0.0")), (Decimal("0.0"), Decimal("0.0"))),
        "up": ((Decimal("0.8"), Decimal("0.0")), (Decimal("0.0"), Decimal("0.0"))),
        "curled": ((Decimal("0.5"), Decimal("0.2")), (Decimal("0.0"), Decimal("0.4"))),
    },
}

# Declared toy linear Jacobians. Not official TABLE I linear volumes.
J_LIN = {
    "with_abduction": {
        "down": ((Decimal("0.4"), Decimal("0.0")), (Decimal("0.0"), Decimal("0.25"))),
        "up": ((Decimal("0.5"), Decimal("0.0")), (Decimal("0.0"), Decimal("0.2"))),
        "curled": ((Decimal("0.6"), Decimal("0.1")), (Decimal("0.0"), Decimal("0.3"))),
    },
    "no_abduction": {
        "down": ((Decimal("0.3"), Decimal("0.0")), (Decimal("0.0"), Decimal("0.2"))),
        "up": ((Decimal("0.35"), Decimal("0.0")), (Decimal("0.0"), Decimal("0.2"))),
        "curled": ((Decimal("0.4"), Decimal("0.1")), (Decimal("0.0"), Decimal("0.25"))),
    },
}

# Declared Eq. (1) toy key vectors (2-D stand-in, not mocap / VideoDex poses).
# i = 1..5 and i = 6..10 share one declared pair each.
EQ1_C = Decimal("1.0000")
EQ1_VH_A = (Decimal("1.0000"), Decimal("0.0000"))
EQ1_VR_A = (Decimal("0.5000"), Decimal("0.0000"))
EQ1_VH_B = (Decimal("0.0000"), Decimal("1.0000"))
EQ1_VR_B = (Decimal("0.0000"), Decimal("0.5000"))
EQ1_N_A = 5
EQ1_N_B = 5


def d4(value: Decimal | float | str) -> str:
    q = Decimal(str(value)).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
    if q == 0:
        return "0.0000"
    return f"{q:f}"


def transpose(matrix: tuple[tuple[Decimal, ...], ...]) -> tuple[tuple[Decimal, ...], ...]:
    cols = len(matrix[0])
    return tuple(tuple(row[j] for row in matrix) for j in range(cols))


def mat_mul(
    left: tuple[tuple[Decimal, ...], ...], right: tuple[tuple[Decimal, ...], ...]
) -> tuple[tuple[Decimal, ...], ...]:
    out = []
    for row in left:
        out_row = []
        for j in range(len(right[0])):
            total = Decimal(0)
            for k, a in enumerate(row):
                total += a * right[k][j]
            out_row.append(total)
        out.append(tuple(out_row))
    return tuple(out)


def det2(matrix: tuple[tuple[Decimal, ...], ...]) -> Decimal:
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def manipulability(jacobian: tuple[tuple[Decimal, ...], ...]) -> Decimal:
    gram = mat_mul(jacobian, transpose(jacobian))
    det = det2(gram)
    if det < 0 and abs(det) < Decimal("1e-18"):
        det = Decimal(0)
    if det < 0:
        raise ValueError("det(J J^T) is negative")
    return det.sqrt()


def scale_vec(scale: Decimal, vec: tuple[Decimal, Decimal]) -> tuple[Decimal, Decimal]:
    return (scale * vec[0], scale * vec[1])


def sub_vec(
    left: tuple[Decimal, Decimal], right: tuple[Decimal, Decimal]
) -> tuple[Decimal, Decimal]:
    return (left[0] - right[0], left[1] - right[1])


def norm2_sq(vec: tuple[Decimal, Decimal]) -> Decimal:
    return vec[0] * vec[0] + vec[1] * vec[1]


def eq1_term(v_h: tuple[Decimal, Decimal], c_i: Decimal, v_r: tuple[Decimal, Decimal]) -> Decimal:
    return norm2_sq(sub_vec(v_h, scale_vec(c_i, v_r)))


def main() -> None:
    print(f"work_plan {WORK_PLAN}")
    print("stand-in: synthetic low-dimensional Jacobians and key vectors")
    print("already-taught 16 DoF is not presented as new; official 20 Hz is taught as new")
    print()
    print("official_wordings (paper figures, not toy output)")
    print(
        "official_abstract: LEAP Hand is low-cost and can be assembled in 4 hours "
        "at a cost of 2000 USD from readily available parts."
    )
    print("official_abstract_fraction: 1/8th of the cost")
    print("official_fig1: It can be assembled in under 4 hours for 2000 USD")
    print("official_fig1_spelling: anthropomorhic")
    print(
        "official_intro: Our hand can be assembled in under 4 hours at a cost of "
        "2000 USD, which is 1/8th the cost of the Allegro Hand and 1/50th to that "
        "of ShadowHand."
    )
    print("official_intro_printer: standard $250 3D printer")
    print(f"official_fig3: {SIMILAR_SIZE}")
    print(
        "official_p5: a commodity 3D printer that costs around 200 USD. "
        "It can be assembled in under 4 hours."
    )
    print("official_p6_printer: A $200 Ender 3 3D printer [66] was used")
    print('official_ref66: "Creality ender 5 3d printer," https://www.creality.com/.')
    print("official_p6_assembly: The assembly process for LEAP Hand takes around 4 hours.")
    print("official_mass: The 4-finger LEAP Hand weighs 595g")
    print(
        "official_20Hz: The policy receives joint angles (16 values) from the motors "
        "and outputs the target joint angles (16) at 20 Hz which is passed as "
        "position commands to the motors."
    )
    print("official_endurance: is able to continuously hold the grasp for an hour")
    print("official_current: The current usage of the top motor reaches 250mA")
    print()
    print("official_table1 caption: We show the manipulability ellipsoid volume for both the linear and angular component at three different finger positions, down, all the way up, and then halfway/curled. We find that LEAP Hand has a large manipulability ellipsoid at all three configurations.")
    print("official_table1 header typography: Down (m^3) / Up (m^3) / Curled (m^3)")
    print(f"official_table1 Allegro Hand linear: 8.11 {TIMES} 10^{{-9}}, 3.98 {TIMES} 10^{{-13}}, 2.39 {TIMES} 10^{{-5}}")
    print("official_table1 Allegro Hand angular: 0, 0, 0")
    print(f"official_table1 LEAP-C Hand linear: 1.60 {TIMES} 10^{{-12}}, 1.23 {TIMES} 10^{{-10}}, 9.28 {TIMES} 10^{{-5}}")
    print(f"official_table1 LEAP-C Hand angular: 1.02 {TIMES} 10^{{-13}}, 1.02 {TIMES} 10^{{-9}}, 2.02 {TIMES} 10^{{-13}}")
    print(f"official_table1 LEAP Hand (ours) linear: 2.02 {TIMES} 10^{{-6}}, 2.42 {TIMES} 10^{{-6}}, 4.51 {TIMES} 10^{{-5}}")
    print(f"official_table1 LEAP Hand (ours) angular: 1.20 {TIMES} 10^{{-5}}, 1.20 {TIMES} 10^{{-5}}, 1.20 {TIMES} 10^{{-5}}")
    print()
    print("official_table2 caption: We show the finger-to-thumb opposability volume in mm^3 by randomly sampling 25,000 joint configurations and finding the instances at which both fingers touch and recording that contact point. The volume of this area of contact is calculated and reported.")
    print("official_table2 header: Index (mm^3), Middle (mm^3), Ring (mm^3)")
    print("official_table2 row label: Allegro")
    print("official_table2 Allegro: 409,135, 348,809, 204,281")
    print("official_table2 LEAP-C Hand: 834,516, 743,764, 638,605")
    print("official_table2 LEAP Hand (ours) bold: 1,125,556, 1,056,746, 804,618")
    print()
    print("official_table3 caption: Pullout Test. A resistance comparison of each hand to pullout force which correlates to grasping strength. Power density is the total amount of motor force per square area of the hand.")
    print(f"official_table3 header: Strength (N); Power Density N {TIMES} DOF/(cm^2)")
    print("official_table3 Bauer et. al [28]: 37.4, 0.677")
    print("official_table3 Allegro Hand [20]: 8.5, 0.35")
    print(f"official_table3 {DMANUS} [21]: 27.8, 0.313")
    print("official_table3 Inmoov Hand [18]: 5.8, 0.116")
    print("official_table3 Adult Human Hand: 26.5, 2.199")
    print("official_table3 LEAP Hand: 19.5, bold 1.045")
    print("official_table3 LEAP-C Hand: 21.5, bold 1.15")
    print()
    print("official_table4 caption: Teleoperation—comparing LEAP Hand and Allegro. Success rate and average completion time of a trained operator completing a variety of teleoperated tasks. LEAP Hand outperforms or matches the Allegro performance on 9/10 tasks.")
    print("official_table4 outperform: success 9/10 against 3/10, time 8/10 against 2/10")
    print("official_table4 Pickup Dice Toy: LEAP 1.0, 6.5 (1.7); Allegro 0.9, 8.6 (2.65)")
    print("official_table4 Pickup Dino Doll: LEAP 1.0, 6.0 (1.5); Allegro 0.9, 8.2 (3.49)")
    print("official_table4 Box Rotation: LEAP 0.7, 28.2 (15.7); Allegro 0.6, 37.2 (12.6)")
    print("official_table4 Scissor Pickup: LEAP 0.6, 32.4 (7.8); Allegro 0.7, 28.6 (9.4)")
    print("official_table4 Cup Stack: LEAP 0.8, 15.4 (7.0); Allegro 0.6, 21.5 (7.6)")
    print("official_table4 Two Cup Stacking: LEAP 0.6, 18.2 (9.2); Allegro 0.3, 27.3 (11.0)")
    print("official_table4 Pour Cubes in Plate: LEAP 0.8, 30.2 (15.2); Allegro 0.7, 36.8 (17.7)")
    print("official_table4 Cup Into Plate: LEAP 0.8, 6.2 (2.5); Allegro 0.8, 10.6 (4.4)")
    print("official_table4 Open Drawer: LEAP 0.9, 18.2 (11.2); Allegro 0.9, 23.6 (12.3)")
    print("official_table4 Open Drawer & Pick: LEAP 0.7, 37.2 (10.2); Allegro 0.6, 33.7 (8.1)")
    print()
    print("official_table5 caption: We test each robot hand on a variety of objects and grasps types and see how much perturbation force they can resist (in newtons). The dexterous morphology of LEAP Hand as well as its strong motors enables the cigarette and flat-hand cupping grasps.")
    print(f"official_table5 header: Object, Grasp Type [61], LEAP, LEAP-C, Allegro, {DMANUS}, Inmoov")
    print("official_table5 wording: grasps types")
    print("official_table5 Mustard: 20, 20, 13, 8, Y")
    print("official_table5 Toy Kick Ball: 20, 20, 9, 20, N")
    print("official_table5 Golf Ball: 16, 20, 7, 0, Y")
    print("official_table5 Softball: 20, 20, 10, 15, N")
    print("official_table5 Drill: 20, 20, 15, 0, N")
    print("official_table5 Pringle Can: 19, 20, 20, 0, Y")
    print("official_table5 Pan (from rim): 20, 20, 20, 14, N")
    print("official_table5 Chopsticks: 16, 13, 0, 0, N")
    print("official_table5 Wood Cylinder: 4, 5, 0, 0, N")
    print(f"official_table5 {CUBE_ROW}: 20, 20, 20, 0, N")
    print("official_table5 M&M: Y, Y, Y, N, N")
    print("official_table5 Wine Glass: 20, 20, 4, 0, N")
    print("official_table5 Credit Card: 20, 20, 8, 0, N")
    print("official_table5 nearby prose: 20N")
    print()
    print(
        "official_table6 caption: Learning from videos via VideoDex [57]. Hand policies are "
        "pretrained on internet videos of humans and finetuned using minimal (\u2248 100) "
        f"teleoperated demos. On this practical use case, LEAP Hand performs better on 12 of 14 "
        f"{TABLE_VI_PAIRS} pairs."
    )
    print("official_table6 wording: finetuned; (\u2248 100)")
    print(f"official_table6 pairs typography: {TABLE_VI_PAIRS}")
    print("official_table6 Allegro Hand: Pick 0.81 / 0.75, Rotate bold 0.89 / 0.69, Open 0.90 / bold 0.80, Cover 0.78 / 0.67, Uncover bold 1.00 / bold 0.90, Place 0.90 / 0.70, Push bold 1.00 / bold 1.00, Overall 6/14")
    print("official_table6 LEAP Hand: Pick bold 0.92 / 0.84, Rotate bold 0.89 / 0.72, Open bold 0.94 / 0.76, Cover bold 0.80 / 0.75, Uncover 0.96 / bold 0.90, Place bold 0.94 / 0.75, Push bold 1.00 / 1.00, Overall bold 12/14")
    print()
    print("official_table7 caption: Comparison of angular velocity for the blind in-hand rotation of a cube in simulation. Since the Allegro Hand lacks abduction/adduction at its extended position, it has low angular velocity. However, LEAP Hand and LEAP-C Hand have this ability and have better performance.")
    print("official_table7 header: Angular velocity (rad/s)")
    print("official_table7 row label: Allegro")
    print("official_table7 Allegro: 0.0828")
    print("official_table7 LEAP-C Hand: 0.2205")
    print("official_table7 LEAP Hand (ours) bold: 0.2288")
    print("official_body_pointer: Tab. VII")
    print()

    print("declared_toy_setup")
    print("declared J is 2x2, stdlib only, not a LEAP URDF")
    for arm in ("with_abduction", "no_abduction"):
        for pose in ("down", "up", "curled"):
            j = J_ANG[arm][pose]
            print(
                f"declared J_ang {arm} {pose}: "
                f"[[{d4(j[0][0])}, {d4(j[0][1])}], [{d4(j[1][0])}, {d4(j[1][1])}]]"
            )
    for arm in ("with_abduction", "no_abduction"):
        for pose in ("down", "up", "curled"):
            j = J_LIN[arm][pose]
            print(
                f"declared J_lin {arm} {pose}: "
                f"[[{d4(j[0][0])}, {d4(j[0][1])}], [{d4(j[1][0])}, {d4(j[1][1])}]]"
            )
    print(
        "declared Eq. (1) key vectors: "
        f"n_a={EQ1_N_A} v_h={{{d4(EQ1_VH_A[0])}, {d4(EQ1_VH_A[1])}}} "
        f"c={d4(EQ1_C)} v_r={{{d4(EQ1_VR_A[0])}, {d4(EQ1_VR_A[1])}}}; "
        f"n_b={EQ1_N_B} v_h={{{d4(EQ1_VH_B[0])}, {d4(EQ1_VH_B[1])}}} "
        f"c={d4(EQ1_C)} v_r={{{d4(EQ1_VR_B[0])}, {d4(EQ1_VR_B[1])}}}"
    )
    print()

    print("hand_calc official w = sqrt(det (J(q)J(q)^T)) on declared toy Jacobians 手算")
    ang_w = {}
    lin_w = {}
    for arm in ("with_abduction", "no_abduction"):
        ang_w[arm] = {}
        lin_w[arm] = {}
        for pose in ("down", "up", "curled"):
            ang_w[arm][pose] = manipulability(J_ANG[arm][pose])
            lin_w[arm][pose] = manipulability(J_LIN[arm][pose])
            print(
                f"hand_calc toy w_ang {arm} {pose}: {d4(ang_w[arm][pose])} 手算"
            )
            print(
                f"hand_calc toy w_lin {arm} {pose}: {d4(lin_w[arm][pose])} 手算"
            )
    print(
        "hand_calc note: these toy w values are not official TABLE I volumes"
    )

    term_a = eq1_term(EQ1_VH_A, EQ1_C, EQ1_VR_A)
    term_b = eq1_term(EQ1_VH_B, EQ1_C, EQ1_VR_B)
    energy = Decimal(EQ1_N_A) * term_a + Decimal(EQ1_N_B) * term_b
    print(
        "hand_calc official Eq. (1) typography: "
        "E_pi( (beta_h, theta_h), q ) = sum_{i=1}^{10} ||v_i^h - (c_i · v_i^r)||_2^2"
    )
    print(
        f"hand_calc official Eq. (1) terms: {EQ1_N_A} * ||({d4(EQ1_VH_A[0])}, {d4(EQ1_VH_A[1])}) - "
        f"({d4(EQ1_C)} · ({d4(EQ1_VR_A[0])}, {d4(EQ1_VR_A[1])}))||_2^2 + "
        f"{EQ1_N_B} * ||({d4(EQ1_VH_B[0])}, {d4(EQ1_VH_B[1])}) - "
        f"({d4(EQ1_C)} · ({d4(EQ1_VR_B[0])}, {d4(EQ1_VR_B[1])}))||_2^2 = "
        f"{EQ1_N_A}*{d4(term_a)} + {EQ1_N_B}*{d4(term_b)} = {d4(energy)} 手算"
    )
    print(
        "hand_calc note: the toy Eq. (1) energy is not an official TABLE I volume"
    )
    print()

    lose_down = ang_w["no_abduction"]["down"]
    lose_up = ang_w["no_abduction"]["up"]
    held = lose_down == 0 and lose_up == 0
    print(
        "predeclared_lose: a disclosed no-abduction stand-in whose angular volume "
        "is 0 in the toy's down / up poses, in the spirit of official Allegro "
        "TABLE I angular 0, 0, 0"
    )
    print(
        "stand-in_disclosure: this no-abduction arm is a toy stand-in, not a "
        "reproduction of the official Allegro row or of official TABLE VII"
    )
    print(
        f"predeclared_lose toy w_ang no_abduction down={d4(lose_down)} "
        f"up={d4(lose_up)}: {'held' if held else 'did not hold'}"
    )
    if not held:
        print("kept, not retuned")
    print(
        f"hand_calc toy w_ang no_abduction curled: {d4(ang_w['no_abduction']['curled'])} "
        "(non-zero; this stand-in is not official Allegro angular 0, 0, 0)"
    )
    print("code_change_after_first_run None")
    print(
        "official table success rates, official pullout newtons, official "
        "2000 USD / 595g, and official angular velocities: 以论文为准"
    )
    print(
        "real LEAP assembly / teleoperation / VideoDex / sim2real / GPU: 本页未运行"
    )


if __name__ == "__main__":
    main()
