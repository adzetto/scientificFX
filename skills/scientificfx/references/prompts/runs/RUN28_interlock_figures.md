# RUN 28, Hardware interlock redesign and the figures that show the trip and the procedure

Work in runs/run28/ and edit and re-render the figure scripts named below in their own run folders (same file names and
print sizes, STYLE_BW section 5b rules, all normal annotation text at least 6.5 pt; subscripts may be smaller). Do NOT
open, read or list anything in report/ (it contains personal data) or patent/. Read specs/CONTEXT.md (REVISED 2026-12-03
paragraphs) and runs/run25/REVIEW.md (Part 1 items 2, 12, 23 and finding N14) first.

1. Hardware overpressure interlock (F92, runs/run21/src and its ngspice netlist):
   - comparator threshold for a trip at 180 kPa (inside the 0 to 200 kPa span of PT102) with about 10 kPa hysteresis;
   - edge triggered manual reset: a held reset button must not clear the latch later when the pressure falls; the latch
     clears only on a new reset edge after the comparator has returned (for example a monostable or a D flip flop on the
     reset edge);
   - the trip de energises the normally open vent SV107 (vent opens) AND the normally closed fill valve SV111 (closes);
   - fail safe on loss of the pressure signal (open sensor wire pulls the comparator input to the trip side) and on cold
     start during an overpressure (power on reset sets the latch).
   Simulate with ngspice (<conda_env>\Library\bin\ngspice_con.exe): a ramp through
   the trip and release, a held reset that spans the release crossing, a short reset after release, a cold start at
   200 kPa and an open sensor wire. Re-render F92 with the schematic and the transients, all labels at least 6.5 pt, and
   report the trip and release pressures and the coil current fall times of SV107 and SV111.
2. State machine F47 (runs/run10/src/f47_state_machine.tex): the fault guard becomes P > 180 kPa; SAFE closes SV111 as well;
   the reset of FAULT needs a new operator reset edge after P is below the release level. Recompile with pdflatex as in
   runs/run10/src/make_all.py (render_tikz), keep 6.30 x 4.00 in, and render the PNG at 300 dpi.
3. SOP flowchart F46 (runs/run10/src/f46_sop_flowchart.tex) and swimlane F68 (runs/run17/src): add step 9, reweighing of
   the cup after venting against its tare, with the mass stability check |dm|/Ms <= 0.01 %; add the 10 s wait and re-trim
   to P0 before the baseline; keep the sizes. Illustrated steps F50 stays as it is.
4. F74 amplitude figure (runs/run18/src): in the caption notes of runs/run18/REPORT.md and as a small note in panel (a),
   say that panel (a) varies the piston amplitude with the PRBS fixed at 10 sccm and shows the piston route.
Run verification/figure_text_check.py on every changed out folder (0 violations), look at every changed PNG, and list all
changed files, numbers and commands in runs/run28/REPORT.md.
