# RULES - muse_gaiadr4brightflux: very bright Gaia DR4 stars (G<13) x Roman saturated photometry
Frozen 2026-12-13, BEFORE any Gaia-predicted vs Roman flux ratio was measured for this task.
Seen before freezing: AGENTS_COMMON.md; progress-muse.md (incl. Wave 13 launch line for this agent);
muse_satbleed RULES/HANDOFF/summary/entry (read-only prior); muse_psfhalo RULES/HANDOFF (read-only);
catalogue-only inventories only: cached DR4 box counts by G (no ratios), satbleed exposures_selected.csv,
one L4 parquet schema. No L2 pixel of a G<13 target, no flux ratio, no outlier was examined before this freeze.

## Novelty gate (2026-12-13, before freezing)
- muse_satbleed (PR1093, read-only prior): same-exposure bleed trail LENGTH/luminosity vs catalogue AB_kron
  for AB<20 stars in 1049/1062/1084 (+x bleed axis, onset bins, corridor sums in absolute nJy). Its entry
  explicitly states under Left out: "True-flux calibration: no attempt is made to recover the unsaturated
  flux of saturated stars from trail luminosity" and "Whether trail luminosity plus catalogue flux recovers
  the true flux is testable ... not attempted here." This task is exactly that left-out measurement, using
  Gaia DR4 as the external true-flux reference. Lengths are reused only as a prior (bleed axis +x).
- muse_psfhalo (PR1061): azimuthally averaged wing surface-brightness profiles of UNSATURATED stars
  (saturated-excluded, kept median AB 17.7-18.4), per detector/filter, radii to 110 arcsec. No total-flux
  recovery, no saturated stars, no Gaia reference fluxes. Distinct observable.
- Skydex index (work/skydex_index/findings.csv): grep brightflux/saturation-flux/flux-recover = 0;
  bleed = 0 in index grep at freeze (satbleed entry is the measurement above). No prior
  code/work/skydex muse_gaiadr4brightflux folders existed. Parallel gaiadr4* agents cover DR4-new sources,
  variables, NSS, XP, PM - none measures bright-end Roman saturated total-flux recovery vs Gaia fluxes.
Proceed; stop-if-duplicate condition not met.

## Task in one line
For Gaia DR4 stars with G<13 falling in Roman commissioning footprints, measure the total flux recovered
from L2 stamps (circular aperture growth incl. unsaturated wings + bleed-axis and other corridors beyond
the aperture) and form the ratio to the Gaia-predicted Roman flux (calibration from unsaturated controls
in the same filters). The median ratio vs G / predicted flux, per filter and per detector, is the
bright-end flux-recovery law. Frozen-gate outliers are flagged in an UNKNOWN-OBJECTS disposition table
(possible variability / unresolved binary / measurement artefact) - no new source is claimed for them here.

## Machine / gates (load gates standard; stricter figures used)
1 computing worker. Start only while 1-min load < 27 (wave-13 brief allowed <35; the stricter <27 is used),
never start at >=32. nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR threads=1 set in os.environ before
numpy import in every script and in the shell launcher (gated_run.py copied read-only from muse_psfhalo).
Own folders ONLY: code/muse_gaiadr4brightflux/, work/muse_gaiadr4brightflux/, skydex/muse_gaiadr4brightflux/.
No git/PRs/publishing/submissions. Other agents files read-only inputs. No new TAP queries: DR4 sample is
built solely from cached cone/box queries (below); catalogue caches and exposure list are read-only reuse.

## Exposures (frozen)
The 12 satbleed exposures (earliest per programme/filter with L4 caches), copied from
work/muse_satbleed/exposures_selected.csv into work/muse_gaiadr4brightflux/exposures_selected.csv by 01:
1049 F062 x2 + F158 x2 (60 s); 1062 F062 x2 + F158 x2 (307 s); 1084 F184 x1 + F106 x1 (294 s) + F158 x2 (601 s).
All 18 detectors of each exposure are searched via catalogue positions. No exposure dropped after pixels seen;
unreadable detector images are logged and their targets counted as failed measurements.

