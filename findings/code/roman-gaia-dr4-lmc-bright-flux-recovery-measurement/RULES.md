# muse_gaiadr4lmcbright RULES - frozen 2026-12-13 (kurn clock ~15:50Z, before any Gaia-to-Roman matching ratio for this task)
Task: Bright Gaia DR4 stars (G<13) in the LMC 1018/1006 footprint x Roman saturated-flux recovery.
L2 stamp aperture growth (wings+bleed, satbleed estimator read-only prior) vs Gaia-predicted Roman flux,
per filter/detector/epoch; flux-ratio outlier table under frozen gates; unsaturated Gaia-matched controls.
Own folders ONLY: code/muse_gaiadr4lmcbright/, work/muse_gaiadr4lmcbright/, skydex/muse_gaiadr4lmcbright/.
No git/PRs/publishing. 1 worker, nice -n 19 ionice -c3, threads=1 before numpy.
Load gate (brief, stricter than AGENTS_COMMON): wait while 1-min load >=40 before any compute step;
never start at >=48; keep >=1 core free. Gated launcher re-reads /proc/loadavg before each step.

## Novelty gate (done first, on disk)
- Wave-13 muse_gaiadr4brightflux (work/.../RULES.md read 2026-12-13): SAME science idea in DEEP FIELDS
  1049/1062/1084 on the 12 satbleed exposures, cached DR4 boxes for those fields. It does NOT include
  1018/1006, LMC filters F087/F129/F213, or 1018 epochs A/B. This task is its LMC-only remainder;
  if that folder later extends to LMC, stop as duplicate (predeclared here).
- muse_satbleed (PR1093, read-only prior): bleed trail length/luminosity vs catalogue AB in
  1049/1062/1084; entry explicitly left out true-flux recovery and LMC programs. Trails/corridor
  estimator reused read-only (copied calio.py/estimator.py; definitions below).
- Skydex index (work/skydex_index/findings.csv): grep bleed=0 (index predates satbleed entry),
  saturat=2 (LMC HB/RGB CMD censuses, catalogue fractions only, no Gaia-predicted L2 recovery).
  No bright-flux-recovery entry. Proceed LMC-only.

## Exposures (frozen, catalogue/L2 keys from data/index/keys.tsv and exposures_1018.csv)
- 1018 F146 (66.41 s): epoch A = first OK exposure r0101801003001001001_0001 (2026-11-17);
  epoch B = first OK exposure r0101802001001001001_0001 (2026-11-29). All 18 detectors each.
- 1006 colour pointing vis=01001001 idx=047 (the muse_lmcbe chosen pointing, nearest 1018 centre):
  one exposure per filter per detector for f062,f087,f106,f129,f146,f158,f184,f213 (8x18 det-exposures),
  keys found in keys.tsv inside 01_select (count must be 144; failure logged, filters with missing
  keys dropped before pixels, stated). Exposure times from L4 schema metadata via remote-column read.
Total planned det-exposures: 36 + 144 = 180. No exposure dropped after pixels seen; failed reads logged.

## Gaia DR4 sample (cached queries only, no new TAP)
Read-only cache: work/muse_romanredorphan/gaia/gaia_DR4_LMC.csv (gaiadr4.gaia_source CIRCLE tiles,
columns source_id,ra,dec,pmra,pmra_error,pmdec,pmdec_error,parallax,parallax_error,
phot_g/bp/rp_mean_mag,ref_epoch; canaries PASS in that agents log 2026-12-13, reused read-only).
Derived bright/control subsets are written to work/muse_gaiadr4lmcbright/gaia/ (query-cache excerpt,
staged as the named cache file; full cache NOT copied - reproduce names it as read-only input).
- PRIMARY bright: phot_g_mean_mag < 13.0, finite ra/dec, finite bp and rp means (bp_rp = bp-rp).
- CONTROL pool: 13.0 <= G < 17.5, finite bp/rp. Unsaturated cuts applied after Roman matching.
Propagation: per-row ref_epoch (fallback 2017.5) to epoch of each exposure start (from L4 metadata /
exposures_1018 mjd), pmra is mu_alpha*: ra += pmra*dt/(3.6e6*cos(dec)), dec += pmdec*dt/3.6e6.
Exposure start MJD from exposures_1018.csv (1018) or L4 meta start_time parsed (1006); dt in years
from 2017.5 decimal epoch approximated as MJD 57752.0 (2017-01-01) + (ref_epoch-2017.0)*365.25.

