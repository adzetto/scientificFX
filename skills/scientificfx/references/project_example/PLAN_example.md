# CE361 Experimental Setup Design (Fall 2026–27) — Specific Gravity of Soil Solids — CL-SIP

Due: **15.12.2026, 17:30** · submitted **individually** · grading follows the lab-report sheet (Discussion 30 pts,
Results 20 pts, "Poor English" −25).

## 1. Assignment requirements → where they are met
| Required item (assignment §3) | Main report section | Key figures |
|---|---|---|
| Cover page: course, title, student name + ID, experiment, date | Cover (placeholders for name/ID) | — |
| Introduction: objective, importance in soil mechanics | §1 | F01, F09, F10, F49 |
| Existing set-up: description, working principle, schematic | §2 (ASTM D854) | F02, F03, F04, F05 |
| Proposed set-up: detailed explanation | §3.1–3.4 | F06–F08, F11–F15, F16–F18 |
| Equipment and materials | §3.5 + Table (BOM) | F12, F26 |
| Experimental procedure | §3.6 | F46, F50, F47 |
| Schematic drawing | §3.2 | F11, F12, F13 |
| Comparison & discussion (accuracy, cost, safety, time; limitations) | §4 | F41–F45, F36–F40 |
| Conclusion: evaluation, feasibility, applicability | §5 | — |
| References (lecture notes, textbooks) | References | — |
Appendices (depth, "patent-level"): A mathematics & proofs (F16–F20), B electronics & circuits (F21, F25–F30),
C thermal & mechanical (F31–F35), D firmware & software (F47, F48, code listings), E digital-twin verification
(F36–F40), F verification log with external analysis software, G data sheet + sample calculation (lab-report rule).
A separate **patent-style specification** (field, background, summary, drawings, detailed description with
reference numerals 100–220, claims, abstract) reuses the line drawings.

## 2. Production plan — 11 Codex runs (gpt-6.2-sol, reasoning "ultra")
| Run | Content | Figures | Depends on | Analysis software used for proof |
|---|---|---|---|---|
| 01 | Fundamentals + existing water pycnometer | F01–F05 | — | SymPy, CoolProp (IAPWS-95) |
| 02 | Gas pycnometry, prior art, significance of G_s | F06–F10 | — | SymPy, CoolProp (He/N2 real gas) |
| 03 | Apparatus engineering & patent drawings | F11–F15 | — | CadQuery (3-D CAD volumes, STEP) |
| 04 | Mathematics, proofs, identifiability | F16–F20 | — | SymPy proofs, scikit-fem (FEM eigen) |
| 05 | Coded excitation & signal processing | F21–F25 | — | SciPy, gcc (C cross-check) |
| 06 | Electronics & circuits | F26–F30 | — | ngspice, Lcapy |
| 07 | Thermal control & mechanical checks | F31–F35 | — | python-control, scikit-fem, Roark |
| 08 | Digital-twin core + estimation results | F36–F40 | — | pytest, SciPy Radau, statsmodels |
| 09 | Uncertainty & comparison | F41–F45 | 08 | `uncertainties` (GUM) vs Monte Carlo (JCGM 101) |
| 10 | Procedure, state machine, timing, applications | F46–F50 | — | consistency audit, image generation |
| 11 | Firmware (C11) + host software (Python) | code | 08 | gcc + unit tests, pytest, golden vectors |
Batch A (parallel): 01, 02, 03, 05, 08 → Batch B: 04, 06, 07, 10 → Batch C: 09, 11 (need 08).
Every run returns `REPORT.md` (captions, numbers, verification table) and `results.json`.

## 3. Review and integration (Claude)
1. Review every figure PNG at print size (B/W, legibility, correctness of physics/numbers); send fix-ups back to Codex.
2. Cross-check numbers between runs (one source: `specs/CONTEXT.md`; simulation numbers: `runs/run08/results.json`).
3. Write the LaTeX report (`report/`) and the patent-style specification (`patent/`), compile, inspect pages, iterate.
4. Collect proofs into `verification/` with a single index (claim → method → tool/version → result → file).

