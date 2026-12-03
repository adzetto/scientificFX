# RUN 23, Soil mechanics context

Run folder: runs/run23/ (write only here: src/, out/, verification/, REPORT.md, results.json). Read specs/CONTEXT.md and
specs/STYLE_BW.md first; STYLE_BW section 5b is mandatory (no bold, no hyphen or dash characters in any figure text;
tags like PT102; ranges with "to"; name CLSIP). Match the look of the existing figures in figures/ (open two or three of
them first). Every number is computed by code; every figure gets a verification entry in REPORT.md (tool, version,
command, result). Before finishing run verification/figure_text_check.py on runs/run23/out and fix until 0 violations.
Use python <conda_env>\python.exe (numpy, scipy, sympy, matplotlib, control,
CoolProp, scikit-fem, statsmodels, uncertainties, pymupdf, lcapy, schemdraw); pdflatex and TikZ are available; ngspice is
<conda_env>\Library\bin\ngspice_con.exe; the digital twin library is core/clsip_core.
Do not use image generation in this run (all figures are drawn or plotted programmatically).
## Figures
F98 f98_gs_flow_of_use (6.30 x 3.60 in, TikZ): diagram of where Gs enters soil mechanics: Gs to e, n, Sr, gamma_sat,
zero air voids line, hydrometer diameters, consolidation e0, critical hydraulic gradient i_c = (Gs - 1)/(1 + e) for piping,
with the formula on each arrow.
F99 f99_phase_nomogram (6.30 x 3.00 in): nomogram or chart linking w, e and Sr for Gs = 2.60, 2.70, 2.80 (lines of equal
Sr in the w versus e plane).
F100 f100_settlement_example (6.30 x 2.60 in, 2 panels): worked consolidation example (normally consolidated clay layer
4 m thick, Cc = 0.30, sigma0 = 80 kPa, delta sigma = 60 kPa, w0 = 35 %): settlement S = Cc H/(1+e0) log10((s0+ds)/s0) with
e0 = w0 Gs for saturated clay; (a) settlement versus assumed Gs; (b) error in settlement versus delta Gs.
F101 f101_hydrometer_example (6.30 x 2.60 in): grain size distribution of a silty clay from a simulated hydrometer test
evaluated with Gs = 2.60, 2.70 and 2.80, showing the shift of the curve and of D50 and the clay fraction.
F102 f102_critical_gradient (6.30 x 2.60 in, 2 panels): (a) critical hydraulic gradient i_c = (Gs - 1)/(1 + e) versus e for
several Gs; (b) factor of safety against heave for an example cofferdam (state the data) versus Gs error.
## Verification
SymPy derivations of e0 = w Gs, i_c and the settlement formula; worked numbers printed in REPORT.md.