# Month 7 plan: Simulation, reinforcement learning & 3D perception

Current / 当前：**M7 4590 min**, Batch-43 PR1. Earlier entries below retain their historical totals.

## Batch-43 PR1 — Official PointVLA Table 1 cells, official Figure 7 Success Rate, official Figure 8 height-adaptability cells, official 0.64, and official Table 2 RoboTwin cells on depth-pointcloud (+180)

Base `2df99fe46c68b53847140e3c713c6aa744069a73` (batch-42 PR1 #225 squash-merged; site **48240**). PR1 on M7 host: **M7 4410→4590 (+180)**. Site **48240→48420** (48420=48240+180), typography `48 420`, still 71 lessons. Host `depth-pointcloud` 810→990. M3 stays 4410; M6 stays 4560; M8 and M11 stay 4710; M9 and M10 stay 4650.

- **H1 / 7.5 depth-pointcloud: 810→990 (+180).** Official Li et al. arXiv 2503.07511 v1 Table 1 cells, official Figure 7 Success Rate `0/3` vs `3/3`, official Figure 8 height-adaptability cells `0/5` vs `5/5` (header `Table Height/ Model`, tight `52mm`, no printed Success Rate row label, no training-height row), official prose `by 0.64` with the labelled 手算 `2.36 − 1.72 = 0.64`, and official Table 2 RoboTwin cells as paper figures, typography from rendered pages including official `Table 1.` / `Table 2.` periods, official tight `3mm` / `52mm` when quoting official height sentences, official `320 × 180` (U+00D7 with spaces), official `47.7 ± 7.4` (U+00B1 with spaces), official as-printed `OpenVLA [24]` vs `[25]`, and official p. 2 `AglieX` vs later official `AgileX`. Official PDF sha256 `a95e4b96250e1cbc45a7c5bea3c94460ec4fc55c80a9cebdb156a2b5d892b521` (8891041 B, 11 pages; content-disposition `2503.07511v1.pdf`). Toy `pointvla_official_tables_toy.py`. Official first run 2026-12-02 07:03:48 Asia/Shanghai; expected sha256 `1b8880cfefd49d8bb8a2e5fbbd7d697c28aec194425621edb8989de8d3be335a` (9301 B, 116 lines); toy sha256 `3f2439bc9097bca51cdd5d9cb00bc8422de060d647b6fae9eb436efac64e8472`. Official `expected/` was not retuned. Parent-style rerun byte-identical. Post-first-run changes: none. Already-taught skip-block / 32 blocks / five injection / house-spaced `3 mm` / `52 mm` and the already-stated “3 seeds with 100 tests each” only cross-referenced; official `0/5` / `5/5` and official `0/3` / `3/3` taught as new; official PointVLA Figure 6, official GraspVLA Tables 2–15, official QuickGrasp TABLE I / Algorithm 1 / Eqs. (1)–(8), and official DexCap TABLES I–IV not folded in; `resources.ts` was not rewritten. DexVLA weights / GPU / UR5e / AgileX / RealSense / RoboTwin 本页未运行. Existing host toys and expected files left byte-identical.

**Allocation / 安排:** 30+30+40+50+30=180 minutes.

**Site accounting / 全站核算:** **48420=48240+180**; **M7=4590**, **71 lessons**, typography `48 420`.

Current / 当前：**M7 4410 min**, Batch-39 PR1. Earlier entries below retain their historical totals.

## Batch-39 PR1 — Official Peng Table I, △t contracts, Algorithm 1, k = 0.8, and Tables II–III on sim-to-real (+180)

Base `e320056a23a5c33584898426daaba84481e12446` (batch-38 PR1 #221 squash-merged; site **47520**). PR1 on M7 host: **M7 4230→4410 (+180)**. Site **47520→47700** (47700=47520+180), typography `47 700`, still 71 lessons. Host `sim-to-real` 540→720. M8 and M11 stay 4710; M9 and M10 stay 4650; M1 stays 3450.

- **H1 / 7.4 sim-to-real: 540→720 (+180).** Official expected-return-across-dynamics objective, official Table I ranges and the official log / uniform sampling rule, official `△t ∼ △t₀ + Exp(λ)` / `0.002s` / 20-step / 5% / `0.01rad` contracts, official Algorithm 1, official §V HER probability `k = 0.8`, and official Tables II–III on the already-citing host `sim-to-real`. The new lesson and Summary sentence cross-reference the existing L8–L17 Peng / 1710.06537 citations and do not present Peng, 1710.06537, or dynamics randomisation as new; HER is cross-referenced to lesson 7.3 and is not presented as new. Official Peng v3 PDF sha256 `a15cb24630a11218865027024ae2353f80f46d40371b42dccb2b24e9d00d62d8` (2845918 B, 8 pages; content-disposition `1710.06537v3.pdf`). Toy `peng_dynamics_randomization_tables_toy.py`. Official first run 2026-12-01 18:28:21 Asia/Shanghai; expected sha256 `163cc695d44dd35e0f540a9ec81f647b7b73459b22bc2e5bcfff8d851c3ddbdd` (6482 B, 78 lines). Official `expected/` was not retuned. Parent-style rerun byte-identical. Pre-declared B_no_rand lose held (paired A−B success `0.3500+-0.1132`, clear, 5/5). C_fixed_dt and D_no_obs_noise were pre-declared to follow Table III direction (A at least as good); both came out as near-ties (`0.0400+-0.0720` and `0.0200+-0.0326`) and were kept, not retuned. Treating official Peng `k = 0.8` as Andrychowicz `k = 4` is false: held. 手算 `20 × 0.002s = 0.04s = △t₀` and `100 × 0.04s = 4s`, and Andrychowicz relabel share `4/(4+1)=0.8000`. Fetch / MuJoCo / PhaseSpace 本页未运行. Existing four host toys and four expected files left byte-identical. `resources.ts` was not rewritten.

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

**Site accounting / 全站核算:** **47700=47520+180**; **M7=4410**, **71 lessons**. M8 and M11 still 4710; M9 and M10 still 4650; M1 still 3450.

Current / 当前：**M7 4230 min**, Batch-38 PR1. Earlier entries below retain their historical totals.

## Batch-38 PR1 — Official SAC Eq. 1–4, α / reward-scale subsumption, and Tables 1–2 on rl-manipulation-sim (+180)

Base `8340e27bf68fd5407bfa01df7fe4bcd47b9650d6` (batch-37 PR1 #220 squash-merged; site **47340**). PR1 on M7 host: **M7 4050→4230 (+180)**. Site **47340→47520** (47520=47340+180), typography `47 520`, still 71 lessons. Host `rl-manipulation-sim` 600→780. M8 and M11 stay 4710; M9 and M10 stay 4650; M1 stays 3450.

- **H1 / 7.3 rl-manipulation-sim: 600→780 (+180).** Official Eq. (1)–(4) of the already-cited Soft Actor-Critic paper (arXiv 1801.01290v2), the official α / α→0 / reward-scale subsumption, and official Tables 1–2. The host already cites Haarnoja / 1801.01290 and gives a one-sentence replay-buffer contrast at L12; the new lesson and Summary sentence cross-reference that wording and do not present SAC, Haarnoja, or 1801.01290 as new. Official PDF re-fetched 2026-12-01 16:15:30 Asia/Shanghai, sha256 `5c33fae017d02f7025730f05198d4a6b103402822c8bbf48cbc5d8a0474c336a` (4388102 B, 14 pages; content-disposition `1801.01290v2.pdf`). Toy `sac_objective_tables_toy.py`. Official first run 2026-12-01 16:19:28 Asia/Shanghai; expected sha256 `977a8b19eb24083518d1b4b50ab26ac2c4b04a9661d223ee1d0cf535dad00322` (2778 B, 58 lines). Official `expected/` was not retuned. A typography-only space in official Eq. (2) (`∼ p` to `∼p`) was corrected before this official first run was recorded. Parent-style rerun byte-identical. Pre-declared lose held: (i) treating the already-printed HER-toy Q-learning step-size `alpha=0.35` as the paper’s temperature α is false; (ii) treating a later default α = 0.2, or automatic temperature tuning from an uncited follow-up, as official Table 1 or Table 2 of this v2 paper is false; (iii) dropping the entropy term (the official α → 0 limit) and still calling V the official soft value in Eq. (3) is false; (iv) treating Table 2’s reward scale 5 as universal is false (Humanoid-v1 is 20, Humanoid (rllab) is 10). 手算 official soft V `1.6931` versus dropped-entropy `1.0000`, labelled 手算 and not as a Table 1 / Table 2 entry. SB3 / ManiSkill / MuJoCo continuous-control 本页未运行. Existing `reward_shaping.py`, `her_sparse_grasp_toy.py`, `potential_based_shaping_toy.py`, and their three expected files left byte-identical. `resources.ts` was not rewritten. 1812.05905 automatic temperature and a later α = 0.2 default were not taught as official Table 1 / Table 2 of this v2 PDF.

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

**Site accounting / 全站核算:** **47520=47340+180**; **M7=4230**, **71 lessons**. M8 and M11 still 4710; M9 and M10 still 4650; M1 still 3450.

Current / 当前：**M7 4050 min**, Batch-27 PR2. Earlier entries below retain their historical totals.

## Batch-27 PR2 / 本月 H3 (+180)

Base `1e3f23f0534a5f3d84170efd2f01e0dc7f57a4e8` (batch-27 PR1 #207 squash-merged; site **44820**). PR2 on M7 host: **M7 3870→4050 (+180)**; M9 moves in the same PR on its own plan. Site **44820→45180** (45180=44820+180+180), still 71 lessons.

- **H3 / 7.3 rl-manipulation-sim: 420→600 (+180).** Potential-based reward shaping, Ng, Harada, Russell Theorem 1 (`potential_based_shaping_toy.py`; tabular value iteration, common random numbers, 5 seeds that repeat the same deterministic MDP). Opened 10-page Berkeley CS287 Fall 2009 course copy (sha256 `e83f9d13b8c5415d78a187a0b9000c5ab6aa90f3029d5c957f5c46caaabed207`; 以论文为准). Title-page typography read visually; this copy's title page does not print a proceedings / journal-ref banner. F = γΦ(s')-Φ(s); sufficiency and necessity kept. acyclic_corridor: B and C exact-tie A on success and original_return (`0.0000+-0.0000`, identical on every seed; declared may near-tie, held as an exact tie, kept). distractor_cycle: B preserves the unshaped optimum (paired B-A exact-tie on success, original_return `0.8100+-0.0000`, and policy_agree_A); C consistently prefers the cycle (paired C-A original_return `-0.8100+-0.0000`, clear, 5/5; uses_cycle `1.0000+-0.0000`). constant_phi: B_const exact-ties A; C loses on original-task return (same `-0.8100+-0.0000`, 5/5). 手算: potential 2-cycle sum `0.0000`, illegal cycle sum `1.0000`. Official first run 2026-11-20 13:09:53 Asia/Shanghai; expected sha256 `33f2df8cf399e2c6de96d3ca734bc9e687139557b436ecc68c387ebbaf03cd5d`. Named Phi = -2 * distance alternative printed and not adopted. ManiSkill / SB3 / a real arm 本页未运行. Not a second sparse-vs-dense or HER toy; existing toys not retuned.

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

**Site accounting / 全站核算:** **45180=44820+360** with M9 +180 on month-9-plan.md; **M7=4050**, **71 lessons**.


Current / 当前：**M7 3870 min**, Batch-25 PR2. Earlier entries below retain their historical totals.

## Batch-25 PR2 / 本月 H3 (+180)

Base `55c7e5033b8600d33584e2ccece0fff29c8e3aab` (batch-25 PR1 #201 merged; site **42660**). PR2 on M7 host: **M7 3690→3870 (+180)**; M8 moves in the same PR on its own plan. Site **42660→43020** (43020=42660+180+180), still 71 lessons.

- **H3 / 7.1 mujoco-so101: 420→600 (+180).** Elliptic versus pyramidal friction cones (`friction_cone_elliptic_pyramid_toy.py`; common random numbers, 5 seeds; shared contact-frame force and slip-velocity samples). Pinned MuJoCo 4.0.1 Computation “Friction cones” body (readthedocs 4.0.1; GitHub `4.0.1:doc/computation/index.rst` blob `6445e6637b52cf57fb14a0853c08251e49634152`; 以文档为准): elliptic and pyramidal sets, `condim` table (regular frictional contact 3 elliptic / 4 pyramidal; `condim=1` both are the non-negative ray). Stdlib stand-in, not `mujoco.step`, not a redo of `grip_sweep`. Declared parameters: `MU_Y=MU_Z=0.5000`, `N_SAMPLE=40`, `FN_SCALE=1.0000`, `SMALL_FRAC=0.2000`, seeds 0–4. Hand calc (printed): pyramid edges `4.0000`; mid-diagonal `fy=fz=0.3005`, `elliptic_sum_sq=0.7225`, `pyramid_l1=1.2021`. Official first run 2026-11-19 22:49:29 Asia/Shanghai; expected sha256 `98eecf26978c2907605d2bf1db67f293b23090385d360a42b99a80c7b43f1e93`. frictionless: B−A admit_rate `0.0000+-0.0000`, **tie: identical on every seed** (declared may tie or near-tie, held as an exact tie, kept). mid_tangential: `ell_in_pyr_out 8.0000+-0.0000`, `pyr_in_ell_out 0.0000+-0.0000`, example `fn=0.9009 fy=-0.2859 fz=0.2859`; B−A admit_rate `-0.2000+-0.0000`, **clear**, 5/5 (discrepancy printed and kept; documented sets did not produce the vice-versa cell; not retuned). high_tangential: C illegal_admit_rate `0.8250+-0.0000`, **clear**, 5/5 (held, kept). Alternative same seeds `MU_Y=MU_Z=1.0000` (not adopted) keeps the official labels. No code change after the first official run. ≠ `solref` sweep / integrator toy / Coulomb grasp cones on avoided `perception-to-grasp`. Real MuJoCo / `mujoco.step` 本页未运行. / 无摩擦时接纳率打平；中位形打印并保留椭圆内、金字塔外的集合差异；大切向时无上界摩擦失败。

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

Current / 当前：**M7 3690 min**, Batch-23 PR2. Earlier entries below retain their historical totals.

## Batch-23 PR2 / 本月 H4 (+180)

Base `5930053b6e4298a41f13906160965fd453365707` (batch-23 PR1 #193 merged; site **40500**). PR2 on M7 host: **M7 3510→3690 (+180)**; M4 moves in the same PR on its own plan. Site **40500→40860** (40860=40500+180+180), still 71 lessons.

- **H4 / 7.2 rl-foundations: 630→810 (+180).** Generalized advantage estimation (`gae_lambda_advantage_toy.py`; common random numbers, 5 seeds; value errors, then every action and reward noise for 40 repetitions of 16 episodes, drawn once per regime and seed and shared by all three arms). arXiv 1506.02438 abs page and PDF body (v6, 20 Oct 2018) read (以原文为准): authors in abs order John Schulman, Philipp Moritz, Sergey Levine, Michael Jordan, Pieter Abbeel (the PDF writes Michael I. Jordan, same order); GAE(γ, λ) as the exponentially-weighted average of k-step estimators, a discounted sum of TD residuals (Eq. 16); λ = 0 one-step residual (Eq. 17), λ = 1 return minus V (Eq. 18); bias–variance statements; cart-pole λ range and the λ = 0 excessive-bias remark 以原文为准, not toy outputs. Declared toy parameters: GAMMA=0.99, P1=0.5, C_R=1, SIG_R=1, N_EP=16, M_DRAW=40, SIG_V=0.3, arms λ = 1 / 0.95 / 0. Hand calc (printed): effective horizon 16.8067 (λ = 0.95) and 100.0000 (λ = 1); g_true 9.8748 / 0.2500 / 5.6038; H = 1 identity. long_noisy: B−A grad_var `-6.7764±0.6108`, **clear**, 5/5 (held); C−B grad_var `-4.1182±1.5598` and grad_mse `-4.0223±1.5024`, **clear** (not declared: λ = 0 wins when V is close and rewards prompt). one_step: all pairs **tie** on both metrics (held). delayed_coarse: C−B grad_mse `18.1442±3.3853` and C−A `18.2344±4.5531`, **clear**, 5/5 (held, kept); B−A grad_mse `0.0902±3.7467` near-tie while B−A grad_var `-7.6030±2.3450` clear. Every pre-declared regime held. Alternatives (declared, same seeds): λ = 0.9 X−A grad_var `-8.4984±1.0608`; λ = 0.98 X−A grad_var `-4.2012±0.4197`; C with the step-indexed true value plus errors on delayed_coarse X−C grad_mse `0.2929±0.5736` near-tie; none adopted. No code change after the first run. ≠ PPO re-derivation, TD3, residual-action. Paper locomotion / GPU / SB3 本页未运行. / 广义优势估计：长回合上中间 λ 方差更低，奖励延迟时 λ = 0 明显估错，不宣布通用的 λ。

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

## Batch-22 PR3 / 本月 H5 (+180)

Base `0193f7837fcf135a369a678d1abac948651bda88` (batch-22 PR2 #190 merged; site **39780**). PR3 on M7 host: **M7 3330→3510 (+180)**; M11 moves in the same PR on its own plan. Site **39780→40140** (40140=39780+180+180), still 71 lessons.

- **H5 / 7.5 depth-pointcloud: 630→810 (+180).** PointVLA (`pointvla_frozen_injector_toy.py`; common random numbers, 5 seeds, 40 scenes per seed). arXiv 2503.07511 abs page checked (title *PointVLA: Injecting the 3D World into Vision-Language-Action Models*; 6 authors in abs order: Chengmeng Li, Junjie Wen, Yan Peng, Yaxin Peng, Feifei Feng, Yichen Zhu) and HTML/PDF body (v1) read: DexVLA base with a frozen action expert; point-cloud features added through small adapters into selected later blocks after a skip-block analysis; height generalisation and real-vs-photo results 以论文为准, not reproduced. Declared toy parameters: W_BLOCK profile 0.30 → 0.06, ETA=0.5, SIG_GRIP=0.04, GRIP_THR=0.90, RGB_CUE=0.1, 32 cloud points, TOL 10 mm, P_OUT=0.3. Hand calcs (printed): height error 0.0441 m, cloud-mean sd 0.0007 m, closing probability 0.9938 / 0.9599 / 0.1056. train_height: paired B−A success `-0.0300±0.0326`, near-tie (declared); C−B success `-0.7900±0.0783`, **clear**, 5/5, **kept**. height_shift: B−A success `0.9750±0.0177`, **clear**, 5/5. real_vs_photo: B−A success `0.4000±0.1000`, **clear**, 5/5; A grasps every photo by construction. corrupted_cloud: B−A success `-0.3050±0.0925`, **clear**, 5/5 — B loses (declared possible), **kept**. All declared regimes held. Alternatives on the same seeds, written before the first run: block 3 (X−B success `-0.0250±0.0177`, small); median cloud (B_median−A `-0.0300±0.0326`, near-tie); TOL 20 mm; RGB_CUE=0.3; none adopted. One code change after the first run: a crash fix (tuples → named fields) before any regime result was printed; no parameter changed. ≠ PCA normals; ≠ pinhole back-projection. DexVLA / GPU / RealSense / robot 本页未运行. / PointVLA：干净点云注入靠后的块时在换桌高和照片上胜，坏点云输给冻结的二维策略。

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

## Batch-20 PR3 / 本月 H6 (+210)

Base `38f5083ba5eaf0de84cc822c6eb698b277596d73` (batch-20 PR2 #182 merged; site **37560**). PR3 on M7 host: **M7 3120→3330 (+210)**; M9 moves in the same PR on its own plan. Site **37560→37980** (37980=37560+210+210), still 71 lessons.

- **H6 / 7.6 perception-to-grasp: 480→690 (+210).** GraspVLA (`graspvla_syngrasp_pretrain_toy.py`; common random numbers, 5 seeds). arXiv 2505.03233 abs page checked (title *GraspVLA: a Grasping Foundation Model Pre-trained on Billion-scale Synthetic Action Data*; **13 authors**: Shengliang Deng, Mi Yan, Songlin Wei, Haixin Ma, Yuxin Yang, Jiayi Chen, Zhiqi Zhang, Taoyu Yang, Xuheng Zhang, Wenhao Zhang, Heming Cui, Zhizheng Zhang, He Wang) and PDF body (v3) read: SynGrasp-1B with domain randomisation; Progressive Action Generation box → grasp pose → flow-matching action; Internet grounding supervises only the box step; paper success rates 以论文为准, not reproduced. Declared toy parameters: 8-D appearance, 6 synthetic + 4 web categories, 30 samples per category, 3 objects, 60 scenes, DR gain 0.4–1.6 / offset −0.5–0.5, real gain 0.60 / offset 0.35, ORI_SIGMA=5.0 deg, ORI_TOL=10.0 deg. Hand calcs (printed): chance pick 0.3333 (0.2000 with 5 objects); grasp ceiling 0.9545. in_family: paired B−A success `0.5400±0.1217`, **clear**, 5/5 — pre-declared win held; shuffled labels paired D−B success `-0.6467±0.1114`, **clear**, 5/5, **kept**; **no-DR did not lose**: paired C−B success `0.0233±0.0630`, near-tie — the expected DR benefit did not appear, printed as it came out. web_category: paired B−A success `0.5667±0.1074`, **clear**, 5/5; C ties B on every seed (pre-declared possible). single_object: every arm identical on every seed (pre-declared near-tie or tie). Alternatives on the same seeds, written before the first run: narrow DR (paired Bwide−Bnarrow success `-0.0367±0.0492`, near-tie), N_OBJ=5 (paired B−A success@alt `0.6333±0.1054`). One code change after the first run, to the closing printed sentence only (it claimed DR was needed); disclosed on the lesson pages. ≠ force-closure ε; ≠ Dex-Net; ≠ Tobin detector DR. GPU / SynGrasp-1B / LIBERO / real grasp cell 本页未运行. / GraspVLA：先定位在杂乱和网络类别上胜，标签错乱输，不做 DR 没有输。

**Allocation / 安排:** 30+20+50+50+60=210 minutes.

## Batch-20 PR2 / 本月 H4 (+150)

Base `bf2716c4ad5d843f4e1c5a8cf4e62b0bd357d81c` (batch-20 PR1 #181 merged; site **37230**). PR2 on M7 host: **M7 2970→3120 (+150)**; M5 moves in the same PR on its own plan. Site **37230→37560** (37560=37230+180+150), still 71 lessons.

- **H4 / 7.4 sim-to-real: 390→540 (+150).** Tobin-style visual domain randomisation (`tobin_visual_domain_randomization_toy.py`; common random numbers, 5 seeds). arXiv 1703.06907 abs page checked (title *Domain Randomization for Transferring Deep Neural Networks from Simulation to the Real World*; 6 authors: Josh Tobin, Rachel Fong, Alex Ray, Jonas Schneider, Wojciech Zaremba, Pieter Abbeel) and PDF body read; paper numbers (1.5 cm, 38/40, fewer than 1,000 textures) 以论文为准, not reproduced. Declared toy parameters: 24-px row, 4.0 px object, 600 training rows, 3-NN, PALETTE=200, U=30.0 px/s, TAU_REAL=0.10 s, TAU_SIM=0.05 s, TOL=1.0 px. Hand calc (printed): wrong-τ aim error 1.5000 px. heldout: paired B−A loc_err `-3.4207±0.8743`, **clear**, 5/5 — pre-declared DR win held. canonical: paired B−A loc_err `0.1828±0.0448`, **clear**, 5/5 — B loses (pre-declared possible), **kept**. moving: paired C−B success `-0.3300±0.1110`, **clear**, 5/5 — wrong τ loses even with visual DR, **kept**. Alternatives on the same seeds, written before the first run: PALETTE=10 beats PALETTE=200 (paired B200−B10 loc_err `0.7390±0.3862`) — the **opposite** direction from the paper's ablation, printed as it came out; TOL=2.0 px hides the τ error (paired C−B success@alt `-0.0450±0.0818`, near-tie). ≠ contact-DR; ≠ lag sysid; ≠ Peng dynamics DR. GPU training / real camera / robot 本页未运行. / Tobin 式视觉域随机化：留出外观上胜，固定纹理上稍输，错误 τ 修不好。

**Allocation / 安排:** 25+25+40+35+25=150 minutes.

## Batch-18 PR2 / 本月 H4 (+180)

Base `26d4664edc52abc3a0c35b8c960ddc29d35b5057` (batch-18 PR1 merged as #173; site **35040**). PR2 on M7 host: **M7 2790→2970 (+180)**; M4 moves in the same PR on its own plan. Site **35040→35400**, still 71 lessons.

- **H4 / 7.1 mujoco-so101: 240→420 (+180).** Semi-implicit / implicit-in-velocity vs explicit Euler energy drift. Toy `mujoco_integrator_energy_toy.py`: stdlib stand-in of the MuJoCo Computation updates (not `mujoco.step`, not a redo of `grip_sweep`); shared lightly damped pendulum and a tumbling asymmetric spinner; arms A explicit / B semi-implicit / C implicit-in-velocity / C_bad flipped D. Common random numbers, 5 seeds. Stable-step: strict `h < h*=2/ω0=0.6385508568 s` (at h=h* a repeated eigenvalue −1 is a Jordan block, linear growth: hand/analytic, not printed); default `h=0.1500 s` is below it; 0.98× `h*` energy-bounded=1, 1.02× grows (spectral radius 1.490835), half step bounded. moderate_h: A−B |dE| 62.9097±3.0587 **clear** 5/5 (A blows 2/5). tiny_h: declared near-tie on |dE| **did not hold** — A |dE| 0.0346±0.0091 looks smaller because energy gain cancels damping, but |E−Eref| 0.4553±0.0855 vs B 0.0019±0.0005 is **clear** (kept). large_h_spin: pendulum A blows 5/5, |dE| 92.5926±16.7441; spinner A and B **tie** (identical velocity update) at 52.8938±16.4901, C 13.3682±0.2701, A−C **clear** 39.5256±16.3407 5/5. inconsistent_D: C_bad blows 5/5, C_bad−C 12514.0224±6611.4795 **clear** (kept). Alternative `C_damp=0`: B and C **tie**, A still loses. Real MuJoCo / Menagerie 本页未运行.

**Allocation / 安排:** 30+30+40+50+30=180 minutes.

**Site accounting / 全站核算:** **35400=35040+360** with M4 +180 on month-4-plan.md; **M7=2970**, **71 lessons**.

## Batch-16 PR2 — TD3 on rl-foundations (+180)

Base `208706f` (batch-16 PR1 merged as #165; site **32820**). PR2 on M7 host: **M7 2610→2790 (+180)**; M5 moves in the same PR on its own plan. Site **32820→33180**, still 71 lessons.

**H / 7.x rl-foundations:** `rl-foundations` 450→**630**. Toy `td3_clipped_double_q_toy.py`: 1-D continuing plant, critics linear in (1, s, a, s², a², s·a), actor a = clip(k·s + b); arms A DDPG-style single critic / B TD3 (two critics, minimum, target smoothing N(0, 0.2) clipped ±0.5, actor and targets every d = 2) / C TD3 without the delay; shared start states, exploration, reward noise, minibatches, smoothing noise and initial weights (common random numbers, 5 seeds). No integration step; critic SGD stability LR·max|φ|² = 0.2700 < 2 asserted (limit LR 0.0741; tests at 0.98× / 1.02×). noisy_reward: B−A bias −0.3451±0.0468 clear 5/5, return near-tie; easy: B−A bias −0.3765±0.0563 and absbias −0.2847±0.1360 clear 5/5, return near-tie; bandit_no_bootstrap (γ = 0): TD3 loses return −0.2140±0.0683 clear 5/5, C−A tie on every seed. C−A line added after the first run (disclosed). Paper numbers 以论文为准; MuJoCo / GPU 本页未运行.

**Allocation / 安排:** 30+30+40+50+30=180 minutes.

**Site accounting / 全站核算:** **33180=32820+360** with M5 +180 on month-5-plan.md; **M7=2790**, **71 lessons**.

## Batch-15 PR2 / 本月 H4 (+180)

Base `d0da082` (batch-15 PR1 merged as #161; site **31710**). PR2 on M7 host: **M7 2430→2610 (+180)**; M4 moves in the same PR on its own plan. Site **31710→32070**, still 71 lessons.

- **H4 / 7.3 rl-manipulation-sim: 240→420 (+180).** Hindsight Experience Replay on sparse grasp goals. Toy `her_sparse_grasp_toy.py`: `reward_shaping.py`'s grid made goal-conditioned, tabular Q indexed by the goal-relative offset (chosen after the first run; the (goal, cell, grip) table printed), replay-only learning with 64 updates per episode (no integration step, discrete grid); arms A sparse / B sparse + HER future k = 4 / C dense; shared episode starts, goals and exploration draws (common random numbers, 5 seeds). near_goal: final **tie**, auc **near-tie**; fixed_goal: B−A 1.0000±0.0000 clear 5/5, B−C **tie**; far_goals: B−A auc 0.5846±0.4715 clear 5/5, B−C **near-tie**; big_grid (added after the first run, 8×8 printed): A = B **tie** at 0, B−C −0.4321±0.2232 clear 5/5 (HER loses). SB3 HER / ManiSkill3 本页未运行.

**Allocation / 安排:** 30+30+40+50+30=180 minutes.

**Site accounting / 全站核算:** **32070=31710+360** with M4 +180 on month-4-plan.md; **M7=2610**, **71 lessons**.

## Batch-13 PR2 / 本月 H4 (+180)

Base `a95f352` (batch-13 PR1 merged; site **29490**). PR2 on M7 host: **M7 2250→2430 (+180)**; M5 moves in the same PR on its own plan. Site **29490→29850**, still 71 lessons.

- **H4 / perception-to-grasp: 300→480 (+180).** Planar two point contacts with Coulomb friction (cone edges `n ± μ t`), wrenches `(fx, fy, τ/L)`, L1 grasp wrench space = hull of four primitive wrenches; force closure = origin strictly inside; ε = distance to the nearest facet (stand-in, labelled); lift stand-in = resist one shared disturbance with total normal force ≤ 1 (exact check over wrench triples). Toy `antipodal_force_closure_toy.py`: shared true / perceived poses, 8 jaw candidates and disturbances (common random numbers, 5 seeds × 40 trials); arms random first candidate / largest-ε antipodal on the perceived object / B's grasp with μ = 0. disc_noisy_centre: B−A fc 0.3500±0.0685 clear 5/5, lift clear with 1 of 5 opposite; box_near_perfect: B−A fc **tie: identical on every seed**, eps and lift small but consistent; box_pose_error: fc clear 5/5 but lift near-tie (0.0600±0.0877), 100 of 200 picks force closure only on the perceived box; frictionless C never force closure. ≠ Dex-Net GQ-CNN; ≠ MoveIt collision-only; ≠ hand-eye. Real gripper / GPU 本页未运行.

**Allocation / 安排:** 30+40+40+40+30=180 minutes.

**Site accounting / 全站核算:** **29850=29490+360** with M5 +180 on month-5-plan.md; **M7=2430**, **71 lessons**.

## Batch-12 PR2 / 本月 H4 (+180)

Base `ad9407a` (batch-12 PR1 merged; site **28380**). PR2 on M7 host: **M7 2070→2250 (+180)**; M5 moves in the same PR on its own plan. Site **28380→28740**, still 71 lessons.

- **H4 / depth-pointcloud: 450→630 (+180).** Local PCA normals: k-NN covariance, eigenvector of the smallest eigenvalue (stdlib cyclic Jacobi), flipped toward the viewpoint; neighbourhood size vs noise / curvature; orientation ambiguity. Toy `pointcloud_pca_normals_toy.py`: shared height-field cloud, depth-noise draws and queries (common random numbers, 5 seeds); arms global plane (no per-point normals) / PCA k = 20 / PCA k = 4. flat_low_noise: k = 20 loses to the global plane on angle (paired B−A 0.7449±0.0397°), residual a small but consistent gap in B's favour (metric rewards fitting noise); ripple_noisy: k = 20 wins; fine_ripple_low_noise: k = 4 beats k = 20 on angle (paired B−C 5.2476±0.4954°). ≠ voxel/RANSAC-only; ≠ ICP. Open3D / PCL on a real sensor 本页未运行.

**Allocation / 安排:** 30+30+40+50+30=180 minutes.

**Site accounting / 全站核算:** **28740=28380+360** with M5 +180 on month-5-plan.md; **M7=2250**, **71 lessons**.

Site supplement beyond @DeRonin_'s 6-month roadmap. Proposal: `/workspace/proposals/m7-m8-proposal.md` §2 / §5 / §6.
Batch 1 (merged #83): scaffold all six lessons; full MDX + examples for **7.1, 7.2, 7.5**.
Batch 2 (this PR): full MDX + examples for **7.3, 7.4, 7.6**; curriculum promoted; portfolio / grip mass nits.
Electives E7-a/b/c stay on the month page topics only (not formal lessons, not in minutes).

Constraints: no shared month-4 pixi; private venv for MuJoCo (`M7_PYTHON`). Runnable toys prefer stdlib / NumPy CPU with fixed seeds. GPU / GUI / true SB3 / ManiSkill / Open3D / SAM2 / Menagerie meshes marked「本页未运行」or「本页未强制」/「需硬件」. Hard facts re-fetched from primary sources (2026-11-04 UTC+8), not copied from the proposal.

| # | slug | minutes | this batch | runnable | verified against |
|---|------|---------|------------|----------|------------------|
| 1 | `mujoco-so101` | 240 | batch 1 | `grip_sweep.py` + `grip_scene.xml` (needs mujoco) | Menagerie robotstudio_so101; MuJoCo modeling/XMLreference; SO-ARM100 Simulation/SO101 |
| 2 | `rl-foundations` | 450 | batch 1 | `ppo_reach.py` (stdlib) | SB3 PPO docs; Gymnasium; Spinning Up; arXiv 1707.06347 |
| 3 | `rl-manipulation-sim` | 240 | **full** | `reward_shaping.py` (stdlib) | ManiSkill install + PickCubeSO100-v1; SB3 SAC; arXiv 1801.01290 / 2410.00425 |
| 4 | `sim-to-real` | 390 | **full** | `sysid_fit.py` + `randomize_eval.py` + `contact_dr_toy.py` (stdlib) | Tobin arXiv 1703.06907; Peng arXiv 1710.06537; Isaac Lab README (Sim 6.2); ISO 10218-1 403 → soft safety wording |
| 5 | `depth-pointcloud` | 450 | batch 1 | `cloud_pipeline.py` (stdlib) | Open3D APIs; Depth Anything V2 licences |
| 6 | `perception-to-grasp` | 300 | **full** | `handeye_toy.py` (NumPy) + `grasp_from_mask.py` (stdlib) | OpenCV `calib3d.hpp` calibrateHandEye (TSAI/Park; ≥3 poses; eye-in-hand vs eye-to-hand); SAM2 LICENSE Apache-2.0 |

Rechecks from proposal §6 (batch 2):
- OpenCV `calibrateHandEye` via raw `calib3d.hpp` (HTML previously 403) — signature + ≥3 poses + eye-in-hand/eye-to-hand notes confirmed.
- ISO 10218-1 still Cloudflare/403 — not cited as hard clause numbers; general e-stop / torque / speed language only.
- Isaac Lab README: GPU-accelerated; Isaac Sim workflows target Isaac Sim 6.2 — elective only, no invented install steps (install HTML scrape empty / path 404).
- micro.ros.org hardware page still not used (M8).

Widgets: RewardCurveWidget / PointCloudWidget deferred (must be measurable via check_widgets; not in this batch).

Verification: `examples/month-7/check.sh` (hooked into `tools/sim/reproduce.sh`), check_diagrams bindings + mutations, check_quotes, lint, tsc, CI build, check_text_size.

Batch-after-obs PR3 (G5, +150): 7.4 `sim-to-real` 240→390 — `contact_dr_toy.py`: contact-parameter DR (friction µ, mass) vs latency-only randomisation tuning one push speed on the same budget (41 candidates × 200 episodes) and seed stream; nominal and shifted µ / mass reported (DR ties nominal success but pays cycle time 0.72 → 1.08 s; fails outside its range at µ = 0.15). No τ refit, no PE narrative; toy friction ≠ MuJoCo. Month 7 **6 lessons / 1 650 min**; site **71 lessons / 18 570 min**.

## Batch-4 PR2 (locked H1/H6)

H1 7.5 240→450 (+210): thresholded Gaussians are not hard surfaces; shared scene/query sphere collision, independent distance truth vs conservative AABB and finite-s K(s) witness test. Month 7 **1 860 min** (1 650 + 210); **2 070 is the future PR3 total after H2 +210**, not this PR. No occupancy A* redo; GPU 本页未运行.

Site: **71 lessons / 19 440 min** (19 050 + 390). See `batch-4-pr2-sources.md` for source checks and the M7 arithmetic correction.

## Batch-4 PR3 (last planned PR)

H2 7.2 240→450 (+210): Plant-A pretrained tracker → shared160 Plant-B transitions per arm → SysID-retune/DR-widen/residual-action simulation fine-tuning → policy-only B deployment. Five seeds with spread; no universal winner; not PPO/contact-DR/PE redo. M7 **2070 min** (1860+210).

Site **71 lessons /19830 min** (19440+390); M7=2070,M11=3000. New material precedes final bilingual Summary. Source/limit audit: `batch-4-pr3-sources.md`.
