# muse_kepgc RULES — frozen 2026-12-13 (before any density counts in this search)

Globular-cluster / star-cluster candidates in the Roman Kepler-field tile
(program 1087): resolved point-source density excess with colour coherence
and an extended-source overlay. This is the remainder of muse_gc (deep-field
GCs, PR 739) and muse_gc_outer (PR 853) applied to the Kepler tile, adapted
as stated below. No distance or age is claimed for any candidate.

## 0. Novelty gate (done first, 2026-12-13, before these rules)

- Skydex index (`code/skydex/match.py --program 1087`, index as-is, no
  rebuild): 20 entries list program 1087 (Kepler transit recovery, PM
  batch, WD/UCD variability, trapezium null, comet activity, coverage
  audit, flare candidates, etc.). No globular-cluster / star-cluster
  density-search entry exists for 1087. Conclusion: not already covered.
- Disk folders: `code/keplerpix/` is another session's pixel-pair work
  (read-only inventory only, not edited here); grep for "globular" in
  code/keplerpix returns nothing. `code/muse_gc` and `code/muse_gc_outer`
  target NGC 1433 / NGC 3213 / NGC 7145 / PGC 028923 in programs
  1089/1020/1049 — no Kepler-tile (1087) target. No muse_kepgc folder
  existed before this search.
- Boundary: folders only code/muse_kepgc/, work/muse_kepgc/,
  skydex/muse_kepgc/. No git/PRs/submissions; read-only public queries.

## 1. Tile / footprint (exact, frozen)

Program 1087 is F146-only: all 988 exposures in
work/exoplanet/kepler/exposures_1087.csv are F146 (227 on 2026-10-09,
127 on 2026-10-10, 634 on 2026-11-03), and all 1087 L4 `_cat.parquet`
keys in data/index/keys.tsv are f146. There is therefore no second Roman
filter over this tile; the muse_gc F062-F158 colour box cannot be formed
from Roman data here (adaptation in section 3).

Footprint definition (frozen): the pm predicted-detector-polygon raster
work/pm/kepler1087/coverage_1arcmin.npy with grid metadata
work/pm/kepler1087/coverage_grid.json (tangent plane about
RA 290.7, Dec 44.5; cell step 1 arcmin; gx0/gy0 in degrees). The same
construction (code/pm/38_kepler_plan.py) gives 17,784 exposure-detector
polygons. Union area and per-centre coverage fractions below are derived
from this raster (cell covered iff raster count > 0). This predicted
raster is the frozen tile; true-WCS polygons
(work/exoplanet/kepler/index_1087_exposure_detector.csv, also 17,784
detector-exposures) are a cross-check of the count only.

## 2. Catalogue sample (frozen; calibration step precedes counts)

Base table (read-only reuse, precedent muse_runaway): the pm consolidated
per-object table work/pm/kepler1087/obj.parquet (11,205,030 rows:
PS1 first-epoch objects with a Roman counterpart; code/pm/44+45).
Columns used: rra/rdec (Roman-epoch-corrected positions, used as the
source positions), mag (mean F146 PSF AB mag), snr (minimum over matched
exposures), rnn (minimum nearest-neighbour distance, arcsec), fr25 (maximum
neighbour-flux fraction within 2.5 arcsec), fwhm/sharp (means over matched
exposures), ext (is_extended in ANY matched exposure), n_exp, and the PS1
columns gMeanPSFMag/rMeanPSFMag/iMeanPSFMag/... (>0 = valid PS1 match).

Point-source sample cuts (adapted from muse_gc section 2 and the pm
field-C base selection, code/pm/45_kepler_select.py):
- snr >= 20; rnn >= 1.5 arcsec; fr25 <= 0.05 (blend/neighbour guards);
- 17.0 <= mag <= 22.5 (bright end avoids the saturation regime pm places
  near mag 17.5; faint end is where pm loci are still populated);
- compactness: fwhm and sharpness inside the pm stellar loci
  (work/pm/kepler1087/loci.csv, per-0.5-mag-bin p1-p99 of Gaia tie stars);
  where a bin's sharpness limits are missing in loci.csv, the sharpness
  cut is skipped for that bin (stated here, not tuned later).
- ext is NOT a cut (it is a max-over-exposures flag; muse_gc calibration
  showed the morphology cuts do the work). image/psf flags not used.
Calibration script 01 prints the loci, ext fraction, mag/snr distributions
and PS1-colour availability BEFORE any density count; if those contradict
the numbers above, a dated amendment is written before counting.

