# RUN 10 — Procedure, software behaviour and application domains

Run folder: `runs/run10/` (write only here). Read `specs/CONTEXT.md` (§7, §9) and `specs/STYLE_BW.md`.

## Figures (5)
**F46 `f46_sop_flowchart`** — full width 6.30 × 4.60 in (TikZ). Standard operating procedure with QA gates exactly per
CONTEXT §9 and the decision logic in `specs/_legacy_color_specs/JOB3_diagrams.md` Diagram 4 — BUT updated: purge is
"3 vacuum/He back-fill cycles (pump to ≤ 2 kPa abs, back-fill 120 kPa)" and the daily E + R calibration takes ≈ 60 min.
Serpentine layout (3 rows), process boxes (thin black), decision diamonds (light-grey fill), failure paths dashed, daily
routine in a separate lane with light-grey background. Step numbers and durations (small italics).

**F47 `f47_state_machine`** — full width 6.30 × 4.00 in (TikZ, UML state-chart notation): states and transitions of
CONTEXT §7 with guards in square brackets and entry/exit actions in small text (e.g. EXCITE: entry / open SV-106,
start PRBS + multisine, reset RLS). Composite state "TEST" containing LOAD…REPORT; FAULT/SAFE reachable from the
composite boundary; initial and final pseudo-states.

**F48 `f48_timing_diagram`** — full width 6.30 × 3.00 in. Logic-analyser-style timing diagram over a 0.25 s window and a
zoomed-out 20 s strip: TICK (1 kHz), ADC-P DRDY, ADC-T DRDY (20 SPS), MFC-ADC sample, decimation frame (every 100 ticks),
RLS update, telemetry frame, STEP pulses (piston set-point updates every 10 ticks), DAC update at a PRBS bit boundary
(shown in the 20 s strip), thermal PI update (10 Hz), watchdog kick. Lane labels on the left; times on a common axis;
clean digital waveforms; brackets marking latency budgets (e.g. RLS computation ≤ 1 ms).

**F49 `f49_applications`** — full width 6.30 × 4.90 in. Application domains of accurate G_s measurement: 3×3 grid of
**black-and-white pen-and-ink technical line-art illustrations** created with your built-in IMAGE GENERATION tool (prompt
style: "black ink technical line illustration on pure white, fine hatching and stippling for shading, no grey wash, no
colour, no text, no letters, no numbers, isometric 3/4 view, clean scientific textbook style"). Panels and the captions
you add programmatically below each image (8 pt bold title + 7 pt note):
(a) Site investigation & soil classification — "phase relations e, n, S_r, γ";
(b) Earthworks & compaction control — "zero-air-voids curve, relative compaction";
(c) Foundations & consolidation — "initial void ratio e₀ for settlement";
(d) Mine tailings & waste (incl. landfill liners — ENV413 link) — "solids density, storage capacity";
(e) Agriculture & soil science — "porosity, water retention";
(f) Construction materials — "cement, fly ash, aggregates, stabilised soils";
(g) Marine & offshore sediments — "carbonate sands, seabed design";
(h) Planetary regolith & simulants — "lunar regolith, ISRU construction";
(i) Geo-environmental & special soils — "organic, saline, water-reactive soils (gas method)".
After generation, copy each PNG from `%USERPROFILE%\.codex\generated_images\<session>\` into `raw/`, convert to pure
black/white (threshold or 1-bit dither only if it stays clean; otherwise keep greyscale line art), inspect, regenerate
anything with text-like artefacts or wrong physics. Compose with matplotlib; embed rasters at ≥ 400 dpi.

**F50 `f50_procedure_illustrated`** — full width 6.30 × 3.60 in. 2×4 grid of the same pen-and-ink style illustrating the
CL-SIP test steps; under each: a numbered black circle badge (white digit) + 8 pt title + 7 pt detail:
1 Oven-dry specimen — "110 ± 5 °C to constant mass"; 2 Cool & weigh — "desiccator; M_s to 0.001 g";
3 Load & seal — "cup into chamber; double O-ring lid"; 4 Purge — "3 vacuum/He back-fill cycles";
5 Thermal stabilisation — "|T − T₀| ≤ 0.02 K"; 6 Leak test — "150 kPa hold; k_L ≤ 10⁻⁵ s⁻¹";
7 Coded excitation — "PRBS (MFC) + multisine (piston), 11.5 min"; 8 Estimate & report — "RLS → V → V_s → G_s; QA".

## Verification
- F46/F47 must be mutually consistent and consistent with CONTEXT §7/§9: write `verification/consistency_check.md`
  listing every state/step, guard and duration and where it appears in each figure.
- Image-generation provenance: list every final prompt and which raw image file was used (REPORT.md); state clearly that
  F49–F50 pictorial content is AI-generated and schematic (not to scale).
