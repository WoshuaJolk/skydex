---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-deep-fields-detector-nonlinearity-curve-measurement
name: "Roman detector nonlinearity curve in deep fields 1049, 1062 and 1084: unsaturated photometric residual curvature vs Gaia-predicted fluxes, per detector and filter"
short_description: "Unsaturated Roman vs Gaia fluxes (1049/1062/1084): residual curvature per detector/filter; no counts-driven suppression"
claim: "Measurement only; no new source is claimed. Catalogue psf_flux values of UNSATURATED stars (saturation-flagged detections excluded, so the saturated regime measured by the brightflux series is out of scope) in deep-field programs 1049, 1062 and 1084 were matched to Gaia DR4 (positions propagated to 2026.75, separation at most 0.10 arcsec, Gaia-neighbour isolation beyond 2.5 arcsec) and aggregated to 31549 star-cells (one per source, program, filter and detector; 7256 unique Gaia sources). A per-(program,filter) Gaia calibration log10(psf_flux) = a + b*G + c*(BP-RP) + d*(BP-RP)^2 fitted only on faint-anchor cells (G at least 19.5) gives predicted magnitudes; the residual r = mag_obs - mag_pred is then measured against predicted magnitude per detector and filter. Pooled quadratic curvature q (fit domain predicted mag 17-21): in F062 it is consistent with zero (1049 F062: q=+0.0018 (scramble SD 0.0012), beta=+0.0051, A=-0.0082 mag, n=4288 star-cells; 1062 F062: q=+0.0085 (scramble SD 0.0088), beta=+0.0095, A=+0.0153 mag, n=1213 star-cells); in redder filters q is negative (1049 F158: q=-0.0406 (scramble SD 0.0042), beta=-0.0344, A=-0.1122 mag, n=3719 star-cells; 1062 F158: q=-0.0851 (scramble SD 0.0178), beta=-0.0623, A=-0.0804 mag, n=919 star-cells; 1084 F158: q=-0.0914 (scramble SD 0.0096), beta=-0.0850, A=-0.1199 mag, n=4862 star-cells). Under the frozen detection rule 26 of 97 measurable (program,filter,detector) cells are flagged, but the frozen controls show the flagged curvature is NOT a detector-counts nonlinearity: the same q appears inside the faint anchor itself (C8), it is carried by the blue/mid colour terciles while the reddest tercile is near zero (C3), and the F158 amplitude is similar at 60 s (1049), 307 s (1062) and 294/601 s (1084) exposure times (C9), whereas a counts-driven gain error must scale with accumulated charge. A labelled diagnostic (Amendment A4) extrapolates the faint-end linear relation to bright magnitudes: the bright-end excess (positive would mean flux suppression) is consistent with zero in 1049 F062 (-0.001 +/- 0.004 mag at predicted mag 18-19) and negative in the redder filters, so no bright-end flux-suppression nonlinearity is detected in the unsaturated regime; the measured curvature is residual Gaia-to-Roman SED-relation curvature. A planted curvature injected into the residuals is recovered in all 13 (program,filter) groups (13/13 pass the frozen band), and 200-permutation scrambles give the null distributions in the tables. This is distinct from the brightflux series (saturated total-flux recovery of G<13 stars from stamps), from muse_bfdeepfields (brighter-fatter PSF size vs flux, no Gaia reference), and from muse_zpconsist (per-detector colour zeropoints between Roman filters, whose frozen magnitude split is the only prior nonlinearity check and which states non-linearity beyond that split was not tested)."
claim_type: measurement
status: candidate
kind: detector-nonlinearity-curve-measurement
batch_count: 97
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutouts:
  - src: findings/assets/roman-deep-fields-detector-nonlinearity-curve-measurement/fig_binned.png
    label: "Median photometric residual r (observed minus Gaia-predicted magnitude) vs Gaia-predicted magnitude, pooled per (program, filter); bars are MAD-based standard errors. The 21-22 bin is excluded from the figure (sample truncation, in tables)."
  - src: findings/assets/roman-deep-fields-detector-nonlinearity-curve-measurement/fig_excess.png
    label: "A4 diagnostic: bright-end excess beyond the faint-end linear relation, per (program, filter) and bright bin. Positive would indicate flux suppression; values are zero or negative."
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-deep-fields-detector-nonlinearity-curve-measurement/fig_q.png
  figure_caption: "Pooled quadratic curvature q of the residual vs predicted magnitude per (program, filter) (fit domain predicted mag 17-21); bars are the 200-permutation scramble standard deviations. Negative q in redder filters is shown by the controls to be SED-relation curvature, not a counts nonlinearity."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI programs 1049, 1062 and 1084 (deep fields)