## 4. Verification matrix (claims that must be proven, not asserted)
- Gs formulas (D854, Boyle, ratiometric) — symbolic derivation (SymPy) with assertions.
- Corrected ARX volume formula and dimensional error of the old one — SymPy + simulation.
- Thermal-relaxation factor and τ_th magnitude — SymPy derivation + FEM eigenvalue (scikit-fem) vs Bessel solution.
- Identifiability — Fisher information rank / condition number.
- Estimator unbiasedness and convergence — digital twin with independent integrators; statsmodels cross-check.
- Uncertainty claims — GUM linear propagation vs JCGM 101 Monte Carlo.
- Circuit performance (filter, noise, RTD, flyback) — ngspice vs Lcapy/analytic.
- Thermal loop margins and settling — python-control + direct simulation.
- Structural safety of the lid/body — Roark closed form vs FEM.
- Firmware correctness — C unit tests + golden vectors vs Python reference; protocol CRC vectors.

## 4b. Status log
- 2026-12-02 15:13 — Codex usage limit hit after ~25 min of 6 parallel ultra runs (reset 20:02).
  Done: run02 (F06–F10 + report), run05 (F21–F25 + report), run01 (F01–F05 + verification logs; REPORT.md missing),
  run10 (F46–F50; F50 panel 8 wrong, captions uneven; REPORT.md missing). Partial: run03 (F12, F15), run08 (core
  library + MC data; piston route noisy/biased — under investigation). Not started: run04, 06, 07, 09, 11.
- Report: cover, Sections 1–3, Section 4 (non-numeric parts), Appendix A, Appendix G, patent-style specification drafted;
  compiles. Independent checks: `verification/independent_checks.py` — 9/9 PASS.
- Next (after reset, max ~3 parallel): resume run08 + run03 (`specs/resume_prompts/`), launch run06; then run04, run07,
  run10 fixes; then run09 and run11 (need run08).

- 2026-12-02 16:15–16:37 — second window: run03, run06, run08 finished (F11–F15, F26–F30, F36–F40; core library with
  12 tests; estimator fault diagnosed and fixed; molar route primary). Codex limit again until 21:12. Runs 04, 07, 09
  interrupted at the start (resume prompts ready).
- Client style rules (2026-12-02): no lists, no bold, no dash characters anywhere, plain short "lazy engineer" sentences,
  math/proof/logic for every figure. Report and patent rewritten accordingly; `verification/style_check.py` = 0 problems.
  Existing figures still need the style pass (RUN12 spec); new runs follow STYLE_BW §5b.
- Next window: resume 04, 07, 09 → then run10 resume, run11 (code), run12 (style pass).

- 2026-12-02 21:15–22:00 — third window (Codex until its limit at 21:27, reset 2026-12-03 02:17; agy Gemini 4 Neon XHigh
  for everything after that). Done: run 07 integrated (GM 3.0, PM 50.6°, lid FEM within 2.4 %, O ring, permeation;
  thermal gate 18.5 min → test 51 min / 46 min with conditioned desiccator), run 09 (F41–F45; molar u_c 0.00075,
  U 0.0015), run 11 (code/: C11 firmware 14/14 tests, host 10/10; rerun independently), run 13 (F51, F52; F49 interim
  4 panels), run 14 (F53–F57, F56 re-rendered by hand), run 15 (F58–F62; F60 sign label fixed by hand), run 17
  (F68–F72), run 23 (F98–F102). New specs RUN14–RUN23 written.
- Report: 12 pt Computer Modern (lmodern), new cover with F51, nomenclature, placeins + flafter float control, D854
  precision table (edition 2014 ILS), K table, buoyancy (SymPy proof, D854 +0.0020, CLSIP −0.0008 corrected), sphere
  thermal expansion (+0.0006 corrected), grain expansion convention, reweighing gate, He adsorption limitation (F61),
  soil description, validation plan, reasonableness, recommendations; data sheets + sample calculations are now
  Appendices A and B. `verification/worked_numbers.py` holds all hand numbers with 3 SymPy checks.
