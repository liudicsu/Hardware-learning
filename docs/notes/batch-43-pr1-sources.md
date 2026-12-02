# Batch-43 PR1 sources

Unit: H1 official PointVLA Table 1 cells, official Figure 7 Success Rate `0/3` vs `3/3`, official Figure 8 height-adaptability cells `0/5` vs `5/5`, official `0.64`, and official Table 2 RoboTwin cells (`depth-pointcloud`, 810→990). Site **48420** = 48240+180; typography `48 420`; M7 **4590** (≤ 4710); M3 stays 4410; M6 stays 4560; M8 and M11 stay 4710; M9 and M10 stay 4650; still 71 lessons. Branch `feat/pointvla-official-tables` from `2df99fe46c68b53847140e3c713c6aa744069a73`. These load facts are recorded here and in the month-7 plan Current header only, not as a student-facing process lecture. Parent stamped the one-unit batch with named amendments (official Figure 8 folded into H1; official p. 2 `AglieX` kept as printed). This PR is the only unit. No second unit was started. `resources.ts` was not rewritten.

## Pins actually opened (re-fetched live at writing)

Official Li et al. 2503.07511 v1 PDF was re-fetched immediately before numbers were written, at **2026-12-02 06:59 Asia/Shanghai**. 以论文为准. The file hash was unchanged versus the stamped plan pin.

- Official body `https://arxiv.org/pdf/2503.07511` (content-disposition `inline; filename="2503.07511v1.pdf"`) — sha256 `a95e4b96250e1cbc45a7c5bea3c94460ec4fc55c80a9cebdb156a2b5d892b521` (8891041 B, 11 pages, PDF 1.5, letter). Title typography recovered from rendered pages. PDF Last-Modified `Tue, 11 Mar 2025 02:21:41 GMT` = **2025-03-11 10:21:41 Asia/Shanghai**. pdfTeX CreationDate / ModDate 2025-03-11 10:21:32 CST. Official typography for Table 1, Figure 7, Figure 8, the official `by 0.64` sentence, the Table 2 protocol, and Table 2 cells was recovered from rendered pages (p. 2, p. 5, p. 7, p. 8, p. 9) plus the PDF text layer, not from two-column `pdftotext` interleave or HTML `± \pm` conversion garbage. Official Figure 8 header is `Table Height/ Model`; official data row is tight `52mm` | `0/5` | `0/5` | `0/5` | `0/5` | `5/5`; there is no printed `Success Rate` row label and no training-height row. Official rendered p. 2 prints `AglieX`; official p. 5 / p. 6 / p. 9 print `AgileX`. Official Table 1 writes `OpenVLA [24]`; official §4.5 writes `OpenVLA [25]`.
- Official abs `https://arxiv.org/abs/2503.07511` — sha256 `268fc0dc3a9da65db02f7446a9ab072416bdafa32e660625fa3375bda1c3d572` (43108 B). Visible v1 only. Identity / version pin for the already-cited card. Not a substitute for the PDF body.

The already-present `<Resource id="pointvla-paper" />` card and the existing PointVLA section through L1282 were left as an exact prefix / byte-identical. The new lesson and the new Summary sentence cross-reference the already-taught skip-block / qualitative height and photo failures and the already-stated “3 seeds with 100 tests each”; those are not presented as new. Official PointVLA Figure 6 few-shot bars, official GraspVLA Tables 2–15, official QuickGrasp TABLE I / Algorithm 1 / Eqs. (1)–(8), and official DexCap TABLES I–IV were not folded in.

Lesson-chosen toy parameters are the official paper figures themselves, work plan `30+30+40+50+30=180`, and a labelled 手算 of official `2.36 − 1.72 = 0.64` (ASCII minus in the printout). There is no synthetic comparison arm and no stand-in. DexVLA weights, GPU, UR5e / AgileX, RealSense, and RoboTwin: 本页未运行.

## Official first run

`pointvla_official_tables_toy.py`, 2026-12-02 07:03:48 Asia/Shanghai, byte-identical on an immediate rerun. Expected sha256 `1b8880cfefd49d8bb8a2e5fbbd7d697c28aec194425621edb8989de8d3be335a` (9301 B, 116 lines). Toy sha256 `3f2439bc9097bca51cdd5d9cb00bc8422de060d647b6fae9eb436efac64e8472`. Official `expected/` was not retuned.

## Post-first-run disclosures

There was no official toy or `expected/` change after the official first run at 07:03:48 Asia/Shanghai. Lesson prose (including the SimOutput embedding and the results / work-plan wording), hooks, curriculum, plans, sources, README typography and tip locks were written after those figures were frozen. The first official en/zh draft already wraps the new `<SimOutput>` in a house ` ```text ` fence so the block wraps exactly one fenced output (matching existing toys on this host); official expected/ was not retuned. A typography-only zh draft keeps full-width colons off adjacent `**` (the work-plan line uses an ASCII colon as in the English draft) and keeps `。` outside bold; official expected/ was not retuned. No lock relaxed except tipping compared values for site 48420, typography `48 420`, M7 4590, and host 990; historical assertion message strings and other hosts’ arms were left in place. Existing `pointvla_frozen_injector_toy.py` / expected, `pointcloud_pca_normals_toy.py`, `gsplat_collision_toy.py`, and `cloud_pipeline.py` were not retuned. Avoided hosts were not reopened. `package.json` / lockfile, `.github/workflows`, `resources.ts`, and the authoritative proposal file were not edited. Month-7 `examples/month-7/check.sh` received exactly one new hook immediately before `exit $fail`, with the historical Tab on L73 left in place.

## Mismatch with the stamped plan

None.

