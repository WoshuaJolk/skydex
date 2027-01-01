# HANDOFF — muse_nonlindeep (detector nonlinearity curve, deep fields)
Updated 2026-12-14 (kurn). Agent: muse_nonlindeep, Muse Ember 1.1 (AI agent). kurn only, 1 worker, gates wait>=40 never>=48, nice/ionice, threads=1. No git/PRs.

## Status: COMPLETE draft, validator exit 0 (offline), awaiting coordinator review
- Entry: skydex/muse_nonlindeep/roman-deep-fields-detector-nonlinearity-curve-measurement/ (claim:/reproduce: complete, viewer figure, images.figure = fig_q.png, batch_count 97 measurable cells, short_description 119 chars). Stage: skydex/muse_nonlindeep/stage_muse_nonlindeep.sh -> 15 files, 487582 bytes (limits 95 files / 4 MB / 500 KB / 150 KB per image all pass; enforced in script).
- Offline validator on scratch stage: exit 0, all CLEAR (dedup CLEAR vs 976 findings, viewer schema CLEAR, code CLEAR 14 files). Log: work/muse_nonlindeep/validator.log. Planted-bad-file test: PLANTED_TEST_TRIPPED (planted_bad_test.txt), then restaged clean.
- Figures viewed by agent (fig_binned, fig_q, fig_excess; all <=150 KB). Scratch repo copy deleted after validation.

## Method (frozen RULES.md 2026-12-14 10:20 UTC, Amendments A1-A4 appended)
Unsaturated slim-catalogue detections (1049/1062/1084) matched to Gaia DR4 (sep<=0.10", isolation >2.5"), aggregated to 31549 star-cells / 7256 sources. Faint-anchor (G>=19.5) per-(prog,filt) Gaia calibration; residual r vs predicted mag; quadratic q per (prog,filt,det) + pooled, domain mp[17,21]. Controls C1 scramble(200), C2 split-half, C3 colour cubic/terciles, C4 anchor sensitivity, C5 separation hygiene (A2-style), C6 isolation, C7 planted (13/13 groups recovered), C8 anchor self-null, C9 exptime. Dedup at freeze: no nonlinearity-curve product on disk (zpconsist split only); brightflux = saturated loss (out of scope here); bfdeepfields = brighter-fatter (distinct).

## Headline results (final A2 run)
- F062 pooled q = +0.0018 (1049) / +0.0085 (1062), scramble-consistent with zero; amplitudes -0.008/+0.015 mag.
- Redder filters pooled q = -0.04..-0.09; 26/97 measurable cells pass frozen rule, BUT C8 (same q inside faint anchor), C3 (reddest tercile ~0) and C9 (F158 A similar at 60/307/294-601 s) attribute it to Gaia-to-Roman SED-relation curvature, not detector counts. Entry reports flags as relation-curvature flags, NOT nonlinearity detections.
- A4 diagnostic: bright-end excess (positive = suppression) ~0 in 1049 F062 (-0.001+/-0.004 mag at mp18-19), negative in red filters: NO bright-end flux-suppression nonlinearity detected in unsaturated regime; F062 limits few-mmag (1049) to ~0.02-0.08 mag (1062).
- Discarded runs A1 (mag_obs anchor truncation) and A2-first (faint truncation) retained as summary_v1_discarded.txt / summary_A1_discarded.txt; see RULES Amendments.

## Files
- code/muse_nonlindeep/: 00_audit.py 01_build.py 02_measure.py 02b_diag.py 03_figs.py 04_entry.py gated_run.py run_all.sh
- work/muse_nonlindeep/: RULES.md HANDOFF.md audit.txt build_log.txt detections_matched.parquet star_cells_primary.parquet calibration.csv curvature_per_cell.csv curvature_pooled.csv binned_medians.csv controls.csv planted.csv bright_excess_diag.csv summary_numbers.txt discarded summaries, staging_log.txt planted_bad_test.txt validator.log
- skydex/muse_nonlindeep/: stage_muse_nonlindeep.sh + entry dir (md, tables.txt, 3 figs)

## Not checked / limits
Saturated regime out of scope (brightflux covers it); slim window 17.0-21.5 only; Gaia mean-flux variability scatter; catalogue psf_flux pipeline bias indistinguishable from gain in F062 (stated in entry); no latent test (no source claimed); no external queries.
