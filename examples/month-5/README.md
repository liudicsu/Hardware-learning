# Month 5 examples / 第 5 个月示例

One folder per lesson; each folder's README lists what it contains and how to run it.
每课一个目录，目录里的 README 写明内容和运行方法。

| Lesson / 课程 | Folder / 目录 | What / 内容 | Checked by / 验证方式 |
| --- | --- | --- | --- |
| 1 Control theory: model, then frequency domain / 控制理论：建模与频域 | [`control-modelling/`](control-modelling/) | `joint_freq.py` (in `tools/sim/models/`): identification, Bode data, margins / 参数辨识、伯德数据、裕度 | `tools/sim/reproduce.sh` (toy model / 玩具模型) |
| 2 State space, LQR and MPC / 状态空间、LQR 与 MPC | [`state-space-lqr/`](state-space-lqr/) | `lqr_sim.py` (in `tools/sim/models/`): cart-pole LQR, MPC on the arm joint / 小车倒立摆 LQR、关节 MPC | `tools/sim/reproduce.sh` (toy model / 玩具模型) |
| 3 Kinematics: FK, numerical IK, singularities / 运动学：正解、数值逆解、奇异点 | [`kinematics-ik/`](kinematics-ik/) | `kinematics.py` (in `tools/sim/models/`) / 正运动学、阻尼最小二乘逆解、奇异点 | `tools/sim/reproduce.sh` (toy model / 玩具模型) |
| 4 Camera calibration and pixel to 3D / 相机标定与像素到三维 | [`camera-calibration/`](camera-calibration/) | `make_views.py`, `calibrate.py`, `pixel_to_table.py`: synthetic photos, OpenCV calibration, ray-plane intersection / 合成照片、OpenCV 标定、射线与平面求交 | `tools/sim/m5/run.sh` (synthetic images, real OpenCV / 合成图像、真实 OpenCV) |
| 5 Pick and place with MoveIt 2 / 用 MoveIt 2 做抓放 | [`moveit-pick-place/`](moveit-pick-place/) | `bringup.launch.py`, `moveit_py.yaml`, `pick_place.py`: the Panda on mock hardware, OMPL and Pilz, attached collision objects / mock 硬件上的 Panda、OMPL 与 Pilz、附着碰撞体 | `tools/sim/m5/run.sh` (real MoveIt 2 on mock hardware / mock 硬件上的真实 MoveIt 2) |

## Install for Lessons 4 and 5 / 第 4、5 课的安装

Lessons 1–3 need only Python 3. Lesson 4 needs NumPy and OpenCV; Lesson 5 needs ROS 2 Jazzy with MoveIt 2. [`pixi.toml`](pixi.toml) installs all of it from RoboStack's packages on any 64-bit Linux, without touching the system:
第 1–3 课只需要 Python 3。第 4 课需要 NumPy 和 OpenCV；第 5 课需要带 MoveIt 2 的 ROS 2 Jazzy。[`pixi.toml`](pixi.toml) 在任意 64 位 Linux 上用 RoboStack 的包装好全部依赖，不改动系统：

```bash
cd examples/month-5
pixi install          # Python, NumPy, OpenCV, ROS 2 Jazzy, MoveIt 2 (about 4 GB / 约 4 GB)
pixi run sim          # = bash ../../tools/sim/m5/run.sh
pixi shell            # a shell with python3 (numpy, cv2), ros2 and MoveIt 2 / 带 python3（numpy、cv2）、ros2 与 MoveIt 2 的 shell
```

For Lesson 4 alone, `pip install numpy opencv-python` is enough. On Ubuntu 24.04, Lesson 5's packages are the apt packages with the same names (`sudo apt install ros-jazzy-moveit ros-jazzy-moveit-py ros-jazzy-moveit-resources-panda-moveit-config`, plus `ros-jazzy-ros2-control ros-jazzy-ros2-controllers`).
只做第 4 课的话，`pip install numpy opencv-python` 就够了。在 Ubuntu 24.04 上，第 5 课的依赖就是同名的 apt 包（`sudo apt install ros-jazzy-moveit ros-jazzy-moveit-py ros-jazzy-moveit-resources-panda-moveit-config`，再加 `ros-jazzy-ros2-control ros-jazzy-ros2-controllers`）。

The site editor ran everything on Debian 13 with this `pixi.toml`, not on Ubuntu and not on a real robot or camera.
本站编者在 Debian 13 上用这份 `pixi.toml` 运行了全部示例，不是在 Ubuntu 上，也没有用真机或真实相机。

## Follow-up enrichment toys / 后续深化玩具

- `control-modelling/sysid_pe_compare_toy.py` — PE vs step, fair energy
- `state-space-lqr/lqr_model_error_toy.py` — observer vs oracle_fullstate under model error

```bash
bash examples/month-5/check.sh
```

## Batch-5 PR2 / 第5批 PR2

