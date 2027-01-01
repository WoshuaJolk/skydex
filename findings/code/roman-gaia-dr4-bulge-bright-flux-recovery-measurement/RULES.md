# RULES - muse_bulgebrightflux: Bright Gaia DR4 stars in Roman bulge (1054) x saturated-flux recovery
Frozen 2026-12-13 BEFORE any Gaia-predicted vs Roman flux ratio, stamp measurement, or outlier was computed for this task.
Seen before freezing: AGENTS_COMMON.md; progress-muse.md (wave/body incl. Wave-15 launch line for muse_bulgebrightflux);
sibling RULES/HANDOFF/code read-only: muse_gaiadr4brightflux (deep 1049/1062/1084, 12 satbleed exposures, bleed-corridor
estimator), muse_gaiadr4lmcbright RULES (LMC 1018/1006 remainder), muse_kepbrightflux folder listing (Kepler field);
muse_satbleed PR1093 prior (bleed lengths only, true-flux recovery explicitly left out); catalogue-only inventories:
exposures_1054.csv counts by filter/date and core-field geometry in code/bulge/common.py (FIELD_RA/DEC, 6 fields),
work/bulge/cat npz completeness by filter, two sample nn_distance medians (F213/F146 npz, catalogue column only),
DR4 bulge tile inventory in work/muse_gaiadr4bulgenew/gaia_dr4/ (file count/columns; reuse read-only, no new TAP).
No L2 pixel of a bright target, no matched-sample flux, and no ratio was examined before this freeze.

## Novelty / dedup gate (2026-12-13, before freezing)
- muse_gaiadr4brightflux (Wave 13): G<13 x 1049/1062/1084 deep fields on the 12 satbleed exposures,
  cached DR4 boxes for those fields. Does NOT include program 1054, bulge filters F087/F213 core-field
  exposures, or bulge crowding/NN gates. This task is the bulge-only counterpart; if that folder later
  extends to 1054, stop as duplicate (predeclared).
- muse_gaiadr4lmcbright (Wave 14): same science in LMC 1018/1006 only. muse_kepbrightflux (Wave 15):
  Kepler-field bright flux only. Neither touches 1054.
- Skydex index check to be re-run at entry build (build_index + match per flagged source); index grep for
  brightflux/saturat at sibling freeze times was 0/none for a recovery entry. No prior
  code/work/skydex muse_bulgebrightflux folder existed at freeze (verified by ls).
Proceed; stop-if-duplicate condition not met.

## Task in one line
For Gaia DR4 stars with G<13 in Roman bulge program 1054 footprints, measure stamp-recovered flux by
crowding-aware aperture growth on L2 images, form ratio to Gaia-predicted Roman flux (calibration from
unsaturated controls in the same filters), report the recovery law per subfield and per filter with frozen
NN-distance (nearest significant neighbour) tiers, and list frozen-gate flux-ratio outliers in an
UNKNOWN-OBJECTS table. No new source is claimed for outliers.

## Machine / gates (brief figures, overriding AGENTS_COMMON defaults where stricter)
1 computing worker. Wait while 1-min load >= 40 before any compute step; never start at >= 48; keep >=1 core
free. nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR threads=1 set in os.environ before numpy import in
every script and in the gated launcher/shell. Own folders ONLY: code/muse_bulgebrightflux/,
work/muse_bulgebrightflux/, skydex/muse_bulgebrightflux/. No git/PRs/publishing/submissions. Other agents
files read-only inputs. No new TAP queries: DR4 sample from cached bulgenew tiles; L4/L2 from public bucket.

## Exposures (frozen selection rule, applied in 01 before pixels)
From data/index/exposures_1054.csv, quality==OK rows only:
- CORE: subfields = the 6 core fields in code/bulge/common.py (FIELD_RA/FIELD_DEC); an exposure is core if
  its (ra_ref,dec_ref) is within 0.05 deg (cos(dec)-weighted) of a field centre. For each field x filter in
  {F146,F087,F213} take the earliest OK core exposure. (Inventory: 18 such exposures, 2026-09-29/30 night 2;
  the trailed 2026-09-15/16 first exposures are thereby excluded by the earliest-night-2 core rule - stated,
  not a post-hoc pixel cut.)
