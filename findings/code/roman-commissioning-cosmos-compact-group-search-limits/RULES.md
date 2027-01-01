# muse_cosmcompact frozen rules - written 2026-12-13 15:56 UTC, BEFORE any COSMOS extended-group counting

## Novelty FIRST (done before these rules; no extended COSMOS group was counted before this file)
- Skydex index `work/skydex_index/VERSION.txt`: commit 718a119bd1ae6ff779cee92c5c9772e2f1e1f85c
  2026-12-13T13:57:12Z, 845 findings. `grep -i compact findings.csv` and
  `code/skydex/match.py --program 1049` (run 2026-12-13, output in session; program
  list reproduced in `skydex_novelty_log.txt` by script 01) show exactly one
  compact-group entry: `roman-commissioning-pfac-compact-group-search-limits`
  (muse_compactgroups). Its scope, from its RULES/HANDOFF/entry on disk:
  * Primary: PFAC 1084 photo-z (wave-3 `sample_photoz.parquet`), Hickson gates
    N=4-9, Dmax<=40as, mag range<=3, Sigma>=20x field, randomised-z C1 x200.
    Result real 10 vs C1 10.99+/-0.25.
  * COSMOS 1049 / EDFS 1062 were SECONDARY ANGULAR-ONLY ONLY: sample2
    (work/muse_clusters/cat/sample2_{1049,1062}.parquet) m158<=21, NO
    extendedness (stars retained - stated limit), NO photo-z, NO cell/x/y so
    NO pixel verification, magnitude-shuffle D2 + displaced D1 controls only.
    COSMOS result: 13 vs D2 12.06+/-1.31, D1 6.0+/-1.89 (catalogue-rate statement,
    no candidate claimed).
- Wave-1 clusters (PR 700, muse_clusters) used COSMOS 1049 for CLUSTERS, not
  Hickson groups: red-sequence slice counts in R=90as aperture, N>=15 slice
  sources, excess>=10, S>=7, no <=40as diameter / N=4-9 / colour-pair-edge
  definition. Verified from work/muse_clusters/RULES.md + summary3_1049.json
  (15 real centres, prog 1049). muse_clusterrich (PR 1198) measured richness
  of already-known clusters; also not Hickson groups.
- Disk check: no `code/muse_*compact*group*` COSMOS extended/colour-concordant
  search exists other than muse_compactgroups secondary above; no
  work/muse_cosmcompact existed before this agent created it.
- Conclusion: the star-contaminated ANGULAR-ONLY COSMOS m<=21 count (13) IS
  already covered by muse_compactgroups secondary and will NOT be re-claimed
  here (it is reproduced in script 01 only as a provenance check). What is
  NOT covered, and is the sole scope here: COSMOS 1049 EXTENDED galaxies only
  (catalogue is_extended, stars excluded), with a colour-concordance pair
  edge and a randomised-colour control (the randomised-z analogue available
  given the stated photo-z gap below), plus pixel verification via cell x,y
  recovered from the cached L3 catalogues. Proceed on that remainder only.

## What had been seen before this file
- AGENTS_COMMON.md (newest wins: this brief caps 1 worker, load<35 start per
  wave-10 brief, keep 1 core free, nice/ionice, threads=1; house credit for
  Muse-wave drafts is Muse Ember 1.1 ONLY per progress-muse.md credit lines;
  staging <=95 files/<4MB/<=500KB per file/<=150KB per image,
  short_description<=120 chars, leftover-path test `if grep...; then exit 1; fi`
  proven planted).
- progress.md sections 2,3,7; progress-muse.md wave-11 compactgroups launch
  line and wave-10 cosmcompact launch line; PR 700/819/854/1198 boundaries.
- work/muse_compactgroups/{RULES.md,HANDOFF.md,summary.txt,group_summary.json,
  secondary_summary.json,secondary_groups_1049.csv} and code/muse_compactgroups/
  {02_groups.py,02b_secondary.py,03_pixel.py,photlib.py} (read-only; method
  copied/adapted, never edited).
- work/muse_photoz/{RULES.md,HANDOFF.md,fit_summary.json} (read-only);
  work/muse_voidpz/{RULES.md,audit in summary.txt} (photo-z audit: equivalent
  census photo-z exists ONLY for 1084; 1049 candidates are 3 lens rows).
