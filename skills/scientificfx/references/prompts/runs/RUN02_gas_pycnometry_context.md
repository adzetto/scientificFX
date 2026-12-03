# RUN 02 — Gas pycnometry principle, prior art and engineering significance of G_s

Run folder: `runs/run02/` (write only here). Read `specs/CONTEXT.md` and `specs/STYLE_BW.md` first.

## Figures (5)
**F06 `f06_boyle_gas_pycnometer`** — full width 6.30 × 2.80 in. Schematic of a constant-volume (Boyle's-law) gas
pycnometer of the ASTM D5550 type, shown in two states side by side: (a) sample cell V_c (with specimen) pressurised to
P₁ with valve to the expansion cell closed; (b) valve opened, equilibrium P₂ in V_c + V_r. Elements: gas inlet valve,
sample cell, expansion (reference) cell V_r, connecting valve, vent valve, pressure transducer. Under the drawing the
derivation (gauge pressures): P₁(V_c − V_s) = P₂(V_c − V_s + V_r) ⇒ V_s = V_c + V_r/(1 − P₁/P₂).

**F07 `f07_pv_relaxation`** — full width 6.30 × 2.60 in, 2 panels (He, CoolProp real-gas properties).
(a) P–v diagram (specific or molar volume) around the expansion: isotherm 25 °C and isentrope through state 1
(P₁ = 150 kPa) — thick solid vs dashed — with states 1 → 2' (adiabatic, immediately after valve opening) → 2
(isothermal after relaxation) marked; arrow "heat exchange with wall".
(b) P(t) after a step volume change of −0.20 cm³ in V = 55.48 cm³ at 106 kPa with τ_th = 0.08, 0.25 s (He) and 1.3 s
(N2): instantaneous adiabatic jump ΔP_ad = γP₀ΔV/V relaxing to the isothermal value P₀ΔV/V with exp(−t/τ_th);
show both asymptotes. This motivates the dynamic, low-frequency design of CL-SIP.

**F08 `f08_measurement_principles`** — full width 6.30 × 2.40 in, three block schematics (a)(b)(c):
(a) liquid displacement (ASTM D854): specimen → water → weighing W1…W4 → G_s (single equilibrium points);
(b) static gas expansion (ASTM D5550): two pressure readings P₁, P₂ → V_s;
(c) CL-SIP: coded inputs u_n (PRBS) and u_v (multisine) → gas chamber G_P(s; V, k, τ_th) → P(t), T(t) → RLS estimator
→ V̂ with σ(V̂) → ratiometric calibration → G_s, with a feedback arrow "QA / re-run". Uniform block style.

**F09 `f09_gs_ranges`** — half width 3.05 × 4.30 in. Horizontal range chart (bars = ranges, diamonds = single values),
three groups with bold headings and thin separators; hatched bars (minerals `///`, soils `...`, other `xxx`):
Minerals (Das & Sobhan): Quartz 2.65; Kaolinite 2.60; Illite 2.80; Montmorillonite 2.65–2.80; Halloysite 2.00–2.55;
K-feldspar 2.57; Na/Ca-feldspar 2.62–2.76; Chlorite 2.60–2.90; Biotite 2.80–3.20; Muscovite 2.76–3.10;
Hornblende 3.00–3.47; Limonite 3.60–4.00; Olivine 3.27–3.37.
Soils (typical): Sand 2.63–2.67; Silt 2.65–2.70; Clay & silty clay 2.67–2.90; Organic soils 1.30–2.00 ("highly variable").
Other (indicative): Carbonate sands (calcite–aragonite) 2.71–2.94; Lunar regolith 3.10; Portland cement 3.15.
x from 1.2 to 4.1; light-grey band 2.60–2.80 "most inorganic soils"; dotted lines at 2.65 and 2.70.

**F10 `f10_gs_sensitivity`** — full width 6.30 × 2.40 in, 1×3.
(a) Zero-air-voids curves γ_d = G_s γ_w/(1 + wG_s) for G_s = 2.60, 2.65, 2.70, 2.75, 2.80 (distinct line styles,
labels at right end), γ_w = 9.81 kN m⁻³, w = 5–30 %; ILLUSTRATIVE Proctor curve γ_d = 18.5 − 0.045(w − 13)² (w = 7–20 %,
open circles at even w); annotate S_r at the optimum for G_s = 2.65/2.70/2.75 (S_r = wG_s/e, e = G_sγ_w/γ_d − 1).
(b) δe/e = (δG_s/G_s)(1 + e)/e (%) vs e = 0.3–2.0 for δG_s = 0.01, 0.03, 0.05 (G_s = 2.70).
(c) Hydrometer (Stokes, 152H): exact ratios D'/D − 1 = [(G_s − 1)/(G_s + δG_s − 1)]^{1/2} − 1 and a'/a − 1 with
a = 1.65G_s/((G_s − 1)·2.65), vs δG_s = −0.10…+0.10 (G_s = 2.70).

## Verification
1. SymPy derivation of the Boyle pycnometer formula from the two isothermal states (gauge vs absolute pressures:
   show which form holds when the expansion cell starts at ambient pressure).
2. CoolProp (helium, HEOS) vs the virial approximation Z = 1 + BP/(RT) at 25 °C, 100–250 kPa: max |ΔZ|; also γ = c_p/c_v
   from CoolProp at 106 kPa, 25 °C (He and N2).
3. Numerical checks: S_r at optimum for each G_s; δe/e at e = 0.5 and 1.0 for δG_s = 0.05; hydrometer errors at
   δG_s = ±0.05. Save in `results.json`.
