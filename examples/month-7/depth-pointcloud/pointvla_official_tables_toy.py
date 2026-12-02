#!/usr/bin/env python3
"""Official PointVLA Table 1, Figure 7, Figure 8, 0.64, and Table 2 cells.

stdlib only. No DexVLA weights, no GPU, no UR5e, no AgileX, no RealSense,
no RoboTwin. Official Table 1 cells, official Figure 7 Success Rate cells,
official Figure 8 height-adaptability cells, official 0.64, and official
Table 2 RoboTwin cells are paper figures, not a robot or simulator run.
Already-taught skip-block / 32 blocks / five injection blocks and the
already-taught house-spaced 3 mm / 52 mm height fact are not presented
as new. Official 0/5 and 5/5, official 0/3 and 3/3, official 0.64, and
the official Table 1 / Table 2 cells are unused official typography in
this printout.
本页未运行. 以论文为准.
"""

from __future__ import annotations

from decimal import Decimal

WORK_PLAN = "30+30+40+50+30=180"
TIMES = "\u00d7"  # official U+00D7, with spaces in 320 x 180
PM = " \u00b1 "  # official U+00B1 with spaces, as in 47.7 ± 7.4

# Official Table 1 cells (rendered p. 7). A failed later step is a lone
# official 0, not 0/11. Fractions are tight 1/11 (U+002F, no spaces).
# OpenVLA citation in this table is official [24], as printed.
TABLE1_CAPTION = (
    "Table 1. Experimental results for long-horizon task on bimanual UR5e. "
    "The task is completed in a sequence. The Avg. Len. denotes the average "
    "success length of the model."
)
TABLE1_HEADER = "Method | 1 | 2 | 3 | 4 | 5 | Avg. Len."
TABLE1_ROWS = (
    ("Octo [34]", "1/11", "1/11", "0", "0", "0", "0.27"),
    ("OpenVLA [24]", "2/11", "1/11", "0", "0", "0", "0.36"),
    ("Diffusion Policy [9]", "2/11", "1/11", "0", "0", "0", "0.36"),
    ("ScaleDP-1B [57]", "4/11", "2/11", "0", "0", "0", "0.72"),
    ("DexVLA [46]", "2/11", "5/11", "1/11", "1/11", "0", "1.72"),
    ("PointVLA", "3/11", "1/11", "1/11", "2/11", "2/11", "2.36"),
)

# Official Figure 7 bottom table (rendered p. 7). Printed Success Rate row
# label is official typography here, unlike Figure 8.
FIG7_CAPTION = "Figure 7. The experimental setup for real-vs-photo discrimination."
FIG7_HEADER = "Model | OpenVLA | Diffusion Policy | ScaleDP-1B | DexVLA | PointVLA"
FIG7_ROW = "Success Rate | 0/3 | 0/3 | 0/3 | 0/3 | 3/3"

# Official Figure 8 table (rendered p. 8). Header slash is immediately after
# Height, then a space, then Model. One official data row. No printed
# Success Rate row label. No second official row for the training 3mm height.
FIG8_CAPTION = "Figure 8. Height adaptability for PointVLA."
FIG8_HEADER = "Table Height/ Model | OpenVLA | Diffusion Policy | ScaleDP-1B | DexVLA | PointVLA"
FIG8_ROW = "52mm | 0/5 | 0/5 | 0/5 | 0/5 | 5/5"
FIG8_CALLOUTS = "photo callouts tight 3mm / 52mm (Train Data Table Height / Test Data Table Height)"

