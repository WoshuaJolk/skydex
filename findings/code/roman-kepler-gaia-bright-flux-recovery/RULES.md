# muse_kepbrightflux RULES — frozen 2026-12-13T21:48Z, BEFORE any Gaia-predicted vs L2-recovered flux ratio

Task: Bright Gaia DR4 stars (G<13) in the Roman Kepler tile (program 1087)
x Roman saturated flux recovery: L2 aperture growth including PSF wings
and bleed column vs Gaia-predicted F146 flux. Frozen outlier gates,
per-detector and per-filter splits, unsaturated controls. Headline =
UNKNOWN-OBJECTS table (flux-ratio outliers passing all vetting below).

Machine/folders (task brief): ONLY code/muse_kepbrightflux/,
work/muse_kepbrightflux/, skydex/muse_kepbrightflux/ in the shared
project tree, accessed via ssh to the shared machine. Max 1 computing worker; start a
worker only while 1-min load <40, NEVER at >=48 (rechecked before every
launch); nice -n 19 ionice -c3; OMP/OPENBLAS/MKL/NUMEXPR threads=1 set in
os.environ BEFORE numpy import in every script and in the shell;
<=~20 GB/process. No git/PRs/submissions. Read-only reuse of other agents'
caches and code (copied, never edited). No re-download of L4 catalogues
already cached; L2 _cal read by HTTP range only (data+dq), nothing bulky
retained. Offline validator and staging are short single steps (gate-exempt
per AGENTS_COMMON).

## Novelty / dedup gate (done 2026-12-13 before this freeze; PASSED)
- Skydex index (work/skydex_index, commit 732db32d 2026-12-13T15:44:33Z):
  `match.py --program 1087` lists 20 entries (PM batch, WD forced photometry,
  transit recovery, flares, ONE single-object DR4 accelerating-WD entry).
  No bright-star saturated-flux-recovery / Gaia-predicted-flux entry for 1087.
- Sibling gaiadr4brightflux (deep fields 1049/1062/1084): at freeze its folders
  contain only calio.py + gated_run.py copied in (no RULES, no counts, no
  entry). Its footprint is the deep fields, NOT 1087. This task is its Kepler
  remainder (single filter F146). calio.py range reader is copied read-only
  (provenance stated in the copy).
- Sibling gaiadr4lmcbright (LMC 1018/1006): no code/work/skydex folders exist
  on disk at freeze; stated footprint is LMC, disjoint from 1087.
- Distinct predecessors (read, not duplicated): muse_satbleed (bleed-trail
  length/luminosity vs AB in 1049/1062/1084, no total-flux recovery vs a
  Gaia prediction, no 1087); muse_psfhalo (L2 wing surface-brightness profile
  16-18.5 mag, no saturated total, no Gaia prediction); muse_persistence
  (next-exposure latents); muse_kepgaia4new/kepxp4/kepnss4/kepvar4 (DR4 match
  existence/classification/variability x 1087, no flux-ratio measurement);
  muse_keppmroman (Roman-only PMs x 1087).
Verdict: Kepler-tile G<13 saturated-flux recovery vs Gaia prediction is NOT
substantively covered. Proceed. (If it had failed: stop with HANDOFF, no counts.)

