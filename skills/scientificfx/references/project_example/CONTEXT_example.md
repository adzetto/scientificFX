# CL-SIP — shared technical context (single source of truth for ALL runs)

Read this whole file before starting. Every number, tag and reference numeral used in any figure must agree with it.
If you believe something here is physically wrong, do NOT silently change it: use it, and explain the issue in
your REPORT.md under "Issues found".

## 1. What is being designed
Course assignment: *Experimental Setup Design* for the **Specific Gravity of Soil Solids** test (Soil Mechanics I).
- **Existing set-up**: water pycnometer, ASTM D854 (volumetric flask, balance, thermometer, de-airing by vacuum
  and/or boiling).
- **Proposed set-up**: **CL-SIP — Closed-Loop System-Identification Pycnometer**. A sealed, thermostatted helium
  chamber holding an oven-dried specimen. The free gas volume V is *identified* from the dynamic pressure response
  to two known coded excitations — a zero-mean Schroeder multisine volume displacement from a micro-piston, and a
  PRBS molar-flow injection from a mass-flow controller (MFC) while a capillary bleed vents to atmosphere — using
  recursive least squares (RLS) on an integral mass-balance model. A three-run **ratiometric calibration**
  (empty chamber E, reference spheres R, specimen S) cancels actuator scale errors. Then
  `Vs = V_ref (V̂_E − V̂_S)/(V̂_E − V̂_R)` and `Gs = Ms/(ρw(20 °C)·Vs)`.

## 2. Constants and reference truth (design / simulation case)
- R = 8.314462618 J mol⁻¹ K⁻¹; jacket set point T0 = 298.15 K (25.00 °C); ambient Pa = 101 325 Pa.
- Water density (Tanaka et al. 2001, air-free; t in °C):
  ρw(t) = 999.97495·[1 − (t − 3.983035)²(t + 301.797)/(522528.9·(t + 69.34881))] kg m⁻³; ρw(20) ≈ 998.207 kg m⁻³.
  **Gs is referenced to water at 20 °C** (as in ASTM D854): Gs = ρs/ρw(20 °C).
- 1 sccm = 101325·10⁻⁶/(R·273.15)/60 mol s⁻¹ ≈ 7.436×10⁻⁷ mol s⁻¹.
- Helium: γ = 5/3, c_v = 1.5R, c_p = 2.5R, second virial coefficient B ≈ +11.8 cm³ mol⁻¹ at 25 °C
  (Z = 1 + BP/(RT) ≈ 1.0005 at 106 kPa). Nitrogen (comparison only): γ = 1.40, c_v = 2.5R, B ≈ −4.5 cm³ mol⁻¹.
- Thermal diffusivity at 25 °C, 1 atm: He ≈ 1.8×10⁻⁴ m² s⁻¹, N2 ≈ 2.2×10⁻⁵ m² s⁻¹.
- Reference specimen: Ms = 120.000 g (oven-dry), Gs_true = 2.700 ⇒ ρs = 2.6952 g cm⁻³, Vs ≈ 44.524 cm³.
- Calibrated chamber volume (cavity + cup + ports + transducer + piston dead volume at mid-stroke): **Vc = 100.000 cm³**.
- Reference volume standard: certified 316 stainless-steel spheres, total **V_ref = 40.000 cm³**, u = 0.004 cm³ (k = 1).
- Runs: E (empty) V = 100.000 cm³, τ_th = 0.25 s; R (spheres) V = 60.000 cm³, τ_th = 0.15 s;
  S (specimen) V = Vc − Vs ≈ 55.476 cm³, τ_th = 0.08 s. Fill ratio φ = Vs/Vc ≈ 0.445.

## 3. Mechanical design (dimensions in mm)
- Chamber body 316L stainless steel: OD 90, cavity Ø50 × 52 deep (cavity ≈ 102.1 cm³).
- Removable sample cup 316L: OD 48, ID 46, height 46, wall and bottom 1.0 (internal volume ≈ 74.8 cm³; the cup is
  always present during calibration so its wall volume is inside Vc). Specimen mass is chosen to fill 80–95 % of
  the cup (≈100–130 g sands; ≈70–90 g pulverised clays).
- Lid 316L, 15 thick, two concentric Viton face-seal O-rings (inner 2.62 mm cross-section, outer 2.62 mm), quick-release
  clamp (or 4 × M6 bolts). Ports in lid: gas inlet with sintered 2 µm filter disc; pressure port to PT-102;
  bleed/vent port; PT100 thermowell into the headspace. Side port 4 mm below the cup rim level → micro-piston.