# Official Table 2 cells (rendered p. 9). Values are paper figures.
# Each tuple is (task, method, demos20, demos50).
TABLE2_CAPTION = (
    "Table 2. Experimental results on RoboTwin [32]. Performance comparison "
    "across different tasks and demonstrations (results for 20 and 50 "
    "demonstrations)."
)
TABLE2_HEADER = "Task | Number of Demonstrations 20 | Number of Demonstrations 50"
TABLE2_CELLS = (
    ("Block Hammer Beat", "DP3 (Point Cloud)", "47.7", "7.4", "58.3", "6.5"),
    ("Block Hammer Beat", "DP3 (Point Cloud+RGB)", "44.7", "3.8", "79.0", "2.0"),
    ("Block Hammer Beat", "DP", "0.0", "0.0", "0.0", "0.0"),
    ("Block Hammer Beat", "PointVLA", "61.2", "4.8", "84.6", "3.9"),
    ("Block Handover", "DP3 (Point Cloud)", "82.7", "6.1", "85.0", "15.6"),
    ("Block Handover", "DP3 (Point Cloud+RGB)", "88.7", "5.0", "94.3", "7.2"),
    ("Block Handover", "DP", "0.0", "0.0", "0.0", "0.0"),
    ("Block Handover", "PointVLA", "89.7", "4.3", "96.1", "1.9"),
    ("Blocks Stack (Easy)", "DP3 (Point Cloud)", "3.3", "3.2", "17.0", "7.0"),
    ("Blocks Stack (Easy)", "DP3 (Point Cloud+RGB)", "2.7", "1.2", "17.0", "1.0"),
    ("Blocks Stack (Easy)", "DP", "0.0", "0.0", "0.0", "0.0"),
    ("Blocks Stack (Easy)", "PointVLA", "10.8", "2.8", "24.3", "4.7"),
    ("Blocks Stack (Hard)", "DP3 (Point Cloud)", "0.3", "0.6", "1.7", "0.6"),
    ("Blocks Stack (Hard)", "DP3 (Point Cloud+RGB)", "0.0", "0.0", "2.0", "2.0"),
    ("Blocks Stack (Hard)", "DP", "0.0", "0.0", "0.0", "0.0"),
    ("Blocks Stack (Hard)", "PointVLA", "2.3", "0.9", "3.7", "1.4"),
    ("Bottle Adjust", "DP3 (Point Cloud)", "55.7", "1.5", "70.7", "2.5"),
    ("Bottle Adjust", "DP3 (Point Cloud+RGB)", "28.3", "12.9", "27.7", "16.5"),
    ("Bottle Adjust", "DP", "13.0", "11.8", "24.7", "13.8"),
    ("Bottle Adjust", "PointVLA", "61.2", "2.8", "74.5", "9.7"),
    ("Container Place", "DP3 (Point Cloud)", "52.7", "4.5", "74.0", "5.6"),
    ("Container Place", "DP3 (Point Cloud+RGB)", "38.0", "7.9", "58.3", "5.9"),
    ("Container Place", "DP", "5.3", "4.2", "16.3", "2.5"),
    ("Container Place", "PointVLA", "58.5", "4.8", "81.3", "3.9"),
    ("Diverse Bottles Pick", "DP3 (Point Cloud)", "13.3", "5.5", "34.7", "6.7"),
    ("Diverse Bottles Pick", "DP3 (Point Cloud+RGB)", "0.7", "0.6", "5.3", "2.1"),
    ("Diverse Bottles Pick", "DP", "0.0", "0.0", "0.3", "0.6"),
    ("Diverse Bottles Pick", "PointVLA", "21.5", "3.8", "38.7", "5.7"),
    ("Dual Bottles Pick (Easy)", "DP3 (Point Cloud)", "37.0", "4.6", "60.3", "7.1"),
    ("Dual Bottles Pick (Easy)", "DP3 (Point Cloud+RGB)", "29.7", "3.5", "67.3", "9.3"),
    ("Dual Bottles Pick (Easy)", "DP", "1.3", "1.5", "26.7", "3.1"),
    ("Dual Bottles Pick (Easy)", "PointVLA", "41.2", "3.2", "68.5", "4.8"),
    ("Dual Bottles Pick (Hard)", "DP3 (Point Cloud)", "33.0", "2.6", "48.0", "5.2"),
    ("Dual Bottles Pick (Hard)", "DP3 (Point Cloud+RGB)", "23.0", "2.0", "46.3", "7.8"),
    ("Dual Bottles Pick (Hard)", "DP", "2.0", "1.7", "32.3", "5.9"),
    ("Dual Bottles Pick (Hard)", "PointVLA", "34.2", "2.7", "51.3", "3.2"),
    ("Dual Shoes Place", "DP3 (Point Cloud)", "5.7", "0.6", "10.0", "2.6"),
    ("Dual Shoes Place", "DP3 (Point Cloud+RGB)", "1.7", "2.9", "3.7", "0.6"),
    ("Dual Shoes Place", "DP", "0.0", "0.0", "3.0", "1.7"),
    ("Dual Shoes Place", "PointVLA", "7.5", "1.8", "13.1", "2.9"),
    ("Empty Cup Place", "DP3 (Point Cloud)", "33.0", "6.2", "70.3", "7.2"),
    ("Empty Cup Place", "DP3 (Point Cloud+RGB)", "26.3", "10.4", "71.3", "4.0"),
    ("Empty Cup Place", "DP", "0.3", "0.6", "14.7", "6.0"),
    ("Empty Cup Place", "PointVLA", "41.2", "4.8", "73.5", "4.2"),
    ("Mug Hanging (Easy)", "DP3 (Point Cloud)", "7.3", "2.9", "14.0", "3.6"),
    ("Mug Hanging (Easy)", "DP3 (Point Cloud+RGB)", "1.0", "1.0", "2.0", "2.0"),
    ("Mug Hanging (Easy)", "DP", "0.0", "0.0", "0.0", "0.0"),
    ("Mug Hanging (Easy)", "PointVLA", "9.3", "1.9", "19.1", "2.8"),
    ("Mug Hanging (Hard)", "DP3 (Point Cloud)", "12.7", "0.6", "11.0", "6.1"),
    ("Mug Hanging (Hard)", "DP3 (Point Cloud+RGB)", "0.0", "0.0", "2.0", "2.0"),
    ("Mug Hanging (Hard)", "DP", "0.0", "0.0", "0.3", "0.6"),
    ("Mug Hanging (Hard)", "PointVLA", "13.5", "1.7", "16.2", "1.9"),
    ("Pick Apple Messy", "DP3 (Point Cloud)", "5.7", "4.5", "10.7", "4.0"),
    ("Pick Apple Messy", "DP3 (Point Cloud+RGB)", "6.7", "2.3", "28.7", "9.5"),
    ("Pick Apple Messy", "DP", "3.3", "1.5", "6.0", "5.0"),
    ("Pick Apple Messy", "PointVLA", "9.3", "2.8", "31.5", "4.7"),
)


