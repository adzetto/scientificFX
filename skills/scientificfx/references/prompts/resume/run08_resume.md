You were interrupted by an API usage limit. Continue RUN 08 exactly where you stopped (re-read specs/RUN08_digital_twin_core.md,
specs/CONTEXT.md and specs/STYLE_BW.md only if you need to). The usage quota is tight: work efficiently, avoid repeating
work that already exists in core/ and runs/run08/, and prioritise finishing the deliverables.

Reviewer note (from the project lead, after inspecting runs/run08/data/mc_sessions.npz):
- Gs_n_cal (molar route, calibrated) = 2.69995 ± 0.00154 — excellent.
- Gs_v_cal (piston route, calibrated) = 2.70203 ± 0.01109 — far too noisy; sigma_V_v ≈ 0.079 cm³ per run, about 25× the
  white-noise Cramér–Rao estimate (σ_P ≈ 0.95 Pa at 10 Hz, ΔP_rms ≈ 220 Pa, N = 6300 ⇒ σ(V̂) ≈ 0.003 cm³).
- kappa_v_hat has mean 1.014 although input κ_v has mean 1.000 ⇒ a systematic −1.4 % bias in the piston-route volume.
- consistency_index_pct has mean 1.39 % (QA limit 0.5 %).
Find the root cause before making figures. Candidates to test one by one with small targeted experiments (noise-free runs,
piston-only and MFC-only excitation, τ_th → 0, perfect temperature): time alignment between P̃ and ΔV_p after decimation
(block-average delay, FIR delay), sign/convention of ΔV_p in plant vs regressor, the fade-in, the product regressor
P̃·ΔV_p, leakage of unmodelled PRBS-driven dynamics (MFC lag τ_MFC = 0.5 s, thermal relaxation at PRBS edges) into θ₁
through regressor correlation, numerical conditioning/normalisation of RLS, and the random-walk component of the noise
in I_k. Report the diagnosis with evidence (a small table of experiments in REPORT.md). Then fix it in core/ — either in
the estimator (e.g. correct alignment, include the MFC lag in the regressor by filtering the read-back, or estimate with
instrumental variables / pre-filtering) or, if it is physical, by a justified design change (e.g. larger piston amplitude
within the ±0.5 cm³ stroke budget, or sequential piston-only and PRBS-only segments) — and re-run the Monte Carlo. Keep
both routes, and state clearly which route the design should report as primary based on the evidence.

Then finish everything in RUN08: core tests (pytest), figures F36–F40 in strict black and white, results.json with the
JOB1 §11 keys, and REPORT.md with captions and the verification table.