- OTHER FILTERS: for each filter in {F062,F106,F129,F158,F184} take the single earliest OK exposure overall.
  Subfield label for these = nearest core field centre to (ra_ref,dec_ref), distance recorded as diagnostic
  (their pointing grids are offset mosaics, so this label is not an exact footprint statement).
Total planned: 23 exposures x 18 detectors. No exposure dropped after pixels seen; failed reads logged and
their targets counted as failed measurements. Subfield of a matched row = exposure subfield label; per-detector
rows keep det.

## Gaia DR4 sample (cached queries only, frozen)
Read-only tiles: work/muse_gaiadr4bulgenew/gaia_dr4/dr4_*.csv (1361 cone tiles, canaries PASS in that agent log).
01 reads only tiles whose filename centre is within RA 263.5-270.5, Dec -32..-27 (outside that box cannot fall
in a selected 1054 footprint), keeps finite ra/dec/phot_g/bp/rp/pmra/pmdec, G<17.5, dedups by source_id
(first tile wins; count duplicates). Columns used: source_id,ra,dec,pmra,pmdec,ref_epoch,phot_g/bp/rp_mean_mag.
- PRIMARY bright: phot_g_mean_mag < 13.0 and finite bp_rp (=BP-RP).
- CONTROL pool: 13.0 <= G < 17.5, finite bp_rp (unsaturated cuts after Roman matching).
Propagation per row: ref_epoch (fallback 2017.5) to exposure start MJD; dt=(mjd-ref_mjd)/365.25 with
ref_mjd = 57754.0 + (ref_epoch-2017.0)*365.25 (2017.5 -> MJD 57936.6); ra += pmra*dt/(3600e3*cos(dec)),
dec += pmdec*dt/3600e3 (pmra is mu_alpha*). Exposure start MJD from exposures_1054.csv mjd_mid minus half
exptime is NOT used; mjd_mid is used as the epoch (difference <0.001 yr, <<1 arcsec except extreme PM;
separations recorded so failures are visible). [Frozen simplification, stated.]

## Roman matching (frozen, catalogue-only step 01, before any L2)
Per selected exposure, all 18 detectors: remote L4 columns via range-read (lmc/common.py logic copied as
lmccommon.py): ra_psf,dec_psf,x_psf,y_psf,psf_flux,psf_flux_err,kron_flux,aper01/02/04/08_flux,
image_flags,psf_flags,sharpness,is_extended,nn_distance. Projected coords x=(ra-ra0)cos(dec0)*3600,
y=dec*3600 with dec0 = median catalogue dec. KDTree nearest + second-nearest within 1.5 arcsec.
MULTI_MATCH if sep2 < 1.5 arcsec (excluded from headline, counted and tabulated).
Bright kept for stamps: margin 210 <= x_psf,y_psf <= 3878 (401px stamp fits 4088 detector), finite x/y,
not MULTI_MATCH for headline tiers (multi rows still written with tier X). No cut on Roman mag/saturation/
sharpness/is_extended for bright (saturated stars fail such cuts by construction); all recorded.
Controls kept for calibration: matched, not MULTI_MATCH, image_flags bit2==0, psf_flux>0, psf/psf_err>20,
is_extended==False, finite bp_rp, margin as above.
Stamp-measured controls: seeded rng(20261213), up to 60 per filter from the calibration pool.