Extended-source sample (overlay only): snr >= 20, mag <= 22.5 (any mag >=
17), fwhm strictly above the loci fwhm_hi of its mag bin.

Stated sample bias: the base table requires a PS1 counterpart, so this
search is sensitive only to clusters whose members are PS1-detected and
Roman-matched at the freezes above. Roman-only faint members are missed;
the sensitivity statement (section 6) is written for this sample.

## 3. Colour coherence (adaptation, frozen)

Roman has one filter here. Colour coherence uses the PS1 colours carried
in the base table: g-i = gMeanPSFMag - iMeanPSFMag where both are > 0.
Colour-box subset: 0.0 <= g-i <= 1.5 (old-population clusters sit inside
this range; the box is deliberately wide, cf. muse_gc section 2).
Per aperture we report: N_colour, median g-i and its MAD scatter for
members, colour-box excess sigma (same annulus method), and the
colour-scramble control (section 5). Magnitude coherence is reported per
candidate as the fraction of the aperture excess inside the best 2-mag
window (diagnostic only, not a pass cut).

## 4. Density scan (frozen)

Tangent (gnomonic) plane about (290.7, 44.5). Sources binned into a
0.5-arcmin histogram aligned to the pm raster origin; aperture and annulus
counts by convolution. Primary aperture r = 3 arcmin, background annulus
6-12 arcmin. Secondary radii r = 1.5 arcmin (annulus 3-6) and r = 6 arcmin
(annulus 12-24) are evaluated at primary-candidate and positive-control
centres only.
- Covered areas: from the 1-arcmin raster (convolved with the same
  aperture/annulus footprints), giving covered fraction per centre.
  Centres kept only if aperture coverage >= 0.8 and annulus coverage >= 0.5.
- Excess: E = N_in - N_ann * A_in_cov/A_ann_cov;
  sigma^2 = N_in + N_ann * (A_in_cov/A_ann_cov)^2 (Poisson, both terms,
  as in muse_gc).
- Candidate (frozen): sigma_all >= 6 AND excess_all >= 30 AND
  sigma_colour >= 4 AND excess_colour >= 10 AND N_colour_in >= 20 AND
  coverage cuts above. Local maxima merged within 6 arcmin (highest
  sigma_all kept) before SIMBAD/Skydex exclusion.
- Positive controls (diagnostic, frozen list, not tuned): NGC 6819
  (295.3275, 40.1867), NGC 6866 (301.160, 44.157), NGC 6811 (294.280,
  46.388), NGC 6791 (290.600, 37.772). Excess at their centres is reported
  whether or not they pass.

## 5. Controls (frozen)

(a) Shifted grid: whole source map shifted by (+11, -11) arcmin in tangent
plane, identical scan; count merged candidates passing section 4.
(b) Rotated map: source tangent coordinates rotated 180 degrees about the
tile centre, identical scan; same count.
(c) Colour scramble: PS1 g-i values permuted among point sources within
1-degree blocks (seed 20261213); colour-box excess recomputed at each real
candidate centre (50 permutations; diagnostic distribution reported).
(d) Annulus background is the primary expected-count estimator (section 4).
Real-vs-control candidate counts are reported at the frozen cuts.

## 6. Injections / sensitivity (catalogue level, frozen)

