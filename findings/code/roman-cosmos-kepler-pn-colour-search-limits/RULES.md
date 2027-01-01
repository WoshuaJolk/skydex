# muse_pndeep frozen rules — frozen 2026-12-13 BEFORE any PN-box survivor count
# in COSMOS 1049 or Kepler tile 1087 (step-zero audit + SIMBAD box samples seen;
# no frozen-box passer counted, listed, or pixel-checked yet)

## 0. Novelty gate (checked first, 2026-12-13; proceed — not covered)
- Skydex match.py --program 1049 (index commit 718a119b, 2026-12-13): movers,
  clusters, binaries, blue/red compact, carbon stars, WD sequence, T-dwarfs,
  photoz voids, etc. — NO planetary-nebula colour/morphology entry for 1049.
- Skydex match.py --program 1087: Kepler proper-motion/WD/flare/transit entries —
  NO PN entry. (--program 1055 was also checked: M13, irrelevant field.)
- On disk (verified read-only): muse_bulgepn = bulge field of program 1054,
  filters F062/F184, F087/F213, F106/F129/F158 subfields (PR1039, scoped no-go,
  known-PN recovery 0 in all subfields). muse_lmcpn = LMC via program 1006
  pointing 047 colours (PR946, no-go: recovery 0/12, real 125 << shuffle).
  muse_grism (PR726) + muse_prism (PR763) + muse_linesynth (PR816) =
  PFAC 1084/1088 dispersed-light emission-line spectroscopy (different fields,
  different method; 18+7 emission objects, none in COSMOS/Kepler footprints).
  Remainder for THIS task, precisely: PN candidates via broadband colour +
  catalogue compactness in COSMOS 1049 (F062/F158) and the Kepler tile 1087
  (F146 morphology; see sec.1 — no second Roman filter exists there).
  NOT a duplicate of any of the above. PROCEED.

## 1. Step-zero audit (00_stepzero.py -> stepzero_audit.txt; 01_simbad.py)
- Release inventory from data/index/keys.tsv (own count): program 1049 has
  ONLY F062 (8022 keys) and F158 (8022 keys); 48 exposures (24/filter),
  3 mosaic epochs x 8 pointings, 2026-10-24..2026-12-08, ra_ref
  150.03..150.44, dec_ref 2.16..2.54 (COSMOS).
- Program 1087 (Kepler mega tile) has ONLY F146 (677869 keys; 988 exposures).
  THEREFORE no Roman colour exists in the Kepler tile in this release, and no
  Kepler source can be promoted to a PN candidate on Roman data alone (sec.5).
  The 1043 multi-filter pointings overlapping the tile (pm HANDOFF: one UCD
  pointing k1043_p00 inside the tile) are not Kepler-tile catalogues and are
  out of scope (stated limit). The pm PS1-cone colour sample
  (work/pm/kepler1087/first.parquet) is a PS1-selected cone sample, not the
  Roman tile catalogue; excluded as parent (stated), not used for selection.
- On-disk catalogues reused READ-ONLY (no bulk downloads): COSMOS —
  work/muse_binaries/cat_slim/1049, 864 slim L4 parquets (432 F062 + 432 F158
  = 24 exp x 18 det per filter) with ra_psf/dec_psf, psf_flux(_err),
  sharpness, fwhm, is_extended, aper fluxes, nn_distance, segment_area.
  Kepler — work/pm/kepler1087/roman, 988 F146 parquets (all detectors merged
  per exposure) with the same morphology columns plus kron_flux.
- SIMBAD (Harvard TAP, 01_simbad.py, 2026-12-13; NGC 6543 must-return control
  PASSED, returned PN at 269.639183,+66.632986): COSMOS padded box
  ra 149.4..151.1, dec 1.6..3.1, otypes PN/HII/Be*/Em*/WR -> 9 rows, ALL Em*,
  **0 known PN**. Kepler padded box ra 282.5..301.8, dec 39.5..47.2 -> 796 rows
  (Em* 745, HII 42, PN 6, Be* 3, WR 0). The 6 PN: PN G079.8+08.6,
  NAME PN AMU 1, PN A66 61, PN K 3-56, PN G075.6+04.3, NAME PN Pa 5.