## NN-distance gates (FROZEN - the bulge crowding discriminator)
Roman nn_distance (nearest catalogue row, any flux) is recorded but is NOT the gate: in 1054 its median is
~0.7 arcsec, so an any-flux gate would discard essentially every bright star over faint undetected-in-Gaia
neighbours that masking already handles. The frozen gate uses the nearest SIGNIFICANT neighbour:
nn_sig_px = pixel distance (from catalogue x_psf/y_psf, same exposure+detector) to the nearest other Roman
source with finite psf_flux >= 0.01 x target psf_flux (target = its own matched catalogue row; self excluded;
if none in detector, nn_sig_px = 9999). Also recorded: nn_sig10_px with the 0.10 threshold, nn_all_arcsec
(Roman nn_distance), and the significant neighbour flux ratio at nn_sig.
Tiers (frozen):
- Tier A (headline): nn_sig_px >= 40.
- Tier B (crowd-sensitive secondary): 20 <= nn_sig_px < 40. Reported separately; never pooled into the
  headline law, except the preregistered fallback: if a filter has <8 Tier-A bright rows, its headline cell
  is flagged unreliable (n<8) and Tier B is shown alongside - the flag is by counts only, decided in 03.
- Tier C (excluded from ratios): nn_sig_px < 20, or MULTI_MATCH (tier X). Tabulated/count­ed, not hidden.
Quality (headline, frozen, applies within tiers): maskfrac100 <= 0.15 AND all four beyond-100 corridor
maskfracs <= 0.30 AND margin pass. Rows failing quality tabulated.

## Stamp estimator (frozen; calio range-read copied read-only from muse_gaiadr4brightflux, est.py logic copied)
Value = data * njy_per_pix (nJy/pix). Per detector-exposure: sky = median finite data, sigma = 1.4826*MAD.
Stamp 401x401 at round(x_psf),round(y_psf), centre 200. Neighbour mask: pixels within 4px of any other
catalogue source (same exp+det, from remote L4 x/y) inside stamp are masked, except pixels within 8px of
target centre (never neighbour-masked). Aperture growth R=[5,10,20,40,70,100]px: F(R)=sum finite unmasked
(pix-sky) in disc; maskfrac/nanfrac per disc. Core: nanfrac in 11x11, peak finite in 11x11.
Corridors 5px wide offsets 11..200 each direction; beyond-100 segments offsets 101..200 (disjoint from R100 disc).
Totals: F_ap100=F(100); F_tot=F_ap100 + sum four beyond-100 segments (PRIMARY recovered flux, as sibling);
F_tot_x = F_ap100 + (+x,-x beyond-100) secondary. NaN contributes 0 (saturated-core loss is measured, nanfrac auditable).
Crowding-aware truncated flux (frozen): Rc = largest R in [5,10,20,40,70,100] with R <= min(100, max(10, 0.5*nn_sig_px));
F_crowd = F(Rc) (no corridors). Correction C_Rc per (filter,Rc) from stamp controls with same Rc (fallback:
pooled-Rc C_filt if a (filter,Rc) control n<10 - counts-based, flagged). R_crowd_corr = (F_crowd/F_pred)/C_Rc.
Shifted control: F40 at (+41,+41)px shift if fits, same masks.

## Gaia-predicted Roman flux (frozen calibration)
Per filter (all 8 pooled across subfields for the fit; subfield split is a diagnostic on ratios, not separate fits):
log10(psf_flux) = a + b*G + c*(bp_rp) + d*(bp_rp)^2 on calibration controls, LSQ, 3 iterations 4-sigma clip.
Report a,b,c,d,n,clipped,RMS dex per filter. F_pred = 10^fit (psf-equivalent nJy). Extrapolation to G<13 stated
wherever used. C_filt = median(F_tot/psf_flux) over stamp controls in Tier A+B passing quality (fallback pooled
all stamp controls if n<10 per filter, flagged). R_corr=(F_tot/F_pred)/C_filt; R=F_tot/F_pred uncorrected;
R_kron=kron/F_pred; R_psfcat=psf/F_pred; R_ap100=(F100/F_pred)/C_filt.

