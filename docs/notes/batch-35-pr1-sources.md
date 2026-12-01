# Batch-35 PR1 sources

Unit: H1 official Jazzy admittance F/T exponential-smoothing contract (`effort-admittance`, 630→810). Site **46980** = 46800+180; typography `46 980`; M9 **4650** (60 below uniquely heaviest M8=4710); M1 **3450** stays lightest; still 71 lessons. Branch `feat/ft-sensor-exponential-smoothing` from `fa45df7fb7ed2855154688a41d2d42439a5fcd65`. These load facts are recorded here and in the month-9 plan Current header only, not as a student-facing process lecture. Parent accepted the one-unit batch; this PR is the only unit. No PR2 was started.

## Pins actually opened (re-fetched live at writing)

Official `ros2_controllers` / `control_toolbox` Jazzy bodies were re-fetched immediately before this sources note was written, at **2026-12-01 10:21:05–10:21:09 Asia/Shanghai**. 以文档为准.

- `ros2_controllers` Jazzy tip `e8d5ac9aa1b391be72843d4942676c1f53ba7765`, commit “Spread nightly CI schedules between 00:00 and 07:00 UTC+1 (backport #2794) (#2796)”, 2026-11-30 09:33:38Z = **17:33:38 Asia/Shanghai**.
- Parameter library `https://raw.githubusercontent.com/ros-controls/ros2_controllers/e8d5ac9aa1b391be72843d4942676c1f53ba7765/admittance_controller/src/admittance_controller_parameters.yaml` — sha256 `c02d538cccb50d8fb65fc0ccf1594625bbf0020de87a8fe192b9f67d0203fa56` (4828 B, 155 lines). Official `ft_sensor.filter_coefficient` is a `double` with **`default_value: 0.05`**, “Specifies the filter coefficient for the sensor's exponential filter.”
- Implementation `https://raw.githubusercontent.com/ros-controls/ros2_controllers/e8d5ac9aa1b391be72843d4942676c1f53ba7765/admittance_controller/include/admittance_controller/admittance_rule_impl.hpp` — sha256 `d817606038b26e38186aa8f1d14565993901d131362c5a68cb3e49e7e46c4faf` (18626 B, 431 lines). In `AdmittanceRule::process_wrench_measurements`, gravity compensation runs first, then `filters::exponentialSmoothing(..., parameters_.ft_sensor.filter_coefficient)`.
- Userdoc RST `https://raw.githubusercontent.com/ros-controls/ros2_controllers/e8d5ac9aa1b391be72843d4942676c1f53ba7765/admittance_controller/doc/userdoc.rst` — sha256 `3bc3a2ef5575b45e4ae9c992beb00970a0a7d9c9f906edf5330ed158e122492d` (3648 B, 64 lines). Points at the parameter-definition file for all parameter descriptions.
- Live HTML `https://control.ros.org/jazzy/doc/ros2_controllers/admittance_controller/doc/userdoc.html` — sha256 `0fea0b7968f23f60c1bd6929fbab02303c584705912ebdf74705cfc740a755c7` (47601 B); Last-Modified Mon, 30 Nov 2026 05:44:46 GMT = **2026-11-30 13:44:46 Asia/Shanghai**. This Last-Modified is site chrome, not a parameter-library revision.
- Example `https://raw.githubusercontent.com/ros-controls/ros2_controllers/e8d5ac9aa1b391be72843d4942676c1f53ba7765/admittance_controller/test/test_params.yaml` — sha256 `d6139b8653146096f7c328569911e4509246c93d906f7be3a1f984fd597864ff` (4576 B, 182 lines) has `filter_coefficient: 0.005`. That is an **example override**, not the official default. 以文档为准 on **0.05**.
- `control_toolbox` Jazzy tip `8a342432bf1eef96413bd30bea613eb3b6c82b50`, commit “Spread nightly CI schedules between 00:00 and 07:00 UTC+1 (#704) (#706)”, 2026-11-30 09:23:17Z = **17:23:17 Asia/Shanghai**. Header `https://raw.githubusercontent.com/ros-controls/control_toolbox/8a342432bf1eef96413bd30bea613eb3b6c82b50/control_toolbox/include/control_toolbox/filters.hpp` — sha256 `1c637126c7c96dac713a11b2caae9cb818d66b679986dffae6929f06f8e78815` (2143 B, 50 lines). Official comment: “Exponential smoothing filter. Alpha is between 0 and 1. Values closer to 0 weight the last smoothed value more heavily.” Implementation: `return alpha * current_raw_value + (1 - alpha) * last_smoothed_value;`.

Claims used from the opened bodies, 以文档为准: official default `ft_sensor.filter_coefficient` 0.05 “for the sensor's exponential filter”; official smoothing is `y = alpha * current_raw_value + (1 - alpha) * last_smoothed_value` with alpha in [0, 1], “values closer to 0 weight the last smoothed value more heavily”; the official controller applies that filter to the wrench **after** gravity compensation in `process_wrench_measurements`. The official `filters.hpp` typo after the include-guard is not part of the contract and is not mentioned in lesson prose.

Lesson-chosen toy parameters (`gravity_N=2.0000`, `step_N=10.0000`, `y0=0.0000`, `n_pre=4`, `n_post=20`, `pulse_pre=2`, `pulse_width=3`, `pulse_post=8`, `clear_frac=0.2000`, official `ALPHA_OFFICIAL=0.05` / `ALPHA_PASS=1.0` / `ALPHA_HOLD=0.0`, work plan `30+25+50+40+35=180`) were named in the toy header / `hand_calc` lines before the official first run. The wrench is a pre-declared teaching signal, not a datasheet. Arm C’s single pre-declared lose mode (α=0 pre-declared as still following the post-compensation step; official range endpoint stays at the last smoothed value) was declared before the first official run. Real F/T hardware and the live `admittance_controller` 本页未运行.

The existing `ros2-admittance` resource entry (URL and admittance-law summary) is left byte-identical; the Jazzy tip pins and raw YAML / header / RST URLs are cited in the new section prose only. No new resource was added. Month 4 `ros2-graph` already teaches the generic EMA; the new lesson cross-references that demo and does not present the recurrence as new, and does not conflate the student launch default 0.2 or `(0, 1]` with official 0.05 and the official 0–1 range.

## Official first run

`ft_sensor_exponential_smoothing_toy.py`, 2026-12-01 10:25:38 Asia/Shanghai, byte-identical on an immediate rerun. Expected sha256 `142a9e134604aba63bf68f9eab2a27cde6fc45ac5cf68d80211fef45fdbeebf0` (3680 B, 46 lines). Official `expected/` was not retuned.

## Pre-declared cells

All held and are disclosed in the en/zh results.

- Step regime, official default α=0.05: first post-step `0.5000` (手算 `0.0500*10.0000+(1-0.0500)*0.0000=0.5000`); terminal `6.4151` (手算 `10.0000*(1-(1-0.0500)^20)=6.4151`; paired last_y versus that 手算 `-5.329e-15+-0.0000`, numerically zero).
- α=1 pass-through: first post-step and last_y `10.0000`; paired B-compensated step series `0.0000+-0.0000`, identical on every sample.
- α=0 hold: first post-step and last_y `0.0000`; stays at `y0`. Paired C-A last_y `-6.4151+-0.0000`, **clear**; paired C-A first_post_step `-0.5000+-0.0000`, **clear**. Pre-declared lose, kept.
- Short pulse: official samples `0.5000`, `0.9750`, `1.4263` (手算); `y_after_pulse=1.3549`. Official default does not reach the pulse height `10.0000`.
- Official versus reversed call order on the same pre-declared raw step: official first_post `0.5000`, last_y `6.4151`, matching the already-compensated official arm (identical on every sample). Reversed first sample `-1.9000` (手算 `0.0500*2.0000+(1-0.0500)*0.0000-2.0000=-1.9000`); first_post `-1.0476`; last_y `5.8312`; paired reversed-official first_post `-1.5476+-0.0000`, **clear**; first_sample `-1.9000+-0.0000`, **clear**. Call-order check only, not a second lose-regime.

## Post-first-run disclosures

There was no official toy or `expected/` change after the first run. Lesson prose (including the SimOutput embedding and the results / work-plan wording), hooks, curriculum, plans, sources, README typography and tip locks were written after those figures were frozen. The first official en/zh draft already wraps each new `<SimOutput>` in a house ` ```text ` fence so the block wraps exactly one fenced output (matching existing toys on this host and `check_quotes`); official expected/ was not retuned. `|m| <= sd` was wrapped in backticks in the first official en/zh draft so the less-than sign would not be parsed as a tag; official expected/ was not retuned. No lock relaxed. Existing `ft_bias_gravity_toy.py`, `admittance_1d.py`, `impedance_vs_admittance_toy.py`, `load_contact_sim.py` and their `expected/`, and the existing admittance-law / ζ / F/T bias / Limits / “No sensor filtering … is modelled.” wording, were not retuned or edited. The existing Summary bullets were left byte-untouched except the allowed one new Summary sentence and the new section immediately before `<Summary>`. Avoided hosts were not reopened. `package.json` / lockfile, `.github/workflows`, and the authoritative proposal file were not edited. Month-9 `examples/month-9/check.sh` had no hook-order spy that required the previous last hook (`chatvla2_reasoning_following_toy.py`) to remain immediately before `exit $fail`; the new hook was added immediately before `exit $fail`, with the ChatVLA-2 hook still in place above it.

## Mismatch with the stamped plan

None.

## Lock changes

New batch-35 PR1 block in `tools/check_diagrams.mjs` (toy, expected, label order, official 0.05 / 1 / 0, sources, plans, README, declared regimes) plus `tools/test_b35p1_ft_sensor_exponential_smoothing_toy.py`. Tipped site-total, host-minute, month-total and typography locks only (46800→46980, typography `46 800`→`46 980`, M9 4470→4650, effort-admittance 630→810). Historical strings inside already-written plan/sources files were not edited, including `Current / 当前：**M9 4470 min**, Batch-27 PR2` and `Current / 当前：**M9 4290 min**, Batch-23 PR3`. Historical lock prompt strings may still mention old counts; predicates were tipped, not relaxed. M8 stays 4710; M1 stays 3450; M11 stays 4530. No lock relaxed.

- README `/46 800/` and `约 46 800 分钟` → `/46 980/` and `约 46 980 分钟`.
- Curriculum sum checks `46800` → `46980`; live M9 sum checks 4470→4650; live host-minute checks 630→810 on effort-admittance.
- Current-curriculum month table: M9 4470→4650; other months unchanged.
