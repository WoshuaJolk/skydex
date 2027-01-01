# muse_m13brightflux RULES - FROZEN 2026-12-13T21:47Z (kurn clock) BEFORE any flux ratio / outlier count
Amendments must be dated with reason; no threshold moves after seeing the count it changes.

Task (M13 1055 ONLY): Bright Gaia DR4 stars in the M13 footprint x Roman saturated
flux recovery vs radius (crowded core: radial strata frozen), aperture growth on
L2 stamps, frozen outlier gates. Headline UNKNOWN-OBJECTS table = flux-ratio
outliers that survive disposition + stamp checks; known cluster variables are
dispositioned and NOT re-claimed.
Folders ONLY: code/muse_m13brightflux/, work/muse_m13brightflux/,
skydex/muse_m13brightflux/. No git/PRs/publishing.
Gates (this brief, overrides older common gates): 1 worker; start a worker only
while 1-min load < 40, never start at >= 40 (hard never >= 48); check load before
each launch (gated_run.py adapted to <40); nice -n 19 ionice -c3;
OMP/OPENBLAS/MKL/NUMEXPR threads=1 in shell and os.environ before numpy.

## Dedup vs other brightflux agents (read on disk 2026-12-13 before freezing)
- muse_gaiadr4brightflux (Wave 13, running): G<13 only, programmes 1049/1062/1084
  only, filters F062/F106/F158/F184, 12 satbleed exposures, 401x401 px stamps with
  R=100 px aperture + bleed corridors, per-filter/per-detector recovery law.
  No 1055, no F146, no M13 core, no radial strata. Distinct field/filter/sample.
- Wave 14/15 brightflux siblings (gaiadr4lmcbright, kepbrightflux, bulgebrightflux):
  LMC/Kepler/bulge footprints by name; no muse_m13brightflux folder existed at
  launch. Ours is M13 1055 only per brief.
- muse_gaiadr4m13 (complete, read-only input): DR4 PM membership + DR4 variables +
  DR4-only x Roman 1055. No saturated-flux recovery, no G-vs-Roman flux ratio,
  no L2 aperture growth for bright stars. Its caches are reused read-only below.
- muse_satbleed (PR1093, 1049/1062/1084): bleed trail length/luminosity, explicitly
  no true-flux recovery. muse_psfhalo: unsaturated wings only. muse_m13wd:
  WD CMD locus. work/m13: F146 time-series variables (known-list source below).
Verdict: NOVEL as scoped (1055/F146 x bright DR4 flux recovery vs radial strata).

## Step-zero audit seen before freeze (aggregates only, 00_audit.py)
work/m13/results/startable.parquet date1: 255,009 rows; F146 mag quantiles
[0,.001,.01,.05,.5]=[12.66,14.68,16.71,18.61,22.17]. mag<17: 2,198 (all sat_frac>0);
mag<18: 4,993 (sat>0 frac 0.83, median sat_frac 1.0, nn median 0.95 arcsec).
Per radial stratum mag<18 counts: 0-2arcmin 2,764; 2-5: 1,223; 5-8: 340;
8-15: 343; 15-30: 227; 30-45: 96. Detector: wfi14 holds 3,961 of 4,993 mag<18
(cluster centre detector); all other dets <=156. Known-list flags among mag<18:
57 rows (any of k_Clement/k_VSX/k_GaiaDR3/k_SIMBAD non-empty). nn is
nn_distance in arcsec (imginj.py labels nn_min_arcsec on the same column).
sat_frac = fraction of exposures with image_flags bit1 (saturated) set for the
source in the L4 time-series build (code/m13/03_search.py).
No flux ratio, recovery median, or outlier count was computed before this freeze.

## Frozen samples
- Centre C=(250.4218,+36.4599). Radial strata (arcmin), frozen:
  [0-2, 2-5, 5-8, 8-15, 15-30, 30-45].
- Roman parent: startable date==1 (2026-11-04 staring F146, exptime ~66 s).
  Columns used: ra/dec/mag/med_psf/med_ap02/med_ap04/m_f146/e_f146/nn/sat_frac/
  qual/is_ext/both_dates/det/sid/x/y, known flags k_Clement/k_VSX/k_GaiaDR3/
  k_SIMBAD/k_ATNF and ksep_*.
- DR4 join (read-only reuse): work/muse_gaiadr4m13/results/roman_dr4_matched.parquet
  (255,009 date1 rows; roman_idx aligns to startable date1 order - asserted in
  code by ra/dec/sid agreement before use). Primary match only:
  dr4_matched03==True (0.3 arcsec, DR4 propagated 2017.5->2026.85 in that work),
  dr4_ambig==False.