## Headline law + splits (frozen)
Primary rows: bright, Tier A, quality pass. Tables: per (filter,G bin [<10,10-11,11-12,12-13]); per (subfield,filter);
per (subfield pooled filters); per filter; per Gbin; per (filter,predAB bin); per detector wfi01..18 (pooled filters,
n>=8 else flagged unreliable); per NN tier (A vs B, pooled and per filter) and per nn_sig bin [<20,20-40,40-90,>=90 px]
(bins on bright rows incl. Tier C for the bin table only, labelled); growth medians F(R)/F_pred/C per radius per filter
(bright Tier A vs controls); corridor fractions per Gbin; crowding-aware law: median R_crowd_corr per filter and per Rc.
No parametric R(G) fit claimed; binned medians with MAD scatter only.

## Outlier gate (frozen BEFORE ratios seen) -> UNKNOWN-OBJECTS table
Within each filter among Tier-A quality bright rows (fallback by counts: if that filter Tier-A n<20, gate stats from
Tier A+B rows of that filter, flagged): m=median(log10 R_corr), s=1.4826*MAD. Flag if |log10R_corr-m|>max(0.30 dex,5s).
Grouped by Gaia source_id: repeatable deviant = flagged >=2 exposure-rows with consistent sign; single-exposure
deviant listed separately; mixed-sign repeatable listed as its own disposition. UNKNOWN-OBJECTS.csv per flagged row:
source_id, ra/dec (Gaia), G, bp_rp, subfield, exp, filter, det, sep, nn_sig_px, tier, F_tot, F_crowd/Rc, F_pred,
R_corr, R_crowd_corr, R_kron, R_psfcat, catalogue flags/fluxes, nanfrac_core11, maskfrac100, n_meas, n_flag, disposition.
No flagged source claimed as new; coordinator decides follow-up. Latent test: not applicable (known bright Gaia stars
in their own saturating exposure, not new single-date faint sources); stated in entry. Skydex match.py cone per
repeatable source recorded in HANDOFF/tables.

## Controls and planted test (frozen)
1. Unsaturated controls: calibration scatter per filter + C_filt (R_corr~1 by construction; pre-correction scatter is the honesty check).
2. Shifted stamps (+41,+41): F_shift40 vs bright F_tot.
3. Corridor directions vs +x bleed axis (satbleed prior) per G bin; opposite direction control.
4. NN-tier control: Tier B vs Tier A median R_corr per filter (crowding sensitivity measured, not assumed).
5. Planted test (02b): into an empty region (>=210px from any catalogue source) of a real selected L2 detector
   image, one exposure per filter group present in CORE (f146,f087,f213) + f062 representative (frozen list):
   (a) Gaussian sigma1.6px total 1e7 nJy unsaturated; (b) same clipped at 2e5 nJy/pix (satbleed saturated-peak scale;
   if a filter peak scale differs it is still reported as this frozen clip). Identical stamp estimator, zero mask.
   Pass: (a) F_tot within 10% of injected; (b) recovered fraction reported and < (a). Positive control = unsaturated Gaia controls (C~1 expected).

## Figures (frozen list) - viewed before reporting, <=150KB each
fig_ratio.png (R_corr vs G and vs predAB, per filter, Tier A points, Tier B faint, outlier crosses),
fig_growth.png (median F(R)/F_pred/C vs R per filter, bright Tier A vs controls),
fig_nn.png (median R_corr vs nn_sig bin per filter + counts), fig_subfield.png (per subfield x filter median R_corr heat-table style),
fig_detector.png (per-detector median R_corr with n), fig_stamps.png (montage: brightest per core filter + top repeatable deviants if any).