- 21:52 agy text quota exhausted too ("Individual quota reached", reset ~01:32); runs 12, 16, 18–22 stopped. The Codex run
  12 had already restyled all 35 old figures in their run folders and built the full 9 panel F49 (runs/run10/out); all
  copied to figures/ → figure_text_check on figures/ = 0 violations (was 233). Run 16 left F64–F67 (need small fixes) and
  no F63; runs 19 and 22 left partial src. Resume prompts in specs/resume_prompts/run16..22_resume.md; timer set for
  01:40 to relaunch (agy) and Codex after 02:17. Patent: 22 claims (reweighing, sphere temperature), 27 pages, style 0.

- 2026-12-03 01:40–03:00 — agy quota back: runs 16, 18, 19, 20 (+ fix pass), 21, 22 finished and integrated (F63–F67,
  F73–F77, F78–F82, F83–F87, F88–F92, F93–F97). New report parts: calibration and traceability, sensitivity of the design
  choices, requirements and V model, validation plan with simulated Bland Altman and CUSUM, board layout and hardware
  interlock, gas physics, venting and vapour. Codex run 24 (strict professor review, 46 findings, estimated 71/100):
  about 44 findings fixed in text and figures (F13 groove, F46 times, F64 label regenerated; acceptance check table with
  implementation status; budgets separated; claims toned down; D854 example 50 g; δ corrected; sign, virial, covariance,
  outflow integral, ARX constant term). Report 106 pages, style 0, figure text 0, no undefined references. Codex run 25
  (second review) running.

- 2026-12-03 06:40–07:45 — second review on agy (run 25): grade 71 → 83/100, 17 resolved, 27 partly, 2 open, plus N1 to
  N18. Fixed in text: acceptance table status now matches the code (F/H/P per row), volume budget 102.10 − 8.45 − 0.23 +
  6.58 = 100.00, 693/691 screens, 92 min daily overhead, captions (V50, automatic checks), latch and RMS wording, 2.7000
  rounding, W4 with glass expansion, separate patent mention, five lab changes, D = 58.5 kN m, six column condition numbers
  (2.97 to 3.04e4), sixth regressor definition, nomenclature I, answer → response, bibliography case, table short captions,
  vectors in normal weight. Codex run 26 redrew F13, F35, F63, F66, F80, F81, F83, F86, F90, F96 (O rings AS568 140/147 with
  2.3 mm land, HX01 inside the jacket, volume table closure, labels). Report 107 pages, style 0, figure text 0, no
  undefined references; patent 27 pages, style 0.

- 2026-12-03 — closing pass: open items closed by Codex runs 27/28 (interlock 180/170 kPa in firmware and hardware, all
  acceptance checks in code, 25 C tests / 41 054 assertions, 23 host tests), cover filled, formal AI disclosure after the
  cover, colour scheme (dark blue, light link blue 3A8DDE, dark red), procedure table 2.4 as breakable longtable. Page
  layout pass: every page checked with a white gap finder and contact sheets; float environments moved next to their
  first reference (sec 3.5, appendices C, D, G), control volume and preparation figures [tp], data sheets as longtables,
  float pages keep their figures as one centred block, verification log columns tightened, one garbled sentence in
  appendix D rewritten. Report 107 pages, no gap above 75 pt except front matter and float page margins, style 0,
  figure text 0, no undefined references.

## 5. Integrity and honesty notes
- All performance numbers for CL-SIP are **simulated design verification**, not laboratory measurements; the report says so.
- The cover carries the student's name and number (the assignment is individual).
- The AI use statement after the cover covers language and LaTeX editing, the AI drawn illustrations named in their
  captions, and the coding assistants used for plots, simulations and the reference software.
