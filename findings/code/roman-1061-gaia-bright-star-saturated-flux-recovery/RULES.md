# muse_1061brightflux RULES - frozen 2026-12-13, BEFORE any L2 pixel flux measurement
(after bucket audit, WCS-sample header audit, and Gaia cone count audit only; no Roman
flux, growth curve, saturation count, or recovered/predicted ratio for any star had been
computed when frozen)

Task: Bright Gaia DR4 stars (G<13) in Roman program 1061: measure saturated-flux
recovery from public L2 cal images by aperture growth (circular wings + column/row
bleed rectangles) in each imaging filter present on disk (F062, F106, F146, F158,
F213), compare with a Gaia-predicted Roman flux per filter calibrated on unsaturated
controls, fit the recovery "measurement law" (recovered/predicted vs predicted flux,
per filter, with per-detector splits), and list as headline UNKNOWN only stars that
pass every frozen outlier gate below. The law, not any single star, is the deliverable.

Dedup: gaiadr4brightflux (deep, all programs) is another agent's scope - this agent is
1061 only, five filters, per-filter/per-detector law. muse_1026brightflux is program
1026 F146 single-exposure method precedent (growthlib/calcut patterns reused with
provenance noted in code); muse_1061varnative is time-series variability in 1061
(mag 18-25 seeds, no bright/saturated stars) - disjoint observable. No 1061 bright-star
saturated-recovery search found on disk 2026-12-13 (grep brightflux folders).

Machine: host as spawned; folders code/muse_1061brightflux/, work/muse_1061brightflux/,
skydex/muse_1061brightflux/. 1 computing worker; start only while 1-min load <40,
NEVER >=48 (rechecked before every launch in run_all.sh); nice -n 19 (ionice -c3 where
available); thread vars=1 in os.environ before numpy AND in shell. No git/PRs/
submissions. Generic UA sky-1061brightflux/1.0, sequential external queries (1/host).
L2 pixel reads: HTTP range reads only (calcut pattern), nothing retained except small
cutout stamps for bright stars. Raw L4 cats deleted after extraction; compact extracted
tables retained as caches.

House credit EXACTLY:
discoverer "@pmcao"
found_by "@pmcao, with Muse Ember 1.1 (AI agent)"
measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"

## 0. Audit before freeze (recorded 2026-12-13)
- Bucket 1061: L2 cal = 1944 files = 108 imaging exposures x 18 detectors
  (F062 36 exp, F106/F146/F158/F213 18 exp each) + 18 grism exposures (ignored).
  L4 cat = same 108 exposures. Exposure ids: F213 r0106101001001003001_*, F062
  ...004001_*, F106 ...005001_*, F158 ...006001_*, F146 ...007001_*.
- WCS samples (first exp per filter, wfi01/05/09): target (52.67917,-52.53056),
  all filters 2026-10-26T21:01 to 2026-10-27T02:56 start times; exptimes F062
  224.5 s, F106/F158/F213 192.9 s, F146 151.8 s. Roman epoch for PM propagation
  fixed at 2026.82 (mid-visit).
- Gaia DR4 cone r=1.3 deg on target, G<18: 5911 rows (canary re-run in step 03 with
  the Sirius cone; the first G<1 canary attempt failed on the fallback host - cone
  itself succeeded at ESA TAP; canary outcome recorded, not assumed).

## 1. Sample (frozen)
- Gaia DR4 gaiadr4.gaia_source cone r=1.3 deg, G<20 for matching/control pool
  (bright sample is the G<13 subset). PM-propagate ra/dec from ref_epoch to 2026.82
  (pmra/pmdec missing -> no propagation, flagged).
