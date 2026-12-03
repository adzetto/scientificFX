# RUN 14, Existing method in depth (ASTM D854)

Run folder: runs/run14/ (write only here: src/, out/, verification/, REPORT.md, results.json). Read specs/CONTEXT.md and
specs/STYLE_BW.md first; STYLE_BW section 5b is mandatory (no bold, no hyphen or dash characters in any figure text;
tags like PT102; ranges with "to"; name CLSIP). Match the look of the existing figures in figures/ (open two or three of
them first). Every number is computed by code; every figure gets a verification entry in REPORT.md (tool, version,
command, result). Before finishing run verification/figure_text_check.py on runs/run14/out and fix until 0 violations.
Use python <conda_env>\python.exe (numpy, scipy, sympy, matplotlib, control,
CoolProp, scikit-fem, statsmodels, uncertainties, pymupdf, lcapy, schemdraw); pdflatex and TikZ are available; ngspice is
<conda_env>\Library\bin\ngspice_con.exe; the digital twin library is core/clsip_core.
Do not use image generation in this run (all figures are drawn or plotted programmatically).
## Figures
F53 f53_d854_flowchart (6.30 x 4.20 in, TikZ): full flowchart of ASTM D854 Method A (moist) and Method B (oven dried) side by
side with the calibration of the pycnometer, deairing options (vacuum, boiling, both), thermal equilibrium, weighings W1 to
W4, temperature reading and K correction, durations under each box, decision diamonds (deairing complete? temperature
steady?), and the points where errors enter (marked E1 to E5 with a small legend: trapped air, temperature, meniscus,
evaporation, hygroscopic uptake).
F54 f54_temperature_correction (6.30 x 2.60 in, 2 panels): (a) K = rho_w(T)/rho_w(20 C) for 15 to 35 C as a line with the
tabulated values at whole degrees as markers and an inset table of K at 16, 18, 20, 22, 24, 26, 28, 30 C (5 decimals);
(b) error in Gs if K is omitted, versus T, for Gs = 2.60, 2.70, 2.80 (exact, not linearised), with the 0.01 band.
F55 f55_deairing_physics (6.30 x 2.60 in, 2 panels): (a) rise velocity of an air bubble in water (Stokes, with the
Hadamard correction noted) versus radius 1 to 500 micrometres and the time to rise 50 mm; (b) dissolution time of a
trapped bubble versus radius from Henry's law (Epstein Plesset model, water at 20 C, 25 % and 75 % air saturation), which
explains why small bubbles in clay pores need hours and why vacuum helps. State the formulas in REPORT.md.
F56 f56_meniscus_error (3.05 x 3.60 in): geometry of the neck and meniscus (sketch inset) and the volume error and Gs
error versus meniscus offset 0 to 1 mm for neck diameters 10, 12, 15 mm, 500 mL flask, 100 g specimen.
F57 f57_d854_tornado (6.30 x 3.00 in): tornado (sensitivity) chart of Gs for the water pycnometer: each input moved by its
standard uncertainty (balance, temperature, flask calibration, meniscus, trapped air, hygroscopic moisture, glass
expansion), bars sorted by size, from a Monte Carlo or one at a time analysis; numeric labels.
## Verification
SymPy derivation of the K correction and of the meniscus volume; check K against CoolProp IAPWS 95; reproduce Epstein
Plesset with scipy ODE integration and compare with its closed form for the no surface tension limit.