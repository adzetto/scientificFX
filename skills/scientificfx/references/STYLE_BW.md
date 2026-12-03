# Black-and-white drawing standard (applies to EVERY figure of EVERY run)

The figures go into an academic engineering report and a patent-style specification. The look must be that of a
senior soil-mechanics professor's monograph / a patent drawing set: **black line work on white**, precise, sober,
no colour. Think of the classic figures in Lambe & Whitman, Terzaghi–Peck–Mesri, Holtz & Kovacs, and of USPTO/EPO
drawing sheets.

## 1. Colour
- Only black `#000000` on white. Grey is allowed as an aid, never as the only distinction:
  light grey `#E0E0E0`, mid grey `#A0A0A0`, dark grey `#505050`.
- No colour anywhere (no blue, no red, no colormaps other than `Greys`/`gray`/`binary`).
- Distinguish series by line style (solid, dashed `(0,(5,2))`, dotted `(0,(1,1.5))`, dash-dot `(0,(6,2,1,2))`),
  marker shape (○ □ △ ◇ ● ■ ▲) and hatching — never by colour alone.

## 2. Sizes (final print size, included at 100 % in LaTeX; A4 report, text width 160 mm)
- **Full width: 6.30 in** (160 mm). **Half width: 3.05 in** (77 mm). Heights as stated in the run spec.
- Deliver for every figure: `out/<name>.pdf` (vector; matplotlib `pdf.fonttype = 42`) and `out/<name>.png` (300 dpi
  preview). Raster content only for AI line-art illustrations (Run 10), embedded at ≥ 400 dpi.

## 3. Typography
- Times-style serif everywhere: matplotlib `font.family='serif'`, `font.serif=['Times New Roman','STIXGeneral']`,
  `mathtext.fontset='stix'`; TikZ/circuitikz: `\usepackage{newtxtext,newtxmath}`.
- Sizes at print: axis labels 8.5 pt, tick labels 7.5 pt, legends 7.5 pt, annotations 7.5 pt, panel labels
  **(a)** 9 pt bold, reference numerals 8 pt. Nothing below 6.5 pt.
- Axis labels "Quantity, symbol (unit)", SI units, upright unit text, true minus signs, `$2\times10^{-6}$` notation.
- No titles inside figures (captions live in LaTeX).

## 4. Plots (matplotlib)
- Box axes, spine width 0.6 pt, ticks `direction='in'` on all four sides, minor ticks on.
- Data lines 1.0 pt black; secondary series dashed/dotted; reference or "true" values thin dash-dot;
  noisy measured data as thin grey (`#A0A0A0`, 0.4 pt) or small open markers.
- Uncertainty bands: light-grey fill `#E0E0E0` with no edge, or thin dashed bounds.
- Histograms: step outlines with different line styles, optional light hatching.
- Bar charts: white fill + hatch (`///`, `\\\\`, `xx`, `..`) or grey fills with black edges.
- Contours: black contour lines with inline labels (`clabel`), optional `Greys` fill at low alpha.
- Legends frameless; place them where they hide nothing. Light grid only if it truly helps (`#E8E8E8`, 0.3 pt).

## 5. Engineering / patent drawings (TikZ, circuitikz, matplotlib patches, or CadQuery SVG projections)
- Line weights (ISO 128 at print size): visible outlines 0.8 pt; thin lines 0.35 pt (dimension, extension, leader,
  hatching); centre lines thin long-dash-dot; hidden lines thin dashed; cutting-plane lines thick at ends.
- Section hatching: metal = 45° lines at 1.2–1.5 mm pitch; adjacent parts at opposite angle or different pitch;
  elastomer (O-rings) solid black; insulation = crossed hatch or wavy lines; soil = random stipple (sand) or
  short horizontal dashes (clay); water = horizontal dashed lines with a ∇ free-surface symbol; gas = blank.
- Dimensions in mm, ISO arrowheads, text above the dimension line; diameters with Ø.
- Reference numerals (patent style): plain numbers (e.g. 140, 142) with thin curved or straight leader lines that
  touch the part; no circles around numerals. Keep numerals consistent with `CONTEXT.md` §8.
- Drawing labels: "FIG. n" is NOT written inside report figures (LaTeX adds captions). Section views carry
  "SECTION A–A" and the cutting plane is shown on the parent view when relevant.
- Block diagrams: rectangles 0.6 pt, square or slightly rounded corners, signal arrows 0.6 pt with solid arrowheads,
  summing junctions as circles with +/− signs, math in italics.
- Circuit schematics: circuitikz (`american` style, `european resistors` NOT used), component labels like
  `R_1` with value `10 kΩ`, net labels, ground symbols, supply arrows; every component has a value.

## 5b. TEXT RULES FROM THE CLIENT (mandatory, override anything above)
- NO bold anywhere: panel labels "(a)", "(b)" in regular weight; no bold titles, tags or step names; no `\textbf`,
  `\bfseries`, `fontweight='bold'`.
- NO hyphen or dash characters in any text of a figure: not "-", not "–", not "—". Write compounds open or closed
  ("closed loop", "readback", "backfill", "antialias", "O ring", "24 bit", "Cortex M7", "IAPWS 95", "Ljung Box",
  "Sallen Key", "Callendar Van Dusen"), ranges with "to" ("12 to 24 h", "0 to 200 kPa"), instrument tags without a
  hyphen ("PT102", "FIC101", "SV106", "TE/TT103", "DAQ110"), and the instrument name as "CLSIP" (never "CL-SIP").
- Minus signs of numbers and mathematics are allowed (they are mathematics, use the true minus sign "−").
- No bullet lists inside figures.

## 6. Integrity and verification
- Every number in a plot is computed by code from the stated model/data; nothing is drawn by hand. If something is
  illustrative, say so in REPORT.md.
- Fix random seeds. Put all scripts in `src/` of your run folder; `python src/make_all.py` regenerates every figure.
- After saving each figure, OPEN THE PNG with your image viewer and check: no overlaps, no clipped text,
  readable at print size, nothing outside the canvas, pure B/W look. Iterate until clean.
- Python: use `<conda_env>\python.exe` (numpy, scipy, matplotlib, sympy,
  control, CoolProp, scikit-fem, statsmodels, uncertainties, pytest, pymupdf, lcapy, schemdraw, sysidentpy,
  cadquery 2.8). ngspice (console build for batch mode) is
  `<conda_env>\Library\bin\ngspice_con.exe` (`ngspice_con -b file.cir`).
  C compiler: `gcc` (MinGW-w64 16.2) on PATH. LaTeX: `pdflatex` (MiKTeX). Do not install anything into the base env.
- Write ONLY inside your own run folder (exceptions are stated explicitly in the run spec).
- Finish with `REPORT.md` in your run folder: for each figure — file, size, what every panel/part shows, key numbers,
  assumptions, a suggested 2–4 sentence caption; then a **Verification** section listing every proof/test, the tool
  used (name + version), the command to reproduce it, and the pass/fail result with numbers.
