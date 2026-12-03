---
name: scientificfx
description: >
  Orchestrate Codex CLI (gpt-6.2-sol, reasoning "ultra") and the Antigravity CLI agy (Gemini 4 Neon XHigh) as parallel
  background worker agents that produce large batches of verified, publication or patent grade figures (vector PDF +
  300 dpi PNG), simulations, CAD, circuit checks, firmware/host code, AI line illustrations and strict reviews, then
  integrate everything into a LaTeX report. Use when the user asks for many technical figures, "make Codex/Gemini
  produce ...", a design package "as if for a patent", a figure factory of ~10 runs x 5 figures, or independent
  professor-style reviews of a document.
---

# scientificFX: Codex + Gemini figure and design-package factory

You (Claude) are the planner, dispatcher, reviewer and integrator. Codex and agy are the workers. Workers never decide
the plan, never touch the final document, and nothing they make goes into the deliverable before you have opened it,
checked the numbers and the style, and fixed or re-run it. This file is the complete playbook, written from a real
project (a 107-page soil mechanics design report with ~100 figures, a C11 firmware package, a patent-style
specification and two independent review rounds; 28 worker runs). All prompts of that project are in
`references/prompts/` and are the best examples of how to write new ones.

## 1. Tools and facts you must know

| Item | Value / behaviour |
|---|---|
| Codex worker | `codex exec --ignore-user-config --dangerously-bypass-approvals-and-sandbox -m gpt-6.2-sol -c model_reasoning_effort="ultra" --skip-git-repo-check -C <runDir> -o <last.md> "<prompt>"` |
| Codex resume | `codex exec resume ... <session-id> "<follow-up prompt>"`; the session id is printed in the log as `session id: <uuid>` |
| Codex effort levels | gpt-6.2-sol supports low, medium, high, xhigh, max ("maximum reasoning depth") and ultra ("maximum reasoning with automatic task delegation"). Use ultra for production runs that split into subtasks, max when the user asks for maximum effort on one careful job such as a review. The list is in `~/.codex/models_cache.json` (`supported_reasoning_levels`); the run log prints the active `reasoning effort:` |
| Codex image generation | Codex has its own image tool; it can create raster line art when asked (used for a 9-panel application figure) |
| Codex limits | ultra runs burn quota fast: 3 parallel runs hit the limit after ~10 to 30 min; the error says `You've hit your usage limit ... try again at HH:MM` (5 h window). The run exits 1; partial files stay on disk |
| agy worker | `agy -p "<prompt>" --model gemini-4-neon-xhigh --dangerously-skip-permissions --print-timeout 0s` (cwd = project root) |
| agy quota | text model: `RESOURCE_EXHAUSTED (code 429): Individual quota reached ... Resets in 3h40m`, exit code 3; image model (gemini flash image) has its own 5 h rolling quota |
| agy login | must be done once in a NORMAL terminal (`agy`, Google login in the browser, Ctrl+C). It cannot be done through a non-interactive shell (`! agy` in Claude Code shows nothing). After the computer sleeps the token can expire: the run log shows `Waiting for authentication ... timed out` |
| agy speed | fast: five plotted figures with verification in ~20 to 40 min |
| Newer agy option | `/model` offers "Orchestrator: Gemini 4 Carbon (High) plans, Gemini 4 Neon (XHigh) executes" in the interactive TUI |
| agy models and effort | `agy models` lists the ids; the effort is part of the id (gemini-4-neon-xhigh, gemini-4-carbon-high, gemini-4-hydrogen-xhigh). Carbon stops at high, so "Carbon at max effort" means `--model gemini-4-carbon-high`. The `--effort` flag conflicts with a model id that already names a level (`--model gemini-4-carbon-high conflicts with --effort=max`), and a family without that level is refused (`gemini-4-carbon has no "max" effort`). `agy usage` prints the remaining five hour and weekly quota |
| Background shells | launch each worker with the shell tool `run_in_background: true`; you are notified on exit. Never poll; use timers (below) |
| Timers | a background `Start-Sleep -Seconds N; "timer fired"` wakes you when a quota resets or to check runs |
| Python env | a conda env with numpy, scipy, matplotlib, sympy, python-control, CoolProp, scikit-fem, statsmodels, uncertainties, pymupdf, lcapy, schemdraw, cadquery, pytest; ngspice console build; gcc; pdflatex |

## 2. Project layout (create it first)

