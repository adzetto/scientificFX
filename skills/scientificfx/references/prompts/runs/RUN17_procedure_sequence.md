# RUN 17, Detailed test sequence

Run folder: runs/run17/ (write only here: src/, out/, verification/, REPORT.md, results.json). Read specs/CONTEXT.md and
specs/STYLE_BW.md first; STYLE_BW section 5b is mandatory (no bold, no hyphen or dash characters in any figure text;
tags like PT102; ranges with "to"; name CLSIP). Match the look of the existing figures in figures/ (open two or three of
them first). Every number is computed by code; every figure gets a verification entry in REPORT.md (tool, version,
command, result). Before finishing run verification/figure_text_check.py on runs/run17/out and fix until 0 violations.
Use python <conda_env>\python.exe (numpy, scipy, sympy, matplotlib, control,
CoolProp, scikit-fem, statsmodels, uncertainties, pymupdf, lcapy, schemdraw); pdflatex and TikZ are available; ngspice is
<conda_env>\Library\bin\ngspice_con.exe; the digital twin library is core/clsip_core.
Do not use image generation in this run (all figures are drawn or plotted programmatically).
## Figures
F68 f68_swimlane (6.30 x 4.40 in, TikZ): swimlane diagram of a full CLSIP test with lanes Operator, Controller firmware,
Gas and valves, Sensors, Estimator; every step from loading to report with arrows between lanes and times.
F69 f69_day_gantt (6.30 x 2.60 in): Gantt chart of one laboratory day: warm up, zero check, E and R calibration runs, six
specimens with load, purge, stabilise, leak test, excitation, report; operator busy time shaded; totals.
F70 f70_valve_sequence (6.30 x 4.00 in, plot from a simulation with core/clsip_core or your own model): pressure versus
time through purge cycles, fill to 150 kPa, leak hold, vent to 106 kPa, baseline and excitation, with lanes below showing
the state of SV106, SV107, SV108, SV111, MFC set point and piston, like a logic analyser.
F71 f71_purge_dilution (6.30 x 2.60 in, 2 panels): (a) residual air fraction versus number of cycles for vacuum and
backfill (2 kPa to 120 kPa) and for pressurise and vent (150 kPa to 102 kPa); (b) error in the volume estimate caused by
residual air (different gamma and Z, compute with CoolProp mixtures or a justified ideal mixing rule) versus air fraction.
F72 f72_specimen_preparation (6.30 x 3.40 in, TikZ flowchart): sampling, quartering or riffling, sieving on 4.75 mm, drying
at 110 C or at 60 C for gypsum or organic soils, cooling in a desiccator, weighing in a closed bottle, transfer to the cup,
with the reason for each step and the error it prevents.
## Verification
Consistency of times with CONTEXT section 9; dilution formula derived with SymPy; F70 generated from the actual sequencer
times of CONTEXT section 7.