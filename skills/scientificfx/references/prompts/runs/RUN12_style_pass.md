# RUN 12 — Style pass over the existing figures (client text rules)

Run folder: `runs/run12/` for notes and logs. **Exception**: you may edit the figure SOURCE files and outputs inside
`runs/run01`, `runs/run02`, `runs/run03`, `runs/run05`, `runs/run06`, `runs/run08` and `runs/run10` (their `src/`,
TikZ `.tex` sources and `out/`), and nothing else. Read `specs/STYLE_BW.md` §5b first.

## Task
The client added two rules for every figure: (1) no bold text anywhere (panel labels "(a)" in regular weight, no bold
titles, step names or tags) and (2) no hyphen or dash characters in any figure text. Apply them to the 35 existing
figures F01–F15, F21–F30, F36–F40 and F46–F50:
- Replace hyphenated words: CL-SIP → CLSIP; read-back → readback; back-fill → backfill; anti-alias → antialias;
  O-ring → O ring; 24-bit → 24 bit; 16-bit → 16 bit; 4-wire → four wire; Cortex-M7 → Cortex M7; IAPWS-95 → IAPWS 95;
  Ljung–Box → Ljung Box; Sallen–Key → Sallen Key; K-feldspar → K feldspar; Na/Ca-feldspar → Na/Ca feldspar;
  geo-environmental → geoenvironmental; water-reactive → water reactive; re-seal → reseal; re-purge → repurge;
  self-test labels with underscores may stay (SELF_TEST is not a dash); any other compound: write it open or closed.
- Instrument tags without hyphen: PT-102 → PT102, FIC-101 → FIC101, TE/TT-103 → TE/TT103, TIC-104 → TIC104,
  ZC/ZT-105 → ZC/ZT105, SV-106 → SV106, NV-106 → NV106, SV-107 → SV107, SV-108/NV-108/VP-108 → SV108/NV108/VP108,
  PSV-109 → PSV109, DAQ-110 → DAQ110, SV-111/RO-111 → SV111/RO111, PR-01 → PR01, PI-01 → PI01, F-01 → F01,
  HV-01 → HV01, CV-01 → CV01, HX-01 → HX01, F-02 → F02, TJ-104 → TJ104, ADC-P → ADC P, ADC-T → ADC T,
  MFC-ADC → MFC ADC.
- Ranges with en dashes ("12–24 h", "0–200 kPa") → "12 to 24 h", "0 to 200 kPa". Title blocks and notes with em
  dashes ("CL-SIP measurement chamber — assembly section") → use a comma.
- Remove bold: matplotlib `fontweight='bold'`, mathtext `\bf`, TikZ `\bfseries`/`\textbf`, circled step badges keep
  their digit in regular weight.
- Minus signs in numbers, tick labels and mathematics stay (they are mathematics; make sure they are the true minus sign).
- Also update F46 and F47 for the revised gates in CONTEXT §9 (residual RMS ≤ 2 Pa instead of the Ljung Box gate,
  calibration κ̂ ∈ [0.99, 1.01], molar route primary) and F30 for the revised TEC filter (100 µH / 47 µF), if Run 10 or
  Run 06 have not already done so.

## Verification (must pass)
Write `runs/run12/src/check_figures.py` that opens every final PDF in the listed `out/` folders with PyMuPDF and reports
(a) any text span containing "-", "–" or "—" that is not a minus sign in a number or math expression, and (b) any span in
a bold font. The final report in `runs/run12/REPORT.md` must show zero violations and list every figure re-rendered. Open
and inspect every changed PNG for overlaps after the text changes.