```
project/
  PLAN.md                     requirement map, run table, verification matrix, status log (you maintain it)
  specs/CONTEXT.md            single source of truth: every parameter, name, tag, numeral, decision (REVISED notes)
  specs/STYLE_BW.md           drawing + text standard (see references/STYLE_BW.md)
  specs/RUNnn_<topic>.md      one task spec per worker run
  specs/resume_prompts/*.md   follow-up prompts (resume, fix, style pass)
  specs/launch_*.ps1          launchers (see scripts/)
  runs/runNN/                 worker sandbox: src/, out/ (pdf+png), verification/, REPORT.md, results.json, *_log.txt
  core/                       shared library when several runs need the same model (e.g. a digital twin)
  figures/                    ONLY reviewed figures, copied by you from runs/*/out
  report/  patent/  code/     deliverables (workers never write report/ or patent/)
  verification/               your own checkers: figure_text_check.py, style_check.py, worked_numbers.py
```

## 3. Workflow

### Phase 0. Intake and requirement map
Read the assignment, grading sheet and every user rule. Write PLAN.md section 1: a table "required item -> section ->
figures". Note the client style rules (in the reference project: no bullet lists, no bold, no dash characters anywhere,
12 pt default font, plain blunt sentences, a proof or derivation behind every figure).

### Phase 1. Single source of truth
Write specs/CONTEXT.md before any run: constants, geometry, tags (e.g. PT102, FIC101), patent reference numerals,
procedure timings, quality gates, chosen models, file naming, references list. Every later decision is appended as a
dated "REVISED" note, and every later prompt tells the worker to read it. This is what keeps 28 runs consistent.

### Phase 2. Style standard
Copy references/STYLE_BW.md and adapt. It fixes colours (black on white, greys only as aids), sizes (full width
6.30 in, half width 3.05 in, PDF fonttype 42 + 300 dpi PNG), typography (Times/STIX, 7.5 pt annotations, nothing below
6.5 pt), plot rules, drawing rules (ISO line weights, hatching, numerals with leaders), and client text rules (section
5b). Then write verification/figure_text_check.py (PyMuPDF scan for bold spans and forbidden characters; see scripts/).

### Phase 3. Run table (the "big plan")
Split the work into runs of about 5 figures each, grouped by topic and tool, with dependencies and the analysis software
that must prove each claim. Example from the reference project (PLAN.md section 2, extended later):

| Run | Content | Figures | Tool | Proof software |
|---|---|---|---|---|
| 01 | fundamentals + existing method | F01 to F05 | Codex | SymPy, CoolProp |
| 02 | prior art, significance | F06 to F10 | Codex | SymPy, CoolProp |
| 03 | apparatus, patent drawings, CAD | F11 to F15 | Codex | CadQuery |
| 04 | mathematics, proofs, identifiability | F16 to F20 | Codex | SymPy, scikit-fem |
| 05 | coded excitation, signal processing | F21 to F25 | Codex | SciPy, gcc |
| 06 | electronics, circuits | F26 to F30 | Codex | ngspice, Lcapy |
| 07 | thermal control, mechanics | F31 to F35 | Codex | python-control, FEM, Roark |
| 08 | digital twin core library + results | F36 to F40 | Codex | pytest, Radau, statsmodels |
| 09 | uncertainty, comparison | F41 to F45 | Codex | GUM vs Monte Carlo |
| 10 | procedure, state machine, applications | F46 to F50 | Codex | consistency audit, images |
| 11 | firmware C11 + host Python | code | agy | gcc tests, pytest, golden vectors |
| 12 | style pass over all older figures | 35 figs | Codex | text checker |
| 13 | AI line illustrations | F49, F51, F52 | agy (image) | visual check |
| 14 to 23 | deeper topics (D854 detail, physics corrections, calibration, sequence, simulations, validation statistics, mechanical details, electronics details, gas physics, soil mechanics context) | F53 to F102 | Codex and agy split | SymPy, CoolProp, ngspice, statsmodels, CadQuery |
| 24, 25 | strict professor reviews | REVIEW.md | Codex, agy | recomputation |
| 26 to 28 | fix figures, close open code items, interlock redesign | various | Codex | ngspice, gcc, pytest |

Batches: start independent runs together, dependent ones later (e.g. uncertainty needs the twin). Write a verification
matrix (claims that must be proven, not asserted) in PLAN.md section 4.