## 2. Locus stage (DISCLOSED calibration source; no downloads)
Box values come from literature/model PN colours as used in muse_lmcpn
(PR946) and muse_bulgepn (PR1039) RULES, recomputed in step-zero — NOT tuned
to any passer/control count in 1049/1087 (none taken before this freeze).
Roman has no narrowband: F062 (0.48-0.76 um) carries [OIII]5007/Hbeta/
Halpha/[NII]/[SII]; F158 (1.38-1.77 um) is essentially line-free continuum.
Cumulative line EW 50/100/200 nm in F062 boosts F062 by -0.18/-0.33/-0.59 mag
(F062 width ~280 nm). Model PN (hot 30-150 kK central star + lines, as in
lmcpn): unreddened F062-F158 ~ -1.3..-2.2. Blackbody continuum F062-F158
(step-zero): 6000K -0.25, 10000K -1.07, 30000K -1.75, 100000K -1.95;
temperature-dependent degeneracy with hot stars is intrinsic and stated:
colours alone cannot prove a PN (HII, Be/Em*, WR, hot subdwarfs/WDs, compact
galaxies, blends share the blue signature). COSMOS is high-latitude
(low, smooth extinction vs bulge/lmcpn cases); no per-source Av is used.
Deliverable is measured known-object recovery + contaminant pass rates +
real-vs-control counts per tier; scoped limits if the box cannot isolate PNe.

## 3. COSMOS 1049 parent, tiers, box (02_build.py, 03_select.py)
Matching: each F158 exposure (24) matched to pooled F062 detections from
exposures starting within +/-2 days (same mosaic epoch), sky radius 0.5 arcsec
(cKDTree on ra*cos(dec),dec), nearest F062 detection chosen. Loose set:
psf_flux>0 and S/N>=3 in both filters. Parent (frozen): S/N158>=10,
S/N062>=5, 17.5<=m158<=25.0 (AB=31.4-2.5log10(psf_flux/nJy)), nn158>=0.8as,
finite positions. No image_flags cut (OTHER_BAD_PIXEL lesson, AGENTS_COMMON).
Dedup: matched parent rows clustered by position (<1 arcsec greedy grid);
representative = highest S/N158 row; cluster size recorded. Row-level and
deduped counts both reported.
Tiers (on representative F158 row, frozen):
- EXT (extended F158): is_extended158 == True.
- PT (point-like core subset): is_extended158 == False AND sharpness158 in [0.20,1.60].
Box (both tiers, all required): F062-F158 <= -0.90.
Controls per tier: (a) shifted boxes thresholds -0.75,-0.60,-1.05,-1.20;
(b) mirror side F062-F158 >= +0.90; (c) locus fraction of parent tier beyond
-0.90; (d) SIMBAD Em* staged contaminant rate through identical parent+box.
Shuffle within mag bins is NOT an operative control here (single-colour
threshold count is permutation-invariant per bin; recorded as vacuous if run,
per muse_bulgepn Amendment A1 precedent). Positive control COSMOS: SIMBAD PN
staged denominators (in-box sample -> loose-matched <1as -> parent -> pass
box); disclosed in sec.1 that the in-box PN count is 0, so COSMOS PN recovery
is vacuous (0/0) and the Em* contaminant rate + controls carry the COSMOS
verdict. Known-PN colours are NOT used to tune the box.

## 4. Kepler tile 1087 parent + tiers (02_build.py; morphology only)
Streaming aggregation over all 988 F146 parquets (read-only pm cache):
rows with S/N>=10, 17.5<=m146<=24.5, finite ra_psf/dec_psf, grouped by
1 arcsec sky cell (floor(ra*3600), floor(dec*3600)). Per cell: n_det,
mean mag/sharpness/fwhm, ext_frac (fraction is_extended), best-S/N row
(position, flux, exp, det, sharpness, is_extended, nn_distance), and the same
computed on odd/even exposure halves for the split-half stability control.
Kepler parent = cells with n_det>=3.
Tiers (frozen): K-EXT ext_frac>=0.5; K-PT ext_frac<0.5 AND best-row sharpness
in [0.20,1.60]. No colour box (sec.1). Controls: (a) split-half tier agreement
rate; (b) SIMBAD staged recovery per tier (in-box PN/HII/Em*/Be* -> matched
<1as to a parent cell -> in tier) vs +60as Dec-shifted cone control match
rate; (c) tier counts per integer mag bin (locus fractions). Positive
control (headline for Kepler): the 6 SIMBAD PN in the sec.1 box, staged per
tier. Kepler yields NO PN candidate by construction (no colour); its
deliverable is tier counts + recovery + limits.

