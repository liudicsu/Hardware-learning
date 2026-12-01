# Lesson 6: Design your own gripper fingers / 第 6 课：设计你自己的夹爪手指

**`grip_force.py`**: how hard a two-finger gripper must squeeze so an object does not slip, for PLA and TPU fingers. The friction values are rough guesses: measure yours with a tilted board (μ = tan angle).
两指夹爪需要多大夹紧力才不打滑（PLA 与 TPU 手指）。摩擦系数只是粗略估计，请用斜板法自己测（μ = tan 角度）。

```bash
python3 grip_force.py
```

**`finray_finger.scad`**: a parametric fin-ray style finger to print in TPU (two thin flanks joined by ribs). The mounting block is generic: measure the jaw you bolt it to. For the SO-101 itself, start from the STEP files in the [SO-ARM100 repository](https://github.com/TheRobotStudio/SO-ARM100).
可用 TPU 打印的参数化鳍条结构手指（两片薄侧壁由肋条相连）。安装块是通用的，请按你的夹爪实测修改。给 SO-101 设计手指时，请从 SO-ARM100 仓库里的 STEP 文件开始。

```bash
openscad -o finray_finger.stl finray_finger.scad
python3 ../cad-parametric/stl_info.py finray_finger.stl 1.21     # TPU density ≈ 1.21 g/cm³
```

Rendered and checked in software only; not printed by the site editor. / 只在软件中渲染和检查过，本站编者没有打印过。

## Enrichment / 深化

`fingertip_retarget_toy.py`: lesson-defined 12-DoF planar multifinger retarget (joint-angle copy vs fingertip IK) under human/robot link ratio, joint limits, partially unreachable targets and a scaled-target variant. Fixed seed; stdout checked by `examples/month-3/check.sh`. LEAP Hand 16 DoF is per its paper; no hand purchase; real mocap not run here.
课内定义的 12 自由度平面多指重定向（关节角拷贝 vs 指尖 IK），含人/机杆长比、关节限位、部分不可达目标与缩放目标变体。固定种子；输出由 `examples/month-3/check.sh` 核对。LEAP Hand 16 DoF 以论文为准；不要求购买；真机动捕本页未运行。

```bash
python3 fingertip_retarget_toy.py
```

`jamming_gripper_holding_force_toy.py`: Brown et al. arXiv 1009.4444 v2 holding-force stand-in (unjammed vs friction-only vs friction plus membrane-seal suction) on shared contact-angle draws. Stdlib; stdout checked by `examples/month-3/check.sh`. Paper fits and the volume-change remark are 以论文为准; no real bag or pump is started.

```bash
python3 jamming_gripper_holding_force_toy.py
```

`leap_official_tables_toy.py`: official Shaw, Agarwal, Pathak arXiv 2309.06440 v1 cost / assembly wordings, official `595g` and `20 Hz`, official Eq. (1), and official TABLES I–VII cells as paper figures, plus a labelled 手算 of official `w` and Eq. (1) on declared toy inputs. Stdlib; stdout checked by `examples/month-3/check.sh`. Official paper figures 以论文为准; real LEAP assembly / teleoperation / VideoDex / sim2real / GPU 本页未运行.
官方 Shaw、Agarwal、Pathak arXiv 2309.06440 v1 的成本 / 装配表述、官方 `595g` 与 `20 Hz`、官方式 (1)，以及作为论文数字的官方 TABLES I–VII 单元格，并在已声明的玩具输入上对官方 `w` 与式 (1) 做带标签手算。标准库；输出由 `examples/month-3/check.sh` 核对。官方论文数字以论文为准；真实 LEAP 装配 / 遥操作 / VideoDex / sim2real / GPU 本页未运行。

```bash
python3 leap_official_tables_toy.py
```