- Footprint/coverage: per-detector quadratic sky->pixel polynomials fitted to L4
  catalogue rows (x_psf,y_psf vs ra_psf,dec_psf) of reference exposures; transfer to
  other exposures of the same pointing via that detector-exposure's wcsinfo
  ra_ref/dec_ref offset. VALIDATION GATE (frozen): on held-out catalogue exposures
  (one per filter, different from the fit exposures), predicted vs catalogue pixel
  median |error| must be <3 px and 90th percentile <10 px per filter; if a filter
  fails, download that filter's remaining cats and match directly (dated amendment
  recorded before any L2 measurement). Catalogue match = propagated Gaia within
  2 arcsec of a cat row (ra_psf,dec_psf).
- BRIGHT (B): G<13.0, in footprint in >=1 filter, bp_rp finite (no-colour stars
  counted and listed separately, never in the law fit or UNKNOWN table).
- MID (M, law-onset sample): 13.0<=G<14.5, in footprint. If counts after step 03
  exceed 250 star-filter measurements for M, a dated amendment before L2 fixes a
  deterministic stratified subsample (seed 1061, by G bin x filter); B is never capped.
- CONTROLS (C, unsaturated): G in [15.5,19.0], bp_rp in [0.0,2.5], cat match <=1.5",
  catalogue image_flags bit1 (saturation) = 0, warning_flags = 0, margin >=45 px,
  isolated (nearest Gaia neighbour >=2.5" and no other source with G < G+3 within
  8"), ruwe<1.4 if present, phot_variable_flag != VARIABLE. Colour-law fit uses
  control catalogue psf_flux (step 03 caches); L2 control subsample = deterministic
  seed-1061 draw (<=4 per detector per filter, cap 160 star-filter measurements),
  used only to validate the L2 aperture measurement itself.
- Displacement control (frozen): Gaia positions shifted +60" in Dec, rematched to
  catalogues; match counts within 2" reported beside real.

## 2. Gaia-predicted Roman flux (frozen)
Per filter, fit on CONTROLS only (never on B/M):
  mag_cat - G = a + b*(bp_rp) + c*(bp_rp)^2 ,  mag_cat = 31.4 - 2.5log10(psf_flux_nJy)
unweighted least squares with two frozen 3-sigma clipping iterations (robust sigma =
1.4826*MAD of residuals). Requirements per filter: n>=50 controls after clipping;
report coefficients, n, RMS, robust sigma, colour range. Predicted flux for any star:
Fp = 10**((31.4 - (G + a + b*c0 + c*c0^2))/2.5) nJy with c0=bp_rp. Stars with
bp_rp outside the control fit range are flagged COLOUR_EXTRAP (excluded from UNKNOWN,
kept in law plots as open symbols/counts).

## 3. L2 aperture-growth measurement (frozen)
- Representative exposure per (star,filter): earliest-start exposure of that filter
  (start times from _wcs.asdf meta exposure.start_time, fetched for all 108 imaging
  exposures x wfi01 only for timing/pointing grouping) whose predicted pixel has
  margin >= 95 px (B) / >=45 px (C,M) from detector edge. REPEAT exposure (F158 only,
  for B stars): the next exposure of the same pointing with margin>=95 px, measured
  identically, used only for repeatability scatter.
- Cutouts by HTTP range reads from the _cal.asdf (data+dq blocks, njy_per_pix =
  conversion_megajanskys*pixel_area*1e15). Half-size: B: 90 px if G<12 else 45 px;
  M: 45 px; C: 40 px. Adaptive enlargement (shape-only, frozen): if circular flux at
  the largest radius exceeds the previous radius by >5% of the largest-radius flux,
  refetch once at half=150 px (B only) and use that stamp.
- Centroid: catalogue (x_psf,y_psf) when matched <=2", else polynomial pixel.
  Apertures about that centre (float centre): circles r = 2,4,7.3298,12,20,30,45,65,85
  px (only radii fully inside stamp); rectangles |dx|<=3,|dy|<=L and |dx|<=L,|dy|<=3
  for L = 10,25,50,85 (bleed axes; y = column direction is the frozen primary).
- Background: median of stamp pixels with 70<=r<85 (B/M) or 25<=r<38 (C) excluding
  |dx|<=5 or |dy|<=5 strips (bleed-excluded annulus). Fluxes = sum(data-bkg) in nJy.
- DQ: saturated = bit1 (value 2), do-not-use = bit0; counts within r<=3.6649 and
  r<=7.3298 recorded. Primary recovered flux (frozen):
  F_rec = flux in (circle r<=85 OR rect |dx|<=3,|dy|<=85) for B with half>=90;
  for smaller stamps the union to the largest complete L, flagged AP_LIM.
  Also recorded: F_r30, F_r85, F_rectY85, F_rectX85, peak pixel in r<=20.
- Planted test (frozen, run before science measurement): synthetic stamp with known
  total flux - (a) clean Gaussian core: F_r30 recovery within 2% of planted total;
  (b) core clipped at fixed level with excess redistributed into a one-sided
  |dx|<=1 column bleed: F_r30 must recover <80% and F_r65/F_r12 must exceed 1.15
  (gate fires). Failure stops the pipeline (no science measurement interpreted).

## 4. Recovery law and frozen outlier gates (frozen)
- Ratios: R_rec = F_rec/Fp, R30 = F_r30/Fp, Rcat = psf_flux/Fp (catalogue, diagnostic).
  Delta-mag residual: dm = -2.5log10(R_rec) (0 = perfect recovery).
- Law: per filter, on saturated B+M measurements (dq_sat within r<=7.3298 > 0,
  AP_LIM excluded, COLOUR_EXTRAP excluded), robust linear fit dm = p + q*(mag_pred -
  median mag_pred) with the same two 3-sigma clip iterations; the fit sample for the
  law is defined by these cuts only (outliers are NOT clipped out of the reported
  table - clip iterations only stabilise the fit; all points retained and flagged).
  Report per filter: p,q,n,RMS,robust sigma; binned medians of R_rec in mag_pred bins.
- Per-detector splits: per filter x detector, median R_rec, median dm residual, robust
  sigma, n (cells with n<3 pooled as "n<3" and not interpreted).
- Controls validation: control L2 F_r30/Fp median and scatter per filter reported
  beside the law (expected ~1); shifted-pixel controls (+-182 px in y, same detector,
  F_r30) for B stars reported as the aperture false-flux floor.
- UNKNOWN (headline table, frozen gates - ALL required):
  1) sample B, saturated (dq_sat_r7>0), bp_rp inside control colour range;
  2) margin>=95 px, valid fraction at largest aperture >=0.99, not AP_LIM;
  3) isolated per sec.1; no Gaia neighbour with G<15 within 9.5 arcsec;
  4) |dm_resid| >= 0.35 mag AND >= 4 * robust_sigma_resid(filter) from the law fit;
  5) same-sign dm_resid >= 0.20 mag in at least 2 filters (or F158 repeat agrees
     within 0.20 mag when only 1 filter passes - stated per row);
  6) not Gaia DR4 variable (phot_variable_flag != VARIABLE and no vari_summary row
     by source_id query, canary-gated; failure -> NOT_CHECKED, row demoted);
  7) no Skydex match within 5 arcsec (match.py, index refreshed);
  8) SIMBAD disposition recorded (Harvard TAP, canary-gated; failure -> NOT_CHECKED
     printed, row kept but labelled SIMBAD_NOT_CHECKED).
  Near-misses (fail exactly one gate) listed separately, never promoted.

