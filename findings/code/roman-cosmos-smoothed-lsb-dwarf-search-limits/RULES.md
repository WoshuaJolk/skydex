# muse_cosmodwarf: smoothed low-surface-brightness dwarf search in COSMOS (1049) — FROZEN RULES

Frozen 2026-12-13 16:01 UTC, BEFORE any detection map, survivor list, or
pixel inspection was made for this search.

## Novelty gate (done before this freeze; result: PASS — proceed)
- Skydex index rebuilt 2026-12-13 (commit 732db32d60d003694e5d988e3ccd8bb70e2dcbb2,
  864 findings). `match.py --program 1049` lists ~95 findings mentioning program
  1049; none is a smoothed low-surface-brightness (LSB) dwarf search.
  Smoothed-dwarf coverage on disk: muse_smoothdwarfs / PR 914 (4x4 blocks in
  1062 EDFS + 1084 PFAC), muse_smoothpfsc / PR 1132 (full 1084 PFAC footprint),
  muse_lmcsmooth / PR 1215 (LMC 1018) — none covers 1049/COSMOS.
- Distinction from same-field searches (which do NOT cover this method):
  muse_satclumps (COSMOS+EDFS resolved point-source overdensity clumps from
  catalogues; masks compact sources and looks for diffuse smoothed light
  here, the opposite signal) and muse_voidgal (matched mag/colour/size
  population tests inside frozen PR851 4-arcmin 2D void apertures; no diffuse
  light detection). Those position lists are used read-only for dedupe only.
- Therefore this search is the 1049 remainder of the smoothpfsc/lmcsmooth
  programme, not a duplicate. If it had been covered, the outcome would have
  been STOP with HANDOFF.

## Disclosure of what was already seen (required)
Seen before this freeze, read-only: AGENTS_COMMON.md; progress.md §§2,3,7;
progress-muse.md (smoothpfsc/lmcsmooth/wave-11 rows); frozen RULES/HANDOFF/code
of muse_smoothpfsc and muse_lmcsmooth and wave-6 muse_smoothdwarfs (machinery
reused with provenance below); Skydex match.py --program 1049 output above;
keys.tsv inventory counts for program 1049 L3 (398 distinct F158 cells, 398
F062 cells, all intersecting the 398 cached-catalogue cells in
work/highz/cat/1049/); column names and row counts of read-only catalogues
work/muse_clusters/cat/sample2_1049.parquet (140,022 rows) and
merged_1049.parquet (399,501 rows, all fl158>0, 1,773 with m158<17);
satclumps candidates_1049.csv mode counts (real 1) and voidgal
centres_1049.csv (512 eligible centres, 109 void_full) row counts only.
No 1049 coadd pixel data was downloaded or viewed, and no detection/survivor
was computed, before this freeze.

## Footprint definition (frozen, exact)
Primary filter F158, program 1049 (COSMOS), ONE coadd per distinct sky cell:
- Candidate cells = distinct sky-cell names with at least one
  roman/public/1049/L3/r01049_p_<visit>_<cell>_f158_coadd.asdf key in
  data/index/keys.tsv, INTERSECTED with the cached-catalogue cells in
  work/highz/cat/1049/<cell>.parquet (the cells from which the read-only
  merged/sample2 1049 catalogues were built; catalogue_mask needs catalogue
  sources there). Inventory at freeze (01_inventory.py, metadata only):
  398 distinct F158 cells, 398 cached cells, intersection = 398 cells
  (no exclusions either way; excluded lists are empty files).
- Chosen coadd per cell (deterministic, frozen): the lexicographically
  earliest F158 visit containing the cell (visit chosen counts:
  v01001001002001 242 cells, v01001001002002 153, v02002001002001 1,
  v02002001002002 2). Chosen coadds are fetched by HTTP range requests
  (data block only) one cell at a time and never retained on disk; only
  binned superpixel npz maps (sb/w/fin/WCS) are retained (<~20 GB total).
