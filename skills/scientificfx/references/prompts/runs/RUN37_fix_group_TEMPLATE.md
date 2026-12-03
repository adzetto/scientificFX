<!-- Fix wave 1 template of the reference project; runs 37 to 41 used it with different NN and file lists. Wave 2 (RUN42 to 46) asked the same owners to apply the CROSS_REQUESTS of the others. -->
# RUN 37, Fix the verified findings of the final reviews, group 37

Run folder: runs/run37/. Several workers fix different files at the same time; obey the ownership rules strictly.

## What you own
You may edit ONLY these files in report_review/ : sec3_proposed.tex.
Never edit any other file in report_review/, never open report/ or personal.tex, never touch figures/ or any other run
folder. report_review/ is shared by all workers, so make small atomic edits (read the file again right before editing).
If a fix needs a change in a file you do not own, do not edit it: write the exact request (file, old text, new text, reason)
to runs/run37/CROSS_REQUESTS.md. If a finding is about a figure (drawing, plot, label inside a figure), do not edit any
figure or script: write the exact change (figure file stem, script path in runs/runMM/src, what to change, new numbers) to
runs/run37/FIGURE_REQUESTS.md, and fix only the caption or the text around it in your own file.

## Input
runs/run37/assigned_findings.json: the findings of six independent reviews (runs 30, 32 to 36) that fall in your files.
Some are duplicates, some can be wrong. The full reviews are in runs/run30 and runs/run32 to run36 (REVIEW.md).
Also read specs/CONTEXT.md (its dated REVISED notes override older text), specs/STYLE_BW.md section 5b, and
specs/assignment/CE361_Experimental_Setup_Design.pdf.

## How to work
1. For each finding: re-verify it yourself first (recompute the number with your own script in runs/run37/verification/,
   read the source line, look at the page). Python: <conda_env>\python.exe.
2. If right, fix it exactly and make every other place in YOUR files that states the same quantity agree (grep). If wrong,
   duplicate or not worth changing, say why in REPORT.md and leave the text alone. Never invent a number: every new number
   must come from your own calculation or from CONTEXT.md. Where two reviews disagree, decide by recomputation.
3. Client style rules stay: no bullet or numbered lists, no bold, no hyphen or dash characters in running text (write
   "set up", "two step", ranges as "0 to 100"), plain blunt short sentences, 12 pt Computer Modern, no \clearpage or
   \vspace tricks to hide white space.
4. To compile, copy the whole folder report_review/ to runs/run37/build/ (fresh copy each time) and run pdflatex three
   times there. Never compile inside report_review/. Check: no undefined references and no overfull box above 3 pt.
   The style checker reads a folder next to the verification folder: python verification/style_check.py report_review
   (it only reads). Other workers edit other files at the same time, so a transient error in a file you do not own is
   not yours; compile again later.
5. Work through all findings, majors first. Do not stop early.

## Output
runs/run37/REPORT.md: one line per finding id (with its source run): fixed, partly fixed, rejected or moved to
CROSS_REQUESTS or FIGURE_REQUESTS, with files and lines changed and the check you ran. Print the counts at the end.