- Micro-piston: 1 mL gas-tight syringe, bore Ø4.61 (area 16.69 mm²), 60 stroke; lead screw 0.5 mm pitch; NEMA-17
  stepper 200 full steps/rev, 16 µsteps → 0.156 µm and ≈2.6 nL per µstep; working excitation ±0.20 cm³ (≈ ±12 mm);
  rotary encoder 4096 CPR; limit switches at both ends.
- Thermal jacket: aluminium jacket around the body with two thermoelectric (Peltier) modules + finned heat sink and fan;
  20 mm closed-cell insulation; outer housing. Jacket plant (power → temperature): K = 0.8 K W⁻¹, τ = 600 s,
  dead time 20 s, actuator limit ±25 W. SIMC-tuned PI (Skogestad 2003), τ_c = θ ⇒ Kc = τ/(K(τ_c+θ)) = 18.75 W K⁻¹,
  τ_I = min(τ, 4(τ_c+θ)) = 160 s.
- Specimen + cup lumped heat capacity C_s = 120·0.80 + 60·0.50 = 126 J K⁻¹; specimen–chamber conductance
  H_He = 0.80 W K⁻¹, H_N2 = 0.25 W K⁻¹.
- Design pressure 250 kPa abs (relief set point); test pressures 106 kPa (excitation) and 150 kPa (leak test).

## 4. Gas system and instruments (P&ID tags)
He cylinder 99.999 % → PR-01 two-stage regulator (+ gauge PI-01, outlet 300 kPa abs) → F-01 particulate filter 2 µm →
HV-01 manual isolation valve → split:
(a) **FIC-101** MFC 0–20 sccm He (0–5 V set point and read-back, response τ ≈ 0.5 s) → CV-01 check valve →
HX-01 pre-conditioning coil inside the jacket → chamber inlet;
(b) **SV-111** fast-fill/purge solenoid valve → RO-111 restriction orifice → chamber inlet (bypasses the MFC).
Chamber **C-101** (with F-02 sintered 2 µm filter discs on every port) inside thermal jacket **TJ-104** with **TIC-104**.
Instruments: **PT-102** absolute pressure transmitter 0–200 kPa (piezoresistive full bridge, 5 kΩ, 20 mV/V FS,
ratiometric 5 V excitation); **TE/TT-103** PT100 class AA, 4-wire, in thermowell; **ZC-105/ZT-105** micro-piston
actuator with encoder.
Outlets: **SV-106** bleed solenoid + **NV-106** capillary/needle valve (laminar conductance G_b = 7.5×10⁻¹⁰ mol s⁻¹ Pa⁻¹)
→ vent; **SV-107** vent solenoid → vent; **SV-108** vacuum solenoid + **NV-108** needle valve → **VP-108** diaphragm
vacuum pump (purge cycles, pump-down ≤ 2 kPa s⁻¹ to protect fines); **PSV-109** relief valve 250 kPa abs → vent.
All vents go to the fume hood. **DAQ-110** = data-acquisition and control unit.
Solenoid valves: 24 V DC, 2 W, normally closed (SV-107 normally OPEN = fail-safe venting).

## 5. Excitation, sampling and estimation
- Test record: **baseline 0–60 s** (bleed closed, no excitation) + **coded excitation 60–690 s** (bleed open).
- **PRBS on the MFC**: maximal-length sequence, order 6 (N = 63), Fibonacci LFSR with polynomial x⁶ + x⁵ + 1, seed
  all ones, bit time Tc = 10 s (period 630 s), levels 0 / 10 sccm He. −3 dB bandwidth ≈ 0.44/Tc = 44 mHz.
- **Multisine on the piston**: 8 odd harmonics k = 1,3,…,15 of f0 = 1/630 Hz (1.59–23.8 mHz), Schroeder phases
  φ_m = −π m(m−1)/K (m = 1…8), peak |ΔV_p| = 0.20 cm³, raised-cosine fade-in over 20 s.
- Initial fill P(0) = 106.0 kPa; bleed time constant τ_b = V/(R T0 G_b) ≈ 29.8 s (run S), 53.8 s (E), 32.3 s (R).
- Leak (good seal) k_L = 2×10⁻⁶ s⁻¹; acceptance limit k_L ≤ 1×10⁻⁵ s⁻¹ (150 kPa hold, 300 s).
- DAQ: pressure on a dedicated 24-bit ΔΣ ADC at 1 kSPS; MFC read-back on a 16-bit SAR channel at 1 kSPS; PT100 on a
  second 24-bit ΔΣ ADC at 20 SPS (50/60 Hz rejection). P and MFC are decimated ×100 by FIR (or block average) to 10 Hz,
  T averaged to 10 Hz ⇒ estimator sample time **Ts = 0.1 s**. Noise (at 100 Hz equivalent): σ_P = 3 Pa, σ_T = 2 mK,
  σ_q = 0.02 sccm. Analogue anti-alias filter: 4th-order Butterworth, f_c = 25 Hz (Sallen–Key, two stages).
