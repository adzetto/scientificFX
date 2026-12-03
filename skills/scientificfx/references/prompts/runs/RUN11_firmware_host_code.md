# RUN 11 — Embedded firmware and host software (reference implementation + tests)

Run folder: `runs/run11/` for logs/notes. **Exception**: write the code package to `code/` in the project root.
Read `specs/CONTEXT.md` (§5–§9) and use the Python library `core/clsip_core` (built by Run 08) as the numerical reference.

## Deliverables
### `code/firmware/` — portable C11, no vendor HAL inside the algorithm modules
- `hal.h` — thin hardware-abstraction interface (timer tick, SPI ADC read, DAC write, GPIO, PWM, step generator, USB
  write) so that algorithms are host-testable. Provide `hal_sim.c` (host simulation stub) — no real MCU drivers needed,
  but add `hal_imxrt1062_notes.md` describing how each HAL function maps onto a Cortex-M7 board (timers, LPSPI, FlexPWM).
- `lfsr_prbs.c/.h` (x⁶ + x⁵ + 1, seed 0x3F), `multisine.c/.h` (Schroeder phases, fade-in, 100 Hz LUT generation in double),
  `fir_decimator.c/.h` (polyphase ×100; coefficients from a generated header), `rtd.c/.h` (Callendar–Van Dusen inversion,
  Newton iteration), `pressure.c/.h` (ratiometric bridge → kPa with calibration polynomial), `pi_ctrl.c/.h` (PI with
  clamping anti-windup, output limits ±25 W, 10 Hz), `rls.c/.h` (4-parameter RLS in double, normalised regressors,
  covariance, symmetric update with Joseph-form option), `estimator.c/.h` (temperature correction, integrals,
  V̂_v/V̂_n/k̂, σ), `calib.c/.h` (ratiometric), `qa.c/.h` (gates of CONTEXT §9 incl. Ljung–Box), `sequencer.c/.h`
  (state machine of CONTEXT §7 — table-driven, every transition logged), `interlocks.c/.h`, `telemetry.c/.h` (framed
  binary protocol: sync word, length, sequence number, payload, CRC-16/CCITT-FALSE), `main_sim.c` (runs a full simulated
  test on the host using recorded data from `runs/run08/data/example_session.npz` exported to CSV by a Python helper).
- `Makefile` (gcc, `-std=c11 -O2 -Wall -Wextra -Wpedantic -Werror -lm`), and `tests/` with a tiny unit-test harness:
  tests for every module, including golden-vector comparison against Python (`core/clsip_core`) for PRBS, multisine,
  FIR, RTD inversion, PI step response, RLS final estimate on the example session (agreement ≤ 1e-9 relative for
  deterministic parts, ≤ 1e-6 for RLS), CRC test vectors ("123456789" → 0x29B1), and sequencer transition coverage
  (every transition and every guard exercised).

### `code/host/` — Python 3.12 host application
- `clsip_host/` package: protocol decoder (CRC check), data logger (CSV + JSON metadata), offline re-estimation using
  `core/clsip_core`, QA report generator (Markdown/PDF-ready tables), CLI `python -m clsip_host replay <csv>`.
- `tests/` (pytest): protocol round-trip, replay of the example session reproduces the firmware's V̂ within 1e-6.

### Documentation
`code/README.md` (build/test instructions, module map, data flow), `code/ARCHITECTURE.md` (layers, timing budget per
1 ms tick with measured host timings, memory footprint estimate), `code/VERIFICATION.md` (all test results with numbers,
gcc version, Python version, coverage of the sequencer).

## UPDATE after Run 08 (authoritative)
Run 08 corrected the estimator (see runs/run08/REPORT.md §"Diagnosis and correction" and core/clsip_core): the
regression now uses a density-equivalent pressure y = R T0 p /(R T̂g + B p) with a causal gas-temperature observer,
the physical bleed impulse ∫(p − Pa)dt, and two extra columns (pressure-offset ramp (t − t_s) and the thermal
sensitivity column h_T). Implement THIS corrected estimator in firmware (the RLS dimension grows accordingly) and use
golden vectors from the corrected core. The molar route is the primary reported route; the piston route is the
consistency check. QA gates (revised): residual RMS ≤ 2 Pa instead of the Ljung–Box gate (keep Ljung–Box as an
informational statistic only); calibration gate κ̂ ∈ [0.99, 1.01].
TEC output filter is 100 µH / 47 µF (CONTEXT §6, revised).

## Verification (must pass before you finish)
`make test` passes with zero warnings; `pytest code/host/tests` passes; golden-vector agreement table filled in;
static checks: compile also with `-fsanitize=address,undefined` if supported by the MinGW toolchain (else state why not)
and run tests under it; `cppcheck` is optional (only if already installed).