- Gaia DR4 cached box queries for the three footprints (read-only)
- Distinct from the brightflux saturated-flux-recovery series (saturated regime; this entry is unsaturated only)
- Distinct from muse_zpconsist (Roman-filter colour zeropoints; no Gaia fluxes, no curvature) and muse_bfdeepfields (PSF size vs flux)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1049, 1062 and 1084, public products via STScI MAST; on-disk slim Level-4 catalogue products and cached Gaia DR4 box queries read-only"
reproduce:
  command: "sh findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/run_all.sh"
  files:
  - path: findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/run_all.sh
    label: "Gated pipeline in order (load gate wait at 40, never start at 48, one worker)"
  - path: findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/gated_run.py
    label: "Load-gated launcher (nice -n 19 ionice -c3, single-threaded numeric environment)"
  - path: findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/00_audit.py
    label: "Counts and schema audit only, before the rules were frozen"
  - path: findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/01_build.py
    label: "Gaia propagation and matching to slim-catalogue detections; frozen sample cuts"
  - path: findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/02_measure.py
    label: "Faint-anchor Gaia calibration, curvature fits per detector/filter, controls C1-C9, planted test"
  - path: findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/02b_diag.py
    label: "Amendment A4 diagnostic: faint-linear bright-end excess with bootstrap, amplitude scramble"
  - path: findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/03_figs.py
    label: "The three figures in this entry"
  - path: findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/04_entry.py
    label: "This entry and the tables bundle, numbers read from the measured tables"
  - path: findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/RULES.md
    label: "Frozen rules with dated Amendments A1-A4, including the two discarded first runs"
  - path: findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/HANDOFF.md
    label: "Agent handover note for this measurement"
  - path: findings/code/roman-deep-fields-detector-nonlinearity-curve-measurement/tables.txt
    label: "Audit, build log, calibration, per-cell and pooled curvature, binned medians, controls, planted test, diagnostic, summaries and frozen rules"
  - path: findings/assets/roman-deep-fields-detector-nonlinearity-curve-measurement/fig_binned.png
    label: "Binned residual medians vs predicted magnitude per program and filter"
  - path: findings/assets/roman-deep-fields-detector-nonlinearity-curve-measurement/fig_q.png
    label: "Pooled curvature q per program/filter with scramble standard deviations"
  - path: findings/assets/roman-deep-fields-detector-nonlinearity-curve-measurement/fig_excess.png
    label: "Bright-end excess diagnostic (Amendment A4)"
  data_inputs: "On-disk slim Level-4 catalogue products (muse_binaries 1049 slim, muse_psfshape 1062 slim, muse_bfdeepfields 1084 slim; each kept AB 17.0-21.5 rows from the public bucket) and cached Gaia DR4 box queries (muse_gaia4xp), all read-only. No new downloads; no external queries."
summary_rows:
- label: "Sample"
  value: "31549 star-cells from 7256 Gaia sources (1049/1062/1084; unsaturated, S/N over 50, separation at most 0.10 arcsec, Gaia-isolated)"
  dim: "Median magnitude per (source, program, filter, detector); saturated detections excluded by the value-2 image flag"
- label: "F062 curvature"
  value: "1049 F062: q=+0.0018 (scramble SD 0.0012), beta=+0.0051, A=-0.0082 mag, n=4288 star-cells; 1062 F062: q=+0.0085 (scramble SD 0.0088), beta=+0.0095, A=+0.0153 mag, n=1213 star-cells"
  dim: "Pooled q with 200-permutation scramble standard deviations; consistent with zero"
