# HANDOFF — muse_lmcdr4new (Gaia DR4-new matches x Roman LMC 1018/1006) — COMPLETE 2026-12-13

Folders only: code/muse_lmcdr4new/, work/muse_lmcdr4new/, skydex/muse_lmcdr4new/.
No git/PRs/publishing. 1 worker (read-only Skydex batch cones in 03 are
short single steps), nice -n 19 ionice -c3, threads=1 before numpy in every
script, load checked before each run (11-13 seen; gate <35).

## Novelty gate (done first, on disk)
muse_gaia4new (PR1210) = deep fields 1049/1062/1084 bright samples only, no
LMC. muse_gaiadr4varlmc = DR4 vari tables x LMC (PMs propagation only, no
DR3-newness census). muse_gaiadr4lmcpm = DR4 PM outliers vs LMC bulk (no
DR3-newness gate). Skydex index (match.py, commits 718a119b/732db32d):
LMC-centre cone hits are variable/brightening tables, no DR4-new LMC
finding. Proceeded with the LMC remainder only (RULES 2026-12-13T15:54Z).

## Headline numbers (frozen gates, full footprint)
- Roman parentS n=684,535 (TierP 639,434 / TierS 45,101; reproduced exactly).
  Footprint hull RA 79.519-80.986, Dec -69.970..-69.157.
- Gaia caches read-only (muse_romanredorphan ESA TAP tiles, canaries PASS):
  DR4 1,195,878 + westfill 190,791 rows; DR3 670,093 + 101,197 (A1 gap-fill
  tiles under dated amendment after coverage check found RA<79.573 missing;
  fresh Sirius canaries PASS both tables, 5 rows each). Merged unique:
  DR4 1,284,105 / DR3 717,906 propagated rows.
- Matched <=1.0 arcsec propagated: DR4 405,542, DR3 255,650.
  DR4-new (DR4 yes, DR3 no, identical radii): 151,653 real vs shifted
  (+-60 arcsec) 114,092-116,197 per shift at 1.0 arcsec;
  TIGHT <=0.3 arcsec: 87,578 real vs 11,341-11,704 shifted — the genuine
  DR4 excess in this dense field is the tight population.
- Gaia-side census: DR4 in-hull PM sources 736,635; DR4-only (no DR3
  propagated <=1 arcsec) 233,798; of those Roman parentS <=0.3 arcsec
  86,864 / <=1.0 arcsec 93,810.
- Bulk PM recomputed from DR4 cache (gaiadr4lmcpm estimator, ruwe cut
  dropped — cache has no ruwe): (1.886, 0.317) mas/yr, S_int (0.395, 0.396),
  nB=392,844 kept 351,899. Prior lmcpm (ruwe-filtered): (1.887,0.316),
  (0.375,0.373). Per-object PM residuals (offset, D) in dr4new_population.

## Foreground subset disposition (no candidate claimed)
- C1-C3 (tight<=0.3, plx S/N>=3 & plx>0.10 mas, PM S/N>=5): n=337.
  Gaussian-noise expectation on stated formal errors for the C2 gate over
  the tight population: 119 expected vs 1,193 observed C2 (337 with PM
  S/N>=5) — a real DR4 excess, but crowded-field parallax solutions are
  non-Gaussian (top rows: G=21.4, plx 25.9+-0.07 mas; TAP re-query of
  source 4658142210068314755 confirms cache faithful), so excess alone
  does not validate individual parallaxes.
- Dedupe (C5): 209/337 already gaiadr4lmcpm foreground-supported
  finalists; 0 in gaiadr4varlmc ranked unknowns. Skydex (C6, batch
  match.py --csv, index 732db32d): 36 within 2 arcsec, 28 none <=10 arcsec.
  Amendment A2 plausibility flag (plx or pmra error <0.1x G-bin median):
  29 flagged. Remainder after C5/C6/A2: 106.
- Pixel (C7, frozen top-20 by plx S/N among remainder): 7 PASS
  (sids 27829, 11669, 17887, 19669, 13971, 12809, 13347), 13 FAIL
  (S/N or 1006-detector-gap catalogue absence; 3 rows had wrong-detector
  cutouts in first run — fixed by searching 1006 F158 cats per candidate,
  reran). Pixel PASS verifies the Roman star, NOT the Gaia parallax.
  Earliest-exposure adapted latent record: pass for all 20 (no claim
  rests on a single exposure; parentS is multi-epoch n1>=150/n2>=450).
- VERDICT: no foreground candidate claimed. Draft is a scoped
  search/limits entry with the full per-object C1-C3 table
  (sep, PM residual vs bulk, mags, every gate verdict).

## Failures / bugs caught and fixed (stated)
- 00 coverage ASSERT on west edge -> amendment A1 + gap-fill tiles (above).
- 02 first build: loc-by-sid exploded (Roman sid repeats per detector);
  rebuilt positionally (counts unchanged, attributes corrected).
- 04 first run: used 1018 det for 1006 cutouts (catsep 100-420 arcsec);
  fixed via direct 1006 F158 detector search, reran (3/20 -> 7/20 pass).
- 05/06: DataFrame.shift method-name collisions; walrus-in-fstring bug.
- Not checked: SIMBAD/NED/VizieR fresh cones; Gaia epoch astrometry;
  DR4 vari/NSS/XP membership beyond gaiadr4varlmc on-disk dedupe; Roman
  PMs; RVs; parallax zero-point; full predecessor-pixel latent test;
  pixel checks beyond frozen top-20; DR4 sources outside cached box.

## Draft / staging / validator
Draft: skydex/muse_lmcdr4new/roman-lmc-gaia-dr4-new-match-search-limits/
(entry + footprint_fg/real_vs_shifted/pmoffset_sep PNGs + 3 pixel panels,
all VIEWED non-blank + tables.txt; code/: run_all, RULES, HANDOFF,
00,00b,01-06, common, calcut). Credit EXACTLY: discoverer
"@pmcao"; found_by/measured_by Muse Ember 1.1 (AI
agent) forms. Stage: skydex/muse_lmcdr4new/stage_muse_lmcdr4new.sh,
planted bad path in 06_draft.py -> stage rc=1 at pre-sed grep, plant
removed -> clean rc=0: 21 files, 499,148 bytes (<=95, <4MB, <=150KB/img,
short_description 97 chars). Offline validator
(check_finding.py --offline on staged md, scratch tree) rc=0,
validator.log in work folder (dedup vs scratch only; coordinator runs
live validator).
Next (coordinator): view figures, live validator, decide publish.