## Gaia DR4 sample (cached queries only, frozen)
Source files (read-only): work/muse_gaia4xp/gaia_dr4_box_{1049,1062,1084}.csv (cached DR4 box queries made
by muse_gaia4xp). Columns: source_id, ra, dec, ref_epoch, parallax, pmra, pmdec, phot_g_mean_mag,
phot_bp_mean_mag, phot_rp_mean_mag, bp_rp, classprob_dsc_combmod_star (others ignored).
- PRIMARY bright: phot_g_mean_mag < 13.0, finite ra/dec/bp_rp.
- CONTROL pool: 13.0 <= G < 17.5, finite bp_rp (unsaturated cuts applied after Roman matching, below).
Positions propagated to each exposure start: dt_years = (MJD_start - MJD(2017.5))/365.25 with
MJD(2017.5) the 2017.5 decimal-year epoch (2017-07-02 approx; documented approximation, error <<1 arcsec
unless pm > 500 mas/yr, and matched separations are recorded so any failure is visible).
ra_prop = ra + pmra*dt / cos(dec) (pmra is mu_alpha*), dec_prop = dec + pmdec*dt; pm in mas/yr, angles in deg.

## Roman matching (frozen; catalogue-only step 01)
Per exposure, L4 cache work/transients/cat/<prog>/<exp>_<filt>.parquet (read-only reuse, same caches as
satbleed; column names per its schema: det, x_psf, y_psf, ra_psf, dec_psf, psf_flux(+err), kron_flux,
aper01..08_flux, image_flags, psf_flags, sharpness, is_extended, nn_distance).
Match propagated DR4 position to nearest Roman row (ra_psf/dec_psf) within 1.5 arcsec (spherical approx
with cos(dec) weighting). Record: sep_arcsec, catalogue fluxes/flags, x_psf/y_psf, det.
Uniqueness: flag second Roman row within 1.5 arcsec (MULTI_MATCH) - excluded from headline, counted.
Bright targets kept for stamp measurement: margin 210 <= x_psf,y_psf <= 3878 (401-px stamp fits on the
4088x4088 detector), finite x/y. No cut on Roman magnitude, saturation flag, sharpness or is_extended for
the bright sample (saturated stars fail such cuts by construction); all recorded.
Controls kept for the Gaia->Roman calibration: matched, image_flags bit2 == 0 (unsaturated), psf_flux>0,
psf_flux/psf_flux_err > 20, is_extended == False, finite bp_rp, margin as above.
Stamp-measured control subset (for the stamp-to-psf aperture correction): seeded (rng 20261213) up to
60 controls per filter from the calibration pool, measured identically to bright targets.

## Stamp estimator (frozen; L2 _cal.asdf via copied calio range-read logic)
Value = data * njy_per_pix (nJy/pix), same scale as L4 catalogue fluxes. Per detector-exposure:
sky = median of finite data pixels, sigma_pix = 1.4826*MAD (whole detector, nJy/pix scale).
Stamp 401x401 px centred on round(x_psf), round(y_psf); centre index 200. Neighbour mask: pixels within
4 px of any other catalogue source in the same exposure+detector inside the stamp are masked, except
pixels within 8 px of the target centre (never neighbour-masked).
Aperture growth (circular, centre pixel included): radii R = [5,10,20,40,70,100] px. F(R) = sum of finite
unmasked (pix-sky) with dx^2+dy^2 <= R^2. Per radius also record masked_frac and nan_frac (over the disc).
Core diagnostics: nan_frac in 11x11 px about centre, peak finite (pix-sky) in 11x11, n_finite.
Corridors (5 px wide, dx=-2..+2 for column corridors etc.): sums of finite unmasked (pix-sky) for offsets
11..200 px in each direction +x,-x,+y,-y, and separately the beyond-aperture segments offsets 101..200 px
in each direction (disjoint from the R=100 disc). Masked fraction per corridor recorded.
Totals (frozen definitions):
  F_ap100   = F(R=100)
  F_tot     = F_ap100 + sum of the four beyond-100 corridor segments (+x,-x,+y,-y)   [primary recovered flux]
  F_tot_x   = F_ap100 + (+x and -x beyond-100 segments)                              [bleed-axis variant, secondary]
NaN pixels contribute 0 to sums (saturated-core NaN charge loss is part of what the recovery law measures);
nan_frac columns make the loss auditable. Quality cut for headline medians (frozen): masked_frac(R=100) <= 0.15
AND all four beyond-100 corridor mask_fracs <= 0.30 AND margin pass. Rows failing quality are tabulated, not hidden.
Shifted control per target: aperture R=40 sum in a stamp shifted by (+41,+41) px if it fits (same masks),
expected ~0 relative to bright fluxes; recorded as F_shift40 (control distribution reported).

