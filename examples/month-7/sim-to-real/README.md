# sim-to-real

- `sysid_fit.py` — fit a 1st-order lag τ from a synthetic step response (rel err < 5 %).
- `randomize_eval.py` — domain-randomisation scan over friction × delay × z-bias with Wilson intervals.
- `contact_dr_toy.py` — contact-parameter DR (friction µ, mass) vs latency-only randomisation: both arms tune the same push speed with the same budget and seed stream, then are scored at nominal and shifted µ / mass. Not sysid; toy friction ≠ MuJoCo. 接触参数域随机化与仅延迟随机化的公平对比；非系统辨识；玩具摩擦 ≠ MuJoCo；真机本页未运行。

Hardware steps in the lesson are marked「需硬件」/ "needs hardware".

- `peng_dynamics_randomization_tables_toy.py` — official Table I ranges and the log / uniform sampling rule, official △t ∼ △t₀ + Exp(λ) contracts, Algorithm 1 with official k = 0.8, and official Tables II–III as paper figures, on a declared 1-D mass-damper stand-in (stdlib). Fetch / MuJoCo / PhaseSpace 本页未运行. / 官方 Table I、动作步长约定、算法 1 与 k = 0.8、Table II–III 论文数字；一维质量-阻尼替身；真机本页未运行。
