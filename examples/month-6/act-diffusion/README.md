# Lesson 2: imitation learning II, multimodal demos, ACT and diffusion / 第 2 课：模仿学习（二），多模态示范、ACT 与扩散策略

`multimodal.py` uses only the Python standard library and fixed seeds. A point gripper must pass a 0.3 m block; the
expert goes round it on the left or the right, 50/50, after a straight lead-in to a fork at (0, 0.2). Every policy
looks at the 10 recorded frames nearest the current position and differs only in what it does with them: average
their actions (what a squared-error network learns), sample one, play an action chunk of 4, 8 or 16 steps from one,
or run 20-step DDPM sampling with the exact denoiser of those frames (what a diffusion policy's network approximates).
`multimodal.py` 只用 Python 标准库并固定随机种子。点状夹爪要绕过一个 0.3 m 的方块；专家先直行到 (0, 0.2) 的岔口，再以
50/50 的概率从左或从右绕过。每个策略都看离当前位置最近的 10 个录制帧，只在“怎么用它们”上不同：取动作均值（平方误差网络
学到的东西）、随机采一个、从其中一个播放 4、8 或 16 步的动作块，或者用这些帧的精确去噪器做 20 步 DDPM 采样（扩散策略的
网络所逼近的东西）。

```bash
python3 multimodal.py
```

No hardware needed. Output quoted in the lesson as **simulated output / 仿真输出**; checked by
`examples/month-6/check.sh` against `examples/month-6/expected/multimodal.txt`.
不需要硬件。课程中以“仿真输出”引用；由 `examples/month-6/check.sh` 与 `examples/month-6/expected/multimodal.txt` 比对。

## hybridvla_action_ensemble_toy.py

HybridVLA-style collaborative action ensemble (arXiv 2503.10631, Section 3.3): one AR head (64 bins, token confidence) and one diffusion head as error models, and the confidence-gated average at θ = 0.96; four regimes (precision, semantic, mixed, easy_precision), five seeds, common random numbers. No training and no time step. Checked by `examples/month-6/check.sh`. HybridVLA weights and a GPU are not run here; paper numbers are per the paper. Not CogACT's ensemble over time, not ACT vs DP.
HybridVLA 式协同动作集成（arXiv 2503.10631 第 3.3 节）：一个 AR 头（64 个区间、词元置信度）和一个扩散头作为误差模型，θ = 0.96 时按置信度门控取平均；四种情形（precision、semantic、mixed、easy_precision），5 个种子，共用随机数。没有训练，也没有时间步。由 `examples/month-6/check.sh` 核对。HybridVLA 权重与 GPU 本页未运行；论文数字以论文为准。不是 CogACT 的时间集成，也不是 ACT 对比 DP。

```bash
python3 hybridvla_action_ensemble_toy.py
```

## flare_future_latent_alignment_toy.py

FLARE-style future latent alignment (arXiv 2505.15659, eqs 2–3) as a linear stand-in: action loss only vs action loss + λ·(−cos) between future tokens and a frozen embedding of the future observation (λ = 0.2, the paper's value) vs λ = 2.0; two regimes (delayed with action-free samples, reactive), five seeds, common random numbers, full-batch gradient descent. Checked by `examples/month-6/check.sh`. GR00T N1 / RoboCasa / GR-1 / GPU are not run here; paper numbers are per the paper. Not CogACT, not HybridVLA, not InternVLA-A1's explicit foresight.
FLARE 式未来潜变量对齐（arXiv 2505.15659 式 2–3）的线性替身：仅动作损失 vs 动作损失 + λ·(−cos)（未来 token 与未来观测冻结嵌入的余弦，λ = 0.2 为论文取值）vs λ = 2.0；两种情形（含无动作样本的 delayed、reactive），5 个种子，共用随机数，全批量梯度下降。由 `examples/month-6/check.sh` 核对。GR00T N1 / RoboCasa / GR-1 / GPU 本页未运行；论文数字以论文为准。不是 CogACT、HybridVLA，也不是 InternVLA-A1 的显式预见。

```bash
python3 flare_future_latent_alignment_toy.py
```

## act_cvae_official_training_toy.py

Official Algorithm 1 CVAE losses (Zhao et al., arXiv 2304.13705 v1) on a synthetic low-dimensional stand-in: labelled hand calculation of L = L_reconst + βL_reg at official TABLE III ASCII `beta` `10`, official TABLES I–II cells as paper figures, and a β=0 arm that is a stand-in for official Fig. 8(c) “No CVAE” / VI-B L1 no-CVAE, not a rerun of that experiment. Stdlib only, five seeds, common initial weights. Checked by `examples/month-6/check.sh`. Real ACT / ALOHA / GPU are not run here; paper numbers are per the paper. Not a transformer, not MuJoCo, and not a rewrite of `multimodal.py`.
官方 Algorithm 1 的 CVAE 损失（Zhao 等人，arXiv 2304.13705 v1）在合成低维替身上：在官方 TABLE III 的 ASCII `beta` `10` 下手算 L = L_reconst + βL_reg，官方 TABLES I–II 单元格作为论文数字，以及一条 β=0 臂，作为官方 Fig. 8(c) “No CVAE” / VI-B L1 无 CVAE 的替身，而不是那次实验的复现。只用标准库，5 个种子，共用初始权重。由 `examples/month-6/check.sh` 核对。真实 ACT / ALOHA / GPU 本页未运行；论文数字以论文为准。不是 Transformer，不是 MuJoCo，也不是对 `multimodal.py` 的改写。

```bash
python3 act_cvae_official_training_toy.py
```
