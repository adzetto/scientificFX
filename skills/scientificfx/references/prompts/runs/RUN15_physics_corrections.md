# RUN 15, Experimental physics corrections

Run folder: runs/run15/ (write only here: src/, out/, verification/, REPORT.md, results.json). Read specs/CONTEXT.md and
specs/STYLE_BW.md first; STYLE_BW section 5b is mandatory (no bold, no hyphen or dash characters in any figure text;
tags like PT102; ranges with "to"; name CLSIP). Match the look of the existing figures in figures/ (open two or three of
them first). Every number is computed by code; every figure gets a verification entry in REPORT.md (tool, version,
command, result). Before finishing run verification/figure_text_check.py on runs/run15/out and fix until 0 violations.
Use python <conda_env>\python.exe (numpy, scipy, sympy, matplotlib, control,
CoolProp, scikit-fem, statsmodels, uncertainties, pymupdf, lcapy, schemdraw); pdflatex and TikZ are available; ngspice is
<conda_env>\Library\bin\ngspice_con.exe; the digital twin library is core/clsip_core.
Do not use image generation in this run (all figures are drawn or plotted programmatically).
## Figures
F58 f58_air_buoyancy (6.30 x 2.60 in, 2 panels): (a) air buoyancy correction factor m_true/m_reading = (1 - rho_a/rho_ref)/(1 - rho_a/rho_obj)
versus object density 0.5 to 9 g/cm3 for rho_a = 1.10, 1.20, 1.25 kg/m3 and steel reference weights 8000 kg/m3, with markers
for water, soil grains (2.70), helium filled chamber parts, steel spheres; (b) resulting error in Gs if buoyancy is
ignored, for the water pycnometer (all four weighings) and for CLSIP (only Ms), versus air density. Derive the D854 case
symbolically (SymPy) and state whether the effects cancel.
F59 f59_thermal_expansion (6.30 x 2.60 in, 2 panels): (a) relative volume change versus temperature 15 to 35 C for 316L
steel (alpha 16e-6/K, volumetric 3 alpha), quartz grains (volumetric about 35e-6/K), calcite, feldspar (use values you
can justify, state them), water and borosilicate glass; (b) effect on Gs referenced to 20 C when the test runs at 25 C,
for each case, with a statement of which effect matters and which does not.
F60 f60_hygroscopic_uptake (6.30 x 2.60 in, 2 panels): (a) first order uptake model w(t) = w_eq (1 - exp(-t/tau)) for an
oven dried specimen exposed to room air (50 % RH) with w_eq and tau for sand, silt, kaolinite and montmorillonite rich
clay (state assumed values and that they are indicative); (b) error in Gs versus exposure time 0 to 30 min (the specimen
appears heavier), with the recommendation lines (weigh in a closed bottle within 1 min).
F61 f61_gas_adsorption (3.05 x 3.40 in): adsorbed amount of N2 and He on clay surfaces versus specific surface area
10 to 800 m2/g using a monolayer estimate at the test pressure and temperature (state the model, cross sectional areas
and assumptions), converted to an apparent volume error in Vs for a 100 g specimen; log axes.
F62 f62_allan_deviation (6.30 x 2.60 in, 2 panels): (a) simulated pressure sensor output with white noise 3 Pa at 100 Hz,
flicker floor and slow drift; (b) overlapping Allan deviation versus averaging time 0.01 to 1000 s with the slopes
-1/2, 0, +1/2 marked, and the optimum averaging time; explain the link to the 630 s excitation period.
## Verification
SymPy for the buoyancy algebra; allantools style overlapping Allan deviation implemented in numpy and checked against the
analytic white noise result sigma/sqrt(tau Fs).