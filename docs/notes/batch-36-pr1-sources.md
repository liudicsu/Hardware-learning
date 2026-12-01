# Batch-36 PR1 sources

Unit: H1 official SARM / RA-BC formulas and κ default 0.01 (`vla-rl-finetune`, 450→630). Site **47160** = 46980+180; typography `47 160`; M10 **4650** (60 below uniquely heaviest M8=4710); M9 stays 4650; M1 **3450** stays lightest; still 71 lessons. Branch `feat/sarm-rabc-official-weights` from `23f15c79270e254c7417e8c5e3651df491804b24`. These load facts are recorded here and in the month-10 plan Current header only, not as a student-facing process lecture. Parent accepted the one-unit batch; this PR is the only unit. No PR2 was started.

## Pins actually opened (re-fetched live at writing)

Official `huggingface/lerobot` bodies were re-fetched immediately before this sources note was written, at **2026-12-01 12:41:09 Asia/Shanghai**. 以文档为准. Hashes were unchanged versus the earlier working fetch in the same session.

- `huggingface/lerobot` tip `aa2cdaeffedf0919f8a9e3ca26fa21d5fdbb3cea`, commit “feat(envhub): serve a repository from its own simulator image (#5508)”, 2026-11-30 14:39:04Z = **22:39:04 Asia/Shanghai**.
- Official body `https://raw.githubusercontent.com/huggingface/lerobot/aa2cdaeffedf0919f8a9e3ca26fa21d5fdbb3cea/docs/source/sarm.mdx` — sha256 `5ab3dde026681564fdc4f37b19e4a9c3bdae8b87232bf4cc5d364ac9ac08ea9e` (23932 B, 593 lines). Formula (2) at L36: `progress_t = P_{k-1} + α̅_k × τ_t`. L417: `r_i = φ(o_{t+Δ}) - φ(o_t)`, with `Δ` the policy’s `chunk_size` (no official SARM default `chunk_size` is stated). L422–425, Equations 8–9: soft weight `w̃_i = clip((r_i − (μ − 2σ)) / (4σ + ε), 0, 1)` and final weight `w_i = 𝟙{r_i > κ} + 𝟙{0 ≤ r_i ≤ κ} × w̃_i`. Official CLI defaults `--sample_weighting.kappa=0.01` (L476, L496) and `--sample_weighting.epsilon=1e-6` (L497). Official caveat (L521, L525): default `kappa=0.01` “was tuned for the paper’s T-shirt folding task (~90s episodes at 30fps)” and should be retuned from logged `sample_weighting/delta_mean` and `sample_weighting/delta_std`; if `sample_weight_mean_weight ≈ 1.0`, kappa is too low and “RA-BC becomes equivalent to vanilla BC.” The table at L508 is a label for the formula already at L424.
- Supporting implementation `https://raw.githubusercontent.com/huggingface/lerobot/aa2cdaeffedf0919f8a9e3ca26fa21d5fdbb3cea/src/lerobot/rewards/sarm/rabc.py` — sha256 `e789cd59a7e1ae4e896a584981ccf4dfe6456bc9dde404cd594b0bd9ddc847f1` (12050 B, 316 lines). Opened only to avoid inventing a μ, σ population: μ and σ are the mean and population standard deviation (`np.mean` / `np.std`, default `ddof=0`) of all valid progress deltas on the corpus. The `max(μ, 0)` floor, the σ-at-ε floor, and later rescaling of a training batch’s weights to sum to `batch_size` are **not** stated in `sarm.mdx` and are not taught as official documentation contracts or official defaults. 以文档为准 on the written formula in `sarm.mdx`.

The SARM paper body (arXiv 2509.25358) was not opened or retaught; this unit cites the official docs. No official SARM default `chunk_size` was invented. The existing `lerobot-sarm` resource entry was left byte-identical. The host already teaches the three-regime κ rule at L48; the new lesson and the new Summary sentence cross-reference that wording and do not present the rule as new.

Lesson-chosen toy parameters (teaching `Δ=5`, `ᾱ=(0.2000, 0.5000, 0.3000)`, progress demos `(40, 40, 40)` and `(20, 80, 60)`, large-delta demos `L1=(50, 80, 50)`, `L2=(40, 100, 60)`, `L3=(30, 70, 40)` plus declared rewind `-0.008`, mid-band demos `M1=(250, 80, 100)`, `M2=(125, 200, 200)`, `M3=(100, 80, 150)` plus declared stutter `0.0` and rewind `-0.006`, official `κ=0.01` / `ε=1e-6`, `clear_frac=0.2000`, work plan `30+25+50+40+35=180`) were named in the toy header before the official first run. Declared corpora already have mean ≥ 0. The pre-declared large-delta lose (official default κ=0.01 yields mean official weight at or near 1.0 on positive samples) and the pre-declared duration-linear lose were declared before the first official run. `compute_rabc_weights`, `lerobot-train`, GPU training, and real SARM models 本页未运行.

## Official first run

`sarm_rabc_official_weight_toy.py`, 2026-12-01 12:39:58 Asia/Shanghai, byte-identical on an immediate rerun. Expected sha256 `a6030b6dcb05394741cf97fa13222055d63b6564561ef44cfeb65128002ec3c2` (5555 B, 79 lines). Official `expected/` was not retuned.

## Pre-declared cells

All held and are disclosed in the en/zh results.

- Official progress at stage 2, τ=0.50 is `0.4500` on both demos (手算 `0.2000+0.5000*0.5000=0.4500`); paired official short-long `0.0000+-0.0000`, identical on every sample. Duration-linear at that checkpoint is `0.5000` vs `0.3750`; paired short-long `0.0938+-0.0632`, **clear**. Pre-declared duration-linear lose, kept. Short stage-2 official `r_i` `0.0625` (手算 `0.5000*5/40=0.0625`) vs duration-linear `0.0417`. On the long demo the two `r_i` values coincide at `0.0312` (declared-duration coincidence `0.5000*5/80=5/160`); disclosed, not used to bury the lose.
- Large-delta corpus: `μ=0.0255`, population `σ=0.0123`, n=10, mean already ≥ 0. Mean official weight on positive samples `1.0000`; paired official-uniform on those positive samples `0.0000+-0.0000`, identical on every sample. Official RA-BC coincides with uniform weighting on the positive samples (official kappa-too-low warning). Pre-declared lose, kept; κ was not raised. Mean official weight on all ten samples `0.9000`; paired official-uniform on all samples `-0.1000+-0.3162`, **near-tie**, kept.
- Mid-band corpus: `μ=0.0112`, population `σ=0.0110`, n=11, 6 samples in `[0, κ]`. Mean official weight `0.5786`, as-1 `0.9091`, as-0 `0.3636`, uniform `1.0000`. Paired official-as-1 `-0.3305+-0.3227`, **clear**; official-as-0 `0.2149+-0.2152`, **near-tie**, kept; official-uniform `-0.4214+-0.3591`, **clear**. `M1_s1` official soft / final weight `0.3351`.

## Post-first-run disclosures

There was no official toy or `expected/` change after the first run. Lesson prose (including the SimOutput embedding and the results / work-plan wording), hooks, curriculum, plans, sources, README typography and tip locks were written after those figures were frozen. The first official en/zh draft already wraps each new `<SimOutput>` in a house ` ```text ` fence so the block wraps exactly one fenced output (matching existing toys on this host and `check_quotes`); official expected/ was not retuned. `|m| <= sd` was wrapped in backticks in the first official en/zh draft so the less-than sign would not be parsed as a tag; official expected/ was not retuned. No lock relaxed. Existing `advantage_filter_toy.py`, `cal_conrft_offline_toy.py` and their three `expected/` files, and the existing four-family / L48 three-regime / Cal-ConRFT / Summary wording, were not retuned or edited except for the allowed one new Summary sentence and the new section immediately before `<Summary>`. Avoided hosts were not reopened. `package.json` / lockfile, `.github/workflows`, and the authoritative proposal file were not edited. Month-10 `examples/month-10/check.sh` had no hook-order spy that required the previous last hook (`thinkact_visual_latent_toy.py`) to remain immediately before `exit $fail`; the new hook was added immediately before `exit $fail`, with the ThinkAct hook still in place above it.

## Mismatch with the stamped plan

None.

## Lock changes

New batch-36 PR1 block in `tools/check_diagrams.mjs` (toy, expected, label order, official 0.01 / 1e-6 / clip formula, L48 cross-reference, sources, plans, README, declared regimes) plus `tools/test_b36p1_sarm_rabc_official_weight_toy.py`. Tipped site-total, host-minute, month-total and typography locks only (46980→47160, typography `46 980`→`47 160`, M10 4470→4650, vla-rl-finetune 450→630). Historical strings inside already-written plan/sources files were not edited, including `Current / 当前：**M10 4470 min**, Batch-27 PR3`. Historical lock prompt strings may still mention old counts, including older “M10 still 4470” / “M9 still 4470” text; predicates were tipped, not relaxed. M8 stays 4710; M1 stays 3450; M9 stays 4650; M11 stays 4530. No lock relaxed.

- README `/46 980/` and `约 46 980 分钟` → `/47 160/` and `约 47 160 分钟`.
- Curriculum sum checks `46980` → `47160`; live M10 sum checks 4470→4650; live host-minute checks 450→630 on vla-rl-finetune.
- Current-curriculum month table: M10 4470→4650; other months unchanged.
