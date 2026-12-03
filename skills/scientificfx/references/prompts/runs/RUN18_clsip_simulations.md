# RUN 18, Simulation studies of CLSIP

Run folder: runs/run18/ (write only here: src/, out/, verification/, REPORT.md, results.json). Read specs/CONTEXT.md and
specs/STYLE_BW.md first; STYLE_BW section 5b is mandatory (no bold, no hyphen or dash characters in any figure text;
tags like PT102; ranges with "to"; name CLSIP). Match the look of the existing figures in figures/ (open two or three of
them first). Every number is computed by code; every figure gets a verification entry in REPORT.md (tool, version,
command, result). Before finishing run verification/figure_text_check.py on runs/run18/out and fix until 0 violations.
Use python <conda_env>\python.exe (numpy, scipy, sympy, matplotlib, control,
CoolProp, scikit-fem, statsmodels, uncertainties, pymupdf, lcapy, schemdraw); pdflatex and TikZ are available; ngspice is
<conda_env>\Library\bin\ngspice_con.exe; the digital twin library is core/clsip_core.
Do not use image generation in this run (all figures are drawn or plotted programmatically).
Use core/clsip_core (the corrected estimator of Run 08) for all simulations; keep runs small enough to finish quickly
(use N = 100 to 200 sessions per point and say so).
## Figures
F73 f73_drift_correction (6.30 x 2.60 in, 2 panels): Gs error versus jacket drift rate 0 to 5 mK/min (a) with and (b) without
the temperature correction and the gas temperature observer.
F74 f74_amplitude_tradeoff (6.30 x 2.60 in, 2 panels): standard deviation and bias of Gs versus piston amplitude 0.05 to
0.5 cm3 and versus PRBS flow level 2 to 20 sccm, showing the noise floor and the nonlinearity limit.
F75 f75_bleed_choice (3.05 x 3.40 in): standard deviation of Gs versus bleed time constant 10 to 120 s for the molar route.
F76 f76_clsip_tornado (6.30 x 3.00 in): tornado chart of the CLSIP Gs (molar route) for each input moved by its standard
uncertainty (pressure noise, offset, temperature noise, drift, actuator scales, sphere certificate, mass, tau_th, leak,
virial B), from one at a time simulations.
F77 f77_periods (6.30 x 2.60 in, 2 panels): (a) standard deviation of Gs versus number of excitation periods 0.5 to 4;
(b) running estimate versus time for 3 periods, with the 1/sqrt(T) guide line.
## Verification
Every point reproducible with a fixed seed; compare F76 with the Run 08 GUM budget (same order of magnitude, explain
differences).