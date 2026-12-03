# RUN 19, Validation plan and statistics

Run folder: runs/run19/ (write only here: src/, out/, verification/, REPORT.md, results.json). Read specs/CONTEXT.md and
specs/STYLE_BW.md first; STYLE_BW section 5b is mandatory (no bold, no hyphen or dash characters in any figure text;
tags like PT102; ranges with "to"; name CLSIP). Match the look of the existing figures in figures/ (open two or three of
them first). Every number is computed by code; every figure gets a verification entry in REPORT.md (tool, version,
command, result). Before finishing run verification/figure_text_check.py on runs/run19/out and fix until 0 violations.
Use python <conda_env>\python.exe (numpy, scipy, sympy, matplotlib, control,
CoolProp, scikit-fem, statsmodels, uncertainties, pymupdf, lcapy, schemdraw); pdflatex and TikZ are available; ngspice is
<conda_env>\Library\bin\ngspice_con.exe; the digital twin library is core/clsip_core.
Do not use image generation in this run (all figures are drawn or plotted programmatically).
## Figures
F78 f78_bland_altman (6.30 x 2.60 in, 2 panels): simulated validation study, 12 reference soils (sands, silts, kaolin,
bentonite, calcareous sand, organic silt) tested by CLSIP and by D854 (use the Run 08 and Run 01 models and their stated
uncertainties): (a) CLSIP versus D854 with the 1:1 line; (b) Bland Altman plot with mean difference and 95 % limits.
F79 f79_control_chart (6.30 x 2.60 in, 2 panels): (a) Shewhart chart of the daily calibration scale factor kappa over 60
simulated days with 3 sigma limits; (b) CUSUM of the same data detecting a slow drift injected at day 40.
F80 f80_requirements_matrix (6.30 x 4.00 in, TikZ): requirements traceability matrix: rows = requirements (u(Gs) 0.005,
no water, test time below 1 h, automatic QA, pressure below 250 kPa, safety, cost), columns = design features and
verification evidence (figure numbers F11 to F50), marks in cells.
F81 f81_v_model (6.30 x 3.40 in, TikZ): V model of the development: requirements, system design, subsystem design, part
design on the left; unit tests, integration tests, system verification, validation on the right; with the actual tests
of this project written in each box.
F82 f82_prototype_gantt (6.30 x 2.80 in): Gantt chart for building and validating a prototype over 16 weeks (design
freeze, procurement, machining, electronics, firmware, assembly, calibration, validation, report) with milestones.
## Verification
Repeatability r and reproducibility R computed as in ISO 5725 style formulas (state them) from the simulated data.