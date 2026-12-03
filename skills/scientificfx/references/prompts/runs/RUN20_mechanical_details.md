# RUN 20, Mechanical detail drawings

Run folder: runs/run20/ (write only here: src/, out/, verification/, REPORT.md, results.json). Read specs/CONTEXT.md and
specs/STYLE_BW.md first; STYLE_BW section 5b is mandatory (no bold, no hyphen or dash characters in any figure text;
tags like PT102; ranges with "to"; name CLSIP). Match the look of the existing figures in figures/ (open two or three of
them first). Every number is computed by code; every figure gets a verification entry in REPORT.md (tool, version,
command, result). Before finishing run verification/figure_text_check.py on runs/run20/out and fix until 0 violations.
Use python <conda_env>\python.exe (numpy, scipy, sympy, matplotlib, control,
CoolProp, scikit-fem, statsmodels, uncertainties, pymupdf, lcapy, schemdraw); pdflatex and TikZ are available; ngspice is
<conda_env>\Library\bin\ngspice_con.exe; the digital twin library is core/clsip_core.
Do not use image generation in this run (all figures are drawn or plotted programmatically).
Use the CadQuery model in runs/run03/cad (read only) or rebuild the parts with the same dimensions.
## Figures
F83 f83_lid_detail (6.30 x 4.00 in): detail drawing of the lid 144: top view with all ports and threads (1/8 NPT or M5,
state choice), section through the ports, O ring grooves with tolerances, surface finish symbols, title block.
F84 f84_cup_and_spheres (6.30 x 3.20 in): detail drawing of the sample cup 150 with a lifting tab and of the sphere holder
for the reference set 220, dimensioned.
F85 f85_tolerance_stackup (6.30 x 2.60 in, 2 panels): Monte Carlo tolerance analysis of the free chamber volume Vc from
machining tolerances (cavity diameter and depth, cup wall, ports): (a) histogram of Vc; (b) contributions; explain why the
ratiometric calibration makes this irrelevant for Gs.
F86 f86_pneumatic_layout (6.30 x 3.60 in): layout drawing of the gas panel: tubing routes, fittings, valve positions,
lengths and the dead volume of each line, with a table of dead volumes.
F87 f87_bench_layout (6.30 x 3.40 in): plan view of the laboratory bench with all units to scale, cylinder restraint, fume
hood connection, cable routes, clearances and the operator position.
## Verification
Volumes from CadQuery compared with hand calculation; dead volume table sums to the port volume used in Vc.