- BRIGHT parent P: primary DR4 match, dr4_phot_g_mean_mag <= 17.0, finite
  dr4_bp_rp, finite m_f146, med_psf>0, not is_ext. (G<=17 is the bright sample;
  G<13 very-bright stars are a small subset reported in G bins, not the sample.)
- SATURATED subgroup: sat_frac > 0.5 (within P and within controls analysis).
- CONTROL pool C (for the Gaia->Roman F146 prediction fit): primary DR4 match,
  17.0 < G <= 20.0, finite bp_rp, sat_frac==0, qual==True, not is_ext,
  nn >= 2.0 arcsec, r_arcmin >= 8, Roman mag 18.0-21.0, no known flag
  (all k_* empty), dr4matched sep_known>2 and sep_simbadfield>2 where present,
  dr4_is_vari==False, finite m_f146.
- Fit (procedure frozen, coefficients from C only): y=m_f146;
  predictors [1, G, bp_rp]; OLS; clip |resid|>3*MADsigma once; refit OLS.
  sigma_ctrl = 1.4826*MAD(residuals of C under final fit), in mag.
  F_pred(nJy) = 10**((31.4-m_pred)/2.5). Extrapolation to G<=17 is labelled.

## Catalogue flux ratios + frozen outlier gate (catalogue stage)
For every row of P: dm = m_f146 - m_pred; R_cat = 10**(-0.4*dm);
also dm_psf = mag - m_pred_psf where m_pred_psf uses the SAME fit form refit on C
with y=mag (secondary, reported).
OUTLIER (frozen): |dm| > max(0.30 mag, 5*sigma_ctrl) AND e_f146 < 0.05.
Direction: dm>0 = Roman fainter than Gaia prediction (under-recovery side);
dm<0 = Roman brighter (over-recovery / variability side). Rank by |dm|/sigma_ctrl.
Per radial stratum report for P: N, N(sat_frac>0.5), median R_cat, median dm,
MAD scatter of dm, N/low/high outliers, and the same medians split sat vs unsat.
Per G bin [<14,14-15,15-16,16-17] likewise (pooled radii). Recovery-vs-radius
headline = stratum table (all P, then nn>=1.5 subset as crowding-clean view).
Positivity/known control: bright known-variable rows of P (any k_* non-empty)
are counted and their outlier fraction reported BEFORE any unknown claim.

## Controls (frozen)
1. Control-pool self-check: outlier-gate false rate inside C per stratum
   (C restricted r>=8 by construction; also evaluated on a C-like sample at all
   radii with the same cuts except r, labelled secondary).
2. Permutation: shuffle (G,bp_rp) pairs among P within each radial stratum
   (rng seed 13, 20 permutations), recompute m_pred/dm/outliers with the fixed fit;
   report real vs permuted outlier counts.
3. Catalogue injection: 200 C rows (rng 13), shift m_f146 by +0.5 and -0.5 mag
   (100 each), run the gate; recovery = fraction flagged. Pipeline-level only.
4. Shifted stamps (pixel stage): aperture sum at (+31,+31) px offset centre.

## L2 stamps + aperture growth (frozen estimator)
Stamp sets (defined by the frozen rules above, deterministic):
 (S1) Stratified bright sample: per radial stratum, P sorted by G asc then sid asc,
      nn>=1.5 arcsec, take up to 10 per stratum (core may yield fewer; stated).
 (S2) Catalogue outliers: OUTLIER rows sorted by |dm|/sigma_ctrl desc, nn>=1.5,
      up to 30. (Outliers with nn<1.5 are tabulated as crowding-rejected, no stamp.)
 (S3) Stamp controls: from C, sorted by sid asc, nn>=2.5, take up to 36 pooled.
