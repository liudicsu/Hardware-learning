# Batch-38 PR1 sources

Unit: H1 official SAC Eq. (1)–(4), the official α / α→0 / reward-scale subsumption, and official Tables 1–2 (`rl-manipulation-sim`, 600→780). Site **47520** = 47340+180; typography `47 520`; M7 **4230** (≤ 4710); M8 and M11 stay 4710; M9 and M10 stay 4650; M1 **3450** stays lightest; still 71 lessons. Branch `feat/sac-eq1-tables` from `8340e27bf68fd5407bfa01df7fe4bcd47b9650d6`. These load facts are recorded here and in the month-7 plan Current header only, not as a student-facing process lecture. Parent accepted the one-unit batch; this PR is the only unit. No second unit was started. `resources.ts` was not rewritten.

## Pins actually opened (re-fetched live at writing)

Official SAC v2 PDF was re-fetched immediately before numbers were written, at **2026-12-01 16:15:30 Asia/Shanghai**. 以论文为准. The file hash was unchanged versus the stamped plan pin.

- Official body `https://arxiv.org/pdf/1801.01290` (content-disposition `1801.01290v2.pdf`; arXiv stamp `arXiv:1801.01290v2 [cs.LG] 8 Aug 2018`) — sha256 `5c33fae017d02f7025730f05198d4a6b103402822c8bbf48cbc5d8a0474c336a` (4388102 B, 14 pages; `pdfinfo` 14; do not trust a 6-page `file(1)` misread). Title: “Soft Actor-Critic: Off-Policy Maximum Entropy Deep Reinforcement Learning with a Stochastic Actor.” Authors Tuomas Haarnoja, Aurick Zhou, Pieter Abbeel, Sergey Levine. PDF Last-Modified `Sun, 22 Jan 2023 20:14:07 GMT` = **2023-01-23 04:14:07 Asia/Shanghai**. Curl Date on the PDF: 2026-12-01 16:15:30 Asia/Shanghai. Official typography for Eq. (1)–(4), including ≜ (U+225C) in Eq. (2) and no visible α in Eq. (3), was recovered from rendered pages, not from interleaved two-column `pdftotext`. Official Table 1: optimizer Adam (Kingma & Ba, 2015); learning rate **3 · 10⁻⁴** (U+00B7, superscript minus four); discount γ **0.99**; replay buffer **10⁶**; 2 hidden layers; 256 units; minibatch 256; ReLU; SAC τ **0.005**, target update interval **1**, gradient steps **1**; SAC (hard target update) τ **1**, interval **1000**, gradient steps **4** (except humanoids) / **1** (humanoids). Official Table 2: Hopper-v1 / Walker2d-v1 / HalfCheetah-v1 / Ant-v1 action dimensions 3 / 6 / 6 / 8, reward scale **5**; Humanoid-v1 17 / **20**; Humanoid (rllab) 21 / **10**. Official caption: Table 2 “lists the reward scale parameter that was tuned for each environment.” Official α prose: α “determines the relative importance of the entropy term against the reward, and thus controls the stochasticity of the optimal policy”; the conventional expected-reward objective “can be recovered in the limit as α → 0”; “for the rest of this paper, we will omit writing the temperature explicitly, as it can always be subsumed into the reward by scaling it by α⁻¹.”
- Official abs `https://arxiv.org/abs/1801.01290` — sha256 `ccaa251e92042743ecd98765a2b1b827a0779608281b742b4b7cec3b60f0bfed` (43925 B). Visible `arXiv:1801.01290v2`. Identity / version pin for the already-cited card. Not a substitute for the PDF body.

The already-present `<Resource id="sac-paper" />` and `<Resource id="sb3" />` cards and the L12 one-sentence on-policy versus off-policy / replay-buffer contrast were left byte-identical. The new lesson and the new Summary sentence cross-reference that wording and do not present SAC, Haarnoja, or 1801.01290 as new. 1812.05905 automatic temperature and a later α = 0.2 default were not taught as official Table 1 / Table 2 of this v2 PDF.

Lesson-chosen toy parameters (official Table 1 / Table 2 cells as declared constants, work plan `30+25+50+40+35=180`, a two-action 手算 of official Eq. (3) with `Q(s,a0)=2.0000`, `Q(s,a1)=0.0000`, `pi(a0|s)=0.5000`, `pi(a1|s)=0.5000`, natural log) were named in the toy header before the official first run. The four pre-declared lose arms were declared before the first official run. Real SB3 / ManiSkill / MuJoCo continuous-control runs: 本页未运行.

## Official first run