## Roman matching (frozen, per exposure+detector, catalogue-only before L2)
Remote L4 columns (range read, code/lmc/common.py copied read-only as lmccommon.py):
ra,dec,x_psf,y_psf,psf_flux,psf_flux_err,kron_flux,aper02_flux,aper04_flux,image_flags,psf_flags,
sharpness,is_extended,label if present,nn_distance if present. Keys from data/index/keys.tsv.
Match propagated Gaia to nearest Roman row in projected arcsec (x=(ra-ra0)cos(dec0),y=dec, dec0=-69.48)
within 1.5 arcsec. Record sep, second-neighbour sep (MULTI_MATCH if <1.5 arcsec, excluded from headline).
Bright kept: 270 <= x_psf,y_psf <= 3818 (521 stamp fits), finite. No Roman mag/sat/sharpness cut (recorded).
Isolation (recorded, not a bright cut): nearest catalogue neighbour distance and its flux ratio; headline
quality uses mask fractions below (neighbour masking handles corridors, as satbleed).
Controls kept for calibration: matched <1.5as, image_flags bit2==0, psf_flux>0, snr>20, is_extended==False,
finite bp_rp, margin as above. Stamp-measured controls: seeded rng(20261213), up to 3 per (exp,det) from
calibration pool ordered by shuffle; bright targets: ALL matched kept (no cap) - count reported in 01.
Population calibration (secondary, per filter): matched_all.parquet (muse_lmcrgb, read-only) rows with
common-valid (n1>=150,n2>=450), sat1<=0.2 and sat2<=0.2, sn>=10 in that filter, matched to Gaia <0.3as,
fit same log-flux model; reported as diagnostic, headline calibration is per-exposure L4 controls above.

## Stamp estimator (frozen; satbleed calio read-only copy, data+dq full det-exposure range-read)
Per det-exposure: sky=median finite data, sigma=1.4826*MAD, values (data-sky)*njy_per_pix (nJy).
Stamp 521x521 at round(x_psf),round(y_psf), centre 260. Neighbour mask: within 4px of any other catalogue
source (same exp-det) inside stamp, except core r<8px never masked (satbleed estimator.py profiles/corridor
reused for lengths/corridor sums). Circular apertures R=[3,5,10,20,40,70,100,160] px: F_R = sum finite
unmasked (pix-sky) in disc; masked_frac and nan_frac per disc recorded. NaN contributes 0 (saturated-core
loss is part of the measurement; nan_frac_core11 recorded).
Corridors (5px wide, satbleed): sums offsets 9..260 per direction yp,ym,xp,xm; beyond-100 segments
offsets 101..260 per direction (disjoint from R100 disc except corridor/disc overlap in corners is counted
only in corridor segment where |offset|>100 along axis and <=2 across - frozen definition).
Primary recovered flux: F_tot = F_R100 + sum four beyond-100 5px corridor segments.
Secondary: F_tot_all = F_R160 + beyond-160 segments (offsets 161..260). Growth table uses F_R/F_pred.
Bleed lengths: satbleed length_beyond8 at 20 sigma_3 per direction (estimator.py, read-only definitions).
Shifted control: F_R40 at (+41,+41) px shift if fits, same mask logic approximated by stamp shift.
Quality (headline): masked_frac(R100)<=0.15 AND all beyond-100 corridor mask_frac<=0.30 AND nan_frac_core11
recorded (not a cut) AND not MULTI_MATCH. Failing rows tabulated.

## Gaia-predicted flux (frozen)
Per programme-filter (1018 f146 pooled epochs for fit, epoch split diagnostic; each 1006 filter separate):
fit log10(psf_flux) = a + b*G + c*bp_rp + d*bp_rp^2 on calibration controls, LSQ, 3x 4-sigma clip.
Report a,b,c,d,n,clipped,RMS dex. F_pred = 10^fit. Extrapolation to G<13 labelled wherever used.
Aperture correction per programme-filter: C = median(F_tot/psf_flux) over stamp-measured controls
(quality pass). R = F_tot/F_pred; R_corr = R/C. Catalogue R_psf = psf_flux/F_pred, R_kron likewise.
1018 fit pooled A+B (same filter/exptime); per-epoch C reported; if per-epoch control n<20, C_epoch=C_pooled
and flagged (frozen fallback, decided by counts only).

