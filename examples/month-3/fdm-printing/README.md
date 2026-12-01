# Lesson 2: 3D printing, materials, calibration & tolerances / 第 2 课：3D 打印，材料、校准与公差

**`snap_fit.py`**: strain and push-on force of a printed cantilever snap-fit arm (straight-beam formulas). The strain limits are cautious rules of thumb, not datasheet values.
打印悬臂卡扣的应变与扣合力（直梁公式）。应变上限是保守的经验值，不是材料手册数据。

```bash
python3 snap_fit.py
```

**`esp32_case.scad`**: a two-part snap-fit case for an ESP32-S3-DevKitC-1 with its headers soldered pins down. Board size from Espressif's v1.1 drawing (62.74 × 25.40 mm); clones differ, so measure yours. The snap arms use the numbers checked by `snap_fit.py`.
ESP32-S3-DevKitC-1（排针朝下焊接）的两件式卡扣外壳。板子尺寸来自乐鑫 v1.1 图纸（62.74 × 25.40 mm），兼容板尺寸不同，请自己测量。卡扣臂尺寸与 `snap_fit.py` 中检查过的一致。

```bash
openscad -o esp32_case.stl esp32_case.scad                     # both parts side by side / 两件并排
openscad -D 'part="base"' -o base.stl esp32_case.scad          # one part / 单件
openscad -D 'part="clash"' -o clash.stl esp32_case.scad        # interference check: "top level object is empty" = no clash
python3 ../cad-parametric/stl_info.py esp32_case.stl
```

Set `clearance` and `fit` to the numbers from your tolerance gauge first. The lid prints flat with its arms standing up, so they bend across the layers: if one snaps, print the lid on its side or use PETG.
先把 `clearance` 和 `fit` 改成你的公差测试件测出的数值。盖子平放打印时卡扣臂是竖着的，弯曲方向垂直于层线：如果断了，就把盖子侧放打印，或改用 PETG。

**`pressure_advance_corner_toy.py`**: synthetic 1-D compressible-melt model of pressure / linear advance on a shared corner path (K = 0, a tuned K, 3 × the tuned K; five seeds, common random numbers). Not Marlin's or Klipper's planner; no printer was run.
压力提前 / Linear Advance 的合成一维可压缩熔体模型：同一拐角路径上比较 K = 0、调好的 K 与 3 倍 K（5 个种子，共用随机数）。不是 Marlin 或 Klipper 的规划器，本页未运行打印机。

```bash
python3 pressure_advance_corner_toy.py
```

Rendered and checked in software only; not printed by the site editor. / 只在软件中渲染和检查过，本站编者没有打印过。

**`rajkumar_flexural_tables_toy.py`**: reprints official Table 1 typography, the official three-point-bending contract including `L= 2.45 inch` = 62.23 mm, official unused Eqs. (2), (3) and (6), and official Table 2 cells as paper figures (stdlib only). Not an Instron, not ASTM, not Dremel, not a rewrite of the existing anisotropy toy; official numbers 以论文为准; 本页未运行.
重印官方 Table 1 排印、含 `L= 2.45 inch` = 62.23 mm 的官方三点弯曲约定、官方未用过的 Eq. (2)、(3) 与 (6)，以及作为论文数字的官方 Table 2 单元格（只用标准库）。不是 Instron、ASTM 或 Dremel，也不是对已有各向异性玩具的改写；官方数字以论文为准；本页未运行。

```bash
python3 rajkumar_flexural_tables_toy.py
```
