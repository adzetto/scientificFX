# RUN 26, Figure fixes after the second review

Run folder: runs/run26/ (notes, REPORT.md, results.json). In this run you MAY edit the source scripts of other run folders
listed below and re-render their figures in place (same file names, same sizes, STYLE_BW section 5b rules). Do not touch
report/ or patent/. Read runs/run25/REVIEW.md (findings N2, N3, N14 and items 9, 10, 13, 24, 30 of Part 1) first.

1. O ring grooves (N3a). The inner face seal groove leaves only 0.555 mm of land to the cavity bore (Ø50.00). Choose AS568
   sizes and groove diameters (Parker ORD 5700 face seal, internal pressure) so that the radial land between the bore and
   the inner wall of the inner groove is at least 2.0 mm and the land between the two grooves at least 1.5 mm; keep the
   groove section 3.66 wide by 1.98 deep for the 2.62 mm cord; enlarge the lid and body outer diameter only if needed
   (now Ø90). Recompute squeeze, gland fill and helium permeation for the new seals with the existing run07 code. Update
   and re-render: runs/run03/src/chamber_section.py (F13), the run 20 lid drawing (F83, runs/run20/src), the run 07 O ring
   figure (F35, runs/run07/src) and any table there. Report the new sizes, lands, squeeze, fill and permeation numbers.
2. Gas panel (N3b, N2). In F86 (runs/run20/src) draw the preconditioning coil HX01 inside the thermal jacket TJ104 around
   the chamber (as in F11, F12 and runs/run20/results.json), and tee the purge line SV111 and RO111 into the chamber inlet
   downstream of HX01 as in the P&ID F12. Make the dead volume table agree with the CAD budget of runs/run03/results.json:
   cavity 102.10, cup wall and bottom 8.45, thermowell 0.23, interior net 93.42 cm3, ports and syringe plus wetted lines
   6.58 cm3, Vc = 100.00 cm3 (adjust line lengths, mainly the coil, and state the closure).
3. F90 grounding (N14, runs/run21/src): move the labels D+/D−, USB GND and USB shield clear of the dashed frame of Host PC
   210 and of the wires.
4. F66 RTD calibration (item 30, runs/run16/src/f66.py): legend "Measured" becomes "Simulated".
5. F80 requirements matrix (item 13 and 9, runs/run19/src): row R2 result "air ≤ 20 ppm incl. feed"; row R4 text and result
   "8 coded checks, 2 planned" (the acceptance table now has 7 firmware checks, 1 host check, 2 planned, 1 operator);
   change "V1 to V44" to "V1 to V50" in F80 and F81.
6. F96 venting (item 10, runs/run22/src): rename the legend entry "SOP (τp = 15 s)" to "Fast pump (τp = 15 s)" and add a
   note that the procedure limits the rate to 2 kPa/s.
7. F63 traceability (item 24, runs/run16/src/f63.py): the dashed MFC link label becomes "Common stable scale cancels".
After each re-render run verification/figure_text_check.py on that out folder (0 violations), look at every changed PNG,
and list all changed files and new numbers in runs/run26/REPORT.md.
