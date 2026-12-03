# RUN 09 — Uncertainty, performance envelope and comparison with the existing method

Run folder: `runs/run09/` (write only here). Read `specs/CONTEXT.md`, `specs/STYLE_BW.md`, and the GUM/MC parts of
`specs/_legacy_color_specs/JOB1_digital_twin.md` (§7, §8, §10 items 7–8) and `JOB2_analytical.md` (Figures 4–5) — use
their CONTENT, but draw in black and white. Import the shared library from `core/clsip_core` (built by Run 08) and reuse
`runs/run08/data/mc_sessions.npz` and `runs/run08/results.json`; if you need extra simulations, call the library.

## Figures (5)
**F41 `f41_uncertainty_budget`** — full width 6.30 × 3.20 in. Horizontal bars (log x, 10⁻⁵–10⁻¹) of u_i(G_s) per source
(JOB1 §8 list): white bars with `///` hatch = uncalibrated, solid dark-grey bars = ratiometric calibration; combined u_c
rows at the bottom; dotted vertical line at the design target u(G_s) = 0.005; numeric labels at bar ends.
Mark "assumed (Type B)" sources with an asterisk.

**F42 `f42_monte_carlo`** — full width 6.30 × 2.70 in, 2 panels: (a) step histograms (density) of G_s — water pycnometer
well de-aired (solid), water insufficient de-airing (dotted), CL-SIP uncalibrated (dashed), CL-SIP calibrated (thick solid,
light-grey fill); true 2.700 dash-dot; legend with mean ± std. (b) GUM (linear, `uncertainties` package) vs Monte Carlo
(JCGM 101) for CL-SIP: coverage-interval comparison (bars) and the MC-histogram vs Gaussian(GUM) overlay — demonstrate
agreement (state the numerical tolerance test of JCGM 101 §8 you apply).

**F43 `f43_design_space`** — full width 6.30 × 2.60 in, 2 panels: (a) black contour LINES (labelled 0.002, 0.005, 0.01,
0.02; light `Greys` fill allowed) of the random u(G_s) vs fill ratio φ = 0.10–0.80 and σ_P = 0.3–30 Pa (log), scaling
σ(V̂_j) = c σ_P V_j²/(P̄ ΔV_rms √T_exc) with c fitted to the MC at the design point and propagated through the
ratiometric formula; design point marked (★ or ⊗) at φ = 0.445, σ_P = 3 Pa; (b) u(G_s) vs excitation duration (2–40 min,
log–log): random ∝ T^{-1/2} (solid), systematic floor (dashed), total (thick); design duration 10.5 min marked.

**F44 `f44_method_comparison`** — full width 6.30 × 2.90 in, 2 panels: (a) radar chart, scores 1–5 for water pycnometer
(ASTM D854: solid, ○), gas pycnometer (ASTM D5550: dashed, □), CL-SIP (dotted thick, △, "design targets") on the axes
and scores listed in `JOB2_analytical.md` Figure 4; (b) Gantt timeline (hours) — water pycnometer lane vs CL-SIP lane with
durations from CONTEXT §9; hatched patterns per task class (handling `///`, de-airing/purge `xxx`, thermal `...`,
measurement solid grey, computation white); whiskers for ranges; daily-calibration bar (E + R ≈ 60 min, once per day)
cross-hatched and separated; totals annotated.

**F45 `f45_risk_matrix`** — half width 3.05 × 3.20 in. 5×5 likelihood–severity matrix with cells shaded by L×S in four grey
levels (≤4 white, 5–9 light, 10–14 mid, ≥15 dark with white text if needed); risks R1–R10 from `JOB2_analytical.md`
Figure 5: inherent (open circle + label) → residual (filled circle) with thin arrows; offsets inside cells so nothing
overlaps.

## UPDATE after Run 08 (authoritative — read runs/run08/REPORT.md first)
- Run 08 corrected the estimator (pressure-offset ramp column, gas-temperature observer, physical bleed impulse).
  Use the CORRECTED Monte Carlo file `runs/run08/data/mc_sessions.npz` (the legacy file is only for comparison).
- The **molar (MFC) route is the primary reported route** (MC: 2.699979 ± 0.000431); the piston route
  (2.700134 ± 0.001338) is the consistency check. Build the GUM budget (F41) for BOTH routes (two groups of bars or two
  panels), with the molar route first; Run 08 already computed the piston budget (u_c = 0.001432 calibrated,
  0.015827 uncalibrated) — reuse its numbers and compute the molar-route budget the same way via core/clsip_core.
- F42: show both calibrated routes, the uncalibrated piston route and the two water-pycnometer scenarios
  (2.68920 ± 0.01110 and 2.65768 ± 0.04124).
- QA gates revised by the project lead (use in any figure/table): residual whiteness test replaced by a residual-RMS
  gate ≤ 2 Pa (corrected fit 0.82 Pa; uncorrected 9.7 Pa); calibration gate κ̂ ∈ [0.99, 1.01]. Report in REPORT.md how
  many of the 1000 MC sessions pass every gate.
- F43(b) systematic floor and design point should refer to the molar route (state it on the figure).

## Verification
1. GUM-vs-MC agreement test (JCGM 101 §8, numerical tolerance δ from the number of significant digits of u).
2. Budget closure: RSS of contributions vs MC standard deviation (ratio within 0.8–1.25 or explain).
3. Water-pycnometer MC (JOB1 §7) reproduced with fixed seed; numbers saved.
4. Sensitivity of the CL-SIP result to the assumed Type-B moisture/adsorption term (0, 0.010, 0.030 cm³).
Save numbers in `results.json`.
