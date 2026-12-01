# Month 6 plan: Robot learning, specialisation & getting hired

Current / 当前：**M6 4560 min**, Batch-41 PR1. Earlier entries below retain their historical totals.

## Batch-41 PR1 — Official ACT Algorithm 1, CVAE losses, TABLE III `beta` 10, and TABLES I–II cells on act-diffusion (+180)

Base `3c5496bb6395d9e808ee7d5ee201e28eb8223dd6` (batch-40 PR1 #223 squash-merged; site **47880**). PR1 on M6 host: **M6 4380→4560 (+180)**. Site **47880→48060** (48060=47880+180), typography `48 060`, still 71 lessons. Host `act-diffusion` 1050→1230. M3 stays 4230; M7 stays 4410; M8 and M11 stay 4710; M9 and M10 stay 4650.

- **H1 / 6.2 act-diffusion: 1050→1230 (+180).** Official Algorithm 1 ACT Training, official CVAE losses L = L_reconst + βL_reg (spaces around `=` and `+`, tight βL_reg) at official TABLE III ASCII `beta` `10`, and official TABLES I–II ACT (Ours) cells as paper figures, typography from rendered Zhao et al. 2304.13705 v1 pages (PDF sha256 `2e2fe25860f5f9cee9e655a2714e9f2264a7a5078bcd267c16d3f39af461345a`). Toy `act_cvae_official_training_toy.py`: synthetic low-dimensional CVAE stand-in, stdlib only, labelled 手算 L = 1.3500 at official β=10; official tables not wrapped in 5-seed noise. Pre-declared lose arm β=0 (drop L_reg, keep Algorithm 1 MSE+βKL) on a synthetic multimodal stand-in is a stand-in for official Fig. 8(c) "No CVAE" and official VI-B L1 no-CVAE (human-data drop 35.3%→2%), not a rerun of that experiment. The pre-declared lose did **not** hold (paired beta10−beta0 mode_hit `-0.6890+-0.0488`, clear, 5/5; official β=10 collapsed to the mean, mode_hit `0.0000+-0.0000`; β=0 mode_hit `0.6890+-0.0488`); kept, not retuned. Alternative toy β=1 printed, same seeds, not adopted. Official m not invented; already-taught Algorithm 2 house typography `w_i = exp(−m · i)` left unchanged. No official toy or expected/ change after the first run 2026-12-01 22:37:50 Asia/Shanghai; toy sha256 `e4ff3c1c46969bc23566ce0ca839e3b0c14323415fba89f0aab24b5bd482397f`; expected sha256 `3e7b37872e7673248e05fe514c0ba6be3ea599d91547e38f5dca590b01033dc4` (67 lines). Official table rates and around 80M parameters 以论文为准. Real ACT / ALOHA / GPU 本页未运行.

**Allocation / 安排:** 30+30+40+50+30=180 minutes.

**Site accounting / 全站核算:** **48060=47880+180**; **M6=4560**, **71 lessons**, typography `48 060`.

Current / 当前：**M6 4380 min**, Batch-26 PR3. Earlier entries below retain their historical totals.

## Batch-26 PR3 — CoBoVLA paraphrase-robust codes on vla-models (+180)

Base `600d5898535a0d81ea8c7c81e72897ea0ea7e060` (batch-26 PR2 #205 squash-merged; site **44100**). PR3 on M6 host: **M6 4200→4380 (+180)**; M10 moves in the same PR on its own plan. Site **44100→44460** (44460=44100+180+180), still 71 lessons. M6 becoming the uniquely heaviest month at 4380 (30 min above M8/M11) is an already accepted and already disclosed choice.

- **H6 / 6.3 vla-models: 1410→1590 (+180).** CoBoVLA paraphrase-robust language / action codes (`cobovla_paraphrase_codes_toy.py`; common random numbers, 5 seeds; shared tasks and paraphrases). Paper: Mehul Arora, Dhruv Agarwal, Ambuj Agrawal, arXiv 2611.22395 v1, submitted 2026-11-17; PDF sha256 `d436d26f72d26b5027f19f425be25d93d01fcb196a81ceeafa9eecda5e87bf53`. Abs Comments: “16 pages, 3 figures, 4 tables, and supplemental material included”; no journal-ref field (subjects cs.CV + cs.RO). PDF title page: no equal-contribution or corresponding typography; the prose contributions list is not a footnote mark. Official NGRAM=2, SMALL_FRAC=0.2000, six unseen paraphrases. canonical: B-A success `0.0000+-0.0000`, **tie: identical on every seed** (declared may-near-tie held). paraphrase: B-A success `1.0000+-0.0000`, **clear**, 5/5 (held). C_foreign success `0.0000+-0.0000` lose held on both official regimes. Alternative continuous pre-quantization vector on the same seeds, not adopted (canonical C would then succeed and drop the official lose cell). No official toy or expected/ change after the first run 2026-11-20 09:36:09 Asia/Shanghai. Paper 91 % / 27.2 % / 91.4 % / 81.1 % / 17 ms 以论文为准. Real LIBERO / GPU 本页未运行. ≠ RDT2 / VQ-BeT / CoT-VLA / LIBERO-X.

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

**Site accounting / 全站核算:** **44460=44100+180+180**; **M6=4380**, **71 lessons**.

Current / 当前：**M6 4200 min**, Batch-26 PR2. Earlier entries below retain their historical totals.

## Batch-26 PR2 — Reward-DAgger robot-gated progress interventions on behaviour-cloning (+180)

Base `4f9d0bb73f9804f264bfa6eaf3e88e6d47a460f3` (batch-26 PR1 #204 squash-merged; site **43740**). PR2 on M6 host: **M6 4020→4200 (+180)**; M5 moves in the same PR on its own plan. Site **43740→44100** (44100=43740+180+180), still 71 lessons.

- **H4 / 6.1 behaviour-cloning: 660→840 (+180).** Reward-DAgger robot-gated progress interventions (`reward_dagger_progress_gate_toy.py`; common random numbers, 5 seeds; shared synthetic progress traces). Paper: Ryan Li, Yigit Korkmaz, Erdem Bıyık, arXiv 2610.04054 v1, submitted 2026-10-02; PDF sha256 `ace2df056a4b2afc0a233c955aa5eb9e92295528784552b212088b7403284778`. Abs has no Comments / journal-ref fields. PDF title page: Li* and Korkmaz*, footnote ⋆ Equal Contribution; no corresponding-author typography. Spearman two-timescale gate (Eqs. 1-4; 以论文为准), not Pearson. Corridor DAgger kept; ≠ HG-DAgger / HAMSTER / MAP-VLA / HIL-SERL / BlenDAgger. Declared: T 80, N_EPS 8, L_S 8, L_L 24, TAU_S -0.5000, TAU_L 0.2000, DELTA_MIN 0.0800, SIG_PHI 0.0150, SMALL_FRAC 0.2000. uneventful: B-A success `0.0000+-0.0000`, **tie: identical on every seed** (declared may-near-tie held); B-A calls `-80.0000+-0.0000`, **clear**, 5/5 effort advantage. drop_stall: B-C effort_return `0.6380+-0.0005` and success `1.0000+-0.0000`, **clear**, 5/5; B-A calls `-34.6000+-0.1046`, **clear**, 5/5 more selective; C success `0.0000+-0.0000` lose held. Alternative TAU_L=1.0000 on the same seeds, not adopted (uneventful B calls rise to `57.0000+-0.0000`). No official toy or expected/ change after the first run 2026-11-20 08:25:24 Asia/Shanghai. Paper gate (75, -0.9, 0.05, 225, 0.0) and ROHE 以论文为准. Real VLA / GPU reward model 本页未运行. / 平淡轨迹成功率打平且门控少调用专家，下降加停滞时选择门控获胜，永不触发失败。

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

**Site accounting / 全站核算:** **44100=43740+180+180**; **M6=4200**, **71 lessons**.

Current / 当前：**M6 4020 min**, Batch-23 PR3. Earlier entries below retain their historical totals.

## Batch-23 PR3 — Hi Robot hierarchical VLA + situated feedback on policy-evaluation (+180)

Base `b2379b6ef2e03301c3ecd2de44edee4d35e930a1` (batch-23 PR2 #194 merged; site **40860**). PR3 touches M6 and M9: **M6 3840→4020 (+180)**; M9 moves in the same PR on its own plan. Site **40860→41220** (41220=40860+180+180), still 71 lessons.

- **H6 / policy-evaluation: 540→**720** (+180).** Hi Robot (arXiv 2502.19417 v2): hierarchical high-level VLM + low-level VLA, mid-task feedback, and a pre-declared atomic near-tie. Toy `hi_robot_hierarchical_feedback_toy.py`. Five seeds, common random numbers. atomic_no_interrupt: A and B tie on instruction_acc and task_progress (identical on every seed, both 1.0000). mid_task_correction: B−A instruction_acc +1.0000±0.0000 and task_progress +0.3333±0.0000, clear, 5/5; C loses the same way; A and C tie (both ignore the mid-task line). Paper IA/TP 以论文为准; real robots / GPT-4o 本页未运行. ≠ Magma / SayCan / ChatVLA-2. Work plan 30+25+50+40+35=180.

## Batch-21 PR3 / 本月 H5 (+180)

Base `122d224c91dfa02e5e7c867354dc246b02d7737e` (batch-21 PR2 #186 merged; site **38700**). PR3 touches M6 and M8: **M6 3660→3840 (+180)**; M8 moves in the same PR on its own plan. Site **38700→39060** (39060=38700+180+180), still 71 lessons.

- **H5 / 6.2 act-diffusion: 870→1050 (+180).** FLARE future-latent alignment (arXiv 2505.15659, 21 authors checked on the abs page in arXiv order; abs, HTML and PDF body read) as a linear stdlib stand-in (`flare_future_latent_alignment_toy.py`; common random numbers, 5 seeds; shared data, frozen target embedding and initial weights). Arms A action loss only / B + λ·(−cos) with λ = 0.2 (the paper's value) / C λ = 2.0. delayed: the declared B win did **not** hold — B−A action_mse `-0.1002±0.1756`, **near-tie**; the declared C loss did **not** hold either — C−B action_mse `0.1016±0.2475`, near-tie. reactive: B−A action_mse `1.343e-4±2.827e-4` **near-tie** (held), B−A success tie; C−B action_mse `0.0166±0.0154`, **clear**, 5/5 (declared loss held, kept). Alternatives λ = 0.05 / 1.0, 12 labelled samples, reactive λ = 1.0 printed; none replaced the defaults. No code change after the first run. Table 2 % and "up to 26 %" 以论文为准; GR00T N1 / RoboCasa / GR-1 / GPU 本页未运行. / FLARE 未来潜变量对齐，论文数字以论文为准。

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

## Batch-19 PR3 / 本月 H5 (+210)

Base `61bb8f769f2d87901bfe1d504ffc25b4fe4d947e` (batch-19 PR2 #178 merged; site **36480**). PR3 touches M6 and M8: **M6 3450→3660 (+210)**, M8 3600→3810 (+210). Site **36480→36900**, still 71 lessons.

- **H5 / 6.3 vla-models: 1200→1410 (+210).** InternVLA-M1 (arXiv 2510.13778, 29 authors checked on the abs page; PDF body read, HTML fetched) spatially guided where-then-how: a direct head without grounding (A) vs a grounding stage trained on a toy grounding corpus, then the same reach (B) vs a shuffled spatial prompt (C) (`internvla_m1_spatial_prompt_toy.py`; common random numbers, 5 seeds, 200 test scenes per seed; G_ITEMS=600 is a toy count, not the paper's 2.3M). cluttered: paired B−A success_pct `14.6000±7.3263`, **small but consistent**, 5/5 (equal to the paper's +14.6 % by coincidence, not a reproduction). single_object and many_demos: paired B−A success_pct **tie: identical on every seed** (many_demos was pre-declared "may near-tie"). camera_shift: paired B−A success_pct `-23.8000±4.4385`, **clear**, 5/5 — B **loses**, **kept**. Shuffled prompt: paired C−B success_pct `-94.2000±1.7176` (cluttered), **clear**, 5/5. Alternative G_ITEMS=60 printed on the same seeds (paired B−A success_pct@alt `12.1000±7.0480` cluttered, `-21.1000±3.6125` camera_shift); no post-hoc retune. ≠ SpatialVLA / Magma / HAMSTER / MolmoAct. Paper numbers 以论文为准; weights / SimplerEnv / GPU 本页未运行. / InternVLA-M1 先定位再动作，论文数字以论文为准。

**Allocation / 安排:** 40+30+60+40+40 = 210 minutes.

**Site accounting / 全站核算:** **36900=36480+420**; **M6=3660**, **M8=3810**, **71 lessons**.

## Batch-17 PR3 — Magma Set-of-Mark / Trace-of-Mark on policy-evaluation (+210)

Base `5825c94` (batch-17 PR2 merged as #170; site **34290**). PR3 touches M6 and M8: **M6 3240→3450 (+210)**, M8 3390→3600 (+210). Site **34290→34710**, still 71 lessons.

- **H5 / policy-evaluation: 330→**540** (+210).** Set-of-Mark + Trace-of-Mark vs a direct point vs shuffled marks. Toy `magma_som_tom_toy.py`: K candidates in [0, 1]², shared scores (target SIGNAL 3.0 + N(0, 1)), A softmax-weighted point + SIG_REG 0.01, B argmax mark quantised to 256 bins + trace with tracked velocity, C permuted labels; 400 scenes × 5 seeds, common random numbers; no integration step. cluttered: B−A grounding +70.6000±1.9653 and success +82.1000±0.6982, clear, 5/5; C−B grounding −78.7500±1.2119. single_target: B−A grounding and success tie (identical on every seed); C = B (identity permutation). static_jitter (declared tie/lose): B−A success −62.1500±1.2324, clear, 5/5. ≠ HAMSTER / MolmoAct / TraceVLA / ThinkAct. Magma numbers 以论文为准; GPU / UI / robot 本页未运行.

**Allocation / 安排:** 30+30+40+40+40+30 = 210 minutes.

Course source: @DeRonin_'s 6-month roadmap (`COURSE_SOURCE` in src/lib/curriculum.ts). Month 6 topics there:
imitation learning (behaviour cloning, ACT, diffusion policy), VLA models and which have open weights,
choosing a specialisation, portfolio and job applications. Milestones are already in curriculum.ts.

Constraints that shape the design: no GPU and no PyTorch on the build box, and every quoted output must be
reproducible from a clean checkout. So each lesson's runnable example is a **standard-library Python toy model**
(fixed seeds, `random.Random`) that shows the real algorithmic effect, quoted as `<SimOutput source="model">`.
The real-hardware path (LeRobot on an SO-101, `lerobot-record` / `lerobot-train`) is given as commands to run on
the learner's own machine, clearly marked as not run here. All code lives in `examples/month-6/<slug>/`, outputs in
`examples/month-6/expected/`, and `examples/month-6/check.sh` re-runs everything and diffs (also hooked into
`tools/sim/reproduce.sh`). `tools/check_quotes.py` checks CodeSource and SimOutput blocks.

| # | slug | lesson | runnable example | how it is verified |
|---|------|--------|------------------|--------------------|
| 1 | `behaviour-cloning` | Imitation learning I: demonstrations, behaviour cloning, covariate shift, DAgger | `bc_reach.py`: a point gripper in a narrow corridor; a scripted expert records episodes in a LeRobot-style table (episode_index, frame_index, observation.state, action); a nearest-neighbour BC policy is trained on 5 / 20 / 80 demos and evaluated over 100 seeded rollouts with actuator noise; then 3 DAgger rounds | success rate, mean off-path distance and failure count per policy compared with `expected/bc_reach.txt` |
| 2 | `act-diffusion` | Imitation learning II: multimodal demos, action chunking (ACT) and diffusion policy | `multimodal.py`: an obstacle the expert passes on the left or the right (50/50). Compares an MSE-style averaging policy (drives into the obstacle), single-step sampling (mode switching, dithering), action chunks with temporal ensembling (ACT idea), and DDPM sampling with the exact denoiser of the demo set (what a diffusion policy's network learns to approximate) | success / collision / timeout counts over seeded rollouts, `expected/multimodal.txt` |
| 3 | `vla-models` | VLA models: what they are, how actions become tokens, which have open weights | `action_tokens.py`: RT-2/OpenVLA-style 256-bin per-dimension tokenisation (1st–99th percentile range) vs. a DCT-based chunk compression in the spirit of FAST; token counts and reconstruction error on a recorded trajectory | `expected/action_tokens.txt`; open-weight facts (OpenVLA, Octo, π0/π0.5 via openpi, SmolVLA, GR00T N1.x, RDT) checked against each official page with "check the official page" note |
| 4 | `policy-evaluation` | Evaluating a policy: success rate, confidence intervals, failure analysis | `eval_report.py`: reads the episode logs written by lessons 1–2, prints success with Wilson 95 % intervals, how many trials are needed to tell two policies apart, and a failure taxonomy table | `expected/eval_report.txt` |
| 5 | `specialisation-portfolio` | Choosing a specialisation, the portfolio and getting hired | `portfolio_check.py`: checks a project folder's README for the parts a reviewer looks for (demo video link, metrics table, failure analysis, reproduce commands, hardware list) and prints what is missing; run on a good and a bad sample project in the repo | `expected/portfolio_check.txt` (pass + fail case) |

Per lesson: zh.mdx + en.mdx in `src/content/m6/<slug>/` (same structure, quiz ids, numbers), README.md in the
example folder, lesson entry with tasks in `month6Lessons` in curriculum.ts, resources in resources.ts
(official pages only, external links). Month 6 `status` stays `"outline"` until all five lessons exist, then `"ready"`.
Verification per lesson: `npx tsc --noEmit`, `npx eslint .`, `npm run build`, `examples/month-6/check.sh`,
`python3 tools/check_quotes.py`; commit and push after each lesson.

## Status (2026-10-20, UTC+8)

All five lessons built and pushed on `opencode/month-6`; Month 6 `status` is now `"ready"`. PR not opened yet.

| lesson | commit |
|---|---|
| 1 `behaviour-cloning` | 75e94c0 (wording fix on seeds: e52530e) |
| 2 `act-diffusion` | ed41329 (wording fix on seeds: e52530e) |
| 3 `vla-models` | ef30048 |
| 4 `policy-evaluation` | 537ee3a |
| 5 `specialisation-portfolio` | 24fd29d |

Changes from the plan above:
- Lesson 2: the nearest-neighbour toy shows the averaging failure (67/100 vs 99/100 for sampling) and the open-loop
  cost of long chunks (chunk 16: 80/100), but not chunking's benefits (the position already tells the policy which
  side it is on; variants with smaller steps and with a pause at the fork did not show it either). The lesson says so
  and explains the benefits (fewer decisions, consistency, pauses, temporal ensembling) in prose only.
- Lessons 1-2 evaluate every policy from one shared seed, which does not give identical per-trial conditions once
  policies take different numbers of steps; the text now says this, and lesson 4 uses per-trial seeds.
- Lesson 4 imports lesson 1's model (no separate episode-log file); lesson 5's sample READMEs live in
  `examples/month-6/specialisation-portfolio/samples/`, and its output is a real run (unlabelled), checked by
  check.sh against expected/ and against the text quoted in both MDX files.
- VLA licence facts were checked on 2026-10-20 against the Hugging Face model cards/API (OpenVLA MIT, Octo MIT,
  SmolVLA Apache-2.0, lerobot/pi05_base Gemma, GR00T N1.6 NVIDIA research licence, GR00T N1.7 NVIDIA Open Model
  License) and the openpi README (code Apache-2.0).

## Follow-up PR3 (+150 here)

F7 `policy-evaluation` 180→330 — `eval_seed_layers_toy.py`: `synthetic_policy_draw_k` (not real training); `shared_IC` / `independent_IC` separate tables; Wilson/Beta count intervals separate from across-draw dispersion; best-seed cherry-pick vs median; checklist fields from arXiv 2409.09491v2 §4. Month 6 then **1 170 min**. With F5+F6: site then **71 lessons / 17 310 min**.

## Batch-after-obs PR2 (G4, +180 here)

G4 `vla-models` 180→360 — `vla_async_chunk_toy.py`: SmolVLA read per the paper; sync vs async (queue remaining fraction &lt; g triggers next request); same chunk prediction / same ℓ_S; idle_s, infer_calls, underruns, action staleness and overlapping chunk switches; async ≠ 10.2 RTC soft-mask ≠ 8.3 timestamp sync. Month 6 **5 lessons / 1 350 min**. With G3: site then **71 lessons / 18 120 min**; after G5–G7: site **71 lessons / 18 570 min** (from `src/lib/curriculum.ts`).

## Batch-7 PR3 / 本月 H6 (+210)

6.2 act-diffusion240→450. M6 **1350→1560**, M10 **2070→2280**. This PR only:23190+210+210=**23610**,71 lessons; no arithmetic mismatch, no earlier PR minutes counted twice.

Allocation:45+45+45+45+30=210 min (model/loss or information declaration / implementation / shared-seed experiment / limits and reading / exercises).
Shared compliant-object kinematic task, all arms/modes receive full noisy snapshot and goals, independent deliberately factorizes it; no local-only versus oracle information advantage. All400 ticks, same noise/gains/caps, arrival/collision/censoring rules explicit; five-seed full-horizon metrics. TwinVLA architecture only from opened original section4; no robots/weights. Add full whole-lesson final Summary because both languages lacked one.
New symmetric en/zh code/stdout/exercises before final Summary, stdlib expected+harness, independent regression locks, opened-source audit in batch-7-pr3-sources.md. No workflows changed.

## Batch-8 PR3 / 本月 H5 + H6 (+420)

Base 1d2717b, after #134. H5 6.1 behaviour-cloning 240→450 (+210), H6 6.3 vla-models 360→570 (+210).
M6 **1560→1980**; site **24240→24660** (+420), still 71 lessons. No arithmetic mismatch with proposal §9 or curriculum.ts on 1d2717b. Batch-8 final total 24660; README site copy updated from the stale 23 610 to 24 660.

- H5: 45 min multimodal BC and the mean failure +45 min BeT k-means bins / VQ-BeT residual VQ + offsets (opened papers) +45 min shared demos, observation bins, heads, rollout stream; equal codebook vectors (8) and Lloyd iterations (12), unequal combinations (8 vs 16) printed +45 min five-seed results (MSE 66 % collisions; k-means and rvq tie on modes) +30 min exercises =210. 5× speed-up 以论文为准; GPU 本页未运行. Not FAST/DCT (6.3), diffusion (6.2) or DAgger.
- H6: 45 min single trunk vs dual system and OpenHelix's real-time perception criterion (π0 not dual-system) +45 min OpenHelix architecture/findings per the paper +45 min equal-compute cadence toy, declared information per arm, eight switch-time seeds +45 min moving-switch vs static scenarios, no winner +30 min exercises =210. Separate from TwinVLA (6.2) and async chunking. Weights/GPU/CALVIN 本页未运行.
- Neither host had a Summary: each now ends with a full whole-lesson Summary in en and zh whose last sentence covers the new section. New code/stdout/exercises precede it.

## Batch-9 PR3 / 本月 H5 (+210)

Base `64579b5` (Batch-9 PR2 merged). PR3 only: **M6 1980→2190 (+210)** and M11 **3000→3210 (+210**, own host in month-11-plan.md); site **25380→25800**, still 71 lessons; no arithmetic mismatch with proposal §9 or curriculum.ts. Batch 9 is complete at 25800.

- **H5 / 6.3 vla-models: 570→780 (+210).** RDT2 three-stage recipe (arXiv 2602.03310, opened; numbers 以论文为准): Stage 1 RVQ tokens + cross-entropy, Stage 2 frozen VLM + flow-matching expert, Stage 3 one-step distillation. Toy: equal 8-bit budget (bins 4×4, single VQ 256, RVQ 2×16, RVQ 4×4) and shared noise draws for FM 1/2/5 NFE vs two lookup students (offline expert NFE reported), five seeds; no winner. New section after the OpenHelix dual-system section, which is unchanged; ≠ VQ-BeT (6.1), ≠ OneDP (10.1). 7B training / GPU 本页未运行. / RDT2 三阶段，不宣布赢家。

**Allocation / 安排:** 40+30+50+60+30=210 minutes. Sources: batch-9-pr3-sources.md.

## Batch-11 PR3 / 本月 H5 (+210)

Base `777543d` (batch-11 PR2 #146 merged; site **27630**). PR3 only: **M6 2190→2400 (+210)** and M8 **3180→3390 (+210**, own host in month-8-plan.md); site **27630→28050**, still 71 lessons; no arithmetic mismatch with proposal §9 or curriculum.ts.

- **H5 / 6.2 act-diffusion: 450→**660** (+210).** CogACT componentized VLM→specialized action module (Qixiu Li et al. arXiv:2411.19650, abs+HTML+PDF opened; numbers 以论文为准). Toy `cogact_dit_action_toy.py`: shared demos/noise/budget; A ridge-linear MLP-head stand-in, B pairwise-expanded+iterative DiT-style expressivity stand-in (not a real transformer), C quantized tokens; unimodal_short exact tie (|ΔMSE|≈0), multimodal_long DiT-style edge; five seeds, common random numbers. ≠ OpenHelix / VQ-BeT / RDT2. GPU/weights 本页未运行. Sources: batch-11-pr3-sources.md.

**Site accounting / 全站核算:** **28050=27630+420** with M8 +210 on month-8-plan.md; **M6=2400**, **71 lessons**.

## Batch-16 PR3 / 本月 H5 + H6 (+420)

Base `b162a86` (batch-16 PR2 merged as #166; site **33180**). PR3 only: **M6 2820→3240 (+420)**; site **33180→33600**, still 71 lessons. Batch 16 content is complete at 33600.

- **H5 / 6.3 vla-models: 990→**1200** (+210).** MolmoAct (Jason Lee et al., arXiv 2508.07917; abs + PDF body read, HTML fetched; numbers 以论文为准): depth perception tokens → 2-D visual reasoning trace (1–5 points) → action tokens; steering by editing the trace. Toy `molmoact_reasoning_trace_toy.py`: kinematic gripper, wall check V/SUB < WALL_T asserted (no integration step); arms A direct kNN / B depth-token + trace / C mirrored or frozen wrong trace; 5 regimes, 5 seeds, CRN. multi_stage_few B−A success +72.0000±8.5513 clear 5/5; multi_stage_many near-tie (−4.5000±4.8088); single_step clear B win (expected near-tie, disclosed); steer_in_plane B beats A and C clearly; steer_depth edited vs frozen near-tie (2-D edit cannot choose along depth). ≠ ThinkAct / CoT-VLA / TraceVLA. 7B / LIBERO / GPU 本页未运行.
- **H6 / 6.1 behaviour-cloning: 450→**660** (+210).** HAMSTER (Yi Li et al., arXiv 2502.05485; abs + PDF body read, HTML fetched; numbers 以论文为准): high-level VLM draws a coarse 2-D path with gripper states, low-level 3-D policy follows it. Toy `hamster_hierarchical_path_toy.py`: arms A monolithic kNN (sees background appearance) / B path + path-relative kNN low level / C off-task path; 4 regimes, 5 seeds, CRN. visual_shift B−A +76.5000±7.4162 clear 5/5; matched_easy clear B win (expected near-tie, disclosed); coarse_path B still ahead (expected loss, disclosed); no_appearance (added after the first run, disclosed) near-tie −2.5000±4.3301. ≠ ACT / DP head; ≠ MolmoAct traces. VLM / real robot 本页未运行.

**Allocation / 安排:** each host 40+30+50+50+40=210 minutes. Sources: batch-16-pr3-sources.md.

**Site accounting / 全站核算:** **33600=33180+420**; **M6=3240**, **71 lessons**.

## Batch-14 PR3 / 本月 H5 + H6 (+420)

Base `386f359` (batch-14 PR2 merged as #158; site **30960**). PR3 only: **M6 2400→2820 (+420)**; site **30960→31380**, still 71 lessons; no arithmetic mismatch with proposal §9 or curriculum.ts. Batch 14 content is complete at 31380.

- **H5 / 6.2 act-diffusion: 660→**870** (+210).** HybridVLA (Jiaming Liu et al., arXiv 2503.10631, HTML + PDF opened; numbers 以论文为准): diffusion and AR actions from one LLM, collaborative action ensemble at θ = 0.96. Toy `hybridvla_action_ensemble_toy.py`: two head error models (no training, no time step), arms A AR only / B diffusion only / C confidence-gated average; shared episodes, evidence and noise (common random numbers, 5 seeds). precision: C−A 21.8500±1.3647, C−B 7.0500±2.0797, both 5/5; semantic: C−B success **tie** (identical on every seed), C−A −26.8500±2.5593 (C loses to the AR specialist, 5/5); mixed: C−A −2.9000±1.5268 (C loses to the best single head, 5/5); easy_precision: success **tie**. ≠ ACT vs DP, ≠ CogACT AAE, ≠ OneDP, ≠ Diffusion Forcing. GPU 本页未运行.
- **H6 / 6.3 vla-models: 780→**990** (+210).** CoT-VLA (Qingqing Zhao et al., arXiv 2503.22020, HTML + PDF opened; numbers 以论文为准): subgoal image first, then an action chunk. Toy `cot_vla_subgoal_toy.py`: count tables on a 1-D track (no time-step integration), arms A direct / B subgoal every chunk / C subgoal every 2nd chunk; shared task, demos, videos and starts (common random numbers, 5 seeds). multi_stage_video: B−A success 62.0000±44.8400 (5/5); multi_stage_no_video, multi_stage_action_rich, single_reach: B−A success **near-tie**, B loses on tokens (clear, 5/5); C loses to B on multi-stage success (clear). New section after Common mistakes, before the Summary; RDT2 section unchanged. ≠ DreamGen / TraceVLA / MAP-VLA / WorldVLA. GPU 本页未运行.

**Allocation / 安排:** each host 40+30+50+50+40=210 minutes. Sources: batch-14-pr3-sources.md.

**Site accounting / 全站核算:** **31380=30960+420**; **M6=2820**, **71 lessons**.
