# RUN 08 — Digital-twin core library and estimation results

Run folder: `runs/run08/`. **Exception**: you ALSO write the shared Python package to `core/clsip_core/` (+ `core/tests/`,
`core/README.md`) in the project root — other runs will import it. Read `specs/CONTEXT.md` (all) and `specs/STYLE_BW.md`.
The detailed physics/estimator description in `specs/_legacy_color_specs/JOB1_digital_twin.md` §§1–9 is authoritative for
the simulator (ignore its colour/figure instructions; use the B/W figures below).

## Part A — `core/clsip_core` (documented, typed, tested)
Modules: `params.py` (all CONTEXT §2–§5 numbers as frozen dataclasses), `water.py` (Tanaka density, D854 relations),
`excitation.py` (LFSR PRBS, Schroeder multisine with fade-in), `plant.py` (nonlinear lumped simulator: states n, T_g, q;
virial EOS; MFC lag; bleed + leak; energy balance; wall-temperature residual; vectorised RK4 over realisations),
`daq.py` (100 Hz sampling, noise, offsets, block-average decimation to 10 Hz), `estimator.py` (temperature correction,
integral regression, normalised RLS with covariance, ARX cross-check with the corrected formula), `calibration.py`
(three-run ratiometric), `qa.py` (Ljung–Box, convergence, consistency, leak gate), `montecarlo.py`, `uncertainty.py`
(GUM budget helpers), `thermal.py` (G_th, PI loop helpers). `pytest core/tests` must pass. Include at least:
isothermal-limit test (τ_th → 0, no noise ⇒ V recovered < 0.01 %), mass-conservation test, RK4 step-halving test,
PRBS properties test, ratiometric-cancellation test, ARX corrected-formula test (< 0.5 %).

Save the example-session data (`runs/run08/data/example_session.npz`) and a Monte Carlo result file
(`runs/run08/data/mc_sessions.npz`, N = 1000 sessions, seed 20260109, distributions as in JOB1 §7) that Run 09 will reuse.

## Figures (5)
**F36 `f36_simulated_record`** — full width 6.30 × 5.00 in, 4 stacked panels sharing t = 0–690 s (example session, run S):
(a) pressure: measured (thin grey) and true (black), baseline phase hatched-light and labelled; (b) MFC read-back (sccm,
solid, left axis) and piston ΔV_p (cm³, dashed, right axis); (c) temperature deviations (mK): jacket (solid), PT100
(grey), gas T_g (dotted); (d) integral-regression residuals (Pa) with ±3σ̂ dashed.

**F37 `f37_rls_convergence`** — full width 6.30 × 4.00 in, 2×2: (a) calibrated V̂_v(t) (solid) and V̂_n(t) (dashed) with
±2σ bands (light grey / hatched) and the true V (dash-dot), y-range ≈ ±1 % of V, t from ≈ 20 s after excitation start;
(b) k̂(t) vs true k; (c) consistency index δ(t) (%, log y) with the 0.5 % limit; (d) residual autocorrelation, lags
0.1–6 s, 99 % bounds, Ljung–Box Q(20) and p printed.

**F38 `f38_leak_test`** — half width 3.05 × 4.40 in, 2 stacked: (a) ΔP(t) at 150 kPa hold for k_L = 2×10⁻⁶, 2×10⁻⁵,
1×10⁻⁴ s⁻¹ (measured thin + exponential fit thick, three line styles; legend with k̂_L ± 95 % CI) and the acceptance-limit
curve (dash-dot); (b) relative G_s error (%) vs k_L (10⁻⁷–10⁻³ s⁻¹, log x) for "outflow identified" (solid, ○) vs
"leak unmodelled" (dashed, □); vertical dotted line at the limit.

**F39 `f39_calibration`** — full width 6.30 × 2.60 in, 2 panels: (a) multipoint linearity — ΔV̂ = V̂_E − V̂_set vs certified
sphere-set volume (0, 10, 20, 30, 40 cm³) with 2σ error bars, LS line (slope = 1/κ_v) and residual inset (mm³);
(b) ratiometric principle — bar-and-arrow schematic of the three runs E, R, S on a common volume axis showing
V̂_E, V̂_R, V̂_S, V_ref and V_s, with the formula V_s = V_ref(V̂_E − V̂_S)/(V̂_E − V̂_R).

**F40 `f40_estimator_crosscheck`** — full width 6.30 × 2.60 in, 1×3 (proof figure): (a) V estimates for run S from:
RLS (ours), batch OLS (statsmodels), ARX + corrected formula (b₁ route and b₂ route), the old formula (shown off-scale
with an arrow and its units), and the truth — point-and-error-bar chart; (b) RK4 (dt = 4, 2, 1 ms) vs scipy `solve_ivp`
Radau (rtol 1e-10): max |ΔP| over the record (log y); (c) isothermal limit: simulated vs analytic pressure response to a
volume step (overlay) with the error.

## Verification
pytest summary; all sanity checks with numbers; statsmodels / SysIdentPy (if it fits an ARX(1,1) with exogenous inputs
easily; otherwise statsmodels OLS only) agreement with the RLS final estimate (< 0.02 %). Save numbers in
`runs/run08/results.json` using the keys of JOB1 §11.
