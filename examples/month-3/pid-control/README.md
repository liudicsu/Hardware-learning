# Lesson 4: PID & control, windup and cascade loops / 第 4 课：PID 与控制，积分饱和与串级回路

**`balancer_cascade/`**: Month 2's balancer (inner PD on pitch at 200 Hz) plus an outer PI loop on wheel speed at 25 Hz that moves the inner loop's setpoint, with anti-windup and a ±3° limit.
在第 2 个月平衡车（200 Hz 俯仰角 PD 内环）的基础上，加一个 25 Hz 的轮速 PI 外环来调整内环设定值，带抗积分饱和和 ±3° 限幅。

Board / 开发板: Arduino Uno + TB6612FNG + two gearmotors with encoders + MPU-6050, wired as in Month 2 Lesson 6, plus:
接法同第 2 个月第 6 课，另加：

| Encoder / 编码器 | Uno |
| --- | --- |
| left A / 左 A | D2 (interrupt / 中断) |
| left B / 左 B | D10 |
| right A / 右 A | D3 (interrupt / 中断) |
| right B / 右 B | D11 |
| VCC / GND | 5 V / GND |

```bash
arduino-cli compile -b arduino:avr:uno examples/month-3/pid-control/balancer_cascade
```

Get the inner loop balancing first and copy your Month 2 `KP`/`KD` into the sketch. `METERS_PER_COUNT` assumes a 12 CPR encoder, a 30:1 gearbox and 65 mm wheels, counting rising edges of A only: change it for your motors. The outer gains (3 and 3) are a cautious start; the lesson's model liked 12 and 12.
先让内环能站稳，再把第 2 个月调好的 `KP`/`KD` 填进来。`METERS_PER_COUNT` 假设 12 CPR 编码器、30:1 减速箱、65 mm 车轮、只数 A 相上升沿，请按你的电机修改。外环增益（3 和 3）是保守的起点，课程里的模型用的是 12 和 12。

The lesson's output for this sketch comes from simavr with the simulated MPU-6050 and injected encoder pulses; no motors or robot physics are simulated (**simulated output / 仿真输出**). The models are [`pid_sim.py`](../../../tools/sim/models/pid_sim.py) and [`cascade_sim.py`](../../../tools/sim/models/cascade_sim.py). Not run on a real robot by the site editor.
课程中这个程序的输出来自 simavr、模拟的 MPU-6050 和注入的编码器脉冲，没有模拟电机和车身物理。本站编者没有在真车上运行过。

**`notch_vs_lead_resonant_toy.py`**: synthetic LTI joint with a compliant mode; PID, PID + notch, PID + lead–lag and a notch 30 % off the mode on shared steps, loads and sensor noise (five seeds, common random numbers). No servo or modal test was run.
合成线性时不变关节加一个柔性模态：在共用阶跃、负载和传感器噪声下比较 PID、PID + 陷波、PID + 超前–滞后，以及偏离模态 30 % 的陷波（5 个种子，共用随机数）。本页未运行真实伺服或模态测试。

```bash
python3 notch_vs_lead_resonant_toy.py
```

**`pid_setpoint_weighting_2dof_toy.py`**: synthetic LTI rigid joint; plain PID, PID with setpoint weights (b = 0.5, c = 0) and PID with only the derivative kick removed, on shared setpoint steps, load steps and sensor noise (five seeds, common random numbers). No servo was run.
合成线性时不变刚性关节：在共用设定值阶跃、负载阶跃和传感器噪声下比较普通 PID、设定值加权 PID（b = 0.5、c = 0）和只去掉微分冲击的 PID（5 个种子，共用随机数）。本页未运行真实伺服。

```bash
python3 pid_setpoint_weighting_2dof_toy.py
```

**`ziegler_nichols_ultimate_gain_toy.py`**: synthetic first-order lag with pure delay; the ultimate gain and period found by a P-only oscillation test, then classic Ziegler–Nichols PID, the no-overshoot row and P only on shared load steps and measurement noise (five seeds, common random numbers). No real plant or autotune was run.
合成一阶滞后加纯滞后对象：先用只有 P 的振荡试验找出临界增益与周期，再在共用负载阶跃和测量噪声下比较经典 Ziegler–Nichols PID、no overshoot 行和只用 P（5 个种子，共用随机数）。本页未运行真实对象或自整定。

```bash
python3 ziegler_nichols_ultimate_gain_toy.py
```

**`ziegler_nichols_pi_pd_pessen_toy.py`**: synthetic first-order lag with pure delay; official Ziegler–Nichols leftover rows PI, PD and Pessen Integral Rule on shared load steps and measurement noise (five seeds, common random numbers), keeping PD's pre-declared load-offset loss. Classic / no-overshoot / P-only stay on the existing ultimate-gain toy. No real plant or autotune was run.
合成一阶滞后加纯滞后对象：在共用负载阶跃和测量噪声下比较官方 Ziegler–Nichols 未用行 PI、PD 与 Pessen 积分规则（5 个种子，共用随机数），并保留 PD 事先声明的负载静差输掉。经典 / no-overshoot / 只用 P 仍在已有 ultimate-gain 玩具里。本页未运行真实对象或自整定。

```bash
python3 ziegler_nichols_pi_pd_pessen_toy.py
```