## 5. Outputs / draft / staging
Tables: audit, Gaia counts, coverage/matches, validation of poly transfer, colour-law
fits, L2 growth measurements, law fits + binned medians, per-detector splits, controls
validation, shifted controls, dispositions, UNKNOWN, near-misses. Figures (viewed):
growth curves (median per filter), R_rec vs mag_pred per filter with law, dm residual
vs mag_pred, per-detector split panel, example stamps (brightest recovered, worst
outlier, one control), counts diagram. Draft
skydex/muse_1061brightflux/roman-1061-gaia-bright-star-saturated-flux-recovery/
with claim:/reproduce: naming every staged file. Staging script: if-grep-then-exit
leftover-path test proven by a planted bad file in a scratch dry run; limits enforced
(<=95 files, <4MB total, <=500KB/file, <=150KB/image, short_description<=120).
Offline validator exit 0 recorded. No git/PR.

## Amendments
- 2026-12-13 (after step 04 counts only; no L2 pixel flux, growth curve, or ratio had
  been computed): B footprint = 41 stars, M footprint = 64 stars. (1) M cap per sec.1
  trigger (64x5=320 > 250 measurements): M subsample = deterministic seed-1061 draw of
  40 of the 64 footprint M stars (file work/.../results/m_subsample.csv written by the
  step-06 pre-run selection); all other M stars counted, not measured. (2) B cutout
  half-size = 90 px for all B (instead of 45 px for G>=12): B count is small (41), and
  a common aperture set avoids AP_LIM asymmetry in the law. (3) Pointings grouped by
  target rounded to 0.001 deg give 10 groups (one pointing split into its pair
  members); poly validated per group (all filters median <0.82 px, p90 <1.31 px).