## Entry, credit, staging (frozen)
Entry: skydex/muse_bulgebrightflux/roman-gaia-dr4-bulge-bright-flux-recovery-measurement/, claim_type measurement,
complete claim:/reproduce: blocks naming ALL staged files. House credit EXACTLY:
discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".
Stage <=95 files, <4MB total, <500KB/file, images <=150KB; staging script must FAIL if a limit is exceeded;
leftover-path test as if-grep-then-exit (never bang-grep under set -e), proved by a planted bad file in a scratch
dry run. Offline validator (scripts/check_finding.py --offline on the scratch stage) exit 0 recorded.
No git/PR by this agent; coordinator local check only, PR only for a confirmed new finding (per brief).

## Amendments
None at freeze. Any later change = dated amendment appended here stating what had been seen when made.

## Amendment A1 (2026-12-13, before any stamp measurement or ratio; 01_select catalogue matching still running, no flux ratio seen)
Planted-test centre/mask changed on catalogue-density grounds only: in 1054 a 401px stamp centre >=210px from
every catalogue source does not exist (median nn_distance ~0.7 arcsec in sample detectors inventoried at freeze;
~20k catalogue rows per detector). Frozen replacement: centre = grid point (step 100px, margin 300..3788)
maximising the minimum catalogue-source distance on that detector; estimator = identical stamp estimator WITH
the standard neighbour mask built from that detector catalogue (core 8px unmasked, as real targets), not a zero
mask. Injected Gaussian is centred in the unmasked core, so recovery fraction remains a valid estimator test;
masked real-source pixels are excluded from both planted cases identically. All other planted definitions unchanged.

## Amendment A2 (2026-12-13, before any matched count or ratio; 01 first attempt killed by PID after tile-read progress only)
Tile prefilter tightened for feasibility, sample definition unchanged: 01 now reads only cached DR4 tiles whose
filename centre is within 0.75 deg (cos28-weighted) of at least one selected exposure pointing centre
(ra_ref/dec_ref from exposures_1054.csv). The frozen RA/Dec box prefiler replaced this would-be read of 1207
tiles (several GB, disk-bound); rows outside every footprint could never pass the frozen 1.5 arcsec match, so
the matched bright/control pool is identical in definition. What had been seen when made: exposure table and
tile-read progress only; no matched counts, fluxes or ratios.

## Amendment A3 (2026-12-13, catalogue counts only; no stamp, flux or ratio seen anywhere in this task yet)
Frozen NN/multi-match gates are unworkable in 1054 as written: in the first three core exposures the
01 catalogue stage (run before any pixel/ratio) gave bright tier counts X(multi) 171-212, C(nn_sig<20px)
24-43, B(20-40px) 7-13, A(>=40px) 0 per exposure. Two defects are therefore amended BEFORE measurement:
(1) MULTI_MATCH (any second Roman row within 1.5 arcsec) excludes most bulge bright stars over faint
second rows that do not threaten identity; replaced by an ambiguous-blend flag: second-nearest Roman row
within 1.5 arcsec with psf_flux >= 25% of the matched row (sep2_fluxratio, added in 01; threshold fixed
here before ratios). (2) Tier thresholds on nn_sig_px (nearest neighbour with >=1% of target psf_flux)
are rescaled to the values 01 actually produces: Tier A headline = nn_sig_px >= 10 AND not ambiguous;
Tier B = 5 <= nn_sig_px < 10 AND not ambiguous; Tier C = nn_sig_px < 5 OR ambiguous. Rc crowding-aware
radius definition unchanged (it already floors at 10px). What had been seen when made: per-exposure
tier counts from 01 catalogue matching for 3 exposures, and the nn_distance inventory at freeze.
No F_tot, F_pred, R_corr or outlier had been computed. 01 is patched to compute nn_sig only for bright
rows and calibration-passing controls (speed; same values by construction) and to record sep2_fluxratio;
03 recomputes tiers from nn_sig_px/sep2_fluxratio using this amendment (01 tier column superseded).

