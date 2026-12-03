# RUN 22, Thermodynamics and gas physics

Run folder: runs/run22/ (write only here: src/, out/, verification/, REPORT.md, results.json). Read specs/CONTEXT.md and
specs/STYLE_BW.md first; STYLE_BW section 5b is mandatory (no bold, no hyphen or dash characters in any figure text;
tags like PT102; ranges with "to"; name CLSIP). Match the look of the existing figures in figures/ (open two or three of
them first). Every number is computed by code; every figure gets a verification entry in REPORT.md (tool, version,
command, result). Before finishing run verification/figure_text_check.py on runs/run22/out and fix until 0 violations.
Use python <conda_env>\python.exe (numpy, scipy, sympy, matplotlib, control,
CoolProp, scikit-fem, statsmodels, uncertainties, pymupdf, lcapy, schemdraw); pdflatex and TikZ are available; ngspice is
<conda_env>\Library\bin\ngspice_con.exe; the digital twin library is core/clsip_core.
Do not use image generation in this run (all figures are drawn or plotted programmatically).
## Figures
F93 f93_gas_comparison (6.30 x 2.60 in): comparison of helium, nitrogen, argon and dry air at 25 C and 106 kPa computed with
CoolProp: Z minus 1, gamma, thermal diffusivity, viscosity and cost or availability note, as grouped bars (normalised).
F94 f94_real_gas (6.30 x 2.60 in, 2 panels): (a) Z(P) at 25 C for helium, nitrogen and air from CoolProp; (b) bias in the
identified volume if the gas were treated as ideal, versus pressure, and the part that cancels in the ratiometric formula.
F95 f95_time_scales (6.30 x 2.80 in): map of the time scales of the problem on one log axis: acoustic transit, gas thermal
relaxation (He, N2), pore gas relaxation, MFC response, bleed, specimen thermal equilibration, jacket, test duration,
with the formulas written next to each.
F96 f96_venting_cooling (6.30 x 2.60 in, 2 panels): simulation of the gas temperature during venting from 150 to 106 kPa and
during the vacuum purge (adiabatic expansion then relaxation to the wall), and the waiting time before the baseline.
F97 f97_moisture_desorption (6.30 x 2.60 in, 2 panels): simulation of water vapour released by a clay specimen into the
helium (first order desorption) and the pressure drift it causes; effect on the identified outflow and on Gs, and how the
baseline drift check detects it.
## Verification
CoolProp version stated; energy balance of F96 checked against the analytic adiabatic limit.