# Batch-37 PR1 sources

Unit: H1 official 3D Cal Table II, Type 1 / Type 2 / Overall, and the 20% / ~240 / 0.5 mm probing guideline (`tactile-sensing`, 420→600). Site **47340** = 47160+180; typography `47 340`; M11 **4710** (ties today’s heaviest M8=4710, does not exceed); M9 and M10 stay 4650; M1 **3450** stays lightest; still 71 lessons. After this PR M8 is no longer uniquely heaviest. Branch `feat/3dcal-table-ii-probing` from `b6ccee76326499958759276b419cdf1504b2a341`. These load facts are recorded here and in the month-11 plan Current header only, not as a student-facing process lecture. Parent accepted the one-unit batch; this PR is the only unit. No second unit was started. `resources.ts` was not rewritten.

## Pins actually opened (re-fetched live at writing)

Official 3D Cal PDF was re-fetched immediately before this sources note was written, at **2026-12-01 14:34:44 Asia/Shanghai**. 以论文为准. The file hash was unchanged versus the stamped plan pin.

- Official body `https://arxiv.org/pdf/2511.03078` (content-disposition `2511.03078v3.pdf`) — sha256 `7d67965063e2debda16cbb7583157387872bc63f11d311b4d1515726c3fc0135` (3277180 B, 8 pages). Title: “3D Cal: An Open-Source Software Library for Depth Reconstruction on Vision-Based Tactile Sensors.” arXiv abs Last-Modified `Mon, 24 Aug 2026 21:12:18 GMT` = **2026-08-25 05:12:18 Asia/Shanghai**. The PDF response’s own Last-Modified was `Tue, 07 Jul 2026 00:08:54 GMT` = 2026-07-07 08:08:54 Asia/Shanghai (recorded; the official date pin is the abs header). Body fetch started 2026-12-01 14:34:42 Asia/Shanghai and finished 14:34:44. Official Table II (TouchNet, unseen objects, µm): Hemispheres Overall 16.984 / 22.413, Type 1 5.641 / 5.143, Type 2 107.127 / 171.605; Pill Overall 16.274 / 23.641, Type 1 8.807 / 7.557, Type 2 65.274 / 152.846; Pawn Overall 52.211 / 48.821, Type 1 18.788 / 17.360, Type 2 296.381 / 290.014. Official Overall prose: “The mean absolute error (MAE) across the entire sensing surface ranged from 16.274 µm to 52.211 µm on the DIGIT and 22.413 µm to 48.821 µm on the GelSight Mini (Table II; Overall Error).” Official Type 1 / Type 2: pixelwise depth errors “in regions where the ground-truth depth was zero (Type 1 Errors; Fig. 5A) and non-zero (Type 2 Errors; Fig. 5B).” “For all three test objects, the average Type 1 error remained below 20 µm on both sensors (Table II, Type 1 Error).” Official Type 2 range: “ranging from 65.274 µm to 296.381 µm on the DIGIT and 152.846 µm to 290.014 µm on the GelSight Mini (Table II, Type 2 Error).” Abstract 156 / 205 are the Type 2 three-object means: (107.127+65.274+296.381)/3 = 468.782/3 = 156.261 ≈ 156; (171.605+152.846+290.014)/3 = 614.465/3 = 204.822 ≈ 205. Official guideline: “Consequently, for optimal performance on both sensors, we recommend probing at least 20% of the total coordinates, or approximately 240 randomly selected coordinates along a 0.5 mm × 0.5 mm grid.” Supporting prose: performance “stabilizes when approximately 20% of the coordinates are used to train the model, but further increases in training data yield negligible improvement.” Later restatement: reconstruction losses “stabilized when the models were trained with data captured from approximately 240 distinct spatial locations across the sensor surface (P = 20%; Fig. 3).” Official grid spacing **d = 0.5 mm**.

The already-present `<Resource id="3dcal-paper" />` card and the L26 abstract 156 / 205 µm wording plus the PDF-wins caveat were left byte-identical. The new lesson and the new Summary sentence cross-reference that wording and do not present 156 / 205, or the existence of 3D Cal, as new. The parked `digit-interface` default VGA 640×480 @ 30fps was not taught.

Lesson-chosen toy parameters (official Table II cells as declared constants, work plan `30+25+50+40+35=180`, teaching Overall / Type 1 three-object means labelled 手算) were named in the toy header before the official first run. The pre-declared lose (treating abstract 156 / 205 as Overall MAE is false, because official Overall ranges are 16.274–52.211 / 22.413–48.821 and 156 / 205 are Type 2 means that do not lie in those ranges) was declared before the first official run. 3D Cal probing, training, TouchNet, and real capture 本页未运行.