## Amendment A4 (2026-12-13, control diagnostics only; no bright-star ratio viewed)
First-pass 03 (which then crashed on a summary-string bug, meas.kind==bright, before any bright law was
printed or inspected by the agent) printed only control-stage diagnostics: per-filter calibration fits and
C_filt = median(stamp F_tot / psf_flux) on stamp controls = f062 2.19, f087 5.39, f106 8.66, f129 37.1,
f146 120.3, f158 35.2, f184 13.8, f213 18.2. A correction of 120x is not an aperture correction; it diagnoses
that detector-median sky subtraction leaves the local bulge crowding background (neighbour wings and
uncatalogued faint-source surface brightness, locally above the detector median) inside the R=100px disc,
dominating faint-control stamps. Frozen estimator change, applied identically to bright targets, controls,
shifted stamps and the planted test, before any bright ratio is examined: stamp sky = median of finite,
neighbour-unmasked stamp pixels at radius >50px from the stamp centre (local annulus background), subtracted
from the stamp. Detector-median sky/sigma are still recorded. The control stamp/psf correction C_filt/C_Rc
then absorbs the (profile-similar) wing level present in that annulus, as in standard aperture photometry.
Calibration fits unchanged (per-filter, as frozen); filters with n_keep<200 or RMS>0.15 dex (f129: n=56,
RMS 0.166 in first pass) are flagged unreliable in the law tables - a counts/RMS-based flag from controls.
What had been seen when made: control calibration coefficients, RMS values and C_filt only, plus the 03
crash traceback. No bright F_tot/F_pred, R_corr median, distribution or outlier had been viewed; the
measurements_ratio.csv written by the crashed run is deleted unread and rebuilt after re-measurement.

## Amendment A5 (2026-12-13, planted + control diagnostics only; no bright ratio viewed)
Chain3 re-measurement with local annulus sky completed all 412 groups, but control diagnostics again show
large-aperture totals are contamination-dominated in 1054: C_filt (F_tot/psf on faint controls) f146 128.7,
f129 41.4, f158 42.7, f213 21.7 (local sky changed these by <15 percent), and the planted test gives
unsaturated F5 recovery 0.99 in every filter while F100/F_tot recovery is 2.1-3.3x (F40 already 1.3x in f146).
The R=100px disc contains the overlapping wings of the dense bulge catalogue sea (median any-flux neighbour
~0.7 arcsec); masking 4px cores does not remove wing surface brightness, and (mean-median) residual over
31,416 px^2 dominates faint controls. Therefore, before any bright ratio is viewed: PRIMARY headline flux =
F_crowd = F(Rc), Rc as frozen (largest growth radius <= min(100,max(10,0.5*nn_sig_px))), corrected by
C_Rc per (filter,Rc) from controls; headline ratio = R_crowd_corr. F_tot (R100+corridors) and R_corr are
retained in every table as a labelled secondary diagnostic. The frozen outlier gate now operates on
log10(R_crowd_corr) with the same threshold formula. Planted pass criterion applies to F10 recovery
(within 10 percent; F5 also reported); F_tot planted fractions are reported as the contamination diagnostic.
What had been seen when made: C_filt values, calibration table, and planted F5/F40/F100/F_tot fractions
from chain2/chain3 control-stage outputs. No bright-star R_crowd or R_corr median, distribution or outlier
was viewed (03 crashed at its summary line in both chains; measurements_ratio.csv from chain3 is deleted
unread before the A5 analysis run).