- Temperature correction: P̃ = P_m·T0/T_m.
- **Integral mass-balance regression** (isothermal ideal gas; divides P̃(V − κ_v ΔV_p) = R T0(n0 + κ_n N − G∫(P̃−Pa)dt) by V):
  `P̃_k = φ_kᵀθ + e_k`, `φ_k = [P̃_k ΔV_p,k, R T0 N_k, 1, −R T0 I_k]ᵀ`, `θ = [κ_v/V, κ_n/V, R T0 n0/V, G/V]ᵀ`,
  N_k = ∫ q_readback dt, I_k = ∫(P̃ − Pa)dt from t_s = 60 s. Then V̂_v = 1/θ̂₁ (piston route), V̂_n = 1/θ̂₂ (MFC route),
  k̂ = θ̂₄·R T0. RLS with λ = 1, normalised regressors, S₀ = 10⁴·I.
- **Discrete ARX view** (as in the 2026 proposal, corrected): P[k] = aP[k−1] + b₁u_n[k−1] + b₂u_v[k−1] + c with exact
  ZOH ⇒ **V = R T0(1−a)/(k b₁)** and **V = −P̄(1−a)/(k b₂)** with k = −ln(a)/Ts (→ R T0 Ts/b₁ for kTs ≪ 1).
  NOTE: the earlier proposal wrote V = R T0(1−a)/b₁, which is dimensionally wrong (m³ s⁻¹): the factor 1/k is missing.
- **Thermal relaxation** (lumped energy balance): pressure response to volume or molar inputs carries the factor
  G_th(s) = (1 + γτ_th s)/(1 + τ_th s): isothermal at low frequency, adiabatic (×γ) at high frequency. LS fitting with an
  isothermal model sees the in-phase part Re{G_th}, so V̂ = V/Re{G_th}. Hence the low excitation band.
- **Ratiometric calibration**: κ̂ = V_ref/(V̂_E − V̂_R); `Vs = V_ref(V̂_E − V̂_S)/(V̂_E − V̂_R)` (Vc need not be known).
- **Route consistency index** δ = |V̂_n,cal − V̂_v,cal|/V̂_v,cal (limit 0.5 %).

## 6. Electronics (example parts are "or equivalent")
- Power: 24 V DC input → 12 V (TEC/fan), 5 V digital, 5.0 V low-noise analogue rail (LDO), 2.5 V precision reference.
- PT-102 front end: bridge excitation 5.0 V ratiometric; instrumentation amplifier gain 40 (zero-drift, e.g. INA188-class);
  4th-order Butterworth Sallen–Key low-pass f_c = 25 Hz (two stages, Q = 0.5412 and 1.3066, e.g. OPA2188-class);
  RC input filter to a 24-bit ΔΣ ADC (e.g. ADS1262-class) with V_ref = bridge excitation (ratiometric).
  Span: 100 mV FS at 200 kPa ⇒ 0.5 µV Pa⁻¹ at the bridge, 20 µV Pa⁻¹ after G = 40.
- TE-103 front end: 4-wire PT100, 500 µA excitation current (IDAC), ratiometric against a 3.24 kΩ 0.01 % 5 ppm K⁻¹
  reference resistor, 24-bit ΔΣ ADC with PGA = 16 (e.g. ADS124S08-class), 20 SPS; Callendar–Van Dusen (IEC 60751)
  A = 3.9083×10⁻³ K⁻¹, B = −5.775×10⁻⁷ K⁻².
- MFC interface: 16-bit DAC (0–5 V) for set point; MCU 16-bit ADC for read-back via unity-gain buffer + RC filter.
- Actuators: 3+1 solenoid valves 24 V, 2 W — low-side logic-level N-MOSFET, 100 Ω gate resistor, 100 kΩ pull-down,
  flyback diode (+ optional 24 V Zener for fast turn-off; use a ≥ 80 V MOSFET); TEC — full H-bridge, 25 kHz PWM,
  LC output filter **100 µH / 47 µF** (revised from 22 µH / 10 µF after the ngspice check in
  verification/tec_ripple_revision: TEC current ripple 2.3 % instead of 56 %); stepper — TMC2209-class
  driver (STEP/DIR, UART), 16 µsteps.
