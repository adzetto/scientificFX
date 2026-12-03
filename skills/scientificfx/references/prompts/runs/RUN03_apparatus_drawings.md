# RUN 03 — Proposed apparatus: engineering and patent drawings (CAD-backed)

Run folder: `runs/run03/` (write only here). Read `specs/CONTEXT.md` (§3, §4, §8 especially) and `specs/STYLE_BW.md`.

## Step 0 — parametric CAD model (proof of geometry)
Build a parametric 3-D model of the chamber assembly with **CadQuery** (try
`<conda_env>\python.exe -c "import cadquery"`; if it is missing or broken,
do the same geometry with analytic solids and say so). Parts: body 142, lid 144, O-rings 146/147 (as tori), clamp 148
(simplified), cup 150, filter discs 156, ports, thermowell 182, syringe barrel 172 + plunger 174 (mid-stroke), jacket
160 (simplified shell), insulation 164. From the model compute and report: cavity volume, cup wall volume, internal
cup volume, port/channel dead volumes, syringe dead volume at mid-stroke, and the resulting V_c (compare with the
design value 100.000 cm³ — if it differs, give the port lengths/diameters that close the gap and use them).
Export `cad/clsip_chamber.step` and `cad/clsip_chamber.stl`. Use CadQuery's SVG export (hidden lines dashed) where it
helps produce exact projections for the drawings below.

## Figures (5) — black line work only
**F11 `f11_system_overview_patent`** — full width 6.30 × 4.20 in. Patent-style front elevation (or 30° isometric) of the
whole apparatus 100 on its base plate 102: cylinder 110 with regulator 112 and gauge 114, filter 116, valve 118,
MFC 130, check valve 132, fast-fill valve 124 with orifice 126, coil 120, chamber 140 inside jacket 160 with insulation
164 and heat sink/fan 168, micro-piston actuator 170 (172–179), transducer 180, PT100 182, bleed valve 190 and capillary
192, vent valve 194, vacuum valve 196/needle 197/pump 198, relief valve 199, DAQ/control unit 200 (202–208) and host
computer 210. Reference numerals with leader lines exactly per CONTEXT §8; no other text inside the drawing.

**F12 `f12_pid_isa`** — full width 6.30 × 3.60 in. Piping & instrumentation diagram per ISA-5.1 using the tags of
CONTEXT §4 (process lines solid, signal lines dashed, instrument bubbles with letters/number split, valve bow-ties,
check valve, relief valve with spring, filters, orifice plate, vacuum pump symbol, vent arrows). Small legend box.

**F13 `f13_chamber_section`** — full width 6.30 × 4.30 in. Engineering drawing sheet: (left) top view with cutting
plane A–A and port positions; (right) **SECTION A–A**, dimensioned (Ø90, Ø50, 52, cup Ø48/Ø46 × 46, lid 15, O-ring
grooves, headspace, side port to piston, thermowell depth), ISO 128 hatching (body vs lid at opposite angles, O-rings
solid black, insulation crossed hatch, soil stipple), centre lines; a compact ISO 7200-style title block (title
"CL-SIP measurement chamber — assembly section", scale "1:1 (nominal)", units mm, material 316L, sheet 1/1,
drawn by "—"). Reference numerals 140–164 and 182 where appropriate.

**F14 `f14_chamber_exploded`** — half width 3.05 × 4.60 in. Exploded isometric (axonometric) line drawing along the
vertical axis: clamp 148, lid 144 with ports, O-rings 146/147, filter disc 156, cup 150 with specimen 152, body 142,
jacket 160 with thermoelectric modules 162, insulation 164. Thin chain lines show the assembly axis. Hidden-line
removed (CadQuery SVG projection is ideal), reference numerals only.

**F15 `f15_piston_actuator`** — full width 6.30 × 2.70 in. Longitudinal section of the micro-piston actuator 170:
chamber side port, syringe barrel 172 with PTFE-tipped plunger 174, coupling, lead screw and nut 176 on a linear guide,
stepper motor 178, encoder 179, two limit switches, mounting bracket. Dimensions: bore Ø4.61, stroke 60, working
stroke ±12, pitch 0.5 mm; a small inset table "resolution 2.6 nL/µstep; ±0.20 cm³ excitation".

## Verification
- CAD volumes vs analytic hand calculation (table, both in `verification/geometry_check.md`).
- Interference/consistency check: the specimen at 85 % cup fill, the side port above the soil surface, the thermowell
  tip in the headspace, at least 3 mm clearance cup–cavity wall. Report pass/fail.
- Save key geometric numbers in `results.json`.