## Headline law + splits (frozen)
Bright quality rows G<13: per (prog,filter,epoch for 1018): n, median R_corr, MAD scatter, median R_psf,
median F_R/F_pred at each R, median nan_core11, median bleed-axis (+x per satbleed prior) length@20.
Per (filter,G bin [<10,10-11,11-12,12-13]) and per detector wfi01..18 (pooled, n>=8 else flagged).
Per-epoch 1018 A vs B median R_corr difference reported (variability-relevant only with outlier gate below).
No parametric R(G) fit claimed; binned medians only.

## Outlier gate (frozen BEFORE ratios seen) -> UNKNOWN-OBJECTS table
Within each (prog,filter) bright quality set pooled G<13 (1018 epochs pooled for gate stats):
m=median(log10 R_corr), s=1.4826*MAD(log10 R_corr). Flag exposure-row if |log10R_corr-m| > max(0.30 dex, 5s).
Group by Gaia source_id: repeatable deviant = flagged >=2 exposures with consistent sign (possible
variability/binary/Gaia blend - listed, NOT claimed as new object); single-exposure deviant listed separately.
Table includes G,bp_rp,filter,prog,epoch,det,sep,F_tot,F_pred,R_corr,R_psf,flags,nan/mask fracs,
bleed lengths, neighbour info, n measured/flagged. Skydex match.py cone per repeatable source recorded.
Latent test: not applicable (known bright Gaia stars in own saturating exposure, not new faint sources);
stated. No candidate claimed in entry claim; coordinator decides.

## Controls + planted test (frozen)
1. Unsaturated controls calibration scatter + C per filter (R_corr~1 by construction; pre-correction scatter is honesty check).
2. Shifted (+41,+41) F_R40 distribution vs bright F_tot.
3. Corridor directions vs +x satbleed axis per G bin; opposite direction control.
4. Planted (02b): into empty region of a real measured det image per prog-filter group (1018 f146, 1006 f062/f158/f213
   representatives, frozen): (a) Gaussian sigma1.6px total 1e7 nJy unsaturated; (b) same clipped at 2e5 nJy/pix
   (satbleed saturated peak scale) with clipped excess redistributed along +x/-x columns within stamp.
   Same stamp estimator at planted centre. Pass: (a) F_tot within 10% of injected; (b) recovered fraction reported
   and < (a) fraction. Positive control = unsaturated Gaia controls (C~1 expected).

## Figures (frozen list, viewed before reporting, <=150KB each)
fig_growth.png, fig_ratio.png (R_corr vs G/predAB per filter), fig_stamps.png (montage brightest per filter),
fig_detector.png. Plus fig_outliers.png if repeatable deviants exist else montage includes top deviants.
images.figure used for growth or ratio figure in entry (house requirement if used).

## Entry/staging/credit (frozen)
Entry id roman-gaia-dr4-lmc-bright-flux-recovery-measurement, claim_type measurement, claim:/reproduce:
naming ALL staged files incl gaia query-cache excerpt. Credit EXACTLY:
discoverer "@pmcao"
found_by "@pmcao, with Muse Ember 1.1 (AI agent)"
measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
Stage <=95 files, <4MB, <=500KB/file, images <=150KB; stage script fails on limit exceed; leftover-path
if-grep-then-exit test proved by planted bad file scratch dry-run; offline validator exit 0.
HANDOFF.md kept current in work/muse_gaiadr4lmcbright/. No git/PRs.
Amendments: dated appendices only, stating what had been seen.

## Amendment 2026-12-13 (planted-test variants, before any planted measurement)
The frozen planted variant (b) redistributed clipped excess inside the estimator corridor definition,
which would trivially conserve flux and could not show a loss. Before running 02b (no planted result seen),
variant (b) is split into: (b) clipped at 2e5 nJy/pix with excess LOST (frozen pass: recovered fraction
reported and < variant (a) fraction); (c) clipped with excess redistributed along +-x 5px corridors
offsets 9..200 (recovered fraction reported; expected > (b)). Variant (a) pass criterion unchanged
(F_tot within 10% of injected 1e7 nJy). No other frozen definition changes.