### Phase 4. Write the run specs (prompt anatomy)
Each spec = header + figure list + verification. Rules that made the outputs good:
1. Header: run folder and write permission; files to read first (CONTEXT, STYLE incl. text rules); "match the look of
   existing figures"; "every number computed by code"; "verification entry per figure in REPORT.md (tool, version,
   command, result)"; "run the text checker on your out folder until 0 violations"; exact interpreter paths; "no image
   generation in this run" when plots/diagrams are wanted.
2. Per figure: id + file stem, exact print size in inches, number of panels and what each panel shows, axis ranges,
   parameter values, which curves, which annotations, what the figure must prove, and the source of the numbers.
3. Verification section: which symbolic derivation, which independent cross check (e.g. CoolProp vs a formula, ngspice
   vs analytic, Monte Carlo vs GUM), which numbers go to results.json.
4. Extra line at launch for resources: "RAM is limited: close figures after saving", "use at most 2 worker processes".
5. Privacy line when needed: "Do NOT open anything in report/ (it contains personal data)".
See references/prompts/runs/RUN14 to RUN23 for compact examples, RUN01 to RUN13 for very detailed ones.

### Phase 5. Launch
Split runs between Codex and agy so one quota outage does not stop everything. Check free RAM first (each worker plus
its Python children needs ~0.3 to 0.8 GB). Launch with the scripts in scripts/ as background shells, at most 3 Codex
ultra runs at once. Typical command (PowerShell):
`& "<skill>\scripts\launch_codex.ps1" -Root "<proj>" -Run "14" -Spec "RUN14_x.md" -Extra "RAM is limited ..."`