- Controller: 32-bit Cortex-M7 MCU with double-precision FPU (e.g. i.MX RT1062-class), 1 kHz hardware timebase,
  USB (galvanically isolated) to the host PC. Star ground at the ADC; analogue and digital grounds joined once.

## 7. Firmware timing and state machine (Run 10 draws it, Run 11 implements it)
- Timebase 1 kHz (TICK). P-ADC conversions every tick (DRDY-synchronised); MFC read-back sampled every tick;
  RTD conversion every 50 ticks (20 SPS). Every 100 ticks: decimation frame → engineering units → T-correction →
  RLS update (10 Hz) → telemetry frame over USB (10 Hz). Thermal PI at 10 Hz; TEC PWM 25 kHz.
- Piston set point from the multisine look-up table updated every 10 ticks (100 Hz), converted to STEP pulses by a
  hardware step generator; MFC DAC updated at PRBS bit boundaries (every 10 000 ticks).
- QA evaluated at 1 Hz. Watchdog 100 ms. Interlocks: P > 200 kPa → MFC to 0, open SV-107; T_jacket > 35 °C → TEC off;
  sensor out of range or USB lost > 2 s → FAULT.
- States: POWER_ON → SELF_TEST → IDLE; IDLE ⇄ WARMUP (jacket to 25.00 °C, ±0.02 K for 5 min); IDLE → LOAD (lid switch) →
  PURGE (3 vacuum/He back-fill cycles: pump to ≤ 2 kPa abs, back-fill to 120 kPa via SV-111) → STABILISE
  (|T − T0| ≤ 0.02 K for 5 min) → LEAK_TEST (150 kPa, 300 s; fail → LOAD "re-seal") → SET_P0 (vent to 106 kPa) →
  BASELINE (60 s) → EXCITE (630 s, RLS running) → [not converged → EXTEND +630 s, at most once] → QA → REPORT →
  VENT → IDLE. Any state → FAULT on interlock → SAFE (vent, heaters off, MFC 0) → IDLE after operator acknowledge.

## 8. Patent reference numerals (use exactly these)
100 apparatus · 102 base plate/frame · 110 helium cylinder · 112 two-stage regulator · 114 supply gauge ·
116 particulate filter · 118 isolation valve · 120 pre-conditioning coil · 124 fast-fill/purge valve ·
126 restriction orifice · 130 mass-flow controller · 132 check valve · 140 measurement chamber · 142 chamber body ·
144 lid · 146 inner O-ring · 147 outer O-ring · 148 clamp · 150 sample cup · 152 soil specimen · 154 headspace (free gas) ·
156 sintered filter disc · 158 gas inlet port · 160 thermal jacket · 162 thermoelectric modules / jacket channels ·
164 insulation · 166 jacket temperature controller · 168 heat sink and fan · 170 micro-piston actuator ·
172 syringe barrel · 174 plunger · 176 lead screw and nut · 178 stepper motor · 179 encoder · 180 pressure transducer ·
182 PT100 probe and thermowell · 190 bleed solenoid valve · 192 capillary/needle valve · 194 vent valve ·
196 vacuum valve · 197 vacuum needle valve · 198 vacuum pump · 199 relief valve · 200 data-acquisition and control unit ·
202 analogue front end · 204 ADC · 206 microcontroller · 208 driver stage · 210 host computer · 212 estimator software ·
220 reference sphere set.