- 2026-12-13 (catalogue-level diagnostic only; still no L2 pixel flux seen): catalogue
  image_flags bit1 is NOT a saturation cut for controls. Among otherwise-clean
  controls, bit1=1 rows follow the Gaia-colour relation (unclipped RMS 0.033 mag in
  F062, 0.29 in F146 before clipping, 0.036 in F213) whereas bit1=0 rows scatter by
  ~0.95-1.27 mag in F062/F146. Amendment: colour-law control rows require
  image_flags bit1 == 1 (plus all other sec.1 cuts); L2 DQ bit1 remains the saturation
  definition for pixels. Control L2 subsample capped at 160 star-filter measurements
  (32 per filter, deterministic seed-1061 shuffle within filter) as originally frozen.
- 2026-12-13 (bug fix before any L2 result was interpreted; first L2 attempt failed on
  out-of-detector centres and was discarded, stamps deleted): poly fits used
  np.median which propagated single NaN coordinates - 102/180 fits were NaN and the
  first validation only covered the surviving detectors. Fixed to nanmedian; refit
  validation now covers all detectors (per-filter median 0.26-0.82 px, p90 <=1.22 px,
  PASS). Footprint counts unchanged (B=41, M=64). Representative-exposure fallback now
  requires the predicted pixel inside the detector (margin>=10 px), else NO_COVERAGE
  (counted, not measured).
- 2026-12-14 (mechanics only, after step 09 ran; no threshold/gate/sample change):
  Gaia vari_summary retry for the 12 gate candidates. Step 09 used SELECT * with
  MAXREC=1000000 and every candidate query failed (RuntimeError empty, ~69 s each)
  while the TOP-3/TOP-1 canary succeeded. Retry (09b_vari_retry.py) uses
  SELECT TOP 5 source_id ... WHERE source_id=<id>, MAXREC=10, sequential cached
  per-star queries with backoff on 408/429/5xx/timeout (10/30/90/270 s, 5 attempts).
  Existence of a vari_summary row is the frozen gate-6 observable, so selecting
  source_id only changes no gate. A positive-control source_id (09 canary:
  a gaiadr4.vari_rrlyrae top row known to be in vari_summary) must return a row
  before any negative is trusted. Gate 6 demotion stands only for rows whose
  retry genuinely fails (then per-row NOT_CHECKED in the entry).
  Skydex column fix (same script): step 09 labelled all candidates
  "NOT_CHECKED (no match file)" although match.py ran rc=0 with 0 matches;
  match.py writes --out only when matches exist, so the merge fell into its
  except branch. Retry treats a fresh rc=0 "0 match(es)" run (with build_index
  refresh) as NO_MATCH_5AS for every candidate and records the stdout.
  Fig5 mechanics: 10b_fig5_fix.py regenerates fig5_stamps.png from the same
  stamps at dpi=75 only (was 226 KB > 150 KB staging limit); no data change.
