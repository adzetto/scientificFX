# RUN 21, Electronics details

Run folder: runs/run21/ (write only here: src/, out/, verification/, REPORT.md, results.json). Read specs/CONTEXT.md and
specs/STYLE_BW.md first; STYLE_BW section 5b is mandatory (no bold, no hyphen or dash characters in any figure text;
tags like PT102; ranges with "to"; name CLSIP). Match the look of the existing figures in figures/ (open two or three of
them first). Every number is computed by code; every figure gets a verification entry in REPORT.md (tool, version,
command, result). Before finishing run verification/figure_text_check.py on runs/run21/out and fix until 0 violations.
Use python <conda_env>\python.exe (numpy, scipy, sympy, matplotlib, control,
CoolProp, scikit-fem, statsmodels, uncertainties, pymupdf, lcapy, schemdraw); pdflatex and TikZ are available; ngspice is
<conda_env>\Library\bin\ngspice_con.exe; the digital twin library is core/clsip_core.
Do not use image generation in this run (all figures are drawn or plotted programmatically).
## Figures
F88 f88_pcb_floorplan (6.30 x 3.60 in): PCB floor plan of the control unit with zones (analogue front end, converters,
references, microcontroller, drivers, power), keep out areas, the ground split and the star point.
F89 f89_power_budget (6.30 x 2.60 in, 2 panels): (a) current and power per rail (bar chart); (b) thermal dissipation per
block with the required heat sinking.
F90 f90_grounding (6.30 x 3.20 in): grounding and shielding diagram: chassis, analogue and digital grounds, cable shields of
the transducer and PT100, isolated USB, single point connection, with the reasoning written in small notes.
F91 f91_adc_noise (6.30 x 2.60 in, 2 panels): (a) noise free bits and effective resolution in Pa versus output data rate for
a 24 bit delta sigma converter (use a generic noise table you justify); (b) total pressure noise budget (transducer,
amplifier, converter, quantisation) as stacked bars.
F92 f92_hw_interlock (6.30 x 3.00 in, 2 parts): (a) schematic of a hardware overpressure trip independent of the
firmware (comparator on the pressure signal with hysteresis, latch, driver of the vent valve, reset); (b) ngspice
transient showing the trip and the hysteresis.
## Verification
ngspice simulation of F92; noise budget sums checked against Run 06 results.