## Official first run

`3dcal_table_ii_probing_toy.py`, 2026-12-01 14:41:22 Asia/Shanghai, byte-identical on an immediate rerun. Expected sha256 `09f023007dddb52e1090da473037301dcf9b9e95e6429342c2f6368262dd3cf4` (1952 B, 31 lines). Official `expected/` was not retuned.

A parentheses-only format fix on the 手算 Overall / Type 1 mean lines, and printing official grid spacing as `0.5` rather than `0.500` in the setup header, was made before this official first run was recorded. Official expected/ was not retuned after 14:41:22.

## Pre-declared cells

All held and are disclosed in the en/zh results.

- Type 2 three-object sums 468.782 / 614.465 and 3 d.p. means 156.261 / 204.822, which round to the already-quoted abstract integers 156 / 205.
- Official Overall ranges 16.274–52.211 / 22.413–48.821. Abstract 156 is not in the DIGIT Overall range; abstract 205 is not in the Mini Overall range. Pre-declared lose (treating 156 / 205 as Overall MAE is false), kept.
- Teaching Overall three-object means 手算 28.490 / 31.625, and Type 1 three-object means 手算 11.079 / 10.020, labelled 手算 and not as official Table II entries. All official Type 1 cells remain below 20 µm.

## Post-first-run disclosures

There was no official toy or `expected/` change after the official first run at 14:41:22 Asia/Shanghai. Lesson prose (including the SimOutput embedding and the results / work-plan wording), hooks, curriculum, plans, sources, README typography and tip locks were written after those figures were frozen. The first official en/zh draft already wraps each new `<SimOutput>` in a house ` ```text ` fence so the block wraps exactly one fenced output (matching existing toys on this host and `check_quotes`); official expected/ was not retuned. A typography-only zh adjustment in that first official draft moved a full-width colon off adjacent `**` (including the work-plan line, which uses an ASCII colon as in the English draft) and kept `。` outside bold; official expected/ was not retuned. Official-quotation percentages in the lesson prose were written with the house space (`20 %`) so the site-wide percent lock passes; fenced expected/ stdout still prints official `20%`; official expected/ was not retuned. `(P = 20%; Fig. 3)` and the Type 2 mean sums were wrapped in backticks in the first official en/zh draft so bare `{…}` would not prerender as JavaScript; official expected/ was not retuned. No lock relaxed. Existing `tactile_marker_toy.py`, `tactile_debias_recal_toy.py` and their two `expected/` files, and the existing AnySkin / marker-toy / L26 wording, were not retuned or edited except for the allowed one new Summary sentence and the new section immediately before `<Summary>`. Avoided hosts were not reopened. `package.json` / lockfile, `.github/workflows`, `resources.ts`, and the authoritative proposal file were not edited. Month-11 `examples/month-11/check.sh` received exactly one new hook immediately before `exit $fail`, with the existing hooks still in place above it.

## Mismatch with the stamped plan

None.

## Lock changes

New batch-37 PR1 block in `tools/check_diagrams.mjs` (toy, expected, official Table II / Type 1 / Type 2 / Overall / 20% / 240 / 0.5 mm, L26 cross-reference, sources, plans, README, declared lose) plus `tools/test_b37p1_3dcal_table_ii_probing_toy.py`. Tipped site-total, host-minute, month-total and typography locks only (47160→47340, typography `47 160`→`47 340`, M11 4530→4710, tactile-sensing 420→600). Historical strings inside already-written plan/sources files were not edited, including `Current / 当前：**M11 4530 min**, Batch-28 PR2` and `Current / 当前：**M11 4350 min**, Batch-24 PR3`. Historical lock prompt strings may still mention old counts, including older “M11 still 4530” / “41580 minutes” / “M8 still 4530” text; predicates were tipped, not relaxed. M8 stays 4710; M1 stays 3450; M9 stays 4650; M10 stays 4650. After this tip M8 is no longer uniquely heaviest (M8 and M11 tie at 4710). No lock relaxed.

- README `/47 160/` and `约 47 160 分钟` → `/47 340/` and `约 47 340 分钟`.
- Curriculum sum checks `47160` → `47340`; live M11 sum checks 4530→4710; live host-minute checks 420→600 on tactile-sensing.
- Current-curriculum month table: M11 4530→4710; other months unchanged.
