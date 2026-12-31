# Month 12 examples / 第 12 个月示例

Standard-library Python toy models for Month 12 (frontier robot hardware).
第 12 个月（前沿机器人硬件）的 Python 标准库玩具模型。

Run all checks from the repository root / 在仓库根目录运行全部校验：

```bash
bash examples/month-12/check.sh
```

| Lesson / 课程 | Folder / 目录 | What it checks / 校验内容 |
| --- | --- | --- |
| 12.1 CAN-FD bit timing & TDC | `canfd-bittiming-tdc/` | Linux SocketCAN `can_calc_bittiming` / `can_calc_tdco` integer checkpoints and 3-regime TDC eye-margin toy / Linux SocketCAN 位时序与 TDC 整数检核及三工况眼图裕量玩具 |
| 12.2 Capstan drives & tendon-driven mechanisms | `capstan-tendon-mechanisms/` | Euler-Eytelwein capstan & routing checkpoints (C1-C6) and 3-regime antagonistic pretension toy / Euler-Eytelwein 绞盘与导向检核点（C1-C6）及三工况拮抗预紧玩具 |
| 12.3 Quasi-direct-drive (QDD) actuator sizing | `qdd-actuator-sizing/` | Motor constant, invariant metrics, impact mitigation & thermal-speed checkpoints (C1-C6) plus 3-regime CRN sizing toy / 电机常数、不变指标、冲击缓解与热-速度检核点（C1-C6）及三工况 CRN 选型玩具 |
