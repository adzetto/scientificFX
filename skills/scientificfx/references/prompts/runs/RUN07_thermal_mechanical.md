# RUN 07 — Thermal control and mechanical design verification

Run folder: `runs/run07/` (write only here). Read `specs/CONTEXT.md` (§3, §7) and `specs/STYLE_BW.md`.
Tools: python-control (`import control`), scipy, scikit-fem, SymPy.

## Figures (5)
**F31 `f31_thermal_network`** — full width 6.30 × 2.80 in, 2 parts. (a) Thermal RC network (circuitikz, thermal ↔
electrical analogy): TEC heat source Q̇ → jacket node (C_j) → R_jc → chamber-wall node (C_w) → R_ws (=1/H) → specimen+cup
node (C_s = 126 J/K) ; wall → R_wg → gas node (tiny C_g); jacket → R_ja (insulation) → ambient source T_a = 22 °C;
PT100 sensing node marked. Choose consistent values that reproduce the first-order-plus-dead-time behaviour of CONTEXT
§3 (K = 0.8 K/W, τ = 600 s, θ ≈ 20 s) and state them. (b) PI loop block diagram: T_set → Σ → PI (Kc, τ_I) → saturation
±25 W → plant K e^{−θs}/(τs + 1) → T_j → PT100 (+noise) → feedback; anti-windup by clamping shown.

**F32 `f32_pi_response`** — full width 6.30 × 2.70 in, 1×3. (a) start-up 22.00 → 25.00 °C (0–120 min) with the −3 W/2 min
lid-opening disturbance at 60 min; inset zoom ±0.05 K with the ±0.02 K band; (b) control effort (W) with saturation
limits; (c) Bode of the loop transfer function L(jω) (magnitude & phase, Padé(3) for the dead time) with gain and
phase margins marked (python-control `margin`). Annotate settling time to ±0.02 K and recovery time.

**F33 `f33_specimen_equilibration`** — half width 3.05 × 3.20 in. |T_s − T₀| (K, log y) vs time (min) after loading:
He (H = 0.80 W/K, ΔT₀ = −3.0 K), N2 (0.25 W/K, −3.0 K), He pre-conditioned (−0.5 K); horizontal lines at 0.02 K and
0.005 K; crossing times annotated. Also the induced pressure drift dP/dt = P₀/T₀·dT_g/dt at the time the QA gate opens
(state the coupling assumption gas↔specimen).

**F34 `f34_lid_stress`** — full width 6.30 × 2.70 in, 2 panels. Lid = circular plate, radius to the O-ring seal line
a = 27.5 mm (between the two O-rings: state the effective radius you use), thickness 15 mm, 316L (E = 193 GPa, ν = 0.27,
S_y = 170 MPa), uniform pressure p = 250 kPa − 101 kPa (design gauge) — and a 1.5 × proof test. (a) Deflection w(r) and
radial/hoop stresses for simply supported and clamped edges: Roark closed form (lines) vs scikit-fem axisymmetric
linear-elastic FEM of the lid solid (markers). (b) B/W contour (lines) of von Mises stress in the FEM half-section.
Report max stress, safety factor vs S_y, max deflection and the cavity-wall hoop stress from Lamé (thick cylinder
r_i = 25, r_o = 45 mm).

**F35 `f35_oring_gland`** — full width 6.30 × 2.60 in. Detailed engineering drawing of the two face-seal O-ring glands
(AS568-size cross-section 2.62 mm, e.g. -0xx; choose the inner/outer sizes that fit the Ø50 cavity and lid): gland depth,
width, surface finish (Ra), corner radii, tolerances, % compression (target 20–30 %) and gland fill (≤ 85 %) — dimensioned
section with a small table. Add an estimate of helium permeation through Viton at 150 kPa (state the permeability
coefficient you assume and its source) and convert to an equivalent k_L for V = 55.5 cm³ — compare with the 1×10⁻⁵ s⁻¹
acceptance limit.

## Verification
1. python-control: GM, PM, crossover; closed-loop step: settling to ±0.02 K; disturbance recovery; compare a direct
   time-domain simulation (scipy, exact dead time via a delay buffer, saturation + anti-windup) with the Padé-based
   linear model.
2. FEM vs Roark: max deflection and max stress agree within 5 % (simply supported and clamped bracket the real case);
   mesh convergence (3 refinements).
3. O-ring compression & fill arithmetic table; permeation-equivalent k_L.
Save numbers in `results.json`.