Exposures: date1 F146 staring set per detector from work/m13/lc/<det>_d1_exposures.csv;
5 exposures per (det) at indices [0, ne//4, ne//2, 3ne//4, ne-1]. Pixel predictions
via the affine star_xy method (code/m13/lcsearch.py, copied logic read-only).
Cutout half=16 px (33x33). Centre = predicted subpixel position.
Background: median of pixels with 10<=r<15 px and finite data (per exposure).
Apertures (circular, subpixel-supersampled weights): R=[1.5,3,5,8] px.
F(R) = sum((data-bkg)*w)*njy_per_pix over finite pixels; NaN pixels contribute 0
and nan_frac(R) is recorded (saturated-core NaN loss is part of the measurement).
Saturation: n DQ SATURATED (bit 1) pixels within R=3 and within R=8; peak finite.
Per target: median over exposures of F(R) for each R (exposures with nan_frac(8)>0.5
dropped, counted). Growth ratios F5/F3, F8/F3 from the medians.
Aperture correction: Acorr = median over S3 controls of (F8_med/F_pred);
stamp recovery R_stamp = (F8_med/F_pred)/Acorr.
STAMP OUTLIER (frozen): log10(R_stamp) outside +/-log10(1.33) i.e. R_stamp<0.75
or >1.33, using at least 3 usable exposures.
Shifted control: F8 at centre+(31,31) px offset in the same stamp geometry
(extended fetch half=16 about the shifted centre is NOT used; shifted sum uses
pixels of the 33x33 cutout within R=8 of (+11,+11) px from centre - stated).

## UNKNOWN-OBJECTS headline table (frozen construction)
Union, one row per Roman source, of:
 (a) catalogue OUTLIERs that are stamp outliers (same sign of log ratio), and
 (b) stamp outliers from S1 whose catalogue dm was NOT an outlier (stamp-only).
Then disposition gates, in order, ALL recorded per row:
 - KNOWN: any k_* non-empty OR sep_known<=2 OR sep_simbadfield<=2 OR
   (dr4_is_vari and a period table present) -> dispositioned-known, NOT unknown.
   Known cluster variables specifically listed with their k_* name/type.
 - CROWD: nn<1.5 (no stamp by construction), is_ext, dr4_ambig -> rejected.
 - DR4 vari flag without period table -> labelled vari-flag-only, not claimed.
Remaining rows = UNKNOWN-OBJECTS (candidates for follow-up, not confirmed new
objects; a saturated star whose large-aperture stamp recovers to ~1 is NOT unknown).
Every row: ra/dec, det/sid, r_arcmin+stratum, nn, sat_frac, both_dates, G, bp_rp,
dr4_pm_verdict, dr4_is_vari/period/class, m_f146, m_pred, dm, R_cat, stamp
F1.5/F3/F5/F8 medians, growth ratios, R_stamp, n_exp saturated pix, known sep/name.

## Known-object / external checks (frozen)
On-disk: startable k_* + ksep_*, dr4matched sep_known/sep_simbadfield/sep_dr3vari,
known_all.csv (work/m13/ext). Fresh SIMBAD TAP cones (2 arcsec) for UNKNOWN rows
cap 20 ranked by |log10 R_stamp| desc, with a canary on a known field star from
simbad_field_0p75deg.csv on the same path; failure = not checked with reason.
Skydex: code/skydex/match.py --csv on the unknowns table (index as found on disk,
no rebuild; index state recorded). TNS: not applicable (stellar flux outliers),
stated. Latent/persistence: sources are known bright DR4 stars measured in their
own exposures (not new single-date faint sources); predecessor-pixel state is
recorded from sat_frac/nn but a numeric latent test is NOT claimed (stated).

## Figures (frozen list, viewed before claims)
fig_recovery_strata.png (median R_cat and R_stamp vs radial stratum, sat/unsat),
fig_dm_G.png (dm vs G coloured by stratum, gate lines, known vars marked),
fig_growth.png (median F(R)/F_pred growth: S1 bright, S3 controls, unknowns),
fig_stamps.png (montage of UNKNOWN + brightest S1 stamps, log stretch).
All PNG <=150 KB each; viewed (rendered and inspected) before drafting.

## Draft / staging (frozen)
Own skydex/muse_m13brightflux/roman-m13-bright-saturated-flux-recovery/ entry.
Credit EXACTLY: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".
claim:/reproduce: complete blocks naming ALL staged files.
Stage limits <=95 files, <4 MB total, <=500 KB/file, <=150 KB/image; staging
script fails if exceeded. Planted-bad-file test in a scratch dry run (leftover
local-path grep as if-then-exit). Offline validator exit 0 required.

## Amendment A1 2026-12-13T21:55Z (sample-construction fix; no gate-formula change)
The first catalogue run was DISCARDED as a construction error, before any revised
ratio was used: its cuts gave P n=47 and C n=8. Stepwise diagnosis (00b_diag.py,
counts only) showed: (i) L4 is_extended==True for 97.7% of matched03 G<=17 stars
(saturated stars are catalogue-classified extended), so "not is_ext" removed the
saturated sample it meant to keep (cf. muse_gaiadr4brightflux RULES, same lesson);
(ii) nn>=2.0 arcsec is above the 90th percentile of nn in the G17-20 unsaturated
pool (median 0.93, 90th pct 1.96), collapsing C to 8 rows.
Fix (cuts only, gate formula max(0.30,5*sigma_ctrl) unchanged): is_ext removed
from P and C cuts (recorded as a column; for UNKNOWNs it is a disposition note,
not a rejection, when sat_frac>0.5 - stamp morphology is the check instead);
C nn cut 2.0 -> 1.0 arcsec (nn>=2 subset scatter reported as secondary).
Revised construction counts (matched03 & G<=17): 2,642; finite m_f146+bp_rp:
~1,965 across all six strata. The discarded run ratios are not used anywhere.
