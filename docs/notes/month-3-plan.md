# Month 3 plan / 第 3 个月计划

Current / 当前：**M3 4410 min**, Batch-42 PR1. Earlier entries below retain their historical totals.

## Batch-42 PR1 — Official LEAP cost / assembly wordings, official 595g / 20 Hz, official Eq. (1), and official TABLES I–VII on gripper-fingers (+180)

Base `671d5d87cc7c5424ac920053f3529fe5f4fe9aac` (batch-41 PR1 #224 squash-merged; site **48060**). PR1 on M3 host: **M3 4230→4410 (+180)**. Site **48060→48240** (48240=48060+180), typography `48 240`, still 71 lessons. Host `gripper-fingers` 750→930. M6 stays 4560; M7 stays 4410; M8 and M11 stay 4710; M9 and M10 stay 4650.

- **H1 / 3.6 gripper-fingers: 750→930 (+180).** Official Shaw, Agarwal, Pathak arXiv 2309.06440 v1 cost / assembly wordings (abstract `in 4 hours at a cost of 2000 USD`; Fig. 1 `under 4 hours for 2000 USD`; intro `under 4 hours at a cost of 2000 USD` / `around 4 hours` on p. 6; official `1/8th of the cost` vs `1/8th the cost`; official `anthropomorhic`; official tight `595g`; official `20 Hz`), official p. 4 `w` typography, official Eq. (1), and official TABLES I–VII cells as paper figures, typography from rendered pages including official TABLE V `1” Cube` (U+201D) and official TABLE VI tight `{task}×{train, test}`. Official PDF sha256 `ac08a57eceab8eb14aae7a322d54507567d2791f482a681b1d64bca74335d8e3` (6075102 B, 11 pages). Toy `leap_official_tables_toy.py`: synthetic 2×2 Jacobian and declared Eq. (1) key-vector stand-in, stdlib only; official tables not wrapped in 5-seed noise. Labelled 手算 toy `w_ang` with abduction `0.5000` / `0.4000` / `0.4600`; official Eq. (1) `E = 2.5000`; those toy numbers are not official TABLE I volumes. Pre-declared lose arm: a disclosed no-abduction stand-in whose angular volume is `0` in the toy's down / up poses, in the spirit of official Allegro TABLE I angular `0`, `0`, `0`, not a reproduction of the official Allegro row or of official TABLE VII. The pre-declared lose **held** (`w_ang` `0.0000` at down and up; curled `0.2000`); kept. Official first run 2026-12-02 02:40:45 Asia/Shanghai; expected sha256 `ce344a583251537513b9e1d99cf12ff39002641209d0f96ede28993d78bf328b` (9922 B, 133 lines); toy sha256 `c2b4a6f113313b713302335c3ee95ecd93f6df328f4c43b0686e45c79532e157`. Official `expected/` was not retuned. Rerun byte-identical. Post-first-run changes: none. Already-taught 16 DoF only cross-referenced; official DexCap TABLES I–IV not folded in; `resources.ts` was not rewritten. Real LEAP assembly / teleoperation / VideoDex / sim2real / GPU 本页未运行.

**Allocation / 安排:** 30+30+40+50+30=180 minutes.

**Site accounting / 全站核算:** **48240=48060+180**; **M3=4410**, **71 lessons**, typography `48 240`.

Current / 当前：**M3 4230 min**, Batch-40 PR1. Earlier entries below retain their historical totals.

## Batch-40 PR1 — Official Rajkumar Table 1, flexural-test contract, unused Eqs. (2), (3) and (6), and Table 2 cells on fdm-printing (+180)

Base `5d83223a9408bd487b9ad5f0066470349c27c3d9` (batch-39 PR1 #222 squash-merged; site **47700**). PR1 on M3 host: **M3 4050→4230 (+180)**. Site **47700→47880** (47880=47700+180), typography `47 880`, still 71 lessons. Host `fdm-printing` 540→720. M7 stays 4410; M8 and M11 stay 4710; M9 and M10 stay 4650.

- **H1 / 3.2 fdm-printing: 540→720 (+180).** Official Table 1 process parameters (rendered typography: nozzle `0.4 mm`, infill `100 %`, layer height `0.2 mm`, shell `0.8 mm`, extrusion `230° C`, build plate `60° C`, filament `1.75 mm`; five sets; official caption), the official three-point-bending test contract (`L= 2.45 inch`, `0.5 inch per minute`, `0.015 s`, Instron 5867, official ASTM `D 7264/ D 7264M`, Dremel 3D45, beam `100 mm x 15 mm x 5 mm`), official unused Eqs. (2), (3) and (6), and official Table 2 full-precision cells as paper figures, on the already-citing host `fdm-printing`. The new lesson and Summary sentence cross-reference the existing Rajkumar / 2202.05692 citations, official Eqs. (1), (4) and (5), the official `100 × 15 × 5 mm` section, the already-taught body extrema 107.95 MPa / 62.32 MPa / 3.36 GPa / 2.185 GPa, and the resource-card 100 % infill, 0.2 mm layers, and tight ASTM D7264; those are not presented as new. Official `L= 2.45 inch` = 62.23 mm is taught and explicitly supersedes the earlier prefix reading that the paper “does not state” a span, without rewriting en/zh.mdx:837 or the existing L = 80 mm toy. Both official `Zig-zag` and body/caption `zigzag` / `Zigzag` are taught. Official Rajkumar v1 PDF sha256 `04967a1e2851e799fc52a58f8dd1608981a58e6b2e2c229a6129c126ff92e9f7` (5031653 B, 14 pages). Toy `rajkumar_flexural_tables_toy.py`. Official first run 2026-12-01 20:23:33 Asia/Shanghai; expected sha256 `fe2e871d789a3aea88ed06b63007b6d0478af9497c9a77dfb3e32a6537956ea3` (4774 B, 67 lines). Official `expected/` was not retuned. Rerun byte-identical. Pre-declared lose arm isotropic / flatwise-only reading of Table 2 that predicts upright strength from the flatwise column: held (paired official_upright−flatwise_prediction max_flexural_stress `-24.8533+-11.0467`, clear, same sign on all 6 patterns). Pre-declared lose denying official lowest-modulus cell Zig-zag+edgewise 2.185246 GPa: held. 手算 `2.45 × 25.4 = 62.23 mm`, Eq. (1) σ = 24.8920 MPa, Eq. (2) ε = 0.00774679, Eq. (3)/(6) E = 3.2132 GPa. Instron / ASTM / Dremel 本页未运行. Existing host toys and expected files left byte-identical. `resources.ts` was not rewritten.

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

**Site accounting / 全站核算:** **47880=47700+180**; **M3=4230**, **71 lessons**. M7 still 4410; M8 and M11 still 4710; M9 and M10 still 4650.

Current / 当前：**M3 4050 min**, Batch-27 PR1. Earlier entries below retain their historical totals.

Current / 当前：**M3 3870 min**, Batch-26 PR1. Earlier entries below retain their historical totals.

## Batch-27 PR1 / 本月 H1 (+180)

Base `0fcb28a514ee381b0f3281e3eb42ab3539910ac4` (batch-26 PR3 #206 squash-merged; site **44460**). PR1 on M3 host: **M3 3870→4050 (+180)**; M4 moves in the same PR on its own plan. Site **44460→44820** (44820=44460+180+180), still 71 lessons.

- **H1 / 3.1 cad-parametric: 450→630 (+180).** First- vs third-angle orthographic projection and the truncated-cone symbol (`first_third_angle_projection_toy.py`; common random numbers, 5 seeds; shared object and shared face drawings). English Wikipedia "Multiview orthographic projection" oldid 1385532381 (以原文为准). Same-convention placement is an exact tie (paired B-A slot_match / boss_ok / notch_ok `0.0000+-0.0000`, identical on every seed). A third-angle sheet read as first-angle swaps left/right and top/bottom (C loses, paired C-A `-1.0000+-0.0000`, 5/5). Ignoring the symbol on a correctly marked first-angle sheet swaps left/right (D loses on boss_ok; notch_ok stays a tie). Official first run 2026-11-20 11:46:03 Asia/Shanghai; expected sha256 `28cc915f82a3ea33ddf243c48e4a59e3ba35171c65ad7782386b4006422f590a`. Named invert-symbol alternative printed and not adopted. Real CAD 本页未运行. Not a redo of the GD&T stack or the interference-fit toy.

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

**Site accounting / 全站核算:** **44820=44460+360** with M4 +180 on month-4-plan.md; **M3=4050**, **71 lessons**.


Current / 当前：**M3 3690 min**, Batch-23 PR1. Earlier entries below retain their historical totals.

## Batch-26 PR1 / 本月 H1 (+180)

Base `783242044cfd250be2d3747a5b31633f650b1369` (batch-25 PR3 #203 squash-merged; site **43380**). PR1 on M3 host: **M3 3690→3870 (+180)**; M4 moves in the same PR on its own plan. Site **43380→43740** (43740=43380+180+180), still 71 lessons.

- **H1 / 3.6 gripper-fingers: 570→750 (+180).** Brown, Rodenberg, Amend, Mozeika, Steltz, Zakin, Lipson, Jaeger, arXiv 1009.4444 v2 holding-force model (`jamming_gripper_holding_force_toy.py`; common random numbers, 5 seeds; shared contact-angle draws). Eqs. 1-2 with `F_h` clamped to 0 at or below `theta_c = arctan(1/mu)`; paper "suction" is a membrane seal, not an industrial cup; paper fits `mu = 1.04 +- 0.06`, `sigma_star = 50 +- 4 kPa`, `d = 1.07 +- 0.07 mm`, volume change less than 0.5 %, and the "about 10 times" remark 以论文为准. Declared toy parameters: `R=0.0125` m, `MU=1.0400`, `SIGMA_STAR=50000.0000` Pa, `D=0.00107` m, seeds 0-4, `SMALL_FRAC=0.2000`. Hand calc (printed): `theta_c=0.7658` rad, `pi/4=0.7854`, `pi/2=1.5708`, `D=1.0700` mm, `50.0000` kPa, `0.2000`. below_theta_c: all `F_h` `0.0000+-0.0000`, **tie: identical on every seed** (declared lose **held**). modest_seal: C-B `11.8387+-8.5333`, **clear**, 5/5 (held); C `13.9682+-9.9559` N, B `2.1295+-1.4229` N. good_theta_unjammed: B-A `3.0794+-0.9884` and C-A `20.6079+-7.1491`, **clear**, 5/5 (held). thin_disk: all `0.0000+-0.0000`, lose held. Alternatives (declared, same seeds): `MU=1.1000` (paper independent `1.10 +- 0.03` 以论文为准) keeps the official labels (modest C-B still clear `12.8686+-8.9134`); not adopted. No official toy or expected/ change after the first official run 2026-11-20 04:07:30 Asia/Shanghai. ≠ form-closure / Ferrari-Canny / fin-ray / industrial vacuum cup. Real bag / pump / Instron 本页未运行. / 低于临界角和薄圆盘时保持力为零；中等包覆下膜密封稳定高于仅摩擦；未阻塞夹不住。

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

**Site accounting / 全站核算:** **43740=43380+360** with M4 +180 on month-4-plan.md; **M3=3870**, **71 lessons**.


## Batch-23 PR1 / 本月 H2 (+180)

Base `38a8c8d453368df23057812729b96cba251672c3` (batch-22 polish #192 merged; site **40140**). PR1 on M3 host: **M3 3510→3690 (+180)**; M2 moves in the same PR on its own plan. Site **40140→40500** (40500=40140+180+180), still 71 lessons.

- **H2 / 3.4 pid-control: 720→900 (+180).** Ziegler–Nichols tuning from the ultimate gain (`ziegler_nichols_ultimate_gain_toy.py`; common random numbers, 5 seeds; load-step size and measurement noise drawn once per regime and seed, shared by all three arms). Wikipedia Ziegler–Nichols method body read (rev 1340563087; 以原文为准): I and D set to zero, P raised to the ultimate gain Ku with stable, consistent oscillations of period Tu; classic PID 0.6 Ku / 0.5 Tu / 0.125 Tu, quarter-wave decay, aggressive with overshoot; the no-overshoot row for applications that must avoid overshoot. Declared toy parameters: K=1, TAU=1 s, DT=0.005 s exact ZOH (0 < A < 1 printed), derivative on the measurement with Tf=Td/10, no actuator limit. Ku/Tu identified by the toy's own P-only bisection: 15.9619 / 0.3943 s (L=0.1 s) and 3.7913 / 1.7179 s (L=0.5 s); hand calc 16.3506 / 0.3850 s and 3.8069 / 1.7106 s. lag: B−A iae `0.3162±0.0080`, **clear**, 5/5 (declared near-tie **did not hold**); the no-overshoot row still overshoots `43.6254±0.0581` %; C−A iae `1.7036±0.0972`, **clear** (C loss kept). delay_quiet: B−A overshoot `-30.9996±0.0000`, **clear**, 5/5 (held). delay_noisy: B−A overshoot `-31.0408±0.2830` (held), B−A iae `0.7306±0.0300`, **clear**, 5/5 in A's favour (the declared iae loss for classic ZN **did not hold**). Alternatives (declared, same seeds): some-overshoot row X−A overshoot `-21.8736±0.4418`, iae `0.4278±0.0131`; Tf=Td/5 `0.0023±0.0033` near-tie; analytic Ku/Tu on lag `1.549e-4±1.278e-4`; none adopted. No code change after the first run. ≠ windup, cascade, lead–lag, notch, 2DOF, relay autotune. Real plant / hardware autotune 本页未运行. / 临界增益法整定，不宣布经典 ZN 总是最好。

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

## Batch-22 PR1 / 本月 H2 (+180)

Base `5c0a2058860b3776983f1a4e19ef0ecf5cf51f0a` (batch-21 polish #188 merged; site **39060**). PR1 on M3 host: **M3 3330→3510 (+180)**; M1 moves in the same PR on its own plan. Site **39060→39420** (39420=39060+180+180), still 71 lessons.

- **H2 / 3.5 so101-arm: 390→570 (+180).** Voltage sag on the shared servo rail (`so101_shared_rail_sag_toy.py`; common random numbers, 5 seeds; six resistance factors and six current factors per regime and seed, shared by all three arms). Wikipedia Voltage drop body read (rev 1384299568; 以原文为准): V = I R, drop in both supply and return wires and across contacts and connectors, a larger conductor diameter reduces the drop. Per-servo currents are the lesson's existing C001 figures (rated 0.5 A, stall 2.0 A at 6 V; 以该课已引用规格为准), the 4 V floor and 4 A nameplate are the lesson's; Feetech documents not re-fetched or newly cited. Declared toy parameters: V_SUP=5.0 V ideal source, R_LEAD 0.10 / R_SEG 0.05 ohm (B_wired), 0.03 / 0.025 ohm (C_thick), jitter ±20 % on R and ±10 % on I. Hand calc (printed): 3.0000 A, 12.0000 A, 1.2000 V, B all_stall 2.3000 V, B rated 4.3250 V. rated: B−A v_min `-0.6654±0.0455`, **small**, 5/5; B−A v_ok **tie**; i_sum `2.9554±0.0504` A. one_stall (gripper): B v_min `3.8588±0.0415` V, B fails v_ok on every seed while A passes (paired v_ok `-1.0000±0.0000`, **clear**, 5/5); i_sum `4.3757±0.0804` A already above 4 A (not pre-declared). multi_stall: B `3.2611±0.0548` V, C `4.2776±0.0237` V, C passes v_ok on every seed where B fails (paired v_ok `1.0000±0.0000`, **clear**, 5/5); i_sum `7.5232±0.3085` A. all_stall: i_sum `11.9266±0.1133` A, B `2.3751±0.1700` V, C `3.9067±0.0644` V, C−B v_ok **tie** (both below 4 V). Every pre-declared regime held. Alternatives (declared, same seeds): R_SEG=0.03 → B still fails v_ok on every seed; R_LEAD=0.20 at rated → `-0.4000±0.5477` near-tie; C R_LEAD=0.05 → C still passes v_ok on every seed; none adopted. No code change after the first run. ≠ components MCU brownout example. Real arm / PSU / stall test 本页未运行. / 共享舵机电源轨的电压跌落，不宣布实测。

**Allocation / 安排:** 30+25+50+40+35=180 minutes.

## Batch-21 PR1 / 本月 H2 (+180)

Base `b918527ab417d2fec73c736169bae90d1a773ae5` (batch-20 polish #184 merged; site **37980**). PR1 on M3 host: **M3 3150→3330 (+180)**; M1 moves in the same PR on its own plan. Site **37980→38340** (38340=37980+180+180), still 71 lessons.

- **H2 / 3.2 fdm-printing: 360→540 (+180).** FDM build-orientation anisotropy (`fdm_build_orientation_anisotropy_toy.py`; common random numbers, 5 seeds; shared load, strength and modulus print-quality draws). Santosh Rajkumar, arXiv 2202.05692 (abs: one author, Santosh Rajkumar; PDF byline Santosh Mohan Rajkumar; abs + PDF body read; 以论文为准): flatwise / edgewise / upright PLA beams, six infills, three-point bending; upright much lower maximum flexural stress, flatwise higher median stress and modulus, zigzag–edgewise lowest modulus. Paper MPa / GPa stay in the citation, not toy outputs. Declared toy parameters: span 80 mm (not stated in the text read), 15 × 5 mm section, strengths 90/85/55 MPa and moduli 3.2/3.0/2.7 GPa (default), zigzag-like 80/78/50 MPa and 3.0/2.2/2.5 GPa. Hand calc (printed): 220 N → σ=70.4000 MPa; I=156.2500 mm⁴; 100 N at 3.2 GPa → 2.1333 mm. Strict boundary: survives iff σ < S. light: B−A snap **tie**, as declared (B−A util `0.2330±0.0133` clear). mid: paired B−A snap `1.0000±0.0000`, **clear**, 5/5; the isotropic guess (arm C) predicts no snap on any seed while upright snaps on all 5. modulus: paired D−A defl `0.8295±0.0478`, **clear**, 5/5 — side-on rule loses on stiffness, **kept**. Alternatives on the same seeds: SPAN=60 mm B−A snap `0.2000±0.4472` near-tie; S_UP=65 MPa `1.0000±0.0000`; load ×0.80 `0.4000±0.5477` near-tie. No code change after the first run. ≠ pressure-advance toy; ≠ wet-nylon note. Real printer / Instron 本页未运行. / FDM 打印方向各向异性。

**Allocation / 安排:** 30+30+40+40+40=180 minutes.

## Batch-20 PR1 / 本月 H1 (+150)

Base `73b59b39de82a388c0a89514269680b5c04048f9` (batch-19 polish #180 merged; site **36900**). PR1 on M3 host: **M3 3000→3150 (+150)**; M4 moves in the same PR on its own plan. Site **36900→37230** (37230=36900+150+180), still 71 lessons.

- **H1 / 3.3 transmissions: 510→660 (+150).** Leadscrew efficiency and self-locking (`leadscrew_self_locking_toy.py`; common random numbers, 5 seeds). Wikipedia Leadscrew body read (rev 1372857424; 以原文为准): T_raise = (F·d_m/2)·tan(φ+λ), T_lower = (F·d_m/2)·tan(φ−λ), η = tan λ / tan(φ+λ), self-locking iff φ > λ (strict), not absolute under vibration. Declared toy parameters F=500.0 N ±10 %, d_m=10.0 mm, MU_NOM=0.15 ±0.03, VIB_FACTOR=0.30; leads 10.0 mm (A) and 2.0 mm (B, C). Hand calc (printed): λ=3.6426°, φ=8.5308°, T_raise 0.5393 N·m, T_lower 0.2138 N·m, η 0.2951. nominal: paired B−A T_lower `0.5823±0.0264`, **clear**, 5/5 (B holds, A back-drives); paired B−A η `-0.3505±0.0034` (trade); paired C−B T_lower `-0.2535±0.0395`, **clear**, 5/5 — vibration unlocks the screw, **kept**. borderline (lead 4.7124 mm, tan λ = MU_NOM): B holds on 3/5 seeds; the pre-declared possible near-tie on the hold flag did **not** occur: paired B−A holds `0.6000±0.5477` (|m| just above sd, 2 of 5 equal), printed as it came out, not retuned. Alternatives on the same seeds: VIB_FACTOR=0.60 keeps the lock (paired C−B T_lower `-0.1444±0.0225`), MU_NOM=0.10 (paired C−B T_lower `-0.1721±0.0363`), trapezoidal α=15.0° (paired B−A holds `0.8000±0.4472`). ≠ gear η(load); ≠ worm / fine-screw one-liner; ≠ backlash. Real jack / printer axis 本页未运行. / 丝杠自锁与效率，振动可解除自锁。

**Allocation / 安排:** 25+30+40+30+25=150 minutes.

## Batch-18 PR1 — frictionless form-closure on gripper-fingers (+180)

Base `8462424` (batch-17 closed incl. polish #172; site **34710**). PR1 on M3 host: **M3 2820→3000 (+180)**; M1 moves in the same PR on its own plan. Site **34710→35040**, still 71 lessons.

**H2 / 3.6 gripper-fingers:** `gripper-fingers` 390→**570**. Carpin, Liu, Falco, Van Wyk, arXiv 1607.06620 §2.5 and Zhang, Tang, Sun, Lan, arXiv 2202.03631 Def. 1 (bodies read; counts 以论文为准: 2-D ≥4 frictionless wrenches, 3-D ≥7 contact points). Toy `form_closure_frictionless_toy.py`: shared 2-D square, first-order gap test, arms A three contacts / B four cyclically offset contacts / C two-finger frictional / aligned-normal fail cell; common random numbers, 5 seeds; no integration step. mu0_form B−A form `1.0000±0.0000` clear 5/5; large_mu_force C ties A and B on force-closure (identical on every seed) while C still fails form-closure; aligned_normals B_four−B_aligned form `1.0000±0.0000` clear 5/5. Mid-edge layout tried first and disclosed (nominal form 0, pure rotation). ≠ Ferrari–Canny ε; ≠ fingertip material; ≠ press-fit. Real gripper 本页未运行.

**Allocation / 安排:** 30+40+40+40+30=180 minutes.

**Site accounting / 全站核算:** **35040=34710+330** with M1 +150 on month-1-plan.md; **M3=3000**, **71 lessons**.


## Batch-17 PR1 — interference (press / shrink) fit on cad-parametric (+150)

Base `2df7604` (batch-16 closed incl. polish #168; site **33600**). PR1 on M3 host: **M3 2670→2820 (+150)**; M4 moves in the same PR on its own plan. Site **33600→33930**, still 71 lessons.

**H1 / 3.1 cad-parametric:** `cad-parametric` 300→**450**. Wikipedia "Interference fit" (HTML body read; 以原文为准). Toy `interference_press_fit_toy.py`: one steel shaft (20 mm) in one steel hub (40 mm, 15 mm engaged), thick-walled-hub pressure stand-in p = E δ / (2d) (1 − (d/D)²), hoop stress vs a 250 MPa yield value, friction press force and holding torque, shrink fitting through α ΔT d; arms A clearance + set screw / B light interference 0.025 mm (shrink) / C excessive 0.070 mm; shared tolerance positions, set-screw torques and loads (common random numbers, 5 seeds); no integration step (closed form). loaded_vibration B−A slip −25.4300±4.5789 clear 5/5; no_load B−A slip and press force tie (identical on every seed); press_no_oven B−A press +13.2461±0.3928 kN clear 5/5 (B loses), C yields in every regime. Not the CAD clash check; not GD&T. Real press / oven: 本页未运行.

**Allocation / 安排:** 30+30+40+30+20=150 minutes.

**Site accounting / 全站核算:** **33930=33600+330** with M4 +180 on month-4-plan.md; **M3=2820**, **71 lessons**.

## Batch-16 PR1 — 2DOF setpoint weighting on pid-control (+180)

Base `c60dee9` (batch-15 closed incl. polish #164; site **32490**). PR1 on M3 host: **M3 2490→2670 (+180)**; M1 moves in the same PR on its own plan. Site **32490→32820**, still 71 lessons.

**H2 / 3.4 pid-control:** `pid-control` 540→**720**. Toy `pid_setpoint_weighting_2dof_toy.py`: rigid joint 1/(s(TM s + 1)), ISA PID with setpoint weights b, c (I on the true error), Kc for a 20 rad/s crossover (PM 60.6°, GM 42.37 dB, shared by every arm); arms A b = c = 1 / B b = 0.5, c = 0 / C b = 1, c = 0; shared targets, setpoint steps, load steps and noise (common random numbers, 5 seeds); RK4 H = 0.25 ms with |R(Hλ)| ≤ 1 asserted (h_max 139.26 ms; tests at 0.98× / 1.02×). setpoint_large: B−A overshoot −19.2551±0.0001 %, clear, 5/5, but rise +132 ms and ise_sp +118.9698±21.0614 (B loses, clear, 5/5); load_step: B−A ise_load **numerically zero**, C−A tie; mixed_noise: load ISE near-tie but the 5 % load band fails (14.2940 %, disclosed); tiny_b (b = 0.1, TI × 4): B loses rise time clearly (926.6000±0.1491 ms). ≠ notch; ≠ lead–lag; ≠ Smith. Real servo 本页未运行.

**Allocation / 安排:** 30+40+40+40+30=180 minutes.

**Site accounting / 全站核算:** **32820=32490+330** with M1 +150 on month-1-plan.md; **M3=2670**, **71 lessons**.

## Batch-15 PR1 — notch filter on pid-control (+180)

Base `df3c1d8` (batch-14 closed incl. polish #160; site **31380**). PR1 on M3 host: **M3 2310→2490 (+180)**; M1 moves in the same PR on its own plan. Site **31380→31710**, still 71 lessons.

**H2 / 3.4 pid-control:** `pid-control` 360→**540**. Toy `notch_vs_lead_resonant_toy.py`: the lead–lag toy's LTI joint, arms A PID / B PID + notch (ω0 = 40 rad/s, ωc = 0.5 ω0) / C PID + lead–lag / D notch at 0.7 ω0; one recipe, shared 20 rad/s crossover, shared steps, loads and noise (common random numbers, 5 seeds); RK4 H = 0.25 ms with |R(Hλ)| ≤ 1 asserted (h_max 72.7 ms on the zr = 0.05 mode). well_damped: B−A ise 5.5960±1.4179 (B loses, clear, 5/5); resonant (zr 0.3): B−A ise 27.4063±6.9473 (B loses, clear, 5/5); resonant_light (zr 0.2): B GM 0.80→2.35 dB but B−A ise 7.5146±3.5371 (small but consistent loss, 5/5); resonant_sharp (zr 0.05, picked after a margins-only prototype; zr 0.1 margins also printed): A, C, D diverge 5/5, B stable (PM 38.3°, GM 2.03 dB). ≠ lead–lag redo; ≠ Smith; ≠ discrete LQR. Real servo / modal test 本页未运行.

**Allocation / 安排:** 30+40+40+40+30=180 minutes.

**Site accounting / 全站核算:** **31710=31380+330** with M1 +150 on month-1-plan.md; **M3=2490**, **71 lessons**.

## Batch-14 PR1 — pressure advance corner toy on fdm-printing (+180)

Base `db28b03` (batch-13 closed incl. polish #156; site **30270**). PR1 on M3 host: **M3 2130→2310 (+180)**; M1 moves in the same PR on its own plan. Site **30270→30600**, still 71 lessons.

**H2 / 3.2 fdm-printing:** `fdm-printing` 180→**360**. Toy `pressure_advance_corner_toy.py`: 1-D compressible-melt stand-in ds/dt = feed − q(s), q ∝ s^(1/n); arms K = 0 / tower-tuned K / 3 × tuned K; shared K_true, n, tower reading error and filament-diameter sequence (common random numbers, 5 seeds); explicit Euler DT = 0.1 ms with DT × λ_max < 2 asserted (λ_max 25.84 1/s → 77.41 ms). sharp_corner: A−B bulge 165.9007±18.7792, clear, 5/5; C−B starve 89.2661±10.3383, clear, 5/5; steady_straight: all arms **tie** (identical on every seed). ≠ snap_fit; not Marlin / Klipper planner. Real printer 本页未运行.

**Allocation / 安排:** 30+30+40+40+40=180 minutes.

**Site accounting / 全站核算:** **30600=30270+330** with M1 +150 on month-1-plan.md; **M3=2310**, **71 lessons**.

## Batch-13 PR1 — lead–lag compensation on pid-control (+180)

Base `bc1e7ce` (batch-12 closed; site **29160**). PR1 on M3 host: **M3 1950→2130 (+180)**; M1 moves in the same PR on its own plan. Site **29160→29490**, still 71 lessons.

**H2 / 3.4 pid-control:** `pid-control` 180→**360**. Toy `lead_lag_vs_pid_toy.py`: joint 1/(s(TM s+1)) with an optional compliant mode; PID / PID + lead–lag (φ = 30° at WC = 20 rad/s, lag z2 = 2, p2 = 0.667 rad/s) / swapped lead pole–zero; one recipe, Kc set for |L(j·WC)| = 1 on every arm; shared steps, load torques and sensor noise (common random numbers, 5 seeds); RK4 H = 0.25 ms with |R(Hλ)| ≤ 1 checked. resonant (wr = 40, zr = 0.3): B−A ISE −2.8025±0.6749, small but consistent, 5/5, but GM 3.00→2.01 dB; well_damped: B−A ISE +0.7150±0.1951, small but consistent loss, 5/5; resonant_light (zr = 0.2): B diverges 5/5 (PM −16.3°). ≠ Smith; ≠ notch; ≠ discrete LQR. Real motor bench 本页未运行.

**Allocation / 安排:** 30+40+40+40+30=180 minutes.

**Site accounting / 全站核算:** **29490=29160+330** with M1 +150 on month-1-plan.md; **M3=2130**, **71 lessons**.

## Batch-11 PR2 — load-dependent gear η on transmissions (+180)

Base `014a8ba` (batch-11 PR1 merged; site **27270**). PR2 on M3 host: **M3 1770→1950 (+180)**; M5 moves in the same PR on its own plan. Site **27270→27630**, still 71 lessons.

**Host / 宿主:** `transmissions` 330→**510**. Toy `gear_efficiency_load_toy.py`: shared τ–ω / ratio / friction CRN; constant η vs Coulomb+viscous vs heavy-fit η; heavy-load near-tie; light-load gap; ≠ backlash-in-loop.

**Allocation / 安排:** 30+30+45+45+30=180 minutes.

**Site accounting / 全站核算:** **27630=27270+360** with M5 +180 on month-5-plan.md; **M3=1950**, **71 lessons**.


## Batch-11 PR1 / 本月 H2 (+150)

Base `262adda` (batch-10 closed; site **26940**). PR1 only on M3 host: **M3 1620→1770 (+150)**; M1 moves in the same PR on its own plan. Site **26940→27270**, still 71 lessons.

- **H2 / 3.1 cad-parametric: 150→300 (+150).** GD&T bilateral / stack-up: shared chain; worst-case vs RSS vs datum re-root; short-chain exact tie; skewed MC shows RSS unsafe; ≥5 seeds; no ASME certification. CMM 本页未运行. / 公差累积，不宣布 ASME 认证。

**Allocation / 安排:** 30+30+45+30+15=150 minutes.

**Site accounting / 全站核算:** **27270=26940+330** with M1 +180 on month-1-plan.md; **M3=1770**, **71 lessons**.

Batch-5 PR1, base39215d6: six lessons retained, **1290→1470 min (+180)**. Only `transmissions` deepened; other lesson minutes unchanged. / 保留六课，只深化 `transmissions`，其余课时不变。

- M1 bench-multimeter:90→240; synthetic specs, rectangular limit/√3, sensitivity-weighted RSS vs linear limits. / 合成规格、矩形限值除 √3、带灵敏度系数的 RSS 与线性限值。
- M2 sensors-fusion:210→360; declared Q/R,9-candidate equal budgets,separate tuning/held-out seeds,no bias oracle. / 声明 Q/R、等9候选预算、调参 / 留出分离、不提供真零偏。
- M3 transmissions:150→330; physical friction+I ablation,sensor-information disclosure,deadband residual/mis-set bands. / 物理摩擦加积分消融、传感器信息披露、死区残差及设错误差带。

This PR only: **19830+180+150+150=20310**,71 lessons; M1=870,M2=1650,M3=1470. Do not substitute batch-final M5/M9/M10 totals. / 本 PR 仅更新前三月，不提前计入本批后续 PR。

All new prose/code/stdout/exercises precede final bilingual Summary. Existing examples/expected retained; hardware 本页未运行. / 新增内容置于最终双语 Summary 前，旧示例输出不变。

## Batch-9 PR2 / 本月 H3 (+150)

Base `159f6ff` (Batch-9 PR1 merged). PR2 only: **M3 1470→1620 (+150)** and M9 **3270→3480 (+210**, own host in month-9-plan.md); site **25020→25380**, still 71 lessons; no arithmetic mismatch with proposal §9 or curriculum.ts. M6/M11 move only in PR3.

- **H3 / 3.5 so101-arm: 240→390 (+150).** Absolute vs incremental encoders at power-on: shared true angle, glitches, unpowered drift and read noise over five seeds; A single-turn absolute, B incremental trusted, C incremental + homing (time cost only), D multi-turn with battery-backed count (flat battery alarms and homes). Single-turn joint vs three-turn shaft vs flat battery; single-turn ambiguity across turns; no winner. Z-index homing stays in 2.4 `encoder_index_cal_toy.py` (referenced, not re-implemented). XL330 e-Manual numbers 以原文为准; real servos 本页未运行. / 掉电后绝对式与增量式、多圈回绕，不宣布赢家。

**Allocation / 安排:** 30+30+45+30+15=150 minutes. Sources: batch-9-pr2-sources.md.