## Amendment 2026-12-13 (control pool, catalogue stage, before any L2 pixel or flux ratio)
Seen before this amendment: only the 01_select progress counts printed to 01.log (bright targets
~44 per exposure; calibration controls passing unsaturated cuts only ~20-40 per exposure under the
frozen 13<=G<17.5 pool, because LMC stars at G13-17.5 are overwhelmingly Roman-saturated and the
unsaturated Roman population in this field is at Gaia G~18-20). No L2 pixel was inspected and no
flux ratio was computed (02/03 had not run; 01 was stopped at exposure 7/10).
Change (catalogue-stage feasibility fix, disclosed): the calibration CONTROL pool becomes
13<=G<20.5 with the same unsaturated/point-like/SNR/margin/not-multi cuts; the catalogue fit then
uses the full unsaturated colour baseline. Stamp-measured controls are seeded (rng 20261213) up to
3 per exposure-detector preferring AB_psf<19.0, falling back to <19.5, then <20.0, then any
calibration control in that exposure-detector (fallback decided by counts in that group only).
Bright sample, exposures, estimator, gates and outlier definitions are unchanged.

## Amendment 2026-12-13 (stamp centre + quality, catalogue stage, before any L2 pixel or stamp flux)
Seen before this amendment (catalogue stage only, diag_sep.py/diag_sep2.py in work/): bright matched
rows have sep median 0.52 arcsec and 398/432 carry a second catalogue row within 1.5 arcsec, versus
control sep median 0.015 arcsec. By sep bin, median catalogue AB_psf-G is 1.78 mag for sep<=0.3 arcsec
but 6.1 mag for sep>1 arcsec, i.e. large-sep "matches" are usually faint neighbours and saturated
Roman catalogue centroids are biased/scattered in this dense field; the frozen not-multi-match quality
cut would retain only ~34 of 432 bright rows and selects on density, not identity. No L2 stamp pixel
and no stamp flux ratio had been inspected when this amendment was made.
Changes (estimator totals, exposures, calibration model and outlier gate unchanged):
1. Stamp centre is the Gaia-propagated position (per-row PM/ref_epoch from the staged Gaia cache
   excerpt joined on source_id, propagated to the target mjd in targets.csv) projected to pixels with
   a per-detector-exposure linear astrometric fit from that exposure catalogue (ra,dec)->(x_psf,y_psf),
   fit on up to 20000 finite catalogue rows of that detector-exposure. Centre offset from the matched
   catalogue row (px) and the fit RMS are recorded per target. If the fit fails or RMS>2px, the matched
   catalogue x/y is used and centre_fallback=1 is recorded.
2. Headline quality replaces "not multi_match" with: Gaia centre margin 270-3818 px, maskfrac(R100)<=0.15,
   beyond-100 corridor mask<=0.30, finite F_tot and F_pred. multi_match and sep_arcsec remain recorded
   columns; 03_analyse additionally reports a sep<=0.3 arcsec subset table (secure-catalogue-match
   diagnostic for catalogue-flux ratios, whose matched row may be a neighbour at large sep).
   Stamp totals are centred independently of the matched catalogue row, so large-sep rows remain
   valid stamp measurements with the neighbour masked.

## Amendment 2026-12-13 (primary estimator, after planted/control diagnostics, before any bright Gaia ratio)
Seen before this amendment: the frozen planted test FAILED its criterion (02b: variant a median recovered
fraction 1.55, 0/9 within 10%; b 1.23, c 1.21) and control stamp totals are neighbour-dominated at large
radius (median F_tot/psf_flux 2.0-7.3 by programme/filter; F100/psf 1.9-6.5), while small apertures are
clean (median F10/psf 0.98, F20/psf 1.02, MAD 0.14). 03_analyse crashed on a DataFrame attribute bug
before computing any bright R_corr, so no bright Gaia ratio had been seen; the diagnostics above are
planted/control/aperture-growth quantities only. In the dense LMC field an R100 aperture contains many
catalogue neighbours whose unmasked wings (mask radius 4px) dominate faint targets.
Change: the PRIMARY recovered flux is now F_rec = F20_local + sum of four beyond-20 corridor segments
(5px wide, offsets 21..260px), where _local means the stamp annulus (180<=r<=260px, finite unmasked)
median residual sky is subtracted per stamp before aperture/corridor sums. The frozen F_tot (F100 +
beyond-100 corridors, global sky) is retained as a secondary column. Aperture growth radii, corridor
length diagnostics, calibration model, quality mask-fraction cuts (now on maskfrac20 and beyond-20
corridor masks) and the outlier gate formula are otherwise unchanged, with R_corr formed from F_rec.
02_measure and 02b_planted are rerun under this amendment; the failed planted outcome for the old
definition is reported in the entry alongside the new-definition planted fractions.

