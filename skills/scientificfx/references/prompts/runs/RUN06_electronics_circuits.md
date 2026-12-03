# RUN 06 — Electronics: schematics with SPICE and symbolic verification

Run folder: `runs/run06/` (write only here). Read `specs/CONTEXT.md` (§4, §6, §7) and `specs/STYLE_BW.md`.
Draw schematics with circuitikz (B/W, american style, every component labelled with reference designator AND value).
Simulate with **ngspice** (batch mode: `ngspice -b netlist.cir -r out.raw` or `wrdata`), cross-check with **Lcapy**
(symbolic transfer functions) and plain SymPy/NumPy. Use generic op-amp macro-models (ideal + GBW/slew-limited
behavioural or a public generic model) and say which. Netlists in `spice/`, results in `verification/`.

## Figures (5)
**F26 `f26_electrical_architecture`** — full width 6.30 × 3.40 in. Block diagram: 24 V input → protection (fuse, TVS,
reverse-polarity) → 12 V rail (TEC, fan) / 5 V digital / 5.0 V low-noise analogue LDO / 2.5 V reference; MCU (Cortex-M7,
1 kHz timebase) with SPI to ADC-P (24-bit, 1 kSPS) and ADC-T (24-bit, 20 SPS, IDAC), I²C/SPI to DAC (MFC set point),
UART to stepper driver, GPIO/PWM to valve drivers and TEC H-bridge, encoder input, lid switch, limit switches,
isolated USB to host PC; star-ground point at ADC-P; analogue/digital ground split. Signal names on arrows.

**F27 `f27_pressure_frontend`** — full width 6.30 × 2.90 in. PT-102 full bridge (4 × 5 kΩ, excitation 5.0 V
ratiometric) → instrumentation amplifier gain 40 (R_G value computed for an INA188-class part: G = 1 + 50 kΩ/R_G; state
the formula you use) → 2-stage unity-gain Sallen–Key 4th-order Butterworth, f_c = 25 Hz (Q₁ = 0.5412, Q₂ = 1.3066; give
E96 resistor and E12 C0G capacitor values and the resulting real f_c, Q) → RC input filter (e.g. 1 kΩ + 10 nF
differential) → ADC input with V_ref = bridge excitation. Show supply decoupling and the reference connection.

**F28 `f28_rtd_frontend`** — half width 3.05 × 3.60 in. 4-wire PT100 measurement: IDAC 500 µA → RTD (force leads) →
R_REF 3.24 kΩ 0.01 % 5 ppm/K to ground; sense leads to AIN+/AIN−; REFP/REFN across R_REF (ratiometric); input RC filters;
PGA 16; formula R_RTD = R_REF·code/(2²³·PGA) and Callendar–Van Dusen inversion. Include self-heating note.

**F29 `f29_frontend_verification`** — full width 6.30 × 3.00 in, 1×3 (proof figure).
(a) Anti-alias filter magnitude (dB) vs f (0.1–1000 Hz): Lcapy/analytic (line) vs ngspice AC (open markers); mark f_c and
attenuation at 500 Hz (alias of 1 kSPS) and 50 Hz.
(b) Phase / group delay (s) vs f — group delay at 0.01–0.1 Hz (the excitation band) must be ≈ constant; print value.
(c) Input-referred noise spectral density of the pressure chain from ngspice `.noise` (nV/√Hz) and the integrated RMS
noise over 0.01–5 Hz converted to pascals (20 µV/Pa after G = 40) — compare with the σ_P = 3 Pa budget
(sensor noise is separate: state assumptions).

**F30 `f30_actuator_drivers`** — full width 6.30 × 3.20 in, 2 parts. (a) schematics side by side: solenoid low-side
driver (logic-level N-MOSFET, 100 Ω gate, 100 kΩ pull-down, flyback diode, optional Zener for faster turn-off),
TEC full H-bridge with LC filter (22 µH / 10 µF) and current sense, MFC interface (16-bit DAC 0–5 V → buffer → MFC set point;
MFC read-back → buffer → RC 1 kΩ/1 µF → MCU ADC), stepper driver connection (STEP/DIR/EN/UART).
(b) ngspice transient of solenoid turn-off: coil current and drain voltage with flyback diode vs diode+Zener (24 V coil,
288 Ω, 50 mH typical — state assumptions); show the clamp voltage and current decay time.

## Verification (each with numbers and pass/fail)
1. Filter: |H| error between Lcapy and ngspice < 0.05 dB up to 200 Hz; real f_c within 2 % of 25 Hz with chosen values.
2. Pressure chain resolution: LSB, noise-free bits, Pa per count, integrated electronic noise in Pa (must be well below 3 Pa).
3. RTD chain: mK per count, self-heating estimate (state the assumed self-heating coefficient), lead-resistance immunity
   of 4-wire (simulate lead resistances 0–10 Ω in ngspice DC sweep → reading change).
4. Solenoid flyback: peak drain voltage < MOSFET V_DS rating (state the rating assumed, e.g. 60 V) — pass/fail.
5. TEC LC filter: ripple current at 25 kHz from ngspice transient.
Save numbers in `results.json`; netlists must run unchanged with the installed ngspice.
