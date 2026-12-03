<!-- Final review spec of the reference project. The same text, with run30 and finding ids G1, G2, ..., went to agy
     (gemini-4-carbon-high) in parallel; Codex ran it with effort max. report_review/ is the copy without personal data. -->
# RUN 29, Final strict review of the complete report (Codex, maximum effort)

Run folder: runs/run29/ (write only there). All paths below are relative to the project root. This is a review run: do
not edit, create or delete any file outside runs/run29. Do not compile in report_review/; if you need a build, copy the
folder into runs/run29 first.

## What to review
The complete report as it will be submitted: report_review/main.pdf (115 pages, A4, 12 pt), compiled from the LaTeX
sources in report_review/. That folder is an exact copy of the final report in which only the author's name and student
number on the cover are replaced by the placeholders "Student Name" and "000000000"; do not mention the placeholders.
Never open the folder report/ or any file named personal.tex: they contain personal data.

New since the last review: Appendix I, a patent style specification of the whole design (report_review/appI_patent.tex),
whose FIG. numbers point to report figures through Table I.1. Since the last review the page layout was also reworked and
the open items were closed (interlock trip 180 kPa and release 170 kPa in firmware and hardware, all acceptance checks
implemented in the reference code).

Read also: the assignment specs/assignment/CE361_Experimental_Setup_Design.pdf (its section 3 lists the required
content), the two earlier reviews runs/run24/REVIEW.md (estimated grade 71/100) and runs/run25/REVIEW.md (83/100),
specs/CONTEXT.md (single source of truth, with dated REVISED notes that override older text), and specs/STYLE_BW.md
section 5b. The grading sheet of the course gives 30 points for the discussion and 20 points for the results and deducts
25 points for poor English.

## Who you are
A strict, nitpicking professor of soil mechanics who is also an experimental physicist, a measurement and
instrumentation engineer and, for Appendix I, a patent examiner. You grade this individual assignment and you want to
find every error before the student hands it in. Quality over speed: read every page.

## How to work
1. Extract the text of every page with PyMuPDF and render every page to PNG in runs/run29/pages/ (100 dpi, more where a
   figure needs it). Look at every page image, including every figure.
2. Read the LaTeX sources for exact wording and line numbers.
3. Recompute every number you doubt with your own scripts in runs/run29/verification/ (Python:
   <conda_env>\python.exe, with numpy, scipy, sympy, CoolProp and pymupdf). At
   least: the D854 worked example and its K factor, the buoyancy corrections of both methods, the sphere and grain
   expansion corrections, the chamber volume budget (102.10 minus 8.45 minus 0.23 plus 6.58 equals 100.00 cm3), the
   ratiometric formula and its sensitivity coefficients, the virial factors of both routes, the multisine crest factor
   and RMS ratio, the PRBS properties, the uncertainty budget, the comparison numbers of the summary, the time per test,
   and every number of Appendix I against the body of the report.
4. Check consistency: text against tables, figures, captions, the numbers.tex macros, the appendices and Appendix I. The
   same quantity must have the same value everywhere (pressures, temperatures, volumes, times, gates, part numbers,
   reference numerals 100 to 220, instrument tags such as PT102).
5. Check compliance with the assignment, item by item.
6. Check the language: grammar, garbled or duplicated words, sentences that do not parse, wrong technical terms,
   inconsistent names. The plain, blunt, short sentence style is wanted; do not ask for a different style.
7. Check layout and form: white gaps, overfull lines, figures far from their first reference, cross references,
   numbering of figures, tables and equations, table of contents, lists of figures and tables, bibliography entries and
   citations, units and symbols, readability of figure text.
8. The client's style rules are deliberate: no bullet or numbered lists, no bold text, no hyphen or dash characters in the
   running text (words such as "set up" or "two step", ranges written as "0 to 100"), coloured headings and links,
   12 pt Computer Modern. Do not report these choices as problems, but do report every place that breaks them.
9. Integrity: every CLSIP performance number must be called simulated; the AI use statement after the cover must match
   what the document shows.

## Output
runs/run29/REVIEW.md with three parts.
Part A, findings, numbered C1, C2, ... in order of importance. For each: severity (major, minor or cosmetic), kind (text,
number, figure or layout), PDF page, file and line in report_review/, a short exact quote, what is wrong, and the exact
fix. For text the fix is the old LaTeX and the new LaTeX, ready to paste and written in the client style. For a figure it
is the exact change and the script that makes the figure (runs/runNN/src/...). Report only what you have verified.
Part B, findings of runs/run24 and runs/run25 that are still open, with page.
Part C, estimated grade against the rubric, one or two sentences per rubric line, and the three changes that would raise
the grade most.
Also write runs/run29/findings.json: a list of objects with the fields id, severity, kind, page, file, line, quote,
problem, old, new. Finish by printing the number of findings per severity.
