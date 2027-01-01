# HANDOFF — muse_eclipticnonlin (ecliptic 1020/1083 unsaturated nonlinearity curvature)

Task: Unsaturated nonlinearity curvature, ecliptic fields 1020/1083 ONLY, per
exposure-time class never pooled (1020: 120s + 307s; 1083: 294s). Frozen RULES,
permutation controls, colour-split caveat, planted validation, pixel subset.
Measurement entry. Own folders only: code/muse_eclipticnonlin/,
work/muse_eclipticnonlin/, skydex/muse_eclipticnonlin/. No git/PRs by this
agent. All compute on kurn: 1 worker, gated (wait while 1-min load >= 40,
never start >= 48), nice/ionice, threads=1 before numpy. Gate never tripped
(loads during run ~14-17).
Credit EXACTLY as briefed: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by
Muse Ember 1.1 (AI agent) on the public products".

## Dedup (done before freeze)
nonlindeep = deep fields 1049/1062/1084; kepnonlin = Kepler 1087 F146;
bulgenonlin = bulge 1054 (all published/local-complete, wave-32 siblings).
muse_eclipticbrightflux = saturated G<13 stamp recovery in 1020/1083
(disjoint regime/sample). muse_eclipticbf = brighter-fatter PSF size
(no Gaia reference). Novelty PASS at freeze (RULES.md).

## Frozen rules and amendments (RULES.md, frozen 2026-12-14 before any residual)
- A1 (retrieval reorder only): fresh ESA Gaia cones unavailable (HTTP 200
  "Temporarily unavailable" HTML, Sirius control could not parse; raw test
  logged). Primary pool = cached muse_gaiadr4ecliptic DR4 cone unions
  (dr4_s1020_p*.csv, dr4_1083_303stare.csv, dr4_1083_orion_irvar.csv),
  bp_rp = BP-RP derived. Thresholds unchanged. Fresh queries attempted and
  logged in the audit (NOT CHECKED when HTML).
- A2 (interpretation labelling after first full run; frozen flags unchanged):
  1020-307s-F062 provisional (degraded anchor RMS 0.265 mag, 751/5103
  clipped); 1083 F213/F146/F106/F158 calibration-broken/sparse, q tabulated
  but not interpreted. See RULES.md.

## Results (verified in summary_numbers.txt / calibration.csv / planted.csv / pixel_summary.csv)
Sample: 202,494 primary detections; 165,653 star-cells; 44,347 unique Gaia
sources. 271 measurable (prog,tclass,filt,det) cells; 51 pass the frozen
scramble+split-half+cubic rule; 22 also pass the colour-split caveat
(16 in 1020-307s-F062, 5 in 1083-F062, 1 in 1020-307s-F129).
- 1020-120s: F062 q=+0.0010 (A=-0.006 mag, consistent zero); redder filters
  q=-0.013..-0.032, A=-0.039..-0.137 mag, but anchor-only q is the same size
  (caveat fails, 0 attributed) — SED-relation curvature, as in nonlindeep.
- 1020-307s: F062 q=+0.174, A=+0.630 mag (bins mp[17,18) +1.31 n=15,
  mp[18,19) +0.61 n=491, flat mp>=19); absent at 120s same filter, hence
  counts-consistent, BUT anchor degraded (RMS 0.265 vs 0.085 mag at 120s,
  A2 provisional label). Other 307s filters: q=-0.030..+0.058, A negative
  except F062/F087; caveat mostly fails.
- 1083-294s: F062 q=+0.038, A=+0.024 mag (5 attributed cells, anchor RMS
  0.133); F106/F146/F158/F213: 2/0/3/0 measurable cells — F213 calibration
  broken (RMS 0.538, b_G=-0.237, faint bins -0.97/-3.65 mag), q not
  interpreted (A2).
- Anchor RMS per group in calibration.csv (F062 groups cleanest:
  0.085/0.133/0.265 mag; redder 0.18-0.36 mag).
