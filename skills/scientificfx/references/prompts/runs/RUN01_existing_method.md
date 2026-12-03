# RUN 01 — Fundamentals and the EXISTING set-up (water pycnometer, ASTM D854)

Run folder: `runs/run01/` (write only here). Read `specs/CONTEXT.md` and `specs/STYLE_BW.md` first.

## Figures (5)
**F01 `f01_phase_diagram`** — full width 6.30 × 2.70 in, 2 panels.
(a) A soil element drawn as a textbook sketch: irregular solid grains (outlined, light stipple), pore water films and
menisci (horizontal dashes), air voids (blank). (b) The idealised three-phase block diagram: stacked blocks Air /
Water / Solids with volumes on the left (V_a, V_w, V_s, V_v, V) and masses on the right (M_a ≈ 0, M_w, M_s, M), with
brace symbols. Under (b) the definitions in math: e = V_v/V_s, n = V_v/V, w = M_w/M_s, S_r = V_w/V_v,
G_s = ρ_s/ρ_w(20 °C) = M_s/(V_s ρ_w). Classic Budhu / Lambe–Whitman look.

**F02 `f02_water_pycnometer_setup`** — full width 6.30 × 3.40 in. Patent-style line drawing of the EXISTING laboratory
set-up with reference numerals 10–34 (numerals for the existing method use 10–39): 10 volumetric flask (500 mL)
with soil–water slurry; 12 calibration mark on the neck; 14 stopper/capillary; 16 vacuum adaptor; 18 vacuum hose;
20 liquid trap flask; 22 vacuum gauge; 24 vacuum pump; 26 hot plate (alternative de-airing by boiling);
28 thermometer; 30 analytical balance 0.01 g; 32 wash bottle with de-aired distilled water; 34 funnel.
Two sub-views side by side: (a) de-airing station (flask on hot plate / under vacuum, trap, gauge, pump);
(b) weighing station (flask filled to the mark on the balance, thermometer). Thin leader lines, no colour, no shading
except light stipple for soil and dashes for water. Provide the numeral key in REPORT.md.

**F03 `f03_pycnometer_weighings`** — full width 6.30 × 2.60 in. Four flask pictograms in a row: W1 empty; W2 + dry
soil; W3 + soil + water to the mark; W4 + water to the mark. Under each the mass symbol; below the row a derivation
strip with arrows: M_s = W2 − W1; V_p ρ_w = W4 − W1; mass of water displaced by solids = (W4 − W1) − (W3 − W2);
boxed result G_s,T = (W2 − W1)/[(W4 − W1) − (W3 − W2)]; G_20 = K·G_s,T, K = ρ_w(T)/ρ_w(20 °C).

**F04 `f04_water_pycnometer_errors`** — half width 3.05 × 4.40 in, 2 stacked panels (B/W line styles).
(a) Relative G_s error (%) vs residual entrapped-air volume V_a = 0–1.0 cm³ for M_s = 25, 50, 100 g (G_s = 2.700):
G_meas/G_true − 1 = −V_a/(V_s + V_a). Shaded light-grey band from −0.37 % to 0 labelled "±0.01 in G_s".
Annotate values at V_a = 0.5 cm³.
(b) G_s error when the test temperature T ≠ 20 °C and no temperature correction is applied (analyst uses M_pw at 20 °C,
K = 1): M_pw,20 = M_p + V_p ρ_w(20); V_p(T) = V_p,20(1 + 1.0×10⁻⁵(T − 20)); M_pws,T = M_p + M_s + (V_p(T) − V_s)ρ_w(T);
G_computed = M_s/(M_pw,20 + M_s − M_pws,T); T = 15–30 °C; curves for 250 mL / 50 g and 500 mL / 100 g.

**F05 `f05_water_density_K`** — full width 6.30 × 2.50 in, 2 panels.
(a) ρ_w(T) for 0–40 °C from the Tanaka (2001) formula (solid) and from IAPWS-95 via CoolProp at 101.325 kPa
(open markers every 2.5 °C); inset or lower sub-axis with the difference (g m⁻³ or ppm).
(b) Temperature coefficient K(T) = ρ_w(T)/ρ_w(20 °C) for 15–30 °C (left axis) and the calibration curve M_pw(T) of a
500 mL pycnometer (right axis, M_p = 160 g, V_p,20 = 500.00 cm³, glass expansion 1.0×10⁻⁵ K⁻¹), dashed.

## Verification (put scripts in `src/verify_*.py`, logs in `verification/`)
1. SymPy: derive G_s,T from the four mass balances symbolically and show it equals the boxed formula; also show the
   first-order error of entrapped air ΔG/G = −V_a/V_s (series expansion).
2. CoolProp (IAPWS-95) vs Tanaka (2001): max |Δρ| over 0–40 °C; state the CoolProp version. (Differences of a few
   g m⁻³ are expected — air-saturation and SMOW isotopic composition; explain.)
3. Numerical spot checks printed to the log: G_s error at V_a = 0.5 cm³ for 50 g; temperature error at 25 °C for both
   flask sizes; K(25 °C).
Save key numbers in `results.json`.