- label: "Redder-filter curvature"
  value: "1049 F158: q=-0.0406 (scramble SD 0.0042), beta=-0.0344, A=-0.1122 mag, n=3719 star-cells; 1062 F158: q=-0.0851 (scramble SD 0.0178), beta=-0.0623, A=-0.0804 mag, n=919 star-cells; 1084 F158: q=-0.0914 (scramble SD 0.0096), beta=-0.0850, A=-0.1199 mag, n=4862 star-cells"
  dim: "Negative q and negative amplitude A (bright cells brighter than the faint-anchor prediction); controls attribute this to SED-relation curvature, not detector counts"
- label: "Bright-end suppression diagnostic"
  value: "1049 F062 excess at predicted mag 18-19 is -0.001 +/- 0.004 mag; redder filters are negative (see fig_excess)"
  dim: "Amendment A4 faint-linear extrapolation with bootstrap standard errors; positive would mean flux suppression"
- label: "Frozen-rule flags"
  value: "26 of 97 measurable (program,filter,detector) cells pass the frozen scramble, split-half and colour-cubic rule"
  dim: "Reported as residual-relation curvature flags, not detector-nonlinearity detections, per controls C3/C8/C9 in the tables"
---

## Evidence

Dedup first (2026-12-14, before freezing): a grep for nonlinearity over the project code, work and skydex trees finds only muse_zpconsist, whose frozen bright/faint magnitude split of per-detector colour offsets is its only nonlinearity check (its entry states non-linearity beyond that split was not tested). No flux-dependent gain curve product exists on disk. The brightflux series measures saturated total-flux recovery of very bright stars from Level-2 stamps; those stars are excluded here by construction (unsaturated detections only), and the saturated regime is explicitly out of scope. muse_bfdeepfields measures PSF size versus flux (brighter-fatter) with no Gaia reference and no photometric gain. Rules were frozen in the attached RULES.md before any residual was computed; Amendments A1-A4 are dated there with what had been seen, including two discarded first runs (a dependent-variable-truncated anchor, then a sample-truncation-driven faint-end parabola) whose summaries are retained in the tables bundle.

## Measured