## Gaia-predicted Roman flux (frozen calibration)
Per filter (f062, f106, f158, f184; programmes pooled - nJy fluxes are exposure-time independent for
unsaturated stars; programme split is a reported diagnostic), fit on controls:
  log10(psf_flux) = a + b*G + c*(bp_rp) + d*(bp_rp)^2
by least squares with 3 iterations of 4-sigma clipping. Report coefficients, n, clipped n, RMS scatter (dex)
per filter. F_pred(star) = 10^(fit at the stars G and bp_rp), in psf_flux-equivalent nJy. Extrapolation to
G<13 is stated wherever used (controls span G>=13; the colour/G plane is covered, brightness is extrapolated
along the fitted linear G term - this is the point of the exercise and is labelled as such).
Aperture correction: per filter, C_filt = median(F_tot / psf_flux) over the stamp-measured unsaturated
controls; corrected ratio R_corr = (F_tot / F_pred) / C_filt. Uncorrected R = F_tot/F_pred also tabulated.
Catalogue ratios R_kron = kron_flux/F_pred and R_psfcat = psf_flux/F_pred tabulated for comparison
(they show what the shipped catalogue recovers vs what the stamp recovers).

## Headline law + splits (frozen)
Primary bright rows: G<13, quality pass. Tables:
- per (filter, G bin [<10,10-11,11-12,12-13]): n, median R_corr, median R, median R_kron, median F_ap100/F_pred,
  median nan_frac_core11, median masked_fracs; plus per (programme,filter,G bin).
- vs Gaia-predicted Roman AB (31.4-2.5log10 F_pred) bins as a secondary axis.
- per detector wfi01..wfi18 (all filters pooled, and per filter where n>=8): median R_corr, n; n<8 flagged unreliable.
- growth: median F(R)/F_pred per radius per filter (shows where recovered flux sits: core vs wings vs corridors).
The recovery law is reported as these medians with MAD scatter. No parametric fit to R(G) is claimed beyond
the binned medians (a linear-in-logR fit, if shown, is labelled descriptive).

## Outlier gate (frozen BEFORE ratios seen) -> UNKNOWN-OBJECTS table
Within each filter (bright primary, quality pass, pooled G<13): let m = median(log10 R_corr),
s = 1.4826*MAD(log10 R_corr). Flag if |log10 R_corr - m| > max(0.30 dex, 5*s).
Flagged Gaia sources (grouped by source_id across exposures) go to UNKNOWN-OBJECTS.csv with, per exposure:
G, bp_rp, filter, programme, det, sep, F_tot, F_pred, R_corr, catalogue fluxes/flags, nan/mask fracs,
nearest-neighbour distance, repeat count (n exposures measured, n flagged). Disposition logic (frozen):
- flagged in >=2 exposures of the same source with consistent sign -> repeatable deviant (possible
  variability / unresolved binary / Gaia blend affecting G or bp_rp); listed as UNKNOWN candidate.
- flagged in exactly 1 exposure -> single-exposure deviant (artefact-suspect); listed separately.
No flagged source is claimed as a new object in the entry; the table is the deliverable and the
coordinator decides follow-up. Latent-image test: not applicable as a source-claim test here (entries are
known bright Gaia stars measured in their own saturating exposure, not new single-date faint sources);
stated in the entry. Skydex-index check per flagged source (match.py) is run and recorded.

## Controls and planted test (frozen)
1. Unsaturated controls: calibration scatter per filter (above) + stamp C_filt correction; controls should
   give R_corr ~ 1 by construction - their pre-correction scatter is the honesty check on F_pred.
2. Shifted stamps (+41,+41 px): F_shift40 distribution vs bright F_tot (contamination check).
3. Opposite / row corridors: -x,+y,-y corridor sums vs +x (satbleed axis prior) per G bin.
4. Planted test (02b): into an empty region of a real selected L2 detector image (per filter used),
   plant (a) an unsaturated Gaussian PSF (sigma 1.6 px, total 1e7 nJy) and (b) the same PSF with pixels
   clipped at a saturation level taken from the median saturated peak measured in step 02 inputs
   (satbleed headline peak scale, read-only). Run the identical stamp estimator at the planted centre.
   Frozen pass criteria: (a) recovered F_tot within 10% of injected total flux; (b) recovered fraction
   reported and < (a) fraction (directional check that core clipping is captured as loss, not invented flux).
   Positive control = unsaturated Gaia controls themselves (stamp/psf agreement via C_filt ~ 1 expected).

