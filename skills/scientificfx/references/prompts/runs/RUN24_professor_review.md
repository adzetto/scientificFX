# RUN 24, Independent review of the report as a strict professor

Run folder: runs/run24/ (write only REVIEW.md and any helper scripts there). Do NOT edit anything outside runs/run24.

Read report/main.pdf (extract the text with PyMuPDF using <conda_env>\python.exe;
render pages to PNG and look at them where layout matters) and the LaTeX sources in report/. Also read specs/CONTEXT.md and
the assignment summary in PLAN.md (section 1) for the grading criteria: cover items, introduction (objective, importance),
existing set up (description, working principle, schematic), proposed set up (detailed explanation, equipment and materials,
procedure, schematic drawing), comparison and discussion (accuracy, cost, safety, time, limitations), conclusion (evaluation,
feasibility, applicability), references (lecture notes, textbooks); lab report rubric: presentation 10, summary 10, purpose
and scope 10 (test, reason, soil description), procedure 10 (references, modifications), results 20, discussion 30
(accuracy, errors, limitations, significance, practical applications, recommendations, reasonableness), data and sample
calculations 10; poor English minus 25; appendix order data sheets then sample calculations; graphs need titles and labelled
curves.

Act as a strict, nitpicking soil mechanics professor and an experimental physicist at the same time. Produce
runs/run24/REVIEW.md with a numbered list of concrete findings, each with page number (PDF page), section, a quote of the
text, what is wrong, and the exact fix you propose. Check in particular:
1. numerical consistency: the same quantity quoted with different values in different places (test time, uncertainty,
   specific gravity results, gate values, specimen masses, temperatures, pressures, number of gates, figure numbers);
2. every equation: dimensions and units, signs, and that the numbers quoted after it follow from it (recompute them);
3. every figure and table is referenced in the text and its caption matches what the figure shows;
4. claims without support or citation, overstated claims, and anything that reads as measured although it is simulated;
5. English grammar and awkward sentences (the client style is deliberately plain: no lists, no bold, no dash characters;
   do not report those as problems, but do report real grammar errors);
6. anything a grading professor would deduct points for, missing items of the rubric, and the cover page items;
7. physics or soil mechanics errors.
Rank the findings by severity (major, minor, cosmetic). Be specific; do not give general advice. Finish with a short
overall assessment and an estimated grade against the rubric.