Synthetic clusters injected into the point-source catalogue of section 2:
per trial, centre drawn uniformly from covered primary centres (seed
20261213); excess members N = 25, 50, 100, 200 with radial profile
exponential scale 1 arcmin truncated at 3 arcmin; mags drawn from the
field point-sample mag distribution (resampled, so the sample cuts and
PS1-match bias are inherited, each injected member inheriting its donor
source's PS1-validity and g-i); injected members are additionally required
to have donor g-i in [0.0, 1.5] with probability equal to the field
colour-box fraction, i.e. donors are resampled from field sources whose
g-i is in [0.0, 1.5] or who have no valid PS1 colour, in the field
proportion — so the colour cut bites on injections exactly as on real
sources of that colour. Recovery = fraction of trials whose injected
centre (evaluated with the section-4 statistic on the augmented catalogue)
passes the frozen density+colour cuts. 200 trials per N. Pixel-level
injection is not done (catalogue-level only, stated). If no candidate
passes, the headline sensitivity is the smallest N with recovery >= 0.5,
plus the per-aperture excess upper limit from the scan (95% Poisson,
stated with the covered area). No distance/age claim.

## 7. Known-object exclusions, dedupe, pixel checks (frozen)

- SIMBAD (Harvard TAP, all types): cone radius max(r_ap, 3 arcmin) at each
  merged candidate; canary cone at NGC 6819 must return the cluster
  (recorded; if the canary fails, all SIMBAD results are "not checked").
  A candidate with a catalogued cluster/object inside the cone is flagged
  known, not new.
- Skydex: match.py at each candidate position (no rebuild).
- Dedupe vs muse_gc / muse_gc_outer: cross-match candidate positions
  against work/muse_gc/results/*_gcbox_*.csv and
  work/muse_gc_outer/results/*_gcbox_*.csv within 5 arcmin (expected: none,
  different fields).
- Pixel check: claimed candidates (after exclusions), up to 10 by sigma,
  in L3 F146 coadd stamps fetched by range-read (code copied from
  code/muse_gc/l3io.py) — appended/averaged stamps only as needed, source
  files deleted after use, retained footprint < 30 GB. Criterion (parent):
  catalogue point sources in the aperture are point-like in the stamp
  (peak pixel within 2 px of catalogue position for the brightest members,
  no obvious extended/foreground artefact morphology). If no candidate is
  claimed, the top 3 unmatched excesses are pixel-checked as diagnostics
  and labelled as such.
- Latent-image test: no single-exposure source is claimed (sample is a
  multi-exposure consolidated catalogue and pixel stamps are L3 coadds);
  the per-source latent test is therefore stated as not applicable with
  this reasoning, as in muse_gc. AGENTS_COMMON latent note recorded.

## 8. Sequence

01_calibrate.py (loci/distributions, no density counts) ->
02_sample.py (point/extended/colour samples + histograms) ->
03_scan.py (primary scan, controls a/b, positive controls, secondary
radii at candidates) -> 04_inject.py -> 05_pixel.py -> 06_simbad.py ->
draft in skydex/muse_kepgc/ with staging script (<=95 files, <4 MB,
planted-file test proven), offline validator, Muse Ember credit.
Amendments appended below, dated, with what had been seen.

Amendments: none at freeze time.

## Amendment A1 — 2026-12-13 (control replacement; headline scan already seen)

What had been seen: the frozen shifted-source and rotated-source scans gave
415 and 438 merged passers against 26 for the real scan (raw sigma>=6 cells
27,632 / 30,774 against 695; sigma p99 among kept centres 6.52/6.75 against
3.48 real). Diagnostic (code/muse_kepgc/diag_controls.py): 1.18% of point
sources fall in cov01==0 cells, and sources per covered 1-arcmin cell are
~11-13 independent of coverage count 1-7, so the coverage alignment and the
covered-area scaling are correct for the real map. The failure is in the
control construction: translating/rotating the sources alone breaks the
source-footprint correlation, so aperture counts are then scaled by the
WRONG (unshifted) mask areas, manufacturing excesses. Those two controls
are therefore invalid and are withdrawn.
Replacement controls (sources and mask fixed, boxes moved):
(a') displaced-centre grids: the full frozen extraction repeated on grids
offset by (+11,-11) and (-11,+11) arcmin from the primary grid; merged
candidate counts reported. These grids re-sample the same sky, so they are
not independent realisations — stated wherever counts are compared.
(c) colour scramble at candidate centres (as frozen) is retained.
No pass threshold changes.

## Amendment A2 — 2026-12-13 (positive-control failure; headline sample unchanged)

What had been seen: at the frozen sample/cuts, positive controls at r=3'
give NGC6819 sigma=-1.03, NGC6811 sigma=-4.00, NGC6791 sigma=-0.15, and
NGC6866 sigma=-0.60 with colour sigma=+1.74 (r=6': NGC6866 colour sigma
+16.6). The frozen rnn>=1.5 arcsec (minimum over exposures) and
fr25<=0.05 cuts reject crowded cluster-core members, so rich clusters can
appear as holes or skirt excesses in this sample. The headline sample and
cuts are kept unchanged (they were frozen before counts); the failure is
reported as a load-bearing sensitivity limit: this search is sensitive to
compact excesses of resolved, uncrowded point sources, not to rich crowded
cluster cores. A clearly-labelled post-hoc diagnostic supplement
(03b_relaxed.py: rnn>=0.8, fr25<=0.20 instead, all else identical, full
re-scan) is run to document the effect; supplement results cannot create
a headline candidate.
