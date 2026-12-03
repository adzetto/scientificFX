# RUN 04 — Mathematical model, proofs and identifiability

Run folder: `runs/run04/` (write only here). Read `specs/CONTEXT.md` (§2, §5) and `specs/STYLE_BW.md`.

## Part A — symbolic proofs (SymPy), each saved as `proofs/Pn_*.py` + a LaTeX-ready derivation in `proofs/Pn_*.tex`
P1 Linearisation of PV = nRT (and of the virial EOS) → ΔP/P₀ ≈ −ΔV/V + Δn/n₀ + ΔT/T₀ (+ the O(B) correction).
P2 Open-system energy balance of the lumped gas (inflow at wall temperature, outflow, P dV work, wall heat transfer
   n c_v(T_g − T_w)/τ_th) → linearised transfer functions from ΔV_p and from ṅ to P; prove both carry
   G_th(s) = (1 + γτs)/(1 + τs) and that Re{G_th} = (1 + γω²τ²)/(1 + ω²τ²).
P3 Exact ZOH discretisation of dP/dt = −k(P − P_a) + (RT₀/V)ṅ − (P₀/V)dV/dt → a = e^{−kTs},
   b₁ = (1−a)RT₀/(kV), b₂ = −(1−a)P₀/(kV) ⇒ V = RT₀(1−a)/(k b₁) = −P₀(1−a)/(k b₂); limit → RT₀Ts/b₁. Show by
   dimensional analysis (SymPy units) that RT₀(1−a)/b₁ has units m³ s⁻¹, i.e. the old formula is wrong.
P4 Integral mass-balance regression: from P(V − κ_vΔV_p) = RT₀(n₀ + κ_nN − G∫(P − P_a)dt) derive y = φᵀθ exactly as
   in CONTEXT §5, and show that with white pressure noise the equation error is white to first order (unlike the ARX
   equation error, which is an MA(1) process with a zero near z = 1 — derive its autocorrelation).
P5 Ratiometric calibration: with V̂_j = V_j/κ (+ε_j), prove V_s = V_ref(V̂_E − V̂_S)/(V̂_E − V̂_R) is independent of κ, and
   derive its first-order uncertainty propagation (sensitivity coefficients).
P6 Gas-pycnometer optimum fill: σ(V_s)/V_s ∝ (1 − φ)²/φ for the piston route (σ(V̂) ∝ V²) — derive and find how it
   depends on φ; compare with Tamari (2004) qualitatively.
P7 Leak/bleed: the outflow term makes the estimator unbiased under a constant leak; derive the bias in V if the leak is
   omitted (first order in k_L).
Run every proof script; each must end with an assertion that passes (`assert sp.simplify(lhs - rhs) == 0` or a numeric
check at random points). Log the outputs to `verification/proofs_log.txt`.

## Figures (5)
**F16 `f16_control_volume`** — half width 3.05 × 3.30 in. Control-volume diagram of the gas in the chamber: dashed CV
boundary around the free gas (headspace + pore gas, specimen grains drawn as stippled obstacles), arrows for ṅ_in
(MFC, at T_w), ṅ_out (bleed + leak), boundary work P dV_g/dt (piston), heat Q̇ = n c_v(T_g − T_w)/τ_th to the wall at
T_w; state variables n, T_g, P, V_g written inside.

**F17 `f17_lumped_analog`** — full width 6.30 × 2.50 in. circuitikz electrical analogue of the pneumatic–thermal system:
pneumatic capacitance C = V/(RT₀) (node voltage ≙ pressure P), MFC = current source ṅ, bleed+leak = resistor 1/G to the
"atmosphere" node P_a, piston = controlled current source (P₀/RT₀)·dΔV_p/dt; thermal relaxation as a series RC
branch giving the (1 + γτs)/(1 + τs) lead–lag. Under it, the impedance/transfer function and the mapping table
(pressure ↔ voltage, molar flow ↔ current, V/(RT) ↔ capacitance). Numeric values for run S.

**F18 `f18_thermal_relaxation`** — full width 6.30 × 2.30 in, 1×3: (a) Re{G_th} vs f (10⁻⁴–10 Hz) for He τ = 0.15 s
(range 0.08–0.25 s as light-grey band) and N2 τ = 1.3 s (0.7–2.0 s, hatched band), dash-dot asymptotes 1 and γ;
(b) phase; (c) |1/Re{G_th} − 1| (%) on log–log axes. In each panel a light-grey vertical band = multisine band
1.59–23.8 mHz and a dotted line at the PRBS −3 dB bandwidth 44 mHz.

**F19 `f19_fem_thermal_tau`** — full width 6.30 × 2.60 in, 2 panels (scikit-fem). Axisymmetric heat-conduction
eigenproblem −α∇²θ = λθ in the gas headspace (r ≤ 25 mm, height h; Dirichlet θ = 0 on walls — isothermal walls;
for the soil surface also Dirichlet). (a) mesh outline (thin) and first-eigenmode isotherms (black contour lines,
labelled) for h = 6 mm (cup in place) — and a second small panel for the empty cavity (h = 52 mm, r = 25 mm);
(b) slowest time constant τ₁ = 1/λ₁ vs h (2–60 mm) for He and N2: FEM (markers) vs the analytic cylinder solution
1/τ₁ = α(j₀₁²/r² + π²/h²) (lines). Discuss how the volume-averaged relaxation time relates to τ₁ (mode weighting) and
whether the CONTEXT values τ_th = 0.08/0.15/0.25 s (He) are plausible.

**F20 `f20_identifiability`** — full width 6.30 × 2.60 in, 2 panels (use the CONTEXT §5 test design; you may write a
compact isothermal simulator yourself). (a) normalised sensitivity functions ∂P/∂θᵢ·θᵢ (Pa) of the four parameters vs
time during the excitation (four line styles); (b) correlation matrix of θ̂ from the Fisher information
F = Σφφᵀ/σ² shown as a 4×4 grey-scale grid with printed values, plus condition number and the rank — prove local
identifiability (full rank) and show which parameters correlate.

## Verification
Proof log (all assertions pass), FEM mesh-convergence table (3 refinements) and FEM-vs-analytic error, Fisher rank and
condition number. Save numbers in `results.json`.