## 9. Standard operating procedure (durations) and QA gates
Daily: warm-up 30 min; zero check of PT-102 vented to barometer 2 min; calibration runs E and R (≈ 30 min each).
Per specimen: (1) oven-dry 110 ± 5 °C to constant mass (≥ 12–24 h; common to all methods); (2) cool in desiccator,
weigh Ms to 0.001 g; (3) load cup, seal lid — 9 min incl. (2); (4) purge 3 vacuum/He cycles — 5 min;
(5) thermal stabilisation — 18.5 min (REVISED after Run 07: band reached at 13 min, full gate with 5 min dwell and
drift limit met at 18.5 min; 13.8 min if the specimen is kept in a desiccator near 25 °C); (6) leak test — 5 min;
(7) coded excitation with online RLS — 11.5 min; (8) QA + report — 2 min. Total ≈ 51 min per specimen (≈ 46 min with a
conditioned desiccator).
QA gates: |T − T0| ≤ 0.02 K and drift ≤ 1 mK min⁻¹; k_L ≤ 1×10⁻⁵ s⁻¹; residual air ≤ 10 ppm (computed from purge);
2σ(V̂)/V̂ ≤ 0.05 %; residual RMS ≤ 2 Pa (REVISED after Run 08: replaces the Ljung–Box gate, which the
integral-model residuals fail structurally; Ljung–Box is reported for information only); δ ≤ 0.5 %;
κ̂ ∈ [0.99, 1.01] (REVISED from [0.995, 1.005]); replicate |ΔGs| ≤ 0.005.
REVISED 2026-12-03 after the professor review (run 24): temperature gate = band |T − T0| ≤ 0.02 K held 5 min, then a
final drift check < 1 mK/min (gives 18.5 min); purge gate residual air ≤ 20 ppm including up to 10 ppm impurity of 99.999 %
helium; new checks: baseline drift < +1 Pa/min during the 60 s baseline (planned, not in firmware), mass stability
|Δm|/Ms ≤ 0.01 % by reweighing after venting (operator), calibration stability of E/R against earlier days (planned);
post-vent: wait 10 s, re-trim to P0, then baseline. Overpressure trip at 200 kPa sits at the top of the PT102 span: move to
≈180 kPa or widen the span, and close SV111 on trip. Specimen mass by closed-bottle difference weighing + buoyancy
correction; Vref corrected from 20 °C certificate to T0 (3α ΔT = 2.4e-4). Uncertainty: design case U = 0.0015 (k = 2) for
sands/coarse silts; worst case at the convergence gate ≈ 0.003; fine soils need a helium adsorption term.
REVISED 2026-12-03 (run 26): face seals AS568-140 (inner, gland OD 61.90, gland ID 54.58, 2.3 mm land to the Ø50 bore)
and AS568-147 (outer, gland OD 73.12), 1.95 mm between grooves, same 3.66 × 1.98 gland; squeeze 24.9/24.8 %, fill
76.1/75.8 %, He permeation 0.56 % of the leak limit (1.1 % worst case). Volume budget: cavity 102.10 − cup 8.45 −
thermowell 0.23 = interior 93.42; ports, syringe and lines 6.58; Vc = 100.00 cm³. HX01 coil inside the jacket.
PRIMARY REPORTED ROUTE (after Run 08): the molar (MFC) route; the piston route is the consistency check.
Water pycnometer (ASTM D854, Method B, representative): weigh 0.25 h; add water + de-air 2.0 h (0.5–8 h);
thermal equilibration 3.0 h (1–12 h); fill to mark, weigh, read T 0.25 h; compute 0.10 h.

## 10. Existing method (ASTM D854) for figures
W1 empty pycnometer; W2 pycnometer + dry soil; W3 pycnometer + soil + water; W4 pycnometer + water.
Ms = W2 − W1; Gs,T = (W2 − W1)/[(W4 − W1) − (W3 − W2)]; G20 = K·Gs,T with K = ρw(T)/ρw(20 °C).
Example: 500 mL flask, Ms = 100 g (50 g for 250 mL). Dominant errors: residual entrapped air, temperature.

## 11. References you may cite (verified)
ASTM D854-23; ASTM D5550-23; ISO 17892-3:2015; Budhu, *Soil Mechanics and Foundations*, 3rd ed., Wiley 2011
(course textbook); Das & Sobhan, *Principles of Geotechnical Engineering*; Holtz, Kovacs & Sheahan 2011;
Lambe & Whitman 1969; Head, *Manual of Soil Laboratory Testing* Vol. 1, 2006; Tanaka et al., Metrologia 38 (2001) 301;
Wagner & Pruß, J. Phys. Chem. Ref. Data 31 (2002) 387 (IAPWS-95); Tamari, Meas. Sci. Technol. 15 (2004) 549;
Viana et al., Talanta 57 (2002) 583; Lowell et al., *Characterization of Porous Solids and Powders*, Springer 2004;
Ljung 1999; Söderström & Stoica 1989; Pintelon & Schoukens 2012; Schroeder, IEEE Trans. Inf. Theory 16 (1970) 85;
Godfrey 1993; JCGM 100:2008 (GUM); JCGM 101:2008; Skogestad, J. Process Control 13 (2003) 291; IEC 60751;
Young & Budynas, *Roark's Formulas for Stress and Strain*, 7th ed. 2002; Parker O-Ring Handbook ORD 5700;
Bell et al., Ind. Eng. Chem. Res. 53 (2014) 2498 (CoolProp); Gustafsson & McBain, JOSS 5 (2020) 2369 (scikit-fem);
Meurer et al., PeerJ Comput. Sci. 3 (2017) e103 (SymPy); Fuller et al., IEEE CDC 2021 (python-control);
Carrier, Olhoeft & Mendell 1991 (Lunar Sourcebook). Do not invent other references.