`camera-calibration/stereo_depth_sigma_toy.py`: standard-library synthetic model; all expected output in `expected/stereo_depth_sigma_toy.txt`, checked by `check.sh`. No new dependency or hardware result. / 标准库合成模型，输出由 `check.sh` 对照；无新增依赖，不是硬件结果。

`camera-calibration/eight_point_essential_toy.py`: standard-library synthetic two-view eight-point model (raw / Hartley / calibrated coordinates); all expected output in `expected/eight_point_essential_toy.txt`, checked by `check.sh`. No new dependency or hardware result. / 标准库合成两视图八点法模型，输出由 `check.sh` 对照；无新增依赖，不是硬件结果。

## Batch-20 PR2 / 第20批 PR2

`camera-calibration/rolling_vs_global_shutter_toy.py`: standard-library synthetic row-scan model (global vs rolling vs slow rolling readout of one moving edge), no hardware; expected output in `expected/rolling_vs_global_shutter_toy.txt`, included in `check.sh`. Real camera 本页未运行. / 标准库合成的逐行扫描模型（全局快门、卷帘快门与慢速读出），不是硬件测量，输出由 `check.sh` 核对。

## state-space-lqr/ — LQG: a Kalman filter with the same LQR gain / LQG：卡尔曼滤波器配同一个 LQR 增益

`state-space-lqr/lqg_kalman_lqr_separation_toy.py`: standard-library synthetic mass-damper with a full-state oracle, a Kalman filter from the true noise covariances, two pole-placed Luenberger observers and a misspecified Kalman filter, all with the same LQR gain (matched, noisy and quiet sensor) on shared initial-state and noise draws; no hardware; expected output in `expected/lqg_kalman_lqr_separation_toy.txt`, included in `check.sh`. Real plant / IMU 本页未运行. / 标准库合成的质量-阻尼对象：全状态 oracle、按真实噪声协方差设计的卡尔曼滤波器、两个极点配置的 Luenberger 观测器和噪声模型写错的卡尔曼滤波器共用同一 LQR 增益，不是实测，输出由 `check.sh` 核对。


## state-space-lqr/ — Official CE295 building-thermal observability / 官方 CE295 建筑热区可观性

`state-space-lqr/ce295_building_thermal_observability_toy.py`: stdlib synthetic check of official CE295 Table 1 / Eq. (28) / eig(A) / Remark 3.2 / Algorithm 5.1 and wiki-lqg continuous duality; expected in `expected/ce295_building_thermal_observability_toy.txt`, included in `check.sh`. Real building 本页未运行. / 标准库合成核对官方 CE295 表 1 / 式 (28) / eig(A) / Remark 3.2 / Algorithm 5.1 与 wiki-lqg 连续对偶，不是实测，输出由 `check.sh` 核对。

## control-modelling/ — Nyquist stability criterion / Nyquist 稳定性判据

`control-modelling/nyquist_stability_criterion_toy.py`: standard-library synthetic Nyquist stability-criterion model (first-phase-margin-only accept, encirclement count Z = N + P, any-healthy-margin accept) on shared declared linear plants and a deterministic omega grid; not a rewrite of the Bode helpers, Smith or computed-torque toys, and not the sampling Nyquist frequency; expected output in `expected/nyquist_stability_criterion_toy.txt`, included in `check.sh`. Real plant / analyser 本页未运行. / 标准库合成的 Nyquist 稳定性判据模型，在共享的声明线性对象和确定性 ω 网格上比较只看第一个相位裕度、按 Z = N + P 计数和把任一健康裕度当成稳定的判定；不改写 Bode 辅助程序、Smith 或计算力矩玩具，也不是采样 Nyquist 频率；输出由 `check.sh` 核对。

## control-modelling/ — Matrioshka model-order selection / Matrioshka 嵌套模型选阶

`control-modelling/sysid_model_order_selection_toy.py`: standard-library synthetic fixed-design (`Phi_V = Phi`) check of De Nicolao (1997) Eq. (7) `E[SSR^V] = sigma^2(N + q + r)`, `FPE`, `AIC`, and `MDL` across nested polynomial models `M_1..M_6` (five CRN seeds, three regimes plus a matched-variance non-Gaussian sensitivity check; training `SSR` pre-declared lose kept); expected output in `expected/sysid_model_order_selection_toy.txt`, included in `check.sh`. Real plant / bench 本页未运行. / 标准库合成固定设计（`Phi_V = Phi`）核对 De Nicolao (1997) 式 (7) `E[SSR^V] = sigma^2(N + q + r)` 与 `FPE`、`AIC`、`MDL` 在嵌套多项式模型 `M_1..M_6` 上的表现（5 个共享随机数种子、三个工况加同方差非高斯噪声敏感性核对，保留训练集 `SSR` 落败臂），输出由 `check.sh` 核对。