## Amendment A6 (2026-12-13, AFTER first-pass headline law was seen - stated plainly; fixes driven by catalogue-separation diagnostics on controls/targets, not by individual outliers)
First-pass (chain5) law showed F146 F_pred median 2.6e5 nJy for G~12.4 stars (R_crowd ~5), i.e. a broken
calibration. Separation diagnostics on the catalogue stage (no flux ratios involved in the diagnostic itself):
median bright match separation by filter is 0.006-0.033 arcsec for f062/f087/f106/f184/f213 but 0.63 (f129),
0.66 (f158) and ~1.0 arcsec (f146); f146 has ZERO calibration controls with sep<0.5 arcsec (all 1332 at
sep~1.28 arcsec, slope vs G ~0.00), f129 has 27, f158 has 67 with bright matches mismatched. The f146/f129/f158
catalogue rows matched within 1.5 arcsec are therefore mostly random neighbours, not the Gaia stars, and their
stamp positions are wrong. Fixes, applied in 03 before any re-analysis: (1) calibration fits use only controls
with sep<0.5 arcsec (clean matches); resulting slopes b_G: f062 -0.389, f087 -0.324, f106 -0.268, f184 -0.299,
f213 -0.355 (RMS 0.021-0.050 dex) vs the contaminated all-controls fits (f087 was -0.161). An RP-based fit was
tested on controls and rejected (worse RMS/slopes in every filter). (2) Filters with median bright sep>=0.3 arcsec
(f129, f146, f158) are flagged MATCHFAIL and excluded from the headline law, growth figures and outlier gate;
their rows remain in measurements_ratio.csv/tables with the flag. A filter with <30 sep<0.5 controls gets no
calibration coefficients (F_pred NaN). (3) Headline filters are therefore f062, f087, f106, f184, f213.
What had been seen when made: first-pass per-filter law medians (which exposed the F146 failure), plus the
separation/slope diagnostics above computed from catalogue columns only. No individual bright outlier was
inspected or selected in making these fixes; the frozen outlier gate formula is unchanged (on R_crowd_corr, A5).

## Amendment A7 (2026-12-13, tier x quality counts diagnostic; stated plainly after first-pass law)
The frozen quality gate (maskfrac100<=0.15 and beyond-100 corridor maskfracs<=0.30, inherited from the
sparse deep-field sibling) removes 100 percent of Tier-A rows in f062 and f106, 94 percent in f087, and
0-17 percent in f146/f213/f184. Maskfrac medians (bright Tier A) are f062 0.41, f087 0.27, f106 0.24 vs
f146 0.08, f213 0.10, f184 0.12: the gate selects catalogue depth (rows per detector differ by filter/exposure
class), not stamp validity - masked pixels are excluded from the sums by construction and controls in the
same exposures are masked identically (C_Rc absorbs the mean loss). Headline quality is therefore relaxed
in 03 to maskfrac100<=0.50 AND all beyond-100 corridor maskfracs<=0.60 (retains 1170/1176 Tier-A rows; the
6 excluded rows are the extreme tail), and median maskfrac100 per cell is added to the law tables so the
crowding load is visible per filter. What had been seen when made: tier x quality counts and maskfrac
distributions by filter (estimator/catalogue diagnostics). No individual row or outlier was selected by
this change; the outlier gate formula and UNKNOWN dispositions are unchanged (A5/A6 pools).

## Amendment A8 (2026-12-13, counts diagnostic; supersedes the A6 matchfail criterion)
The A6 matchfail flag used the median separation over ALL bright rows per filter, which is dominated by
Tier-X (ambiguous, mostly mismatched) rows and therefore misclassifies clean filters: all-tier bright sep
medians are >=0.3 arcsec for f087/f106/f062 although their Tier-A sep medians are 0.049-0.151 arcsec and
their sep<0.5 calibration slopes are healthy (A6). Tier-A sep medians by filter are: f062 0.049, f087 0.151,
f106 0.136, f129 0.121, f146 0.831, f158 0.050, f184 0.024, f213 0.029 arcsec. The matchfail criterion is
therefore corrected to the Tier-A median separation (>=0.3 arcsec): only f146 is matchfail on this criterion.
F129 remains excluded from ratios because it has only 27 sep<0.5 controls (no calibration fit, F_pred NaN,
A6 rule). F158 is retained in the headline (Tier-A sep clean; 42 Tier-A rows with finite R_crowd). What had
been seen when made: per-filter Tier-A sep medians and tier x quality counts (catalogue diagnostics).
No bright ratio, outlier or individual row influenced the criterion change.