## Amendment 2026-12-13 v3 (centre, calibration, quality - before any bright Gaia ratio)
Seen before this amendment (diagnostics on v1/v2 measurement tables, planted bases and control rows
only; 03_analyse crashed before any bright R_corr/F_pred ratio was computed):
- centre_fallback=1 for all 972 v2 rows: the v1 global linear astrometric fit RMS exceeded the 2px
  threshold on every detector-exposure (detector distortion), so Gaia centring was never applied and
  stamps were centred on the catalogue row, which diag_sep2 showed is a faint neighbour for many
  large-sep bright rows.
- Control contamination is additive, not multiplicative: median control F_rec/psf_flux is 1.36-2.48
  by filter while median control psf_flux is ~1.4e5 nJy (excess ~2-4e5 nJy), whereas bright F_rec
  median is ~8e6 nJy; a multiplicative aperture correction C (~2) would falsely halve bright fluxes.
- Dense-field mask fractions: median maskfrac20=0.149 and beyond-20 corridor mask=0.34, so the frozen
  0.15/0.30 quality cuts pass only ~21-24% of rows (and the old R100 cuts passed 0.4% of controls,
  which emptied the aperture-correction table and crashed 03).
- Planted v2 (amended F_rec): variant a median 1.12 (3/9 within 10%), b 0.81, c 0.77. The a excess is
  consistent with the planted-base clean replacement injecting annulus-mean flux (~1e6 nJy over the
  replaced disc) in dense stamps; the clean replacement is fixed in 02b (clipped annulus pixels).
Changes (exposures, filters, Gaia calibration fit model, outlier-gate formula unchanged):
1. Centre: per-target LOCAL astrometric fit from catalogue rows within 300px of the matched row
   (expand to 600px if <50 rows), linear in projected sky coordinates; Gaia-propagated position is
   projected with that local fit. Fallback to catalogue x/y if <20 rows, RMS>2px, or PM missing.
2. Calibration: ADDITIVE per-programme/filter contamination A = median over quality stamp controls of
   (F_rec - psf_flux) nJy (per-epoch for 1018 when n>=20, else pooled - count-based fallback as before).
   Corrected flux F_corr = F_rec - A; R_corr = (F_corr/F_pred) with no multiplicative C (the old
   multiplicative C is tabulated as a diagnostic only).
3. Quality: edge_fail=0, maskfrac20<=0.30, beyond-20 corridor mask max<=0.50, centre_fallback=0,
   finite F_rec and F_pred. Pass fractions and mask distributions are reported in tables.
4. 02_measure (v3) and 02b_planted are rerun under this amendment; v2 measurements are archived.

## Amendment 2026-12-13 v4 (Gaia calibration slope, control-diagnostic driven, ratios disclosed)
Seen before this amendment: v3 03 results in full (per-filter median R_corr 0.12-0.42 for 1006 filters,
1.29 for 1018 f146; free-slope fits b=-0.42..-0.25 by filter; stamp pixel diagnostics showing an
~8x9px NaN saturated core and no measurable bleed flux beyond ~15px on bright stamps). The free G-slope
is physically -0.4 at fixed colour (both are magnitude systems); fitted departures track the SNR>20
selection on the dependent variable in the calibration pool (controls are almost all G>16.7, median
G~19, so the truncation flattens the slope, e.g. 1018 f146 b=-0.248), and bp_rp in the pool spans
-7.9..+10.3 (unreliable faint/crowded colours). The 1018-vs-1006 f146 R discrepancy is quantitatively
explained by this slope bias over the ~7-mag extrapolation.
Change: calibration fit fixes b=-0.4 exactly (log10 psf_flux = a -0.4G + c*bp_rp + d*bp_rp^2),
fitted on controls with bp_rp in [-0.5,3.0] and G<=19.5 (same SNR/unsaturated/point-like pool cuts),
3x4-sigma clipping in residuals. The free-slope fit is reported as a diagnostic column only.
Bright headline quality additionally requires bp_rp in [-0.5,3.0] (colour_ok); excluded bright rows
are counted in summary.txt. All v3 bright ratios under the old calibration are superseded by this
refit and the superseded values are stated in the entry summary/HANDOFF for audit.
