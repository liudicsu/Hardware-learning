# Quasi-Direct Drive (QDD) actuator sizing / 准直驱（QDD）执行器选型

Standard-library Python toy model for Month 12 Lesson 12.3 (`qdd-actuator-sizing`).
第 12 个月第 12.3 课（`qdd-actuator-sizing`）的 Python 标准库玩具模型。

## Run / 运行

From the repository root / 在仓库根目录运行：

```bash
python3 examples/month-12/qdd-actuator-sizing/qdd_actuator_toy.py
bash examples/month-12/check.sh
```

## What it checks / 校验内容

- Hand-calculation checkpoints `C1`–`C6`: effective actuator scaling (`K_Ta`, `K_Ma`, `J_a`), gear-ratio-invariant motor metrics (`S_M`, `S_T`) and general vs ideal `K_M`, thin-ring gap-radius scaling vs measured ratio, 1-DOF impact mitigation factor (`IMF_1D`), hot-copper continuous torque envelope (`tau_cont`), and SVPWM no-load speed ceiling plus ODRI Solo torque check.
- Deterministic 5-seed CRN comparison of `A_qdd_6to1` (`N = 6`), `B_direct_drive_1to1` (`N = 1`), and `C_high_ratio_50to1` (`N = 50`) across `R1_dynamic_trot`, `R2_impact_compliance`, and the pre-declared losing regime `R3_static_hold_heavy_lose`.
- All outputs are simulated toy numbers, not physical dynamometer measurements / 所有输出均为仿真玩具数值，并非实机测功机测量值。
