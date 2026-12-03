# scientificFX

Claude boss. Codex worker. Gemini worker. Workers draw. Boss look. Bad picture go back. Good picture go in report.

Many figure. Black and white. Every number from code. Every claim proven by real tool. No guess.

![overview](examples/f51_clsip_overview_illustration.png)

## what is this

Agent skill for Claude Code. It turn Claude into factory manager.

- Claude write plan, write one truth file, write task prompt per run.
- Claude start **Codex CLI** (gpt-6.2-sol, effort ultra) and **agy** (Antigravity CLI, Gemini 4 Neon XHigh) in background. Many at once.
- Each worker do one run: about 5 figures, scripts, verification, `REPORT.md`, `results.json`.
- Claude open every PNG. Check style. Check numbers. Fix or send back.
- Claude put good figures into LaTeX. Compile. Check again.
- Then Claude ask worker to grade report like angry professor. Fix. Grade again.
- Last, Claude walk every page. White hole after figure? Move figure. Hole gone.

Real project made with this: 28 worker runs, about 100 figures, 107 page report, C11 firmware with 25 test programs,
host software with 23 tests, ngspice circuits, FEM, CadQuery CAD, Monte Carlo, two review rounds (grade 71 then 83).

## install

```
npx skills add adzetto/scientificFX
```

Add `-g` for all projects. Or copy by hand:

```
skills/scientificfx  ->  ~/.claude/skills/scientificfx
agents/scientificfx.md  ->  ~/.claude/agents/scientificfx.md   (optional, gives agent identity)
```

## need

- Claude Code.
- `codex` CLI, logged in. Model `gpt-6.2-sol`, reasoning `ultra`.
- `agy` CLI, logged in. Model `gemini-4-neon-xhigh`. Login only in real terminal: type `agy`, finish Google login in browser, Ctrl+C. Login from inside Claude (`! agy`) show nothing. Not work.
- Python env: numpy scipy matplotlib sympy python-control CoolProp scikit-fem statsmodels uncertainties pymupdf lcapy schemdraw cadquery pytest.
- ngspice (console build), gcc, pdflatex.
- RAM. Each worker eat 0.3 to 0.8 GB. Check before launch.

## use

Tell Claude:

```
use scientificfx. topic: <your thing>. 10 runs x 5 figures. black and white. prove everything with real software.
split runs between codex and gemini. then review like strict professor and fix.
```

Claude do rest. You drink tea.

## how it work

```
            you
             |
          Claude  ------ PLAN.md, specs/CONTEXT.md, specs/STYLE_BW.md, specs/RUNnn_*.md
          /     \
     Codex x3   agy xN        (background shells, launch_codex.ps1 / launch_agy.ps1)
        |          |
   runs/runNN/out/*.pdf *.png  +  REPORT.md  +  results.json
          \     /
          Claude looks at every picture, text checker = 0, numbers recomputed
             |
        figures/  ->  LaTeX report  ->  checkers  ->  strict review run  ->  fix  ->  review again
```

## pictures it made

| | |
|---|---|
| ![](examples/f13_chamber_section.png) | ![](examples/f92_hw_interlock.png) |
| CAD section with numerals and tolerances | circuit + ngspice transients |
| ![](examples/f41_uncertainty_budget.png) | ![](examples/f53_d854_flowchart.png) |
| uncertainty budget, GUM vs Monte Carlo | TikZ flow chart |
| ![](examples/f63_traceability_chain.png) | ![](examples/f86_pneumatic_layout.png) |
| traceability chain | gas panel + dead volume table |
| ![](examples/f68_swimlane.png) | ![](examples/f73_drift_correction.png) |
| swimlane of one test | digital twin study |
| ![](examples/f102_critical_gradient.png) | ![](examples/f58_air_buoyancy.png) |
| soil mechanics example | physics correction |

![applications](examples/f49_applications.png)

## caveman rules (learned hard way)

- One truth file. `specs/CONTEXT.md`. Every number live there. Every prompt say "read it first". Change decision, write REVISED note.
- Spec say exact size, panels, values, what figure must prove. Vague spec, vague figure.
- Worker never touch report. Worker write only own run folder.
- Every number from code. Every claim checked by second tool (SymPy, CoolProp, ngspice, FEM, Monte Carlo).
- Look at every PNG. Worker say "done". Worker lie sometimes. Labels overlap. Sign wrong. Legend no marker.
- Codex ultra get tired. Three runs, twenty minutes, limit. Wait five hours. Resume session. Or give run to Gemini.
- Gemini get tired too. Exit 3 + `RESOURCE_EXHAUSTED`. Set timer. Do other work.
- Computer sleep, agy login die. Login again in real terminal.
- PowerShell `@"..."@` eat `$V` in LaTeX. Use Python script file with `@'...'@`. Never Set-Content UTF-8 file.
- Two runs draw same part different. Reviewer catch it. Grep figure text for old numbers after every decision.
- Five figure at end of section = half empty page. Put each figure after paragraph that cite it. `page_gaps.py` find holes.
- Never fix hole with `\clearpage`. That is hiding, not fixing.
- Bash heredoc eat `\\` too. Edit script go in file. Write tool. Raw string.
- No personal data in prompts. Name of human stay home.
- Simulation is simulation. Never call it measurement.
- AI picture caption say AI picture. AI use statement say all AI use. Honest.

## inside

```
skills/scientificfx/
  SKILL.md                         full playbook: tools, workflow, prompt templates, checklists, failure modes
  scripts/launch_codex.ps1         start Codex worker (background)
  scripts/resume_codex.ps1         continue Codex session after limit
  scripts/launch_agy.ps1           start Gemini worker (background)
  scripts/figure_text_check.py     find bold text and forbidden characters in figure PDFs
  scripts/style_check.py           check LaTeX text rules (no lists, no bold, no dashes)
  scripts/contact_sheet.py         many report pages in one picture, check layout fast
  scripts/page_gaps.py             find white holes on every page of compiled PDF
  scripts/pick_pages.py            chosen pages side by side, big, to judge holes
  scripts/latex_overfull.py        overfull boxes with source file
  scripts/worked_numbers.py        example: hand numbers + SymPy proof behind report text
  references/STYLE_BW.md           black and white drawing standard
  references/prompts/runs/         all 28 real task prompts (RUN01 to RUN28)
  references/prompts/resume/       resume, fix and follow up prompts
  references/project_example/      real CONTEXT.md and PLAN.md (run table, verification matrix, status log)
agents/scientificfx.md             agent identity for Claude Code
examples/                          some figures it made
```

## license

MIT. Take. Use. Make good figure.