- Controls: C1 scrambles (200/cell) in tables; C2 split-half, C3 cubic +
  terciles, C4 anchor G>=19.0, C5 sep 0.05/loose, C6 no-isolation,
  C8 anchor self-null, C9 exptime side-by-side — all in controls.csv.
- Planted C7 PASS: 19/19 (prog,tclass,filt) groups in frozen band,
  zero plant exact (planted.csv).
- D1 diagnostic: bright excesses per class in bright_excess_diag.csv
  (120s redder filters negative -0.03..-0.13 mag = no suppression;
  307s-F062 [18,19) +0.369 +/- 0.138 mag on the degraded anchor).
- Pixel P1: per class first F158 exposure, dets 1/9/18: 36/36 pass in each
  class (108/108), median aper8/psf 0.970 (120s) / 1.104 (307s) / 0.985
  (1083), 0 sat-DQ, 0 errors. Validates catalogue scale on F158 subset;
  does not test F062-307s peaks (stated in entry).
- UNKNOWN-OBJECTS headline: 0 (measurement; no object claimed).

## Figures
fig_binned (per-class binned medians), fig_q (pooled q viewer figure),
fig_excess (D1), fig_pixel (aper ratios) in the entry dir, all <=150 KB
(73-109 KB per run log). Viewed by the agent after scp to the Mac reader
(recorded at staging below); coordinator views independently.

## Staging / validator (scratch dry run on kurn, scratch deleted after)
- Clean stage: 17 files, 738,218 bytes (<=95 / <4 MB / <=500 KB per file /
  <=150 KB per image enforced by stage script); short_description 102 chars.
- Planted bad-file proof: a planted bad local path appended to the source
  tables.txt -> stage script FAILED rc=1 at the if-grep leftover-path test;
  source restored, clean restage rc=0. Record: planted_bad_test.txt.
  (One earlier sequencing attempt overwrote the staged copy before the grep
  and proved nothing; discarded and replaced by this source-planted proof.)
- One YAML hard failure was found by the validator on first run (unquoted
  colon in an identifiers line) and fixed in 05_entry.py (quoting only).
- Offline validator (scripts/check_finding.py --offline, run inside the
  scratch checkout): exit 0. Internal dedup CLEAR vs 976 findings, viewer
  schema CLEAR, code/calculations CLEAR (16 files, 687 KB); external
  SKIPPED (offline). Log: work/muse_eclipticnonlin/validator.log.
- Figures viewed by the agent (scp'd PNGs): fig_binned, fig_q, fig_excess,
  fig_pixel all legible; edge labels in fig_q/fig_excess given clip_on=False
  and figures regenerated + entry rebuilt before staging.
- Entry staged LOCALLY only under
  skydex/muse_eclipticnonlin/roman-ecliptic-1020-1083-unsaturated-nonlinearity-curvature-measurement/.
  No git/PR by this agent (coordinator decides; wave-12 rule).

## Not checked / limits
- Fresh Gaia cones NOT CHECKED (ESA outage; cached unions used, A1).
  If ESA recovers, rerun 00_audit fresh path for a superset pool.
- 1083 redder filters sparse/broken under cached pool (A2) — not a null,
  an insufficient-coverage statement.
- Pixel subset is F158-only per class; F062-307s bright peaks untested
  at pixel level beyond the catalogue flag cuts.
- Selected-exposure subset only (<=10 per group), slim window 17.0-21.5,
  fit domain mp[17,21); saturated regime out of scope (eclipticbrightflux).
- Pipeline (L4) estimator bias vs brightness indistinguishable from gain.
- Latent test inapplicable (no source claimed), stated in entry.

## Run / reproduce
code/muse_eclipticnonlin/run_all.sh (gated): 00_audit -> 01_build ->
02_measure -> 03_diag_pixels -> 04_figs -> 05_entry. Log:
work/muse_eclipticnonlin/run_all.log. Process faults (all mine, logged):
first audit run stopped on ESA HTML (no Gaia rows trusted; became A1),
00b_test.py raw-response diagnostic retained in code folder (not staged).