- EXCLUDED areas (stated): (a) repeat/duplicate F158 coadds of an
  already-chosen cell in other visits (not searched separately — would
  double-count the same sky at different depths; per-cell empirical MAD
  noise absorbs depth differences, per-cell resid sigma/noise reported);
  (b) all non-F158 filters except F062 second-filter checks for provisional
  diffuse survivors (1049 L3 exists only in F062+F158 per keys.tsv);
  (c) any cell failing download/parse (recorded failed, excluded, no
  substitution).
- Searched area reported per cell and summed = finite, unmasked-usable
  (w>=0.3), edge-trimmed superpixel area (0.55 arcsec superpixels), exactly
  as smoothpfsc cells.csv. Nominal cell area 5000x5000 native at 0.055
  arcsec = 0.00584 deg2. Unique-sky area (tangent-plane raster) and
  sky-deduped survivor counts within 10 arcsec are reported additionally,
  because chosen coadds from different visit tessellations may overlap on
  the sky (smoothpfsc Amendment 2 precedent); per-cell pipeline counts
  remain the headline detection counts.

## Statistic (frozen; smoothpfsc/wave-6 verbatim, provenance stated)
Provenance: code/muse_smoothpfsc/sd_lib.py + l3io.py copied read-only into
code/muse_cosmodwarf/ (wave-6 muse_smoothdwarfs core, carried verbatim into
muse_smoothpfsc), with only the program/footprint/second-filter constants
changed as declared here. No other code is edited.
Masking (wave-6 RULES M1 as replaced by Amendments 2-3, via smoothpfsc):
source list = sample2_1049.parquet plus merged_1049 rows with m158<17
(catalogue_mask further requires fl158>0); radii (icl A4 exactly):
m<17:20, <18:12, <19:8, <20:5, <21:3, <22:2, <24:1.2, else 0.8 arcsec.
M2: non-finite native pixels excluded; superpixel usable if unmasked-finite
fraction >=0.3; value = mean SB (nJy/arcsec2; MJy/sr x 1e15/206265^2) over
unmasked finite native pixels only. M4: coverage weight w = unmasked-finite
fraction per superpixel.
Binning: 10x10 native to 500x500 superpixels of 0.55 arcsec.
Background/detection (wave-6 D1-D5 via smoothpfsc, verbatim):
D1 per-cell block-median background: 8x8-superpixel blocks (4.4 arcsec),
block = median SB over usable superpixels (empty blocks take cell median);
median-filter block grid 15x15 (~66 arcsec); bilinear upsample to 500x500 by
block centres (map_coordinates). Residual = SB-background on usable
superpixels, 0 elsewhere (w=0).
D2 normalised Gaussian smoothing G(resid*w)/G(w) at sigma 1.5, 3, 6 arcsec
(scipy gaussian_filter, mode=constant).
D3 noise per cell/kernel: 1.4826 x MAD of smoothed residual over
superpixels with w>=0.5 and >=30 superpixels from edge. S/N = smoothed/sigma.
D4 peaks: local maxima (maximum_filter footprint ceil(2*sigma) odd) per
kernel; deduped across kernels within 10 arcsec keeping highest S/N. Counts
at S/N >=4,5,6,7,8,10 per kernel and deduped. SURVIVOR (inspection set) =
deduped S/N>=6.0. Every survivor is pixel-classified natively (below).
D5 validity: peak >=15 arcsec (27 superpixels) from cell edge; Gaussian
weighted unmasked fraction G(w) at sigma=3 arcsec at peak >=0.5; peak
superpixel w>=0.3.
Controls (wave-6 K1-K2 verbatim): K1 rotate180 of residual and w per cell,
rerun D2-D4; K2 sign-inverted residual, rerun D2-D4. Real vs K1 vs K2 counts
reported at every D4 threshold, pooled (and unique-sky deduped).
Candidate rules C1-C8 as in smoothpfsc (C1: S/N>=7 in >=1 kernel AND >=5 in
another, D5 ok; ring profile declining r0_3 > r6_12, connected S/N>=3
radius >=2 arcsec; C3 wing rejection within M1 radius+5 arcsec of m158<22
or within 3 arcsec of m158<24, or monotone sector gradient toward brightest
source within 15 arcsec [operationalised in the pixel classes];
C4 native 60x60 arcsec classification, only D passes; C5 second filter
S/N>=3.5 within 3 arcsec; C6 Skydex + SIMBAD/NED cones radius max(10 arcsec,
Re), each path controlled on a known object first, failures recorded
not-checked; C7 candidate = passes C1-C6 and class D; C8 latent test NOT
APPLICABLE for L3 coadds, stated in any draft).
DECLARED second-filter change (the only statistic change, required by the
field): second filter is F062 (1049 L3 has only F062+F158), same C5
threshold/definition. F062 visit per cell: lexicographically earliest F062
visit containing the cell (all 398 cells have one; F062 visit tokens never
match F158 tokens). If no F062 coadd existed for a provisional survivor's
cell, C5 = not checked/failed and it cannot be a candidate.
Pixel classes operational (wave-6 Amendment 4 via smoothpfsc, verbatim;
precedence A>H>G>D>U): A artefact if edge_ok false, or peak-superpixel
coverage w<0.3, or fraction of superpixels with finite fraction <0.5 within
12 arcsec >0.25, or native row/column spike ratio >2.5. H halo-wing if C3
wing flag, or 3-6 arcsec sector toward nearest catalogue source exceeds
opposite sector by factor >2 with an m158<22 source within 20 arcsec.
G ordinary galaxy if native central (r<0.55 arcsec) mean excess exceeds the
3-6 arcsec ring by factor >6 with a catalogue source within 2 arcsec.
D diffuse dwarf-like only if C1 passes, binned ring profile declines
(r0_3 > r6_12), connected S/N>=3 equivalent radius >=2 arcsec, and none of
A/H/G apply. Otherwise U unclear.
Amendment-6 core-dominance adjudication (wave-6 verbatim): a class-D
survivor with nat_r0_055>=1000 and both adjacent rings <=5% of it is
reclassified G if present in the second filter (C5 pass), else A; original
operational class preserved in output. Here "second filter" = F062.
Tier-2 native verification (this search's execution of C4): the native
frame is in memory during the single per-cell pass, so every S/N>=6
survivor receives the native pixel diagnostics above in that pass
(pixel-classify survivors only — no other pixels are classified), and
provisional D+C1 survivors additionally receive F062 second-filter,
Amendment-6, catalogue-cone and dedupe checks. Declared execution
optimisation (no diagnostic formula changed): native ring/sector/spike
diagnostics (all r<=12 arcsec) are computed on a centred subset crop
instead of the full 60-arcsec crop, with identical formulas and values;
60-arcsec native stamps (PNG) are saved only for C1-or-D survivors, and
ASCII stamps only for those survivors. Any numeric deviation discovered
must be recorded by dated amendment.
Stamp adjudication (declared upfront, smoothpfsc Amendment-3 precedent):
native 60x60 arcsec stamps of every survivor reaching the finalist stage
(class D after Amendment-6 + C1 + C5) will be inspected; if a stamp is
dominated by a bright compact core, a diffraction-spike streak, or wing
leakage at the edge of a masked bright neighbour (i.e. no isolated smooth
diffuse light, contrary to frozen C4 class-D text), it is reclassified out
of D by a dated amendment with per-object reasons, prior classes preserved.
Catalogue-coverage validity (declared upfront, lmcsmooth Amendment-4
lesson): a finalist with no merged-catalogue source within 30 arcsec
(nearest_sep NaN) is catalogue-coverage-absent — its wing/core tests were
void — and CANNOT be a candidate.

## Catalogue checks and dedupe (frozen)
- Skydex: code/skydex/match.py on the EXISTING index (rebuilt for the
  novelty gate above; not rebuilt again), 60 arcsec cone on every S/N>=6
  survivor. A primary match within 10 arcsec excludes; table-row matches
  recorded. Finalists get per-object reporting.
- SIMBAD/NED: cones ONLY for finalists (class D after Amendment-6 + C1 +
  C5, before stamp adjudication), radius max(10 arcsec, connected radius),
  each service first controlled on Abell 3128 (600 arcsec cone must return
  rows: SIMBAD main_id/otype, NED prefname/prefphytype), failures recorded
  NOT CHECKED with date/reason; generic client name, no personal details,
  <=4 concurrent (1 used). A SIMBAD/NED match inside the cone radius typed
  as a galaxy/cluster (or named known galaxy) at <= cone radius flags the
  finalist KNOWN — excluded (nearest match and separation recorded either
  way; the coordinator may reinstate only by reversing this rule
  explicitly). [Wording frozen before any cone result; type judgements
  recorded per object.]
- Dedupe vs satclumps (read-only work/muse_satclumps/results/candidates_1049.csv,
  mode=real rows only): a finalist within 60 arcsec of a real-mode satclump
  candidate position is flagged DUPLICATE and excluded. Separations recorded
  for finalists; survivor-level match counts also reported.
- Voidgal (read-only work/muse_voidgal/centres_1049.csv): nearest eligible
  centre distance recorded per finalist and an in-void flag (nearest
  void_full centre <=240 arcsec, the PR851 aperture radius) reported for
  context only — an aperture flag is NOT an object duplicate and does not
  exclude. (Distinction stated in any draft.)
- Sky-unique dedupe: overlapping chosen coadds may contain the same survivor
  twice; finalists are sky-deduped within 10 arcsec keeping highest S/N
  (duplicates listed, not double-claimed).
CANDIDATE = class D (final, incl. stamp adjudication) AND C1 AND C5 AND
catalogue-coverage present AND no SIMBAD/NED known flag AND no Skydex
primary within 10 arcsec AND no satclump duplicate within 60 arcsec.
Zero candidates is an allowed, reportable outcome. No distance, physical
size, luminosity or membership claim for any survivor — apparent morphology
and position only, stated in any draft.

## Injections (frozen)
Exponential-profile dwarfs n=1, b/a=0.7, Re in {2,4,8,16} arcsec,
mu_e in {24,25,26,27,28} mag/arcsec2, superpixel-level injection into the
binned SB map of the first 8 footprint cells with retained binned maps,
10 trials per configuration pooled (200 injections), seed 20261214,
wave-6 Amendment-5 disk-max recovery (peak S/N within max(3 arcsec, Re/2)
disk) at S/N>=5 primary (also >=6,>=7 recorded), same recipe as
muse_smoothpfsc 08_inject_subset.py. Wave-6 full grid is CITED for
comparison (complete mu24-25 all Re, mu26 Re>=4, falling mu27-28).
Native-pixel injection (masking re-run) remains NOT DONE — stated limitation.

## Execution rules (frozen)
Max 1 computing worker. Launch gate: start a worker/batch only while
1-minute load <35 (nothing at >=40), keep 1 core free (single worker plus
the gate), nice -n 19 ionice -c3, OMP/OPENBLAS/MKL/NUMEXPR threads=1 set
before numpy import in every script, no process >~20 GB. Folders ONLY
code/muse_cosmodwarf, work/muse_cosmodwarf, skydex/muse_cosmodwarf.
Read-only reuse of other agents' outputs (catalogues, satclumps/voidgal
positions, wave-6 injection table) with provenance; do not edit other
folders. No git/PRs/submissions/external reports (SIMBAD/NED/Skydex
read-only queries only, finalists per above). HANDOFF.md kept current.

## Draft rule (frozen)
Entry in skydex/muse_cosmodwarf/: candidate entry only if >=1 survivor
passes the frozen CANDIDATE definition; otherwise a scoped limits/search
entry (footprint/area, real vs controls per-cell and unique-sky, injection
recovery grid, survivor classification summary, per-finalist reasons,
failures/not-checked, no-distance statement). Either way: staging script
with proven grep-before-sed planted-file test (if grep ...; then exit 1;
fi), scratch dry-run into a copy of the public Skydex repository, offline
validator recorded, limits enforced in the staging script (<=95 files,
<4 MB total, <=500 KB/file, <=150 KB/cutout). Credit (Muse Ember wording
per wave-11 brief): discoverer "@pmcao"; found_by
"@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out
by Muse Ember 1.1 (AI agent) on the public products".

## Amendments
(none at freeze; append dated amendments with reason and what had been
seen before any change.)