`sac_objective_tables_toy.py`, 2026-12-01 16:19:28 Asia/Shanghai, byte-identical on an immediate rerun. Expected sha256 `977a8b19eb24083518d1b4b50ab26ac2c4b04a9661d223ee1d0cf535dad00322` (2778 B, 58 lines). Official `expected/` was not retuned.

A typography-only space in official Eq. (2) (`∼ p` rather than `∼p`) was corrected before this official first run was recorded. A discarded pre-freeze run at 16:19:18 Asia/Shanghai had that extra space; it was not used as official expected/. Official expected/ was not retuned after 16:19:28.

## Pre-declared cells

All held and are disclosed in the en/zh results.

- Official Eq. (3) writes −log π(a_t|s_t) without a visible α. The already-printed HER-toy Q-learning step-size `alpha=0.35` is not the paper’s temperature α. Pre-declared lose (i), kept.
- Official Table 1 and Table 2 do not list a temperature α, a later default α = 0.2, or automatic temperature tuning. Pre-declared lose (ii), kept.
- 手算 official soft V `1.6931` versus the same Q with the entropy term dropped `1.0000` (`entropy_term=0.6931`). Dropping the entropy term (the official α → 0 limit) and still calling V the official soft value in Eq. (3) is false. Pre-declared lose (iii), kept. These 手算 figures are not Table 1 or Table 2 entries.
- Official Table 2 reward scales are not a universal 5: Humanoid-v1 is 20, Humanoid (rllab) is 10; the official caption says the scale was tuned per environment. The scale is not a temperature α. Pre-declared lose (iv), kept.

## Post-first-run disclosures

There was no official toy or `expected/` change after the official first run at 16:19:28 Asia/Shanghai. Lesson prose (including the SimOutput embedding and the results / work-plan wording), hooks, curriculum, plans, sources, README typography and tip locks were written after those figures were frozen. The first official en/zh draft already wraps each new `<SimOutput>` in a house ` ```text ` fence so the block wraps exactly one fenced output (matching existing toys on this host); official expected/ was not retuned. A typography-only zh adjustment in that first official draft keeps full-width colons off adjacent `**` (the work-plan line uses an ASCII colon as in the English draft) and keeps `。` outside bold; official expected/ was not retuned. Official equations that contain braces are in house `<Formula>` string children so bare `{…}` would not prerender as JavaScript; official expected/ was not retuned. No lock relaxed. Existing `reward_shaping.py`, `her_sparse_grasp_toy.py`, `potential_based_shaping_toy.py` and their three `expected/` files, and the existing L12 / `sac-paper` wording, were not retuned or edited except for the allowed one new Summary sentence and the new section immediately before `<Summary>`. Avoided hosts were not reopened. `package.json` / lockfile, `.github/workflows`, `resources.ts`, and the authoritative proposal file were not edited. Month-7 `examples/month-7/check.sh` received exactly one new hook immediately before `exit $fail`, with the existing host hooks at L38–L40 still in place above it.

## Mismatch with the stamped plan

None.

## Lock changes

New batch-38 PR1 block in `tools/check_diagrams.mjs` (toy, expected, official Eq. 1–4 / α subsumption / Tables 1–2, exact prefix through L1377, no presentation of SAC or 1801.01290 as new, no 1812.05905 / α = 0.2 invention, sources, plans, README, declared lose) plus `tools/test_b38p1_sac_objective_tables_toy.py`. Tipped site-total, host-minute, month-total and typography locks only (47340→47520, typography `47 340`→`47 520`, M7 4050→4230, rl-manipulation-sim 600→780). Historical strings inside already-written plan/sources files were not edited, including `Current / 当前：**M7 4050 min**, Batch-27 PR2` and `Current / 当前：**M7 3870 min**, Batch-25 PR2`. Historical lock prompt strings may still mention old counts, including older “41580 minutes” / “M7 4050” / “rl-manipulation-sim 600” text; predicates were tipped, not relaxed. M8 and M11 stay 4710; M1 stays 3450; M9 stays 4650; M10 stays 4650. No lock relaxed.

- README `/47 340/` and `约 47 340 分钟` → `/47 520/` and `约 47 520 分钟`.
- Curriculum sum checks `47340` → `47520`; live M7 sum checks 4050→4230; live host-minute checks 600→780 on rl-manipulation-sim.
- Current-curriculum month table: M7 4050→4230; other months unchanged (M3 stays 4050).
- Tipped the b27p2 “new section is the last before Summary” predicate on `rl-manipulation-sim` only, so it also accepts the later official Eq. (1)–(4) heading immediately after the potential-based section; the historical assertion message string is unchanged. The `moveit-servo` arm of that lock is untouched. This is not a relaxation: the potential-based section must still sit before Summary, and the next `##` on this host must be the new official-equation section.
