# RUN 13 — Illustrations with Gemini image generation (agy, Gemini 4 Neon XHigh)

Run folder: `runs/run13/` (write ONLY here): `raw/` for generated images, `src/` for composition scripts, `out/` for
final figures, `REPORT.md`. Read `specs/CONTEXT.md` and `specs/STYLE_BW.md` first; section 5b of STYLE_BW (no bold,
no hyphen or dash characters in any text) is mandatory.

## How to work
Use your `image-generator` subagent for the pictorial content. Save every generated PNG into `runs/run13/raw/` with a
descriptive name. Generated pictures must contain NO text, NO letters, NO numbers, NO logos. All words, numbers, panel
letters and callouts are added afterwards with matplotlib (Python:
`<conda_env>\python.exe`, Times style fonts, regular weight, sizes from
STYLE_BW). Inspect every raw image; regenerate anything with text-like marks, wrong physics or a style that does not
match the rest. Keep each figure visually consistent (same viewpoint, line weight, hatching density).

Picture style for every prompt: "black ink technical line illustration on pure white, like a 1960s engineering textbook
or a patent drawing, fine hatching and stippling for shading, no grey wash, no colour, no text, no letters, no numbers,
clean outlines, 3/4 isometric view, generous white margin".

## Figures (save as out/<name>.pdf with the raster embedded at 400 dpi or more, and out/<name>.png at 300 dpi)
1. `f49_applications` — 6.30 × 4.90 in, 3×3 panels, application domains. Under each picture a plain 8 pt title and a
   7 pt note, centred, identical spacing in every panel, panel letter "(a)" in regular weight:
   (a) Site investigation and soil classification — note "phase relations e, n, S_r, γ" (picture: small drilling rig
   on a site beside a cut away soil profile with layers and a sampling tube);
   (b) Earthworks and compaction control — "zero air voids line, relative compaction" (vibratory roller on an embankment
   lift, cut away compacted layers);
   (c) Foundations and consolidation — "initial void ratio e0 for settlement" (building on a footing over a clay layer,
   slight settlement bowl);
   (d) Mine tailings and landfill liners — "solids density, storage capacity" (tailings dam and lined landfill cell
   section);
   (e) Agriculture and soil science — "porosity, water retention" (crop field with a cut away soil block, roots, pores);
   (f) Construction materials — "cement, fly ash, aggregates, stabilised soil" (cement bag, powder heap, aggregate,
   cylinder specimen);
   (g) Marine and offshore sediments — "carbonate sands, seabed design" (monopile in the sea, seabed section with shells);
   (h) Planetary regolith — "lunar regolith, construction on the Moon" (lunar surface with craters, small rover sampling
   regolith, printed regolith dome);
   (i) Geoenvironmental and special soils — "organic, saline, water reactive soils" (peat section with fibres next to a
   salt crusted soil surface).
   The titles above contain NO dash in the final figure: use exactly these words with "and" (the dashes above only
   separate title and note in this spec).
2. `f50_procedure_illustrated` — 6.30 × 3.60 in, 2×4 panels, the CLSIP test steps. Under each picture: a step number in a
   thin circle (regular weight), an 8 pt title and a 7 pt note: 1 Oven dry specimen, "110 ± 5 °C to constant mass";
   2 Cool and weigh, "desiccator, M_s to 0.001 g"; 3 Load and seal, "cup into chamber, double O ring lid"; 4 Purge,
   "3 vacuum and helium backfill cycles"; 5 Thermal stabilisation, "|T − T0| ≤ 0.02 K"; 6 Leak test, "150 kPa hold,
   k_L ≤ 1e−5 1/s" (write it with mathtext as $k_L \le 10^{-5}\,\mathrm{s}^{-1}$); 7 Coded excitation, "PRBS on the MFC
   and multisine on the piston, 11.5 min"; 8 Estimate and report, "RLS, V, V_s, G_s and quality checks". The pictures
   must show the CLSIP hardware of CONTEXT (small cylindrical steel chamber in a jacket, syringe actuator on a stepper
   stage, compact mass flow controller, pressure transducer, helium cylinder, small DAQ box, laptop). Picture 8 must
   show the CLSIP bench with the laptop, NOT a compression or triaxial load frame.
3. `f51_clsip_overview_illustration` — 6.30 × 3.90 in. One technical cut away illustration of the whole CLSIP bench
   (16:9): cylindrical steel chamber cut open to show the soil cup and the headspace, aluminium jacket with cooling fins and
   fan, insulation, syringe micro piston on a stepper stage at the side, mass flow controller and pressure transducer on top,
   thin tubing to a helium cylinder with regulator, small vacuum pump, DAQ box and laptop. Then overlay thin leader lines and
   plain reference numerals (no circles, regular weight) exactly from CONTEXT section 8: 110 cylinder, 112 regulator,
   130 mass flow controller, 140 chamber, 150 cup, 152 specimen, 160 jacket, 164 insulation, 168 heat sink and fan,
   170 piston actuator, 180 pressure transducer, 198 vacuum pump, 200 control unit, 210 host computer. Check on the final
   PNG that every leader line ends on the right object.
4. `f52_water_pycnometer_illustration` — 6.30 × 3.20 in, 2 panels in the same style: (a) the deairing of a soil slurry in
   a volumetric flask under vacuum with trap and gauge on a lab bench; (b) weighing the flask filled to the mark on an
   analytical balance with a thermometer. Panel letters regular weight, a short 7 pt note under each ("deairing under
   vacuum, 0.5 to 8 h" and "weighing at the calibration mark, 0.01 g").

## Checks before you finish
Run `<conda_env>\python.exe verification/figure_text_check.py runs/run13/out`
(from the project root) and fix until it reports 0 violations. Open every final PNG and check spacing and leader lines.
Write `runs/run13/REPORT.md`: every final prompt, which raw file went into which panel, what was regenerated and why, and
a suggested caption per figure (say that the pictures were made with an AI image model and are schematic, not to scale).