def pm(mean: str, sd: str) -> str:
    return f"{mean}{PM}{sd}"


def main() -> None:
    print(f"work_plan {WORK_PLAN}")
    print(
        "paper_figures: official Table 1 / Figure 7 / Figure 8 / 0.64 / "
        "Table 2 cells are paper figures, not a RoboTwin or UR5e reproduction"
    )
    print(
        "already_taught_not_new: official skip-block analysis, official 32 "
        "blocks, official first 11 / up to five consecutive blocks / five "
        "injection blocks, official height-adaptability and real-vs-photo "
        "qualitative failure modes, and the already-taught house-spaced "
        "3 mm / 52 mm fact"
    )
    print(
        "card_counts_not_new: the resource card already states 3 seeds with "
        "100 tests each and DexVLA 2B Qwen2-VL + 1B ScaleDP / 32 DiT blocks"
    )
    print()

    print(f"official_table1 caption: {TABLE1_CAPTION}")
    print("official_table1 title typography: Table 1. (period after the number)")
    print("official_table1 caption break: bimanual (line-break hyphen biman-ual)")
    print(f"official_table1 header: {TABLE1_HEADER}")
    print("official_table1 spanning: Packing Laundry Detergent over steps 1 2 3 4 5")
    for method, s1, s2, s3, s4, s5, avg in TABLE1_ROWS:
        print(
            f"official_table1 {method}: {s1} | {s2} | {s3} | {s4} | {s5} | {avg}"
        )
    print("official_table1 failed later step typography: lone official 0, not 0/11")
    print("official_table1 OpenVLA citation: OpenVLA [24]")
    print()

    avg_point = Decimal("2.36")
    avg_dex = Decimal("1.72")
    margin = avg_point - avg_dex
    # Official prose "by 0.64". Toy uses ASCII minus; official numbers kept
    # at official precision. This labelled 手算 matches 2.36 - 1.72 = 0.64.
    print(
        "official_p7 prose: As shown in Table 1, PointVLA achieves the "
        "highest average length in long-range tasks, surpassing DexVLA, "
        "a strong baseline, by 0.64."
    )
    print(f"hand_calc official Avg. Len. margin: 2.36 - 1.72 = {margin} 手算")
    print("hand_calc note: 2.36 and 1.72 are official Table 1 Avg. Len. cells")
    print()

    print(f"official_figure7 caption: {FIG7_CAPTION}")
    print(f"official_figure7 header: {FIG7_HEADER}")
    print(f"official_figure7 row: {FIG7_ROW}")
    print(
        "official_figure7 note: qualitative real-vs-photo failure of "
        "OpenVLA and DexVLA is already taught; official 0/3 vs 3/3 is new"
    )
    print()

    print(f"official_figure8 caption: {FIG8_CAPTION}")
    print(
        "official_figure8 caption roman: Even if the model is trained on a "
        "standard height, when PointVLA encounters different table heights "
        "at test time, it can adapt to the new height and successfully "
        "complete the task. In contrast, conventional 2D vision-based "
        "imitation learning methods fail completely."
    )
    print("official_figure8 caption break: different (line-break hyphen dif-ferent)")
    print(f"official_figure8 {FIG8_CALLOUTS}")
    print(f"official_figure8 header: {FIG8_HEADER}")
    print(f"official_figure8 row: {FIG8_ROW}")
    print(
        "official_figure8 typography: no printed Success Rate row label; "
        "no official training-height 3mm table row"
    )
    print(
        "official_s45 height typography: this foam layer was 3mm thick; "
        "we increased the foam thickness to 52mm"
    )
    print(
        "official_s45 citations as printed: OpenVLA [25], DP [9], "
        "ScaleDP-1B [57], and DexVLA [46]"
    )
    print(
        "official_figure8 note: the 3-to-52 height fact is already taught "
        "in house-spaced 3 mm / 52 mm; official 0/5 vs 5/5 is new; official "
        "tight 3mm / 52mm is official typography when quoting the official "
        "height sentences"
    )
    print()

    print("official_p2 typography: AglieX arms resembling the Aloha platform.")
    print(
        "official_s41 embodiment: Bimanual AgileX. Two 6-DoF AgileX arms, "
        "each with a wrist-mounted camera and a base camera."
    )
    print("official_s41 typography: keep as-printed AglieX on p. 2; later AgileX")
    print("official_s41 UR5e collection rate: tight 15Hz")
    print("official_s41 AgileX wrist-camera sentence: tight 30Hz")
    print("official_s41 UR5e space: 14-dimensional configuration and action space")
    print("official_s41 RoboTwin platform: 14-degree-of-freedom")
    print()

    print(
        "official_table2 protocol: In all experiments, we use a standard "
        f"image resolution of 320 {TIMES} 180 for camera input, including "
        "the L515 and the top camera."
    )
    print(
        "official_table2 protocol: The tests were conducted using datasets "
        "of 20 and 50 samples."
    )
    print(
        "official_table2 protocol: Following the training setup in RoboTwin, "
        "the policy was trained using three random seeds (0, 1, 2) without "
        "cherry picking for each experiment. Each policy was then tested "
        "100 times, yielding three success rates."
    )
    print("official_table2 protocol typography: 320 \u00d7 180 (U+00D7 with spaces)")
    print("official_table2 seeds typography: (0, 1, 2); wording tested 100 times")
    print()

    print(f"official_table2 caption: {TABLE2_CAPTION}")
    print(f"official_table2 header: {TABLE2_HEADER}")
    print("official_table2 plus-minus typography: space, U+00B1, space")
    for task, method, m20, s20, m50, s50 in TABLE2_CELLS:
        print(
            f"official_table2 {task} / {method}: {pm(m20, s20)} / {pm(m50, s50)}"
        )
    print()

    print("code_change_after_first_run None")
    print(
        "official Table 1 / Figure 7 / Figure 8 / 0.64 / Table 2 cells: 以论文为准"
    )
    print(
        "DexVLA weights, GPU, UR5e / AgileX, RealSense, and RoboTwin: 本页未运行"
    )


if __name__ == "__main__":
    main()
