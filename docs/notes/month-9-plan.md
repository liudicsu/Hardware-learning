# Month 9 plan: Long-horizon tasks, contact control & mobile manipulation

Current / 当前：**M9 4650 min**, Batch-35 PR1. Earlier entries below retain their historical totals.

## Batch-35 PR1 / official F/T exponential-smoothing contract (+180)

Base `fa45df7fb7ed2855154688a41d2d42439a5fcd65` (batch-33 PR1 #217 squash-merged; site **46800**). PR1 on M9 host: **M9 4470→4650 (+180)**; host `effort-admittance` 630→810. Site **46800→46980**, typography `46 980`, still 71 lessons. M8 stays uniquely heaviest at 4710 (60 above M9). M1 stays 3450.

- **H1 / effort-admittance: 630→810 (+180).** Official Jazzy admittance F/T exponential-smoothing contract (`ft_sensor_exponential_smoothing_toy.py`; stdlib, noiseless, deterministic teaching wrench). Parameter-library default `ft_sensor.filter_coefficient` **0.05**, official `filters::exponentialSmoothing` after gravity compensation. Pins re-fetched at writing: `ros2_controllers` Jazzy tip `e8d5ac9aa1b391be72843d4942676c1f53ba7765`; parameter library sha256 `c02d538cccb50d8fb65fc0ccf1594625bbf0020de87a8fe192b9f67d0203fa56`; `admittance_rule_impl.hpp` sha256 `d817606038b26e38186aa8f1d14565993901d131362c5a68cb3e49e7e46c4faf`; `control_toolbox` `filters.hpp` at `8a342432bf1eef96413bd30bea613eb3b6c82b50`, sha256 `1c637126c7c96dac713a11b2caae9cb818d66b679986dffae6929f06f8e78815` (以文档为准). Official first run 2026-12-01 10:25:38 Asia/Shanghai; expected sha256 `142a9e134604aba63bf68f9eab2a27cde6fc45ac5cf68d80211fef45fdbeebf0` (3680 B, 46 lines). Official default first post-step `0.5000` (手算); terminal `6.4151`; α=1 pass-through exact; α=0 stays at last smoothed value (`0.0000`), pre-declared lose, kept (paired C-A last_y `-6.4151+-0.0000`, clear). Month 4 `ros2-graph` already taught the generic EMA; this cut does not present that recurrence as new and does not conflate the student launch default 0.2 or `(0, 1]` with official 0.05 and the official 0–1 range. Real F/T / live `admittance_controller` 本页未运行. Work plan 30+25+50+40+35=180.

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

**Site accounting / 全站核算:** **46980=46800+180**; **M9=4650**, **71 lessons**.


Current / 当前：**M9 4470 min**, Batch-27 PR2. Earlier entries below retain their historical totals.

## Batch-27 PR2 / 本月 H4 (+180)

Base `1e3f23f0534a5f3d84170efd2f01e0dc7f57a4e8` (batch-27 PR1 #207 squash-merged; site **44820**). PR2 on M9 host: **M9 4290→4470 (+180)**; M7 moves in the same PR on its own plan. Site **44820→45180** (45180=44820+180+180), still 71 lessons. **M9 = 4470 is 90 min above current heaviest M6 = 4380**; disclosed, not a dump onto M8 / M11.

- **H4 / 9.2 moveit-servo: 180→360 (+180).** Official Servo collision-proximity scale (`servo_collision_proximity_toy.py`; planar 1-D stand-in, common random numbers, 5 seeds that repeat the same deterministic jog). Pinned moveit2_tutorials `6ea5a7425d58c4b4d36788a8d105bf7715fe77d7` (2026-11-18 23:53:55 UTC = 2026-11-19 07:53:55 Asia/Shanghai): RST blob `151ea6dc5625bd89cb98a809c270cafbfe06d9ef` sha256 `68ce415dd7b5fef7fcb7d7158d344b339924e3e597295e29dddb94a12fdaa6b5`; yaml blob `2b6c0f5b51bc754630a6e7602e0f1b94556aa591` sha256 `41a7f006c243fc54058b794fcf6848254f5fd6c94637a992775b16085f644adf` (以文档为准). Opened demo-config constants `self_collision_proximity_threshold: 0.01`, `scene_collision_proximity_threshold: 0.02`, `check_collisions: true`, `collision_check_rate: 10.0` — not vendor-universal defaults and not toy measurements. Scale is 1 at threshold to 0 at contact. far_scene: A and B exact-tie on progress `0.0500+-0.0000` (declared may exact-tie or near-tie, held as an exact tie, kept); C over-conservative loses on progress (paired C-A `-0.0253+-0.0000`, clear, 5/5). in_band_scene: B cuts collision_steps from `41.0000` to `0.0000` (paired B-A `-41.0000+-0.0000`, clear, 5/5). in_band_self: B cuts collision_steps from `71.0000` to `0.0000` (paired B-A `-71.0000+-0.0000`, clear, 5/5). Official first run 2026-11-20 13:09:53 Asia/Shanghai; expected sha256 `525c20a39dd4ab19d9311cdbb818362347893091554d8e6f9cddeb457d653882`. Named quadratic-scale alternative printed and not adopted. Existing `servo_loop_sim.py` (κ>12, scaled_rows=3) not retuned. MoveIt / FCL 本页未运行. Not Pilz and not IBVS.

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

**Site accounting / 全站核算:** **45180=44820+360** with M7 +180 on month-7-plan.md; **M9=4470**, **71 lessons**.


Current / 当前：**M9 4290 min**, Batch-23 PR3. Earlier entries below retain their historical totals.

## Batch-23 PR3 — ChatVLA-2 open-world reasoning-following on llm-skill-planning (+180)

Base `b2379b6ef2e03301c3ecd2de44edee4d35e930a1` (batch-23 PR2 #194 merged; site **40860**). PR3 touches M9 and M6: **M9 4110→4290 (+180)**; M6 moves in the same PR on its own plan. Site **40860→41220** (41220=40860+180+180), still 71 lessons.

- **H5 / llm-skill-planning: 240→**420** (+180).** ChatVLA-2 (arXiv 2505.21906 v2): open-world reasoning and reasoning-following, distinct from SayCan on this page and from ChatVLA static experts. Toy `chatvla2_reasoning_following_toy.py`. Five seeds, common random numbers. in_domain: A and B tie on pick_acc and reason_then_pick (identical on every seed, both 1.0000). ood: B−A pick_acc +0.6100±0.0548 and reason_then_pick +0.9800±0.0447, clear, 5/5; C loses on OOD versus B. Paper 43/52 and the other table scores 以论文为准; GPU / whiteboard 本页未运行. Work plan 30+25+50+40+35=180.

## Batch-20 PR3 / 本月 H5 (+210)

Base `38f5083ba5eaf0de84cc822c6eb698b277596d73` (batch-20 PR2 #182 merged; site **37560**). PR3 on M9 host: **M9 3900→4110 (+210)**; M7 moves in the same PR on its own plan. Site **37560→37980** (37980=37560+210+210), still 71 lessons.

- **H5 / 9.9 world-models-overview: 840→1050 (+210).** InternVLA-A1 (`internvla_a1_mot_foresight_toy.py`; common random numbers, 5 seeds). arXiv 2601.02456 abs page checked (title *InternVLA-A1: Unifying Understanding, Generation and Action for Robotic Manipulation*; **42 authors**, full names in arXiv order on the lesson pages and in `internvla-a1-pdf`) and PDF body (v2) read: one Mixture-of-Transformers, three experts (understanding, visual foresight generation, action), masked self-attention understanding → generation → action; paper numbers (692M frames, +4.4 % / +2.6 % / +26.7 % vs π0.5, 77.0 % → 57.6 % without the generation expert) 以论文为准, not reproduced. Declared toy parameters: 50 scenes, H=0.5 s, V=10.0–30.0 cm/s, SIGMA 0.3 / 1.2 cm, P_CORRUPT=0.3, CORRUPT_CM=6.0 cm, TOL=2.0 cm. Hand calcs (printed): travel 5.0000–15.0000 cm; extrapolation noise sd 0.6708 / 2.6833 cm. dynamic: paired B−A success `0.9920±0.0110`, **clear**, 5/5 — pre-declared foresight win held. static: paired B−A success `-0.0040±0.0089`, **near-tie** — held. static_noisy: paired B−A success `-0.3720±0.0729`, **clear**, 5/5 — pre-declared possible loss happened, **kept**. Corrupted foresight: paired C−B success `-0.3120±0.0576` (dynamic), **clear**, 5/5 — **kept**. Alternatives on the same seeds, written before the first run: TOL=3.0 cm (static_noisy paired B−A success@alt `-0.2960±0.0410`), P_CORRUPT=0.1 (paired C−B success@alt `-0.1080±0.0642`, small but consistent). No post-hoc choice; no code change after the first run. ≠ InternVLA-M1; ≠ DreamGen IDM; ≠ WorldVLA; ≠ MemoryVLA. GPU / RoboTwin / real robot 本页未运行. / InternVLA-A1：目标运动时前瞻胜，静止带噪时输，前瞻出错稳定地输。

**Allocation / 安排:** 30+25+50+45+60=210 minutes.

## Batch-12 PR3 / 本月 H5 (+210)

Base `4982bb2` (batch-12 PR2 merged; site **28740**). PR3 on M9 host: **M9 3690→3900 (+210)**; M11 moves in the same PR on its own plan. Site **28740→29160**, still 71 lessons.

- **H5 / world-models-overview: 630→840 (+210).** WorldVLA (arXiv 2506.21539): one autoregressive backbone for action and world-model data; action attention mask that hides prior actions inside a chunk. Toy `worldvla_action_mask_toy.py`: linear-Gaussian stand-in, ridge arms on the same 40 demos, shared decode error (σ 0.15) and 256-bin tokenizer; arms causal (teacher-forced, runs on its own previous token) / masked / parallel head; common random numbers across arms and regimes, 5 seeds. H = 1: **tie, identical on every seed**; H = 5 and H = 10 with noisy vision: causal arm behind (chunk RMSE paired A−B 0.0396±0.0114 and 0.0634±0.0117, small but consistent; H = 10 last-step and success clear gaps); clean vision: small gaps on RMSE, success near-tie; masked = parallel on every seed. ≠ MemoryVLA bank; ≠ DreamGen IDM; ≠ RTC. LIBERO 以论文为准; GPU 本页未运行.

**Allocation / 安排:** 40+40+50+50+30=210 minutes.

**Site accounting / 全站核算:** **29160=28740+420** with M11 +210 on month-11-plan.md; **M9=3900**, **71 lessons**.

## Batch-10 PR3 / 本月 H5 (+210)

Base `e814307` (batch-10 PR2 merged; site **26520**). PR3 only on M9 host: **M9 3480→3690 (+210)**; M10 +210 on month-10-plan.md. Site **26520→26940**, still 71 lessons.

- **H5 / 9.9 world-models-overview: 420→630 (+210).** MemoryVLA perceptual-cognitive memory bank: shared delayed-cue POMDP; Markov vs fixed window vs retrieve/consolidate; ≥5 seeds; ≠ MTC stage memory; ≠ DreamGen IDM/LAPA. GPU 本页未运行. / 记忆库检索，不宣布 MemoryVLA 基准。

**Allocation / 安排:** 45+45+45+45+30=210 minutes.

**Site accounting / 全站核算:** **26940=26520+420** with M10 +210; **M9=3690**, **71 lessons**.

<!-- historical -->

Current / 当前（历史）：**M9 3480 min**, Batch-9 PR2. Earlier entries below retain their historical totals.

Site supplement beyond @DeRonin_'s 6-month roadmap (Months 7–11). Proposal archive: `/workspace/proposals/m9-proposal.md`. Track B electives: `/workspace/proposals/promote-electives-proposal.md`.

**Batches 1–3 (merged):** full MDX + examples for **9.1–9.7**. **Track B:** append **9.8 `visual-servoing`** then **9.9 `world-models-overview`** (end of array only).

**Electives** (month-page further-reading only, not formal lessons): `lekiwi-build`, `micro-ros-foc`, `ft-sensor-admittance`. (`world-models-overview` promoted to 9.9; `multi-view-extrinsics`, `intervention-logging` and `edge-deploy-checklist` are now Month 10 lessons 10.3–10.5 — see `docs/notes/month-10-plan.md`.)

Constraints: private env; runnable toys prefer stdlib CPU with fixed seeds. ROS 2 / MoveIt demos / real SO-101 Present Load logging / paid LLM APIs / real LeKiwi / OpenCV webcam / world-model training marked「本页未运行」.

| # | slug | minutes | status | runnable | verified against |
|---|------|---------|--------|----------|------------------|
| 1 | `mtc-long-horizon` | 420 | full + H7 | `stage_graph_toy.py`, `mtc_stage_memory_toy.py` | MoveIt Task Constructor |
| 2 | `moveit-servo` | 180 | full | `servo_loop_sim.py` | MoveIt realtime_servo_tutorial |
| 3 | `effort-admittance` | 630 | full | `load_contact_sim.py`, `admittance_1d.py`, `impedance_vs_admittance_toy.py`, `ft_bias_gravity_toy.py` | Feetech STS3215 + ros2 admittance |
| 4 | `llm-skill-planning` | 240 | full | `saycan_score_toy.py` (fake LLM) | SayCan arXiv 2204.01691 |
| 5 | `failure-recovery` | 330 | full + batch-8 H4 | `recovery_bt_toy.py`, `recovery_escalate_budget_toy.py` | Inner Monologue + BT.CPP Fallback / RetryUntilSuccessful |
| 6 | `nav-arm-compose` | 450 | full + H2 | `nav_pick_bt.py`, `multi_robot_corridor_toy.py` | LeKiwi elective; ORCA primary / MRS curriculum IL reading |
| 7 | `multi-skill-demo` | 180 | full | `demo_gate.py --all` | Thin demo; does not replace 8.7 |
| **8** | **`visual-servoing`** | **630** | **Track B + batch-8 H3 + batch-9 H4** | **`tag_error_jog.py`**, **`ibvs_interaction_matrix_toy.py`**, **`visual_trace_prompt_toy.py`** | OpenCV ArUco/PnP docs; Servo command side; ViSP IBVS tutorial + Wikipedia (secondary) |
| **9** | **`world-models-overview`** | **630** | **Track B + G3 + batch-10 H5** | **`latent_predict_toy.py`**, **`neural_traj_idm_toy.py`**, **`memoryvla_bank_retrieve_toy.py`** | DreamerV3 / DayDreamer / UniSim / DreamGen reading; MemoryVLA 2508.19236 |

Widgets deferred. No prices anywhere.

Verification: `examples/month-9/check.sh`, check_quotes, check_diagrams, check_widgets, lint, check_wokwi, tsc, CI build.

Deepen PR3 (+180): 9 lessons / **2 100 min** then. Impedance commands effort; admittance commands motion through an explicit inner servo on the same mass/damper/spring/wall, disturbances and noise. Peak force, penetration and post-release settling compare chosen gains/interfaces, not universal safety. SO-101 stays Load proxy + admittance; external F/T elective. Site was 71 lessons / 16 050 min before follow-up observability batch.

## Batch-after-obs PR2 (G3, +240 here)

G3 `world-models-overview` 180→420 — `neural_traj_idm_toy.py`: DreamGen four-stage read (finetune video WM → generate video → IDM / latent-action pseudo-labels → train policy); synthetic low-dim frames; IDM fitted on real labelled pairs then applied to WM frames; WM rollout error and IDM error swept independently on shared eval ICs; DreamGen Bench correlation per the paper; original dict toy kept. Month 9 **9 lessons / 2 340 min**. With G4: site then **71 lessons / 18 120 min**; after G5–G7: site **71 lessons / 18 570 min** (from `src/lib/curriculum.ts`).

## Batch-5 PR2 (+210 here)

9.6 `nav-arm-compose`:240→450. M9 **2340→2550 min**,9 lessons;this PR site **20310→20700** with5.4+180,M5=1800. Shared corridor/start-goal/noise,5 seeds,equal speed/acceleration;mutex communication is extra information;holonomic reciprocal-stop is an ORCA-inspired sketch,not the full LP. Collision episodes,actual/capped arrival times,deadline misses,finite deadlock/starvation proxies and min separation all retained. No winner presumed. Curriculum IL paper reading only,以论文为准;real fleet本页未运行. / 相同输入与运动约束，披露预约额外信息和简化边界，保留所有失败，不复现论文。

## Batch-5 PR3 (+180 here)

9.1:240→420; M9 **2550→2730**,9 lessons. Site **20700→21090** with M10+210 (1860). Same planning stream, genuine stale-prefix rejection, charged revalidation/root fallback, bounded expansions; node counts only, no wall-clock claim. Cache is our sketch, not an MTC API promise; Panda/SO-101本页未运行. Batch-5 final totals applied now, not in earlier PRs.

## Batch-6 PR2 / 本月 H5 (+210)

9.3 effort-admittance **420→630**, M9 **2730→2940**, nine lessons. Sensor-frame synthetic static wrench, declared payload-on-sensor sign; six orientations ×16=96 free-space rows identify mass, COM and six offsets by LS. Twelve held-out poses, five seeds, shared contact/noise; raw / one-pose tare (first 16 rows only, disclosed) / estimated bias-only / estimated gravity compensation. No oracle parameters, force/torque RMSE, F1 and free-space false triggers with mean/std/min/max. Single-pose zero fails when orientation changes; rank-deficient calibration rejected. / 明确轴向与原点，不把 Load 当牛顿，不替换旧路径；真实 F/T 本页未运行，无需购买。

Allocation 45+45+45+45+30=210 min. Sources: opened/curl200 ft_tools_ros2 calibration README and official Jazzy admittance frames/CoG docs; sign convention difference stated. / 已打开并核对来源，不冒称运行软件包。

M8 separately +180: **21570+180+210=21960**, **M8=2850**, **M9=2940**, **71 lessons**. M1/M2 remain 1020/1980; no PR3 minutes. All additions before sole final Summary, en/zh code/stdout identical, old expected outputs unchanged. / 正确月标题，仅计本 PR。

## Batch-8 PR2 — IBVS and escalation budget (Month 9 hosts only)

Base166392f, after #133. H3 9.8 visual-servoing 240→420 (+180), H4 9.5 failure-recovery 180→330 (+150).
M9 **2940→3270**, nine lessons; site **23910→24240** (+330), still 71 lessons. No arithmetic mismatch with proposal §9 or curriculum.ts on 166392f. Earlier table rows above now show current per-lesson minutes; historical batch paragraphs keep their own totals.

- H3: 40 min PBVS/IBVS error spaces and 2×6 point interaction matrix +40 min shared-estimate setup (same noisy points, model scale, λ, cap, FOV; no true-depth oracle) +50 min wrong-Z / near-edge / large-roll / rank-deficient readings over five seeds +50 min exercises =180. Formula from the opened ViSP IBVS tutorial; camera retreat/singularity literacy from Wikipedia (secondary). LAAS course notes returned an Anubis bot-check page to curl, so they are not cited. Not 9.2 Servo κ-scale, not 10.4 extrinsics. Webcam/OpenCV/robot 本页未运行.
- H4: 35 min ladder and rung costs +35 min shared failure stream / common random numbers / equal detect signal +40 min three arms and operator-budget sweep over five seeds +40 min handoff schema and exercises =150. Autonomous Retry+Fallback carries most recoveries; human handoff is never the only success path. Not 8.5 watchdog, not Nav2 recoveries, not MTC stale prefix; 10.5 intervention merge only cross-linked. Real robot / operator console 本页未运行.
- New sections, code, stdout and exercises sit before each sole final Summary; each Summary gained one sentence in en and zh. No winner declared in either toy. Excludes VQ-BeT and dual-system (PR3).

## Batch-9 PR2 / 本月 H4 (+210)

Base `159f6ff`. PR2 only: **M9 3270→3480 (+210)** and M3 **1470→1620 (+150**, own host in month-3-plan.md); site **25020→25380**, still 71 lessons; no arithmetic mismatch with proposal §9 or curriculum.ts.

- **H4 / 9.8 visual-servoing: 420→630 (+210).** TraceVLA-style visual trace prompting (arXiv 2412.10345, opened; paper numbers 以论文为准): raw frame vs raw + trace overlay vs lagged, jittered trace under the same k-NN cloning, demos, eval starts and five seeds. The trace is drawn only from past frames, so no privileged pose leaks to any arm. Wipe (history hidden from the frame) vs reach (Markov); trace helps wipe, costs reach; no winner. Kept distinct from IBVS (a control law); OpenVLA weights / GPU / WidowX 本页未运行. / 视觉轨迹提示 ≠ IBVS，不宣布赢家。

**Allocation / 安排:** 40+30+50+60+30=210 minutes. Sources: batch-9-pr2-sources.md.