- **Sample.** Slim Level-4 catalogues (AB 17.0-21.5 window) for 1049 (864 files), 1062 (432 files) and 1084 (918 files, built by the muse_bfdeepfields agent) matched to Gaia DR4 propagated to 2026.75. Detection cuts (frozen): S/N over 50, point-like, psf_flags zero, unsaturated (value-2 image flag clear; no OTHER_BAD_PIXEL cut, fraction reported in tables), neighbour beyond 1 arcsec, 20 px edge margin. Match hygiene follows the brightflux-series Amendment A2 pattern: separation at most 0.10 arcsec and no other Gaia source within 2.5 arcsec; separation sensitivity (0.05 arcsec primary-tight, and the loose 0.10-0.50 arcsec sample) is control C5. Aggregation gives 31549 star-cells.
- **Calibration.** Per (program,filter), log10(psf_flux) on G and BP-RP (quadratic) fitted only on faint-anchor cells (G at least 19.5, Amendment A1 regressor-side anchor) with 3x4-sigma clipping: 1049 F062: n_anchor=2329, RMS 0.100 mag; 1049 F158: n_anchor=2301, RMS 0.307 mag; 1062 F062: n_anchor=896, RMS 0.122 mag; 1062 F087: n_anchor=871, RMS 0.187 mag; 1062 F106: n_anchor=780, RMS 0.262 mag; 1062 F129: n_anchor=755, RMS 0.292 mag; 1062 F158: n_anchor=781, RMS 0.306 mag; 1062 F184: n_anchor=888, RMS 0.333 mag; 1084 F087: n_anchor=1833, RMS 0.180 mag; 1084 F106: n_anchor=2038, RMS 0.242 mag; 1084 F129: n_anchor=2167, RMS 0.280 mag; 1084 F158: n_anchor=4022, RMS 0.312 mag; 1084 F184: n_anchor=3711, RMS 0.324 mag. Anchor RMS in the redder filters (0.18-0.33 mag) is the honesty scale for the residual relation and is itself part of the result: the Gaia-to-Roman SED relation at the faint end already carries curvature (control C8).
- **Curvature.** Residual r versus predicted magnitude, quadratic fit per (program,filter,detector) and pooled with detector intercepts, fit domain predicted mag 17-21 (Amendment A2). F062: 1049 F062: q=+0.0018 (scramble SD 0.0012), beta=+0.0051, A=-0.0082 mag, n=4288 star-cells; 1062 F062: q=+0.0085 (scramble SD 0.0088), beta=+0.0095, A=+0.0153 mag, n=1213 star-cells. Redder filters: 1049 F158: q=-0.0406 (scramble SD 0.0042), beta=-0.0344, A=-0.1122 mag, n=3719 star-cells; 1062 F158: q=-0.0851 (scramble SD 0.0178), beta=-0.0623, A=-0.0804 mag, n=919 star-cells; 1084 F158: q=-0.0914 (scramble SD 0.0096), beta=-0.0850, A=-0.1199 mag, n=4862 star-cells. 26 of 97 measurable cells pass the frozen rule (scramble, split-half, cubic-colour); per-cell values, binned medians and scramble distributions are in the tables.
- **Why the flagged curvature is not detector nonlinearity.** (1) C8: the same q is fitted inside the faint anchor cells alone, at count levels where a detector gain nonlinearity must be negligible. (2) C3: colour terciles disagree — the reddest tercile q is near zero/positive while blue/mid terciles are negative — an SED-relation signature. (3) C9: F158 amplitudes at 60 s, 307 s and 294/601 s exposure times are similar (-0.11, -0.08, -0.12 mag); accumulated-charge nonlinearity must scale with exposure time. Accordingly the entry reports the curvature as a measurement of the residual Gaia-to-Roman relation with a limits statement for detector suppression, not as a detector-nonlinearity detection.
- **Bright-end suppression diagnostic (Amendment A4).** Linear faint-end (predicted mag 19-21) relation extrapolated brightward: excess at predicted mag 18-19 is -0.001 +/- 0.004 mag for 1049 F062 and negative in every redder group (figure and bright_excess_diag.csv in the bundle). Positive excess would mean bright fluxes are suppressed; none is detected. In F062 the cleanest limit is at the few-millimagnitude to ~0.02 mag level (1049) to ~0.08 mag (1062, 79 bright cells); in redder filters the SED-relation curvature (~0.1 mag) dominates any counts effect and no separation below that level is claimed.
- **Controls and planted test.** 200-permutation scrambles per cell/group (C1, binding null); star split-half by source-id bit 7 (C2); cubic-colour refit and colour terciles (C3); anchor sensitivity G at least 19.0 (C4); separation hygiene at 0.05 arcsec and the loose sample (C5, median separations by magnitude bin are flat at 0.006-0.014 arcsec — no bright-end centroid inflation); isolation dropped (C6). Planted test (C7): adding +0.08*((20-mag_pred)/3)^2 mag for predicted mag below 20 is recovered within the frozen band in 13/13 groups (planted.csv).

## Limits

Slim window AB 17.0-21.5 truncates both ends; nothing is claimed outside predicted mag 17-21 (the 21-22 bin shown in tables is truncation-affected and excluded from fits). Saturated stars are out of scope by construction. Gaia DR4 uses single mean fluxes: variability between the Gaia and Roman epochs contributes scatter, guarding against it only via the colour-tercile control. BP-RP is an empirical SED proxy; residual colour structure is the anchor RMS. Catalogue psf_flux is the Level-4 pipeline product: a pipeline flux-estimator bias versus brightness would be indistinguishable from detector gain in the F062 groups specifically, which is stated rather than hidden. No source is claimed, so no latent-image test applies; no external queries were made.