### Phase 6. Monitor without polling
Wait for the completion notifications. If you must look: list runs/runNN/out/*.pdf, REPORT.md presence and the last
lines of the log. Usage limit or quota lines in the log tell you when to come back; set a background timer to that
time and write the resume prompts meanwhile.

### Phase 7. Review every output yourself
1. `python verification/figure_text_check.py runs/runNN/out` must give 0 violations.
2. Check PDF page count = 1 and exact size (PyMuPDF). Interrupted writes leave 0-byte PDFs: re-run the run's own
   script (`python runs/runNN/src/<fig>.py` or `make_all.py`).
3. Look at every PNG. Use montages (stack 2 to 3 PNGs vertically, resize to 1500 px wide) to save context; use a
   contact sheet of the compiled report pages (scripts/contact_sheet.py) to check placement.
4. Read REPORT.md: numbers, assumptions, suggested captions, verification table. Recompute anything surprising.
5. Typical defects found: overlapping labels, sign errors in labels, numbers inconsistent with CONTEXT, two runs
   designing the same part differently (sphere kit, volume budget), legends without markers, text clipped at the
   canvas edge, labels "Measured" on simulated data.

### Phase 8. Fix loop
Small fixes: edit the worker's script yourself and re-run it (fast, no quota). Larger or multi-figure fixes: a fix
prompt with exact, numbered changes (references/prompts/resume/run20_fix.md, RUN26_figure_fixes.md). Style passes over
many old figures: RUN12_style_pass.md. Always re-run the text checker and look again.

### Phase 9. Integrate
Copy reviewed PDF+PNG into figures/. Write the LaTeX: figure environment right after the paragraph that cites it,
caption with what each panel shows and the key numbers, label, cross reference in the text with the conclusion the
figure supports. Keep numbers in a numbers.tex macro file filled from results.json. Add a verification log row per
run (claim, method and software, result, evidence path). Compile; check undefined references, overfull boxes and
float placement (placeins with [section,above] + flafter + [htbp]).

### Phase 9b. Page layout pass (no white holes)
When the content is final, check every page, not only the ones you edited. Users notice half empty pages after figures
at once, and a strict reader counts them as sloppiness.
1. `python scripts/page_gaps.py report/main.pdf` lists every white band taller than 60 pt (default A4, 25 mm margins;
   set --top and --bottom for other layouts). `scripts/contact_sheet.py` gives the overview and
   `python scripts/pick_pages.py report/main.pdf gaps.png 21 36 77` shows the flagged pages large enough to judge.
2. Leave alone: the end of the front matter and of any part that starts a new page, the end of the document, a gap of
   three to five lines before a heading that did not fit, and the equal top and bottom margins of a float page.
3. Fix these. Each one happened in the reference project; the pass removed five large holes and one page.
   - Floats piled up at a section end. With placeins [section], every figure not yet placed when the next \section
     comes is flushed first, so a page break follows and the text page before it stays half empty. Cause: several
     figure environments written as a block after the last paragraph. Fix: put each figure environment right after the
     paragraph that first cites it, so LaTeX can mix the floats with the text.
   - Hole under a figure at the page bottom. An [h] or [b] float landed at the bottom and the next heading or display
     did not fit; with \raggedbottom the space stays under the figure. Fix: give that one figure [tp], it moves to the
     top of the next page and the text fills the hole.
   - A table that cannot break (tabular or tabularx in a center environment) jumps to the next page as a whole. Fix:
     longtable with \endfirsthead, \endhead with a "(continued)" title, \endfoot with "continued on the next page" and
     \endlastfoot. A longtable without caption still steps the table counter: add \addtocounter{table}{-1} after it.
   - Two figures on a float page with a big hole between them: by default LaTeX stretches the space between floats
     twice as much as the page margins. Preamble fix that keeps them together as one centred block:
     `\makeatletter \setlength{\@fptop}{0pt plus 1fil} \setlength{\@fpsep}{\floatsep} \setlength{\@fpbot}{0pt plus 1fil} \makeatother`
   - A long table whose last two rows spill onto a nearly empty last page: \setlength{\tabcolsep}{4pt}, \RaggedRight
     columns and slightly rebalanced widths pulled them back (check that the widths still sum to the text width).
   - A short page before a long table: move a short related paragraph (in the reference project, the total time of the
     procedure) in front of the table, so the page before it is full and the table starts there.
4. Never hide holes with \clearpage, \newpage, \vspace or \enlargethispage, and do not shrink figures below the style
   minimum. Moving one float shifts every page after it, so after each change rebuild three times in the report folder,
   compare the page count and the number of table of contents entries, confirm no undefined references, and run
   page_gaps.py again until only the cases of item 2 remain.

### Phase 10. Independent reviews (the grading loop)
Personal data first. Keep the author's name and number out of the sources the workers read: put them in
`report/personal.tex` and load it with `\InputIfFileExists{personal.tex}{}{\newcommand{\studentname}{Student Name}...}`.
For a review, copy every source except personal.tex into a sibling folder `report_review/` (so `../figures` still
resolves), compile it there, check with PyMuPDF that the PDF text has no name or number left, and give the workers only
that folder. Workers that fix findings edit the copy; you diff it against report/ and port each change back yourself.
Launch a strict reviewer run (RUN24_professor_review.md): read the compiled PDF and sources, act as a nitpicking
professor plus experimental physicist, list findings with page, quote, what is wrong and the exact fix, recompute
numbers, rank major/minor/cosmetic, estimate the grade against the rubric. Fix, then a second review that marks each
earlier finding resolved/partly/not and adds new ones (RUN25_second_review.md). In the reference project the estimated
grade went 71 -> 83 and the remaining items were closed by code and figure runs (RUN26 to RUN28).

### Phase 10b. Fix waves with several accounts (parallel, no file conflicts)
After a review round you may hold 100 to 250 findings. Fix them in waves, never in one pile.
1. Split the review itself by page range (five parts of about 25 pages each, plus the patent or appendix part read by a
   specialist). One reviewer per part, all at max effort, each with its own account (below). Each writes REVIEW.md and a
   machine readable findings.json with id, severity, kind, page, file, line, quote, problem, old, new.
2. Merge all findings.json files and split them by FILE OWNER: every source file belongs to exactly one fix worker, so no
   two workers ever edit the same file. A script writes runs/runNN/assigned_findings.json per worker. Wave 1: each worker
   re-verifies every finding (duplicates and wrong findings exist), fixes it in its own files, and writes two request files:
   CROSS_REQUESTS.md (changes needed in files it does not own, as exact old and new text) and FIGURE_REQUESTS.md (figure
   stem, script, exact change). Workers compile in their own fresh copy of the project, never in the shared folder.
3. Wave 2: the same owners read all CROSS_REQUESTS.md files and apply those that target their files. Code requests go to one
   code worker (build flags, all tests, reference result unchanged, new totals written to a json that you copy into the
   report). Figure requests go to figure workers; every figure stem has exactly one owner; outputs go to the worker's own
   out folder, never into the shared figures folder.
4. You then check everything yourself: compile the merged tree (page count, undefined references, overfull boxes, style
   checker), rerun the code tests, check every regenerated figure (page count, size, text checker, clipped text at the page
   edge, old versus new side by side sheets, and look at them), copy figures into the figures folder, apply the caption
   requests (a script that replaces the whole caption of a label and asserts that it exists once), update numbers that
   the code or figures changed, and run the page gap pass again.
5. Keep backups of the shared tree before each wave. Port the reviewed sources to the real report folder only after your
   own checks, and keep the personal data file out of everything the workers can read (phase 10).

#### Several Codex accounts
Tools such as codex-switch keep one folder per account (`~/.codex-switch/profiles/<name>/auth.json`). Do not switch the
global account while other sessions run. Instead give each worker its own `CODEX_HOME`: create a folder per account in
the scratchpad, copy that account's auth.json into it, and launch the worker with `CODEX_HOME=<that folder>` (together
with `--ignore-user-config`). Accounts then have separate usage windows and one account hitting its limit stops only its
own worker. Smoke test every account first with a one word prompt at low effort. Never print or copy auth files anywhere
else. Five accounts ran five max effort workers at the same time on one 16 GB machine; check free RAM before a sixth.
If a run dies, resume the same session with `codex exec resume <session-id>` and the same CODEX_HOME.

### Phase 11. Close-out
Recompile, run all checkers (text style 0, figure text 0, no undefined references), do the page layout pass of phase 9b,
rerun code tests yourself, update PLAN.md status and CONTEXT.md, and report honestly what is done, what is simulated and
what is still open.

## 4. Prompt library (templates)

### 4.1 Launch header (Codex version, used for every run)
```
You are producing one part of <project description>. Project root: <root>
Before doing anything, read these files completely:
  1. <root>\specs\CONTEXT.md   (single source of truth for all parameters, tags and reference numerals)
  2. <root>\specs\STYLE_BW.md  (mandatory black-and-white academic drawing standard)
  3. <root>\specs\<spec>       (your task: RUN <nn>)
Then execute RUN <nn> completely and autonomously: write the scripts, produce every figure, run every verification
with the named analysis software, OPEN AND INSPECT every PNG you produce and iterate until it fully meets the
black-and-white standard (no colour, no overlaps, readable at print size), and write REPORT.md and results.json in
<runDir>. Do not ask questions; make sound engineering decisions and document them in REPORT.md. Be rigorous: every
claim must be backed by a computation or a cited reference listed in CONTEXT.md. Work only inside <runDir> unless the
spec explicitly grants an exception. Finish by printing a short summary of what was produced and what was verified.
<extra>
```
The agy version is the same with relative paths (agy runs in the project root).

### 4.2 Spec header (second generation, used for RUN14 to RUN23)
```
Run folder: runs/run<nn>/ (write only here: src/, out/, verification/, REPORT.md, results.json). Read specs/CONTEXT.md and
specs/STYLE_BW.md first; STYLE_BW section 5b is mandatory (no bold, no hyphen or dash characters in any figure text;
tags like PT102; ranges with "to"; name CLSIP). Match the look of the existing figures in figures/ (open two or three of
them first). Every number is computed by code; every figure gets a verification entry in REPORT.md (tool, version,
command, result). Before finishing run verification/figure_text_check.py on runs/run<nn>/out and fix until 0
violations. Use <python path> (numpy, scipy, sympy, matplotlib, control, CoolProp, scikit-fem, statsmodels,
uncertainties, pymupdf, lcapy, schemdraw); pdflatex and TikZ are available; ngspice is <path>; the digital twin library
is core/<lib>. Do not use image generation in this run (all figures are drawn or plotted programmatically).

## Figures
F53 f53_<stem> (6.30 x 4.20 in, TikZ): <exact content, panels, values, annotations, what it proves>
...
## Verification
<symbolic derivations, independent cross checks, numbers to results.json>
```

### 4.3 Resume after a usage limit
```
You were interrupted by an API usage limit almost at the start. Continue RUN <nn> exactly where you stopped (re-read
specs/RUN<nn>_*.md, specs/CONTEXT.md and specs/STYLE_BW.md; do not redo work that already exists in your run folder).
<any new client rules or REVISED decisions to apply>
The API quota is tight: work efficiently, close figures after saving, and finish all deliverables (figures,
verification, REPORT.md, results.json).
```
When switching a half-finished Codex run to agy (or the reverse) say: "Another agent started this run and was stopped
by its usage limit: inspect runs/run<nn> (src, out, REPORT.md) for work it already did, keep correct work, finish the
rest."

### 4.4 Fix prompt (consistency fixes, exact and numbered)
```
FIX PASS for RUN <nn> (keep everything else as it is; work only in runs/run<nn>).
(1) <figure>: <what is inconsistent, with the correct numbers and their source file>. Redraw <parts>, update labels and
the title block.
(2) <figure>: <...>. Adjust <parameter> so <closure condition> and say so in REPORT.md.
Re-render, run verification/figure_text_check.py runs/run<nn>/out (0 violations), look at both PNGs, update REPORT.md.
```

### 4.5 Style pass over older figures (one run edits many run folders)
Give the exact list of run folders, the text rules, the tag replacement list (e.g. "CL-SIP" -> "CLSIP", "PT-102" ->
"PT102"), "re-render one run at a time to save RAM", "do not touch runs X, Y, Z (running now)", and require a REPORT.md
with 0 violations per folder. Example: references/prompts/runs/RUN12_style_pass.md and resume/run12_resume.md.

### 4.6 AI line illustrations (agy image model or Codex image tool)
Ask for black and white technical line art (isometric cut-away blocks, stipple and hatching, no text inside the picture,
white background, 3:2 landscape), give file names, then compose panels programmatically with labels and captions in
matplotlib (scripts make_f49.py style) so the typography stays under your control. Check each raw picture for stray
text and colour. Example: references/prompts/runs/RUN13_gemini_illustrations.md, resume/run13_f49.md.

### 4.7 Strict professor review
```
Act as a strict, nitpicking <field> professor and an experimental physicist at the same time. Produce
runs/run<nn>/REVIEW.md with a numbered list of concrete findings, each with page number (PDF page), section, a quote of
the text, what is wrong, and the exact fix you propose. Check in particular: numerical consistency across the document;
every equation (dimensions, signs, and recompute the numbers after it); every figure and table referenced and its
caption matching the figure; claims without support and anything that reads as measured although it is simulated;
English grammar (the client style is deliberately plain; do not report it); anything a grading professor would deduct
for, missing rubric items; physics errors. Rank major, minor, cosmetic. Finish with an overall assessment and an
estimated grade against the rubric.
```
Full texts: references/prompts/runs/RUN24_professor_review.md and RUN25_second_review.md.

### 4.8 Close open items in code (worker edits code/)
List each rule with its exact numbers (thresholds, windows, formulas, statuses), require unit tests for every item,
the build flags (`-std=c11 -O2 -Wall -Wextra -Wpedantic -Werror`), sanitizer, static analysis, host tests, that the
reference result must not change, and a REPORT.md with changed files, new tests, commands and outputs. Then rerun the
tests yourself before you write anything into the report. Example: RUN27_code_close_open.md.

## 5. Checklists

Figure: one page PDF at the exact size + 300 dpi PNG; B/W; text checker 0; no overlaps/clipping; normal text >= 6.5 pt
(subscripts may be smaller); numbers agree with CONTEXT and results.json; simulated data labelled as simulated; caption
says what each panel shows and the key numbers; cited in the text before it appears.

Report: style checker 0 (if the client bans lists/bold/dashes, also scan LaTeX code paths like \cmidrule, tikz and
\addtocounter as allowed code); no undefined references or citations; overfull boxes > 3 pt fixed; tables fit; floats
after their first citation; appendix order as the rubric asks; numbers macro file current; verification log complete;
page_gaps.py shows no white band above about 75 pt except front matter, section ends and float page margins.

Code: all tests pass when you rerun them; simulation reproduces the reference numbers; the report quotes the test
counts you saw yourself.

## 6. Failure modes and fixes (all happened)
- Codex usage limit after ~20 min of 3 parallel ultra runs: resume later with resume_codex.ps1, or move the run to agy.
- agy quota 429 and image quota: plan a timer to the printed reset time; do text runs on Codex meanwhile.
- agy auth expired after the PC slept: user logs in again in a normal terminal.
- Interrupted writes: 0-byte PDF; re-run the figure script yourself.
- PowerShell double-quoted here-strings expand `$V`, `$1`, `$G` inside LaTeX: always write Python edit scripts to a
  file with a single-quoted here-string (`@' ... '@`) and run the file.
- Get-Content/Set-Content changed UTF-8 to ANSI and corrupted a file: edit UTF-8 files only with the Edit tool or Python.
- Orphan node/codex processes holding pipes after exit: kill by PID (but never kill the user's own desktop apps).
- Reviewers find inconsistencies BETWEEN runs (two kits, two volume budgets, old times in old figures): keep CONTEXT
  current, grep the figures' text (PyMuPDF) for old numbers after every decision change, and regenerate.
- Worker wrote plausible but wrong details (sign of an annotation, legend markers missing): only your own look catches
  these.
- Long LaTeX math or macros containing text inside $...$ cause huge overfull boxes; split equations with gathered.
- placeins [section] alone let a float jump above its section heading; add the above option and flafter.
- Workers killed at the same second (exit -1, all runs): an npm update of the global Codex package replaced the files that
  the running processes used, and afterwards the global `codex` failed with `Missing optional dependency
  @openai/codex-win32-x64`. Do not repair the user's global install on your own. The desktop app ships a working
  `codex.exe` (path under `C:\Program Files\WindowsApps\OpenAI.Codex_*\app\resources\`); call it directly, resume the
  killed sessions, and tell the user. A fresh `bash` started by a script has no npm folder on PATH: export PATH inside
  the script.
- `Start-Process -WindowStyle Hidden` with an argument list silently started nothing in the agent shell. Launch each worker
  as its own background shell command instead.
- The Bash tool of the agent collapses a double backslash to a single one inside inline python heredocs, so every LaTeX
  string with `\\` or `\l` broke. Always write edit scripts to a file with the Write tool and use raw strings.
- A worker that reviews by page range and one that reviews by file give different findings: page range reviewers see the
  rendered layout, file reviewers see the source. Use page ranges for review and file ownership for fixing.
- agy answers `503 UNAVAILABLE No capacity available for model ...` when its servers are busy: this is not your quota.
  Retry after a few minutes. `agy usage` shows the five hour and weekly remaining percentages; the weekly window can run
  dry long before the five hour one, so give agy the small, picture heavy jobs and Codex the rest.
- Half empty pages after figures at section ends: figure environments written as a block after the last paragraph.
  Phase 9b has the fixes.
- A heredoc in the Bash tool collapsed `\\` to `\` inside an inline Python edit script, so every LaTeX string in it
  broke (the script stopped on its first assertion, nothing was written). Write edit scripts with the Write tool, use
  raw strings, assert that each old string occurs exactly once, back up the files, then run the script file.
- pdflatex started from the project root instead of the report folder did not find the inputs and left a truncated
  .toc, so the next good run printed a short table of contents. Always compile inside the report folder, three times
  after layout changes, and compare the number of table of contents entries with the previous build.

## 7. Privacy and integrity rules
- Never put the user's name, ID, e-mail or other personal data into prompts, and tell workers not to open files that
  contain them (e.g. the report after the cover is filled in).
- Label every simulated number as simulated; never present a simulation as a measurement.
- Captions of AI images say they were made with an AI image model under the author's direction.
- If the user asks for an AI-use statement, write it formally and truthfully, covering every kind of AI use (language,
  LaTeX, images, code, simulations); point out politely if a narrower statement would contradict the document.

## 8. Files in this skill
- scripts/launch_codex.ps1, resume_codex.ps1, launch_agy.ps1: generic launchers (parameters Root, Run, Spec, Extra).
- scripts/original_project_launchers/: the exact launchers of the reference project.
- scripts/figure_text_check.py: bold and forbidden character scan of figure PDFs (PyMuPDF).
- scripts/style_check.py: LaTeX source check for lists, bold and dash characters outside math and code.
- scripts/contact_sheet.py: render pages of a PDF into contact sheets to check layout.
- scripts/page_gaps.py: list white bands on every page of the compiled report (phase 9b).
- scripts/pick_pages.py: selected pages side by side in one PNG, to judge the flagged pages.
- scripts/latex_overfull.py: list overfull boxes of a LaTeX log with their source files.
- scripts/worked_numbers.py: example of a hand-number script with SymPy checks behind the report text.
- references/STYLE_BW.md: the drawing and text standard.
- references/project_example/CONTEXT_example.md and PLAN_example.md: the single source of truth and the plan with run
  table, verification matrix and the full status log of the reference project.
- references/prompts/runs/RUN01 to RUN37: every task prompt that was given to Codex or agy (RUN29 is the final review
  that ran on Codex at max effort and on agy Carbon High at the same time).
- references/prompts/resume/: every resume, fix and follow-up prompt.