## Figures (frozen list) - viewed before reporting
fig_growth.png (median aperture growth F(R)/F_pred vs R per filter, bright vs controls),
fig_ratio.png (R_corr vs G and vs predicted AB per filter, medians + points, outlier crosses),
fig_stamps.png (montage of bright stamps: brightest few per filter, log stretch, aperture/corridor marks),
fig_detector.png (per-detector median R_corr with n). All PNG <=150 KB each.

## Entry, credit, staging (frozen)
Entry: skydex/muse_gaiadr4brightflux/roman-gaia-dr4-bright-star-flux-recovery-measurement/ (id to be confirmed
unique at build), claim_type measurement, complete claim:/reproduce: blocks, UNKNOWN-OBJECTS table in the bundle.
House credit EXACTLY: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".
Stage <=95 files, <4 MB total, <500 KB/file, images <=150 KB; staging script must FAIL if a limit is exceeded;
leftover-path test as if-grep-then-exit (never bang-grep under set -e), proved by a planted bad file in a scratch
dry run. Offline validator (scripts/check_finding.py --offline on the scratch stage) exit 0 recorded.
No git/PR by this agent; coordinator local check only, PR only for a confirmed new finding (per brief).

## Amendments
None at freeze. Any later change = dated amendment appended here stating what had been seen when made.

## Amendment 2026-12-13 (catalogue-stage bugfix, before any pixel or ratio)
01 first run crashed in cKDTree.query: cached DR4 boxes contain NaN pmra/pmdec rows, making propagated positions NaN. Pool now also requires finite pmra/pmdec/ra/dec. No matched sample, pixel or ratio had been seen when fixed; definitions unchanged.

## Amendment 2026-12-13 (catalogue-stage, before any flux ratio; partial first 02 run discarded)
What was seen: only select_summary.txt catalogue counts (no pixel ratio, no F_pred): the 12-exposure set
gave 56 bright rows / 35 unique sources, and the frozen G 13-17.5 control pool collapsed under the
unsaturated cuts in long exposures (1062/F106/F184 counts 0-6 per exposure; F106 calibration impossible).
Amendments, all catalogue-only: (1) exposure set expanded by the next 2 earliest quality-OK exposures per
(prog,filt) with an L4 cache present (01_select.py, printed in select_summary.txt); (2) control pool
extended to 13<=G<21 (unsaturated cuts unchanged - in 294-601 s exposures only G~19-21 stars are
unsaturated); (3) stamp-measured control subset = brightest-G unsaturated controls per filter (<=60),
deterministic, replacing the seeded random draw. Bright definition (G<13), estimator, calibration form,
quality cuts and the outlier gate are unchanged. The partial first measurement run (28/107 groups) was
stopped and its outputs deleted before the rerun; no ratio from it was computed or used.

## Implementation-fix amendment 2026-12-13 (before analysis; no ratio seen)
02b_planted crashed: its coarse 300-px grid found no centre >210 px from every catalogue source in a
dense detector. Centre search is now a seeded random search (>208 px, same margin). Estimator and
planted criteria unchanged. 01/02 outputs retained; chain resumed at 02b. 03 had not run.

## Implementation-fix amendment 2 2026-12-13 (before analysis; no ratio seen)
The seeded random empty-site search also failed: no pixel in a dense detector is >208 px from every one
of ~1e5 catalogue sources. Planted method changed to baseline-subtracted injection: the Gaussian is added
to a real stamp, the identical neighbour mask/estimator is run on planted and baseline stamps, recovered =
difference, expected = same estimator on the pure Gaussian with the same mask. Criteria unchanged
(unsat within 10% of expected; clipped below unsat). This tests estimator arithmetic on real pixels
(noise cancels in the subtraction by construction); it is not a sensitivity claim. 03 still had not run.

## Figure-fix amendment 2026-12-13 (after viewing figures; no measurement change)
Fig_stamps was a placeholder: on a resumed 02 rerun (all groups already done) example_stamps.npz was
overwritten empty. Fix: 04b_stamps.py re-reads the four detector images of the brightest measured star
per filter and re-cuts stamps; 04_fig/05 rerun. No selection, estimator or table changes. (The chain was
also resumed once by the coordinator from measure_done.txt; outputs identical, verified in summary.txt.)