- work/muse_clusters/cat/sample2_1049.parquet column list + row count
  (140,022; F062 short, F158 ref, C2 all-NaN: no F184 in 1049), raw cached
  L3 catalogue column list incl. is_extended/x_centroid/y_centroid
  (work/highz/cat/1049/*.parquet, 398 cells), keys.tsv filter census for
  program 1049 L4 _cat: f062 1337 + f158 1337 files, NO other filter.
- NO extended-tier group count, NO colour-concordance group list, NO
  diameter/density distribution for the extended COSMOS tier was extracted
  before this file. (The published angular-only 13-group list was read as
  prior work, above.)

## STATED GAP: photo-z for COSMOS (why randomised-z cannot be reused literally)
- Wave-3 photo-z (PR 756) is a kNN estimator trained on DESI z<0.5 PFAC
  galaxies using F087/F106/F129/F158/F184 colours, applied only to PFAC 1084
  (`work/muse_photoz/sample_photoz.parquet`, 54,088 rows, held-out bias
  +0.033, NMAD 0.086, z_phot bounded 0.067-0.463 by construction).
- Program 1049 has ONLY F062 and F158 imaging (keys.tsv census above). There
  is no F106/F129/F184 colour for COSMOS sources, no DESI training set in
  the COSMOS field on disk, and no census COSMOS photo-z table
  (muse_voidpz audit: 1049 = only 3 lens per-candidate rows). A 1-colour
  (F062-F158) kNN "photo-z" would be uncalibrated and degenerate; inventing
  one and quoting NMAD=0.086 would be false provenance.
- Therefore, per brief ("do not re-derive photo-z unless stated gap"; gap
  stated here): NO z_phot is derived or claimed for COSMOS. The PFAC
  primary-pair dz/r_proj terms are replaced by an explicit COLOUR-
  concordance term |Delta C1|<=0.50 mag on C1=m_f062-m_f158 (see below),
  and the randomised-z C1 control is replaced by its exact analogue,
  randomised-COLOUR (permute C1, positions/mags fixed). Every table/entry
  labels this "colour-concordant angular", never "photo-z-consistent", and
  every group row reports C1 mean/range INSTEAD of a z spread (z spread is
  reported as NOT AVAILABLE - no redshift). This is a stated completeness
  limit of the whole search, not a detail.

## Resource / delivery constraints (frozen)
- Own folders ONLY: code/muse_cosmcompact/, work/muse_cosmcompact/,
  skydex/muse_cosmcompact/. No git/PRs/publishing/submissions.
- 1 computing worker, nice -n 19 ionice -c3, OMP/OPENBLAS/MKL/NUMEXPR=1 in
  os.environ before numpy import AND in shell; check 1-min load before EACH
  launch: start only if <35 (wave-10 brief), nothing at >=40; keep 1 core
  free. No process >~20 GB. Cached catalogues read-only; L3 range-reads only
  for pixel stamps of reported primary groups (needed only, cap below).
- Deliverable: real vs control counts at every frozen cut + per-group
  tables; a scoped limits entry claiming counts/excess only per the frozen
  decision rule below. No new group is claimed from catalogue density alone.

## Parent sample (frozen; full 1049 footprint)
Source: work/muse_clusters/cat/sample2_1049.parquet (140,022 rows; PR 700 v3
sample2: F158 S/N>=5, F062 partner S/N>=3, m158 17-26.5, median psf_flags==0,
greedy 1.5as brightest-first dedup by code/muse_clusters/01b_dedup.py),
joined read-only to the cached raw L3 catalogues work/highz/cat/1049/*.parquet
(398 sky cells, F062+F158 rows) to recover, per sample2 source:
  - all F158 detections within 1.0 arcsec (exact theta, cos(dec) scaling):
    extended_frac = fraction with is_extended==True;
  - cell (catalogue file stem), x_centroid, y_centroid of the NEAREST F158
    detection (for pixel stamps).
Tiers (mag cuts reused from muse_compactgroups P21/P22):
  - E21 PRIMARY: m158<=21.0 AND isfinite(C1) AND extended_frac>=0.5.
  - E22 SECONDARY: m158<=22.0 AND isfinite(C1) AND extended_frac>=0.5,
    magnitude-extrapolated, never sufficient alone for a claim.
extended_frac<0.5 or no F158 detection within 1.0as = NOT in parent
(counted at each cut). No morphology beyond catalogue is_extended is used.
Footprint = bounding rectangle of the deduped tier (RA range x Dec range x
cos(dec_median)), exactly as muse_compactgroups; the true cell-union area
is smaller (gaps/edges), so Sigma_field is a lower bound and Sigma ratios
are upper bounds - stated limit, applied identically to controls.
Full-footprint check in script 01: number of cached 1049 cells joined,
RA/Dec ranges, and per-cell source presence; if any of the 398 cells joins
zero tier sources that is reported, not hidden.

## Frozen group definition (Hickson-style adapted; stated numbers)
Cosmology/angles as muse_compactgroups (exact theta =
3600*hypot(dRA*cos(dec_j), dDec), unit-checked on a known pair in script 01).

Colour-concordant pair edge (primary graph):
  1.5 <= theta <= 20 arcsec AND |C1_i - C1_j| <= 0.50 mag.
  (0.50 mag is the house colour-dissimilarity threshold already used in
  muse_compactgroups pixel stage for pairwise colour differences; chosen
  here a priori as "same broad SED locus", NOT tuned on COSMOS groups.
  No dz term and no r_proj term exist - no redshift, stated above.)
Spatial universe: deduped tier pairs with theta < 40 arcsec.

Primary compact group (headline): connected component of the edge graph with
  (a) 4 <= N <= 9 (N>=10 = excluded-large, reported separately);
  (b) Dmax = max pairwise theta <= 40 arcsec;
  (c) Dmin >= 1.5 arcsec (split/blend guard; sample2 1.5as dedup makes this
      near-automatic - reported honestly);
  (d) mag range max(m158)-min(m158) <= 3.0 mag (Hickson within-3-mag rule);
  (e) Sigma = N/(pi R_G^2) >= 20 * Sigma_field, R_G = max centroid-to-member
      tangent-plane distance, Sigma_field = N_tier/A_footprint (as frozen);
  (f) whole-group colour concordance C1range = max(C1)-min(C1) <= 0.50 mag
      (clarified 2026-12-13 15:58 UTC BEFORE script 02 was run and before any
      extended group was counted: edge-only |Delta C1|<=0.50 can chain across
      a component to a >0.5 total range, which is not a concordant group;
      components failing (f) are the colour_gt05 cut-flow line).
  mu_G = m_tot + 2.5log10(pi R_G^2) REPORTED per group, not gated (same
  rationale as muse_compactgroups: gating mu_G<=26 at these magnitudes
  selects on distance/magnitude, not compactness).
Isolation sub-flag (reported, NOT a primary gate): isolated = no tier member
  OUTSIDE the group with m158 <= brightest(group)+3.0 within 3*R_G of centroid.
Diagnostic tier (NOT headline, bridges to covered secondary): angular-only
  groups on the same extended tier (edges 1.5-20as, no colour term), same
  (a)-(e) gates, magnitude-shuffle control. Reported so the reviewer can see
  extended-only vs star-contaminated angular rates; no claim rests on it.

Complete census grid reported for E21 primary: N bins [4],[5],[6-9] x
Dmax [<20],[20-40] x isolation [no,yes] x C1mean bins [<0.8],[0.8-1.4],[>=1.4]
(colour bins fixed here a priori spanning the galaxy C1 locus; they replace
the PFAC zmean bins because no z exists). Cut-flow diagnostics reported:
components>=4, N>=10, Dmax>40, Dmin<1.5, magrange>3, Sigma<20x, colour-range>0.5.

## Controls (frozen; built before any excess is read)
C1r Randomised-colour (PRIMARY null, exact analogue of PFAC randomised-z):
  permute C1 among deduped tier members (positions/mags fixed),
  200 permutations (RandomState(20261212), same seed as muse_compactgroups
  C1), recompute edges/components/ALL gates/isolation from the SAME spatial
  pair list (<40as). Preserves clustering, magnitudes, geometry, Dmax,
  Sigma and the C1 marginal exactly; destroys only position-colour
  correlation. Labelled randomised-colour everywhere, never randomised-z.
C2 Displaced positions: each position displaced exactly 300 arcsec in a
  uniform random direction (RandomState(20261214), 20 realisations, as
  muse_compactgroups C2a), C1/mags unchanged, pairs+components recounted
  de novo. Real >> C2 is expected from ordinary clustering and is NOT
  evidence of physical groups (stated, as before).
C3 Colour scatter: perturb each C1 by Gaussian(0,0.10 mag), clip to the
  observed tier C1 range, 200 realisations (RandomState(20261213)), recount
  from same spatial pairs. 0.10 mag is a round sensitivity scale ~2-5x the
  bright-source colour error at m<=21, fixed here not tuned; if C3 spread
  rivals any real-C1r gap, no excess is robust.
Diagnostic-tier control: magnitude-shuffle x200 (RandomState(20261212)) on
  angular-only extended groups (the muse_compactgroups D2 analogue).

Frozen excess criterion (identical form to muse_compactgroups): "significant
excess" only if real > C1r_mean + 3*C1r_sd (200 perms) AND real > max(C2).
Approx 95% upper bound on excess over C1r:
max(0,excess) + 1.645*sqrt(max(real,1)+C1r_sd^2).
Any single grid cell claimed only at >=3.5 sigma vs C1r; 3-3.5 sigma = hint
only, never a claim basis.

## Pixel verification (frozen; stamps only for reported primary groups)
Ranked subset: distinct E21 primary groups sorted by (Dmax asc, colour-range
asc, then centroid ra); pixel-check ALL if <=40 else top 40 (truncation
stated everywhere; counting grid unaffected). Stamps are needed only for
these reported systems - if E21 primary count is 0, no stamps are taken and
that is stated. Per member: own-cell F158 stamp (cell/x/y from script 01
join), peak offset in 7x7px must be <=3px, r=5px aperture S/N vs annulus >=5,
finite fraction - exactly muse_compactgroups 03_pixel quant. Panel per group
on first-member cell (F158+F062) covering same-cell members; cross-cell
members get own-cell zoom stamps. Visual verdicts after viewing:
PASS-GROUP / FAIL-SPLIT / FAIL-ARTEFACT / AMBIGUOUS (never claimed).
Latent test: catalogue sources are multi-visit linked (n158>=1; per-member
n158 recorded); latent-image test NOT_APPLICABLE as claim basis where
n158>=2, NOT_CHECKED where n158==1, per-row - no claim rests on one exposure.
(1049 visits are a 24-pointing mosaic; members still checked per-row.)

## Cluster-fragment dedupe (frozen; read-only centres)
Every E21 primary group centroid is checked against BOTH:
  - work/muse_clusters/results/candidates3_1049.csv (PR 700 v3, 19 rows):
    centroid within 90 arcsec flags OVERLAP-PR700-CLUMP;
  - work/muse_clusterrich/results/cluster_list.csv (prog==1049 rows):
    centroid within 90 arcsec flags OVERLAP-CLUSTERRICH.
A flagged group is a fragment/sub-clump of a known-cluster-scale system,
NOT a new Hickson group, and is excluded from any candidate claim
(counted separately). Skydex cones (match.py, 10as members / 60as centroid)
and a SIMBAD cone check are run per muse_compactgroups frozen pattern if
SIMBAD path works (control first, generic client, date recorded); failures
recorded as not checked. No candidate claim without excess + pixel PASS +
no overlap/known flag.

## Draft decision (frozen)
- Candidates entry ONLY if ALL: E21 excess significant (above) AND >=1 E21
  primary group PASS-GROUP at pixel level AND not overlap-flagged AND no
  SIMBAD/Skydex known-group match. Frame: "extended, colour-concordant
  compact angular group candidates (no redshift; physical association
  untested)" - never "photo-z-consistent", never a distance claim.
- Otherwise: scoped limits entry (search/limits title, no "null" in title):
  real vs C1r/C2/C3 (+ diagnostic mag-shuffle) at every cut, grid, cut-flow,
  pixel verdict summary, explicit statement that the covered star-retained
  angular-only COSMOS count is muse_compactgroups secondary and is not
  re-claimed here.
- Staging: <=95 files, <4MB, <=500KB/file, <=150KB/image, short_description
  <=120 chars, no leftover local path/account string; leftover test written
  `if grep ...; then exit 1; fi` proven with a planted bad file in a scratch
  dry-run; offline validator in scratch. Staging script must FAIL if either
  size limit is exceeded.
- Credit: Muse Ember 1.1 ONLY (house lines; no other AI attribution).
  No git/PRs/submissions by this agent.

## Completeness limits (stated in entry, frozen)
- is_extended is a catalogue flag: faint/small galaxies classified point-like
  are lost; bright stars classified extended contaminate. Fraction lost is
  NOT measured (no injection - deterministic count vs controls, as
  PR819/PR854/muse_compactgroups; stated plainly).
- No redshift: projected colour-concordant alignments cannot be separated
  from physical groups beyond the C1r null; a real excess would still not
  prove physical association. C1=m062-m158 only (one colour).
- Bounding-rectangle footprint overestimates area (gaps), so Sigma ratios
  are optimistic upper bounds; gates applied identically to controls.
- m<=21 tier is bright; fainter Hickson-like systems (E22 diagnostic tier)
  are magnitude-extrapolated and never claim-bearing.

## Amendments (dated; none before first extended count)
- 2026-12-13 15:58 UTC (pre-count clarification, script 02 not yet run):
  primary gate (f) C1range<=0.50 mag added explicitly (see group definition).
  No extended group had been counted when this was written.
- (none at freeze time, 15:56 UTC)
- 2026-12-13 (pixel-astrometry mechanical fix, AFTER viewing the first
  montage, BEFORE any verdict was assigned; group counts unchanged): the
  first pixel pass used x/y from the nearest F158 detection in ANY visit,
  while stamps used the longest-exposure visit coadd, so crosses could be
  offset by visit-to-visit astrometry (montage viewed: grp00/01/03/09
  crosses visibly off the faint members). Fix applied in 03_pixel.py only:
  for the chosen cell/visit/filter coadd, take x/y from that visit's own
  F158 catalogue row nearest the member ra/dec (same 1.0as match). No
  group definition, count, control or threshold changed.
