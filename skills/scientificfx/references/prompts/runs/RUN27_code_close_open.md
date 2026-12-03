# RUN 27, Close the open acceptance and safety items in the reference code

Work in code/ (firmware and host) and write notes to runs/run27/ (REPORT.md, results.json). Do NOT open, read or list
anything in report/ (it contains personal data) or patent/. The current design decisions are in specs/CONTEXT.md
(read the REVISED 2026-12-03 paragraphs in section 9 and the seal paragraph) and the review findings are in
runs/run25/REVIEW.md (finding N1 and Part 1 items 2, 9, 11, 13, 23).

Implement, with unit tests for every item, in the portable C11 firmware (code/firmware) and the Python host
(code/host/clsip_host), keeping the firmware and the host consistent:
1. Overpressure interlock threshold 180 kPa (was 200 kPa); on trip set the MFC to zero, open the vent SV107 AND close the
   fill valve SV111; latch the fault until an explicit operator reset AFTER the pressure is below the release level (the
   reset acts on its edge, a held reset must not clear the fault later by itself).
2. Purge check: residual air computed as x_feed + (x0 - x_feed)(P_vac/P_fill)^n with x_feed = 10 ppm for 99.999 % helium
   (configurable), gate 20 ppm, and one extra purge cycle when the gate fails (at most one), then fault.
3. Calibration check: both kappa_n and kappa_v in [0.99, 1.01]; plus a calibration stability check that compares the
   E and R free volumes with a stored history (mean of the last days) within 0.01 cm3 (host side with a JSON history file).
4. Baseline drift check: slope of the temperature corrected pressure over the 60 s baseline below +1 Pa/min (firmware),
   reported with its value.
5. Temperature gate: band |T - T0| <= 0.02 K held for 5 min, then the drift fitted over the LAST 60 s below 1 mK/min
   (firmware and host re-estimation must use the same window).
6. Replicates: a missing replicate gives the status PROVISIONAL (not PASS); two replicates within 0.005 give PASS; else
   THIRD_TEST_REQUIRED (host report and firmware QA flags).
7. Mass stability (operator check, host): the host accepts the bottle weighings before and after transfer, the cup tare
   and the cup weighing after the test, computes Ms by difference with the air buoyancy correction
   Ms = m (1 - rho_a/8000)/(1 - rho_a/rho_s) and the gate |dm|/Ms <= 0.01 %, and records all values in the report JSON.
8. Post vent sequence: after venting to P0, wait 10 s, re-trim to P0 within +-200 Pa, then start the 60 s baseline.
Rebuild with gcc -std=c11 -O2 -Wall -Wextra -Wpedantic -Werror, run all firmware tests, the firmware simulation
(main_sim, it must still give Gs 2.699953 molar and 2.700142 piston for the example session, now with QA status for all
checks), the UB sanitizer target and cppcheck if available, and the host pytest suite. Update code/VERIFICATION.md and
code/README.md, and list in runs/run27/REPORT.md every changed file, every new test, the exact commands and their outputs.
