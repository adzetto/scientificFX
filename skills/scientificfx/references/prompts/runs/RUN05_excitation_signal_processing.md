# RUN 05 — Coded excitation and signal processing

Run folder: `runs/run05/` (write only here). Read `specs/CONTEXT.md` (§5, §6, §7) and `specs/STYLE_BW.md`.

## Figures (5)
**F21 `f21_lfsr_logic`** — full width 6.30 × 2.40 in. Logic schematic (circuitikz flip-flops/XOR, IEEE distinctive
shapes, B/W) of the 6-stage Fibonacci LFSR for x⁶ + x⁵ + 1: six D flip-flops Q1…Q6 on a common clock (bit clock
0.1 Hz derived from the 1 kHz timebase by ÷10 000), XOR of taps 6 and 5 fed back to D1, output Q6 → level shifter →
"MFC set point 0 / 10 sccm". Below: timing strip of CLK and the first 20 output bits (seed 111111).

**F22 `f22_prbs_properties`** — full width 6.30 × 2.40 in, 1×3: (a) one period of the ±1 sequence (63 bits, Tc = 10 s)
as a step plot; (b) circular autocorrelation R(τ)/R(0) vs lag −150…150 s with the −1/63 floor (dotted) and the
triangular main lobe of width 2Tc; (c) one-sided power spectrum: discrete lines at m/630 Hz with the sinc² envelope
(dashed), first null at 1/Tc = 0.1 Hz, −3 dB point at ≈ 0.44/Tc marked.

**F23 `f23_multisine`** — full width 6.30 × 2.40 in, 1×3: (a) ΔV_p(t) over one period with Schroeder phases (solid) vs
zero phases (thin dashed), same RMS; (b) crest factor CF = peak/RMS for Schroeder, zero-phase and random phases
(100 draws, box/strip plot); (c) amplitude spectrum (stems at the 8 odd harmonics; even harmonics absent → used to
detect non-linear distortion).

**F24 `f24_frequency_allocation`** — full width 6.30 × 2.00 in. One logarithmic frequency axis 10⁻⁴–10³ Hz showing as
labelled horizontal bars/markers: bleed corner 1/(2πτ_b) (runs S, R, E), multisine band, PRBS −3 dB bandwidth and first
null, thermal corners 1/(2πτ_th) for He (0.08–0.25 s) and N2 (0.7–2 s), MFC response 1/(2π·0.5 s), estimator Nyquist
5 Hz, anti-alias f_c 25 Hz, ADC rate 1 kHz, mains 50 Hz. Clear stacked lanes ("plant", "excitation", "acquisition").

**F25 `f25_signal_chain`** — full width 6.30 × 2.10 in. Block diagram (TikZ) of the DAQ and processing chain with sample
rates under the arrows: bridge sensor / PT100 / MFC read-back / encoder → conditioning (excitation, INA) → anti-alias
(4th-order, 25 Hz) → ADCs (24-bit 1 kSPS; 24-bit 20 SPS; 16-bit 1 kSPS) → FIR decimation ×100 → 10 Hz → engineering
units → temperature correction → RLS (Ts = 0.1 s) → V̂, σ(V̂), QA flags. A thin "common hardware clock" bar below
also clocks the DAC (MFC set point) and the STEP generator (piston) — input/output synchronisation.

## Verification
1. Python: prove the m-sequence properties numerically — period 63, 32 ones/31 zeros, run-length distribution,
   two-valued autocorrelation (exactly −1/63 off-peak).
2. C cross-check: write `c/lfsr.c` (+ `c/test_lfsr.c`) implementing the LFSR exactly as the firmware will; compile with
   `gcc -std=c11 -O2 -Wall -Wextra -Werror`, run, and compare its first 630 bits with Python (must be identical).
3. Design a linear-phase FIR decimator (×100, 1 kHz → 10 Hz; pass band ≤ 1 Hz with ≤ 0.01 dB ripple, stop band ≥ 80 dB
   from 5 Hz) with scipy; report taps, attenuation at 50 Hz, group delay; save coefficients to `c/fir_coeffs.h`.
4. Spectral estimates of the generated PRBS/multisine (FFT over one period) vs theory — max deviation.
Save numbers in `results.json`.
