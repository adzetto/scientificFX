# RUN 16, Calibration and traceability

Run folder: runs/run16/ (write only here: src/, out/, verification/, REPORT.md, results.json). Read specs/CONTEXT.md and
specs/STYLE_BW.md first; STYLE_BW section 5b is mandatory (no bold, no hyphen or dash characters in any figure text;
tags like PT102; ranges with "to"; name CLSIP). Match the look of the existing figures in figures/ (open two or three of
them first). Every number is computed by code; every figure gets a verification entry in REPORT.md (tool, version,
command, result). Before finishing run verification/figure_text_check.py on runs/run16/out and fix until 0 violations.
Use python <conda_env>\python.exe (numpy, scipy, sympy, matplotlib, control,
CoolProp, scikit-fem, statsmodels, uncertainties, pymupdf, lcapy, schemdraw); pdflatex and TikZ are available; ngspice is
<conda_env>\Library\bin\ngspice_con.exe; the digital twin library is core/clsip_core.
Do not use image generation in this run (all figures are drawn or plotted programmatically).
## Figures
F63 f63_traceability_chain (6.30 x 3.40 in, TikZ): traceability diagram from the SI units (kg, m, K, s) through national
metrology institute standards to the working standards of the laboratory (OIML weights, certified spheres, reference
barometer, reference PRT, flow standard) and to the CLSIP quantities (Ms, Vref, P, T, q), with the calibration interval
and the uncertainty at each level written in small text.
F64 f64_reference_spheres (6.30 x 2.60 in, 2 panels): (a) choice of a sphere set giving 10, 20, 30, 40 cm3 from standard
ball diameters (show the combinations); (b) u(V)/V = 3 u(d)/d versus diameter for u(d) = 0.5, 1, 2 micrometres, with the
design point; include a hydrostatic weighing alternative in the text of REPORT.md.
F65 f65_pressure_calibration (6.30 x 2.60 in, 2 panels): simulated calibration of PT102 against a reference gauge at 11
points 0 to 200 kPa up and down: (a) residuals of a linear and a cubic fit (Pa) with hysteresis loop; (b) uncertainty of
the calibrated reading versus pressure.
F66 f66_rtd_calibration (6.30 x 2.60 in, 2 panels): (a) Callendar Van Dusen fit residuals of a PT100 calibrated at 0, 15,
25, 35 C against a reference thermometer (simulated with realistic noise); (b) self heating test: reading versus excitation
current squared, extrapolated to zero current.
F67 f67_mfc_calibration (6.30 x 2.60 in, 2 panels): (a) MFC calibration with a primary piston prover (simulated points),
reading versus true flow for helium and nitrogen, gas correction factor; (b) relative error versus set point. Explain why
the ratiometric calibration of CLSIP still removes the scale error.
## Verification
Least squares fits with statsmodels including parameter uncertainty; GUM propagation with the uncertainties package.