## 5. Claim rule (frozen)
COSMOS candidate claimed ONLY if ALL hold for its tier: real >=
mean(-0.75,-1.05 shifted controls) + 3sigma Poisson AND real/mean>=1.5 AND
real > mirror count; AND pixel pass (sec.6); AND SIMBAD cone <2as shows no
PN/HII/Be*/Em*/WR match; AND Skydex match.py <2as no existing entry; AND
dedupe <2as vs grism/prism emission objects (sec.7) none. Otherwise: scoped
limits draft, unmatched pixel-passers never promoted on colours alone.
Language: "candidate" only; no confirmation without spectroscopy, stated.

## 6. Pixel verification + latent (COSMOS claimed/diagnostic subset only)
Cap 48 deduped passers: round-robin EXT/PT ranked by colour significance
((-0.90 - c)/sigma_c) descending. L2 _cal.asdf ranged cutouts (s3util get,
needed stamps only, DELETED after use) in F062 and F158 at the representative
row's exposure/detector/pixel: pass = peak S/N>=5 within central 7x7 px,
peak within 3 px of centre, in EVERY filter. Adapted latent check
(catalogue-level, bulgepn sec.6 pattern): brightest source within 0.66as
(6 px) of the passer sky position in the preceding on-disk exposure on the
same detector (cat_slim, any filter, by start); PASS if 1.2e-4*flux_back
< 20% of passer psf_flux158. Full same-detector predecessor L2 pixel read:
not run unless a candidate is claimed (recorded). Kepler: no stamps (no
claimed subset exists there by sec.4/5; recorded not-checked).

## 7. Known-object checks, dedupe, draft (frozen)
SIMBAD cones for finalists: per-object TAP cone (ra/dec box +-30as, sep<10as
listed, <2as decisive) for every pixel-pass finalist + canary control
(NGC 6543 cone must return itself; PN A66 61 cone likewise) — query dates
recorded in outputs. Skydex match.py --csv on pixel subset (10as) and <2as
in disposition. Dedupe <2as (and <10as reported) vs: muse_grism
final_passers_table.csv (18), muse_prism final_passers_table.csv (18+7),
muse_bulgepn disposition.csv, muse_lmcpn disposition.csv (different fields;
run anyway, expect 0). Draft in skydex/muse_pndeep/: candidates entry only if
sec.5 passes for >=1 object, else scoped search/limits entry covering both
fields. Credit (wave rule): discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with analysis by Muse Ember 1.1
on the public products" (bulgepn/lmcpn format; coordinator confirm).
Staging: <=95 files, <4MB, <=500KB/file, <=150KB/image, must fail if exceeded;
planted-bad-file proof in scratch dry run; offline validator.
Folders ONLY code/muse_pndeep, work/muse_pndeep, skydex/muse_pndeep.
Cap 1 computing worker, nice -n 19 ionice -c3, thread env=1 before numpy,
launch only while 1-min load <35 (task gate; nothing >=40), 1 core kept free.
No git/PRs/publishing/external reports. No bulk downloads (SIMBAD queries +
ranged L2 cutouts for <=48 passers only, deleted after).

## Amendments
### A1 (2026-12-13; before any parent/box/passer count — only the step-zero
audit and a loose-match build total (24,270 rows) had been seen)
The read-only muse_binaries cat_slim/1049 cache is mag-window truncated
(17.0<=mag<=21.5 in each file's own filter; binaries 02_fetch.py), which would
bias the COSMOS parent/box. Correction: fetch full L4 catalogues for all 48
1049 exposures x 18 detectors from the public bucket, slim ourselves to
S/N>=3 & mag<=26 rows in work/muse_pndeep/cat1049/ (01b_fetch1049.py), and use
ONLY that for COSMOS selection. Parent/box/tier/control values unchanged.
Kepler aggregation from pm full-L4 parquets (verified: pm 41_fetch_roman.py
keeps all rows) unchanged. The binaries-slim loose build is discarded.
### A2 (2026-12-13; after first cone pass and disposition run; no box/tier/
claim threshold changed)
(i) Finalist SIMBAD cone queries narrowed from +-30as/TOP100 to +-15as/TOP1000
after the first pass hit TOP-100 truncation in dense COSMOS (100 rows/box);
the decisive <2as emission-class check uses the complete field box sample
(9 rows) plus the rerun cones, both canaries returning themselves.
(ii) Disposition pixel-join key widened from round(4dp) to round(6dp) after a
duplicate-key miscount (39+10 vs 48 checked); corrected counts 39 pass + 9 fail.
(iii) 03_select staged-table default columns added after a KeyError when no
Em* matched; no counts affected (crash was in the diagnostic print).