## Footprint and filter split (frozen)
Program 1087 Kepler tile ONLY: 988 L4 exposures, F146 ONLY (single filter;
per-filter split therefore has exactly one stratum, stated in every table —
no other filter exists in this program's cache or this task).
Footprint = work/pm/kepler1087/footprint_det.csv (17,784 exposure-detector
footprints, 145.5 deg^2 covered >=once) and cones.csv (314 cones r=0.5 deg).
Dates 2026-10-09 (227 exp), 2026-10-10 (127), 2026-11-03 (634).
Field Roman epoch = median MJD of footprint_det.csv (computed, recorded).

## Gaia bright sample (frozen; Gaia-first, no ratio seen yet)
Source (read-only reuse, no new TAP query): work/muse_kepgaia4new/gaia/
gaia4_1087.csv (DR4 cone union, 314 cones; columns source_id, ra, dec,
pmra/pmdec+errors, parallax+error, phot_g/bp/rp_mean_mag, ruwe, ref_epoch).
Read in chunks; dedupe by source_id.
Primary sample: phot_g_mean_mag < 13.0, finite ra/dec.
Recorded per source: G, BP, RP, bp_rp (computed), pmra/pmdec, parallax,
ruwe, ref_epoch. No ruwe/parallax cut in the primary sample (recorded only).
Propagate with pmra/pmdec from ref_epoch (per-row if finite else 2017.5) to
the field Roman epoch (cos(dec) RA term). Gaia-neighbour distances computed
within the sample+cache rows with G<17 (nearest other source, arcsec).

## Roman matching and target selection (frozen, before L2 ratios)
Roman consolidated cache (read-only): work/pm/kepler1087/obj.parquet
(raMean/decMean + mag per consolidated row). Match propagated Gaia position
to nearest obj row: matched iff sep <= 1.0 arcsec (units sanity: median sep
of matches reported; if median >0.3 arcsec, STOP and diagnose).
Per-exposure detections (read-only): work/pm/kepler1087/roman/*_f146.parquet
(988 files; columns ra_psf/dec_psf/x_psf/y_psf/psf_flux/sharpness/det/
image_flags etc.). For each matched Gaia source, collect detections within
1.0 arcsec of the propagated position across exposures.
Eligible L2 detection (ALL): 320 <= x_psf <= 3768 AND 320 <= y_psf <= 3768
(4088x4088 detector; disk R=100 + bleed corridor to |dy|=300 fits);
finite x/y. Best eligible detection = highest psf_flux_err-based S/N
(psf_flux/psf_flux_err) among eligible; ties -> earliest exposure id.
Isolation (ALL for headline bright sample): nearest other Gaia source with
G<17 at >=10 arcsec from propagated position AND nearest other obj.parquet
row >=10 arcsec. (Recorded either way; failing sources are counted, not measured.)
Colour eligibility for headline: finite bp_rp AND bp_rp within the catalogue
control colour range defined below (computed before bright L2 measurement;
sources outside are measured if selected but flagged COLOUR-EXTRAP and
excluded from UNKNOWN-OBJECTS headline).
Cap (frozen, seeded): at most 64 headline bright targets. If more pass all
cuts, seeded subsample (numpy default_rng(20261213), no replacement) stratified
by G bin (<11, 11-12, 12-13) proportional... implemented as: shuffle within
each bin with that seed, round-robin across bins until 64. Count passing
before cap is reported (the census denominator). If fewer pass, take all.

## Catalogue colour transform (frozen form; fitted on UNSATURATED controls only)
Catalogue calibration set (built before any bright L2 read): Gaia DR4 matched
(<=1.0 arcsec, propagated) to work/muse_kepgaia4new/sample_1087.parquet rows
(F146<=20, >=3 detections) with 14.0 <= G <= 19.0, finite bp_rp, Roman
median mag_f146 in [16.0, 20.5] (unsaturated regime; sample sharpness-cut
already applied upstream), isolation: Gaia nn(G<17) >=5 arcsec (recorded).
Fit (frozen form): magF146_psf = a + b*(G-16) + c*(bp_rp-1) + d*(bp_rp-1)^2
by least squares, then 2 iterations of 3-sigma clipping (residual sigma =
1.4826*MAD). Record a,b,c,d, n, clipped n, residual MAD (mag and dex).
Colour range = [1st, 99th] percentile of bp_rp in the clipped calibration set.
Predicted flux for any Gaia source: F_pred[nJy] = 10^((31.4 - magF146_pred)/2.5).
This transform is fitted ONLY on catalogue-unsaturated controls; it is applied
to bright stars by extrapolation in G (colour range gate above applies).

## L2 aperture-growth estimator (frozen; IDENTICAL for bright and controls)
Images: L2 *_cal.asdf per (exposure, detector) read by HTTP range requests
(copy of the gaiadr4brightflux/satbleed calio reader into this folder;
data+dq only, nothing written to disk). Pixel value = data * njy_per_pix
(nJy/pix) from file photometry metadata. Keys from data/index/keys.tsv:
roman/public/1087/L2/<exp>_0001_wfi<DD>_f146_cal.asdf pattern (verified in
00_stepzero against keys.tsv before any measurement; exact key logged per read).
Sky: median of finite data pixels sampled every 4th pixel over the whole
detector (recorded per image). Finite pixels used regardless of DQ bits
(saturated core/trail pixels ARE the signal; non-finite pixels excluded and
counted). DQ saturated fraction in core recorded as diagnostic.
Centre: catalogue (x_psf, y_psf) float; integer centre column/row = round.
Neighbour mask: pixels within 6 pix of any OTHER catalogue source centre in
the same exposure-detector L4 file (all rows with finite x/y), except pixels
within 10 pix of the target centre are never neighbour-masked.
Growth (cumulative, sky-subtracted, neighbour-masked pixels excluded from sums):
disk sums F_disk(R) for R in [3,5,8,12,20,35,60,100] pix.
Bleed corridor: columns cx-2..cx+2 (5 cols), dy segments (+y: 101..300,
-y: -300..-101 relative to cy) — i.e. corridor OUTSIDE the R=100 disk along
the column axis, both signs separately and summed (F_corr). Corridor masked
fraction recorded. (Column axis = detector y, per satbleed bleed-axis finding;
row-direction corridor at dx segments is measured as a rotated control.)
HEADLINE recovered flux: F_rec = F_disk(100) + F_corr(+y outside 100) + F_corr(-y outside 100).
Also recorded: F_disk(60)+corridor outside 60, row-corridor control flux,
peak pixel (5x5 max, sky-sub), n_satDQ within 5 pix, aperture masked fractions.
Per-target flags (frozen): MASKBAD if masked fraction >0.05 in disk100 or
>0.30 in corridor; EDGE if centre margin <320 (already eligibility).
MASKBAD targets are excluded from headline UNKNOWN-OBJECTS (reported separately).

## Unsaturated L2 controls (frozen selection; SAME estimator)
From the catalogue calibration set (clipped inliers), select 40 controls:
seeded (rng 20261213) stratified by bp_rp tertile and G (14-16.5, 16.5-19),
isolation Gaia nn(G<17) >=10 arcsec, with an eligible L2 detection (margin
rule above; best detection = highest S/N as for bright). Measure with the
identical L2 estimator. Controls define:
  logR = log10(F_rec / F_pred) per star (F_pred from frozen transform),
  med_c = median(logR_controls), sig_c = 1.4826*MAD(logR_controls).
FROZEN OUTLIER GATE (formula fixed here, numbers from controls only):
  thr = max(0.25 dex, 4.0 * sig_c)
  outlier iff |logR - med_c| > thr.
Expected false rate from controls reported by applying the identical gate to
each control (leave-in count stated; with n=40 this is a sanity count, and
the 4-sigma Gaussian expectation ~0.006% one-sided is stated alongside).
Also controls: rotated (row) corridor flux / F_rec ratio distribution.

## Bright measurement and repeats (frozen)
Measure F_rec for every selected bright target (cap 64) in its best eligible
detection. For headline outliers only (gate above, pre-vetting): measure a
second eligible detection (next-best S/N in a DIFFERENT exposure; if none,
record SINGLE-EXPOSURE) and require logR sign agreement within thr of first
for UNKNOWN-OBJECTS tier; disagreement -> tier REPEAT-FAIL (reported, not headline).
Per-detector split: median logR and outlier counts by detector (wfi01..18,
n shown; n<3 flagged unreliable). Per-filter split: F146 only (single stratum).
Also split by G bin (<11, 11-12, 12-13) and by bp_rp tertile (diagnostics).

## Vetting of outliers (frozen; UNKNOWN-OBJECTS = pass ALL)
Required: (1) gate pass; (2) repeat agreement (or SINGLE-EXPOSURE flagged tier
below headline — SINGLE-EXPOSURE objects go in a separate table, not headline);
(3) not MASKBAD in either measurement; (4) colour in calibration range;
(5) isolation cuts pass (already); (6) peak pixel saturated-DQ count >0 OR
G<13 saturation expectation recorded (unsaturated-looking bright outlier =
suspicious, downgraded tier); (7) no Skydex match <2 arcsec (match.py,
index version recorded; known-object disposition per object);
(8) SIMBAD disposition attempted via TAP cone with must-return canary
(control source must return); failures recorded NOT CHECKED with reason;
(9) latent/persistence: out of scope as a *detection* claim (these are bright
Gaia-known stars, not faint single-date sources) — stated inapplicable with
reason; multi-exposure repeat (item 2) is the persistence-relevant check.
UNKNOWN-OBJECTS table columns: source_id, ra/dec (Roman epoch propagated Gaia),
G, bp_rp, F_pred, F_rec (+repeat), logR, gate thr, detector(s), exposure(s),
flags, Skydex/SIMBAD disposition. Measured vs inferred separated in text.

## Planted test (frozen; before trusting bright ratios)
Inject into an empty region (no catalogue source within 400 pix) of ONE real
selected L2 detector image: synthetic star = circular Gaussian sigma=1.5 pix
(total flux F_in) + column bleed rectangle 5 cols wide, dy to +250, uniform
per-pixel amplitude carrying 30% of F_in, + sky already present. Run identical
estimator (neighbour mask = real catalogue). PASS iff recovered F_rec within
10% of F_in and F_disk(100) alone recovers < F_rec (bleed term needed).
Report numbers; if FAIL, estimator numbers are not trusted — fix is an
AMENDMENT (dated, below) and re-plant before bright measurement. Also plant a
pure-Gaussian (no bleed) case: F_rec must recover >=99% (wing check).

## Figures (frozen list; all viewed before reporting)
fig_growth.png (median growth curves bright vs controls, normalised),
fig_ratio_vs_G.png (logR vs G, gate band, controls + bright),
fig_ratio_detector.png (per-detector median logR bright),
fig_colour_transform.png (calibration magF146 vs G coloured by bp_rp + residuals),
fig_stamps_outliers.png (L2 stamps of any outliers / brightest exemplars),
fig_corridor.png (corridor +y/-y/row control sums vs F_disk60 for bright).
Empty/broken figures must be regenerated from tables and re-viewed (wave lesson).

## Amendments (dated; may only remove objects or fix bugs, never loosen gates)
- A1 (2026-12-13T21:53Z, BEFORE any L2 measurement or flux ratio; stepzero counts and one
  crashed catalogue build only): (i) Sibling recheck — muse_gaiadr4brightflux and
  muse_gaiadr4lmcbright folders appeared in full after this freeze; their RULES confirm
  footprints deep 1049/1062/1084 and LMC 1018/1006 respectively, disjoint from 1087.
  Dedup verdict unchanged (proceed, Kepler only).
  (ii) Estimator bugfix from read-only priors: satbleed (PR1093) bleed lengths are comparable
  in all four directions (xp/yp/xm/ym medians 8/7/8/6 px at AB<17) with +x as nominal axis;
  the deep sibling's primary F_tot likewise sums all four beyond-100 corridors. Headline
  F_rec is therefore amended to F_disk(100) + (+x,-x,+y,-y corridor segments beyond R=100
  to 300 px, 5 px wide each); the planted bleed is injected along +x. Gate formula, sample,
  caps and vetting unchanged. (iii) Code bugfixes with no definitional effect: 01 obj_nn
  indexing/scale crash; 00 exposure-date MJD origin (1858-11-17, not 2000-01-01).
- A2 (2026-12-13, before any ratio): 01 calibration join bugfix — positional assignment
  instead of index-aligned join (which produced NaN Gaia columns and crashed the NN query).
  No definitions changed. Catalogue-stage counts seen: bright matched obj<=1as n=9,418,
  median sep 0.139 arcsec; isolation-passing bright candidates n=2,675 (cap-64 denominator).
- A3 (2026-12-13T21:59Z, before any completed detection scan or ratio; first scan reached
  only 100/988 files in ~5 min at load ~26): selection procedure amended for I/O feasibility.
  Bright: seeded (20261213) stratified preselection of 192 from the 2,675 isolation candidates;
  detections scanned only in footprint-bbox-covering exposures (0.02 deg expansion) for those
  192; eligibility/best/second as frozen; final cap 64 by seeded (20261214) stratified
  round-robin among eligible preselected. Controls: pool restricted to sample_1087
  margin-eligible best detections (best_x/best_y in [320,3768]); their best detection is the
  sample best_exp/best_det/x/y; cap 40 seeded stratified as frozen. Gates, estimator,
  vetting, colour range and denominators (2,675 candidates; preselected/eligible counts
  reported) unchanged. No-peeking: no flux ratio had been computed when A3 was made.
- A4 (2026-12-13, before any of this task's L2 measurements/ratios; chain in 02 scan):
  saturated L2 cores can be partly non-finite (deep sibling measurements.csv:
  nanfrac_core11 up to 0.53, disk100 nanfrac <=0.008). Estimator now records
  nanfrac_disk100/nanfrac_r5/nanfrac_core11 per target (non-finite pixels contribute
  0, as before); maskbad additionally flags NANBAD nanfrac_r5 > 0.05, excluded from
  headline UNKNOWN-OBJECTS in both first and repeat measurements. Counts reported.

## Deliverables (frozen)
Scripts code/muse_kepbrightflux/ with run_all.sh (gated launcher: load<40
start, never >=48, 1 worker, nice/ionice, threads=1) listing commands in order;
outputs work/muse_kepbrightflux/; draft entry staged under
skydex/muse_kepbrightflux/ with staging limits enforced by the staging script
(<=95 files, <4 MB total, <=500 KB/file, <=150 KB/image; fails if exceeded),
leftover-path test as if-grep-then-exit proven with a planted bad file in a
scratch dry run, offline validator (check_finding.py --offline) exit 0 logged.
claim:/reproduce: blocks complete in the entry. HANDOFF.md in work/.
Credit EXACTLY: discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by
Muse Ember 1.1 (AI agent) on the public products".
