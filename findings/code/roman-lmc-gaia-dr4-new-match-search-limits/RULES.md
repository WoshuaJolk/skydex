# muse_lmcdr4new — frozen rules

Date frozen: 2026-12-13T15:54Z, BEFORE any Gaia DR3/DR4-to-Roman matching in
this search (step-zero aggregates of prior agents, cited below, were seen;
no DR4-new count for the LMC had been seen by this agent).
Worker cap (brief, stricter than AGENTS_COMMON): **1 computing worker**,
launch only while 1-min load <35 re-checked per launch, keep 1 core free,
`nice -n 19 ionice -c3`, OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1 set in shell
and os.environ before numpy, <=~20 GB. Folders ONLY: code/muse_lmcdr4new/,
work/muse_lmcdr4new/, skydex/muse_lmcdr4new/. No git/PRs/submissions.

## Question
Roman LMC sources (programs 1018/1006) newly matched in Gaia DR4: Roman
sources with a DR4 counterpart but no DR3 counterpart (identical radii both
releases), and DR4 sources in the footprint with no DR3 counterpart matched
to Roman sources. In the LMC the bulk population is LMC members (bulk PM
~1.9,0.3 mas/yr, parallax ~0.02 mas); the novel-object subset is the
distance-supported foreground tail (significant parallax), dispositioned
against the LMC bulk PM model measured from the same DR4 cache.

## Novelty gate (done first, on disk, before counting)
- muse_gaia4new (PR1210, work/muse_gaia4new/RULES.md frozen 2026-12-13
  05:13 UTC): DR4-new vs DR3 in DEEP FIELDS 1049/1062/1084 bright samples
  (F158<=20) only. No 1018/1006, no LMC cone, no bulk-PM model. This task is
  its LMC field remainder, with the gaia4new matching recipe adapted to the
  dense LMC field as frozen below. NOT a duplicate.
- muse_gaiadr4varlmc (work/muse_gaiadr4varlmc/): DR4 vari_* tables x LMC
  (RR/Cepheid recovery + unexplained variables). gaia_source PMs used there
  only for propagation; NO DR3-vs-DR4 source-newness census of Roman
  sources, NO foreground/parallax subset. Distinct; dedupe by source_id.
- muse_gaiadr4lmcpm (work/muse_gaiadr4lmcpm/): DR4 PM outliers vs LMC bulk
  (D>6, offset>1 mas/yr, PM S/N>=5) in the same footprint. No DR3-newness
  gate, no parallax-defined foreground census of DR4-new Roman matches.
  Distinct; dedupe by source_id vs its finalist list.
- muse_romanredorphan: FRaint Roman-only orphans (no DR3 AND no DR4) in deep
  fields + LMC. Inverse selection (no counterpart). Its cached LMC DR3/DR4
  TAP cones are reused read-only here (below); the science cut is disjoint.
- Skydex index (code/skydex/match.py, index commit 718a119b 2026-12-13,
  cone 120 arcsec at LMC centre 80.2826,-69.4822): matches are LMC variable/
  brightening tables and a compendium text, no DR4-new LMC finding.
  Per-candidate cones are run again for any claimed subset (below).
VERDICT: proceed with the LMC remainder only. If a later folder is found
covering DR4-new x LMC, stop as duplicate (recorded here in advance).

## Footprint and Roman sample (frozen; exact catalogues)
Roman product (read-only): work/muse_lmcrgb/matched_all.parquet (1018 F146
epochs + 1006 colours; 1,861,129 rows). Definitions verbatim from
muse_lmcrgb / gaiadr4varlmc / gaiadr4lmcpm step-zero:
- common-valid: common==True AND n1>=150 AND n2>=450 (745,251 expected).
- parentS (PRIMARY Roman denominator): common-valid AND finite sn_f106,
  sn_f129, sn_f158 all >=10 AND sharp in [0.35,1.10] (684,535 expected;
  exact reproduced count reported, discrepancy stated, cut unchanged).
- TierP: parentS AND sat1<=0.2 AND sat2<=0.2 AND m_f158 in [18,23]
  (639,434 expected). TierS: parentS but not TierP (saturated bright end
  and/or outside 18-23; NEVER called unsaturated).
- Footprint: projected convex hull of common-valid rows (decim10 hull,
  matplotlib Path in coords projected about (80.2826,-69.4822) with
  x=(ra-ra0)cos(dec0), y=dec-dec0), same recipe as gaiadr4varlmc/lmcpm.
  Hull includes detector gaps approximately — stated limitation.
  Valid footprint bbox (prior agents): RA 79.519-80.986, Dec -69.970..-69.157.
- Magnitude strata (reported, not selected): m_f158 <18, 18-20, 20-23, >23,
  crossed with TierP/TierS.
Any reproduced-count mismatch vs expected is reported verbatim; cuts are
not moved.

## Gaia data (frozen; cached ESA TAP cones, read-only reuse)
Service: ESA Gaia TAP sync, generic User-Agent, sequential (1 concurrent),
read-only. NO new field queries are frozen; the cached cones below are
reused read-only, and ONE fresh must-return canary (Sirius-field 0.1-deg
cone on gaiadr4.gaia_source, must return >0 rows) is run in script 00 to
confirm the TAP path before the caches are trusted. If that canary fails
after 3 attempts, DR4 caches are NOT trusted and the search stops as
NOT CHECKED (stated, not inferred).
- DR4 cache: work/muse_romanredorphan/gaia/gaia_DR4_LMC.csv
  (gaiadr4.gaia_source; CIRCLE tiles r=0.15 deg on a 0.20-deg grid over the
  muse_lmcbe parent footprint expanded 0.12 deg, deduped by source_id,
  clipped to the expanded box; 1,195,878 unique rows; canaries PASS in
  work/muse_romanredorphan/gaia_lmc_query_log.txt 2026-12-13).
- DR3 cache: work/muse_romanredorphan/gaia/gaia_DR3_LMC.csv (same tiles;
  gaiadr3.gaia_source; 670,093 unique rows; canaries PASS same log).
- Columns in both caches: source_id, ra, dec, pmra, pmra_error, pmdec,
  pmdec_error, parallax, parallax_error, phot_g/bp/rp_mean_mag, ref_epoch.
  (No ruwe column in these caches — limitation stated wherever the bulk
  estimator differs from gaiadr4lmcpm, which had ruwe<=1.4 in its B sample.)
- Coverage check (frozen, script 00, before matching): cache box
  (min/max ra,dec per release) must cover the parentS bbox expanded by
  70 arcsec on every side (60 arcsec control shift + 1 arcsec match radius
  + propagation allowance). In-hull row counts per release reported. If
  coverage fails, an amendment (dated, before matching) freezes sequential
  canary-checked tile queries to fill the gap; no silent extrapolation.
- Source definitions: a Gaia source is a cache row (source_id unique per
  release after dedupe). DR4 vs DR3 identity is by position only (IDs are
  release-specific; no cross-release ID join is assumed).

## Propagation and matching (frozen)
Epoch: 2026.91 (1018 date-B, per gaiadr4varlmc/lmcpm).
Propagate each Gaia source with finite ra/dec/pmra/pmdec from its own
ref_epoch (fallback: per-release median finite ref_epoch) to 2026.91:
ra += pmra*dt/(3.6e6*cos(dec)), dec += pmdec*dt/3.6e6, dt in years.
Sources without finite PM keep catalogue position (catalogue tier).
Matching (identical recipe both releases, gaia4new): nearest neighbour in
projected coords (x=ra*cos(dec0), y=dec, arcsec) to Roman parentS rows.
- Primary match: propagated (or catalogue for no-PM) position <=1.0 arcsec.
- Tight tier: <=0.3 arcsec (recorded; required for claimed candidates).
  Basis seen before freeze: gaiadr4varlmc DR3 step-zero audit median
  propagated sep 0.037 arcsec, 88% <=0.3 arcsec; gaiadr4lmcpm used 0.3 arcsec
  primary in the same field. 1.0 arcsec is retained as the population
  (gaia4new-comparable) radius; the dense field makes 1.0 arcsec alone
  chance-prone, which the shifted controls and the tight tier address.
- Extended tier (recorded, never a match): catalogue neighbour 1.0-5.0 arcsec.
Units check: separations computed in projected arcsec and spot-checked
against a known pair in script 00 log (past 57x bug lesson).

## LMC bulk-PM model (frozen estimator, recomputed from the DR4 cache)
Estimator = gaiadr4lmcpm recipe minus its ruwe cut (no ruwe in cache):
B = in-hull (propagated) DR4 rows with finite pmra/pmdec and finite errors
0<err<=1.0 mas/yr. Iterate 4 times per axis independently: centre =
median(kept), scatter = 1.4826*MAD(kept), keep both axes within 5*scatter.
Bulk = final median (pmra,pmdec); S_axis = 1.4826*MAD(final);
S_int_axis^2 = max(S_axis^2 - median(err_axis^2 over final), 0.02^2).
Per source: offset = hypot(pmra-bulk_ra, pmdec-bulk_dec) mas/yr;
sigma_axis = sqrt(S_int_axis^2 + err_axis^2);
D = sqrt(sum_axis ((pm_axis-bulk_axis)/sigma_axis)^2);
PM S/N (vs zero) = sqrt((pmra/err_ra)^2+(pmdec/err_dec)^2);
parallax S/N = parallax/parallax_error (finite, err>0).
Prior same-field values (gaiadr4lmcpm, ruwe-filtered B): bulk
(1.887,0.316), S_int (0.375,0.373) mas/yr — comparison only; gates use the
recomputed values from this cache (both reported).

## Definitions (frozen)
- DR4-new (population): Roman parentS source with a DR4 primary match
  (<=1.0 arcsec) AND no DR3 primary match (<=1.0 arcsec), identical tiers.
  Reported per TierP/TierS x m_f158 stratum, real vs shifted controls.
  Subsets recorded: tight (DR4 sep<=0.3), DR3-extended-neighbour flag,
  no-PM DR4 match, parallax/PM S/N classes. "Materially improved" (matched
  in both, DR4 parallax-or-PM S/N>=3 while DR3 <3) tallied, not claimed.
- Gaia-side census: DR4 sources in hull with finite PM whose nearest DR3
  propagated source is >1.0 arcsec away ("DR4-only Gaia sources"), and the
  fraction with a Roman parentS match <=0.3 / <=1.0 arcsec. Same numbers
  under Roman shifts are the control.
- FOREGROUND CANDIDATE (only claimable subset through quality/pixel gates;
  all required):
  C1 DR4-new population member with DR4 propagated sep <=0.3 arcsec.
  C2 parallax S/N >=3 AND parallax >0.10 mas (gaiadr4lmcpm foreground tier;
     LMC parallax ~0.02 mas, so this is <10 kpc at face value; distance
     1000/parallax pc quoted only as arithmetic, Lutz-Kelker caveat).
  C3 PM S/N >=5 with finite errors >0.
  C4 Roman tier TierP or TierS recorded with sat1/sat2 (saturation stated
     per object; TierS never called unsaturated).
  C5 dedupe flags recorded: source_id in gaiadr4lmcpm finalists
     (results/finalists_final.csv, verdict quoted) or in gaiadr4varlmc
     ranked-unknown tables (work/muse_gaiadr4varlmc/results/) = flagged
     already-dispositioned, NOT claimed as novel from this search.
  C6 Skydex match.py cone 10 arcsec: no finding within 2 arcsec (recorded
     per candidate; index commit recorded).
  C7 pixel PASS under the frozen pixel criteria below (needed only for
     objects passing C1-C6; NOT CHECKED pixel = not claimed).
  PM residual vs bulk (offset, D, sigma) is recorded per candidate but is
  NOT a gate for C1-C7 (a foreground star may share the LMC bulk PM;
  parallax is the distance gate). Objects passing C1-C4 but failing C5-C7
  are listed with the failing reason, never claimed.
- No class word (white dwarf, halo star, runaway) is claimed beyond the
  arithmetic above; "foreground candidate (unconfirmed)" is the wording.

## Controls (frozen; dense field)
Shift every Roman parentS position by +-60 arcsec in RA (cos(dec) applied)
and Dec (4 shifts), re-run identical DR4 and DR3 matching and the DR4-new
and C1-C3 tallies per shift. Report real vs each shift per tier/stratum.
In this crowded field a 60-arcsec shift stays inside the LMC, so shifted
counts measure the chance-match floor at the same density — they are
expected to be large at 1.0 arcsec and are the reason C1 requires 0.3 arcsec.
No scrambled/inverted control is substituted for the shifted control.

## Per-object follow-up for candidates (frozen, in order)
1. DR4 astrometry/photometry: sep (propagated/catalogue), parallax+-err and
   S/N, pmra/pmdec+-err, PM S/N, offset/D vs bulk recomputed model, G/BP/RP,
   BP-RP, ref_epoch.
2. Roman: sid, det, m_f158 (mean1018 F146), m_f062/m_f106/m_f129/m_f184/
   m_f213, sn, sharp, ext, nn, n1/n2, sat1/sat2, tier, stratum.
3. Dedupe flags (C5) and Skydex cone (C6) per object.
4. Pixel check (C7, claimed subset only): program-1006 L2 cal cutouts
   F062/F158/F184/F213 at the Roman position (method adapted read-only
   from muse_romanredorphan code/muse_romanredorphan/05_pixels_lmc.py +
   calcut.py, copied into own folder). PASS = every rendered filter peak
   S/N>=5 in central 7x7 px, peak <=3 px from centre, catalogue match
   <1 arcsec (romanredorphan LMC criteria verbatim). Truncation rule: if
   >20 objects pass C1-C6, pixel-check the top 20 by parallax S/N desc
   (ties source_id asc) and state the truncation; the rest are
   NOT CHECKED and not claimed.
   Latent statement (frozen): parentS requires n1>=150 and n2>=450
   multi-epoch catalogue medians (1018 epochs) plus Gaia astrometry, so
   the latent/persistence predecessor test is inapplicable to the claimed
   population (gaiadr4varlmc/gaiadr4lmcpm precedent). For pixel-checked
   candidates the romanredorphan adapted earliest-exposure presence in
   the 1006 sequence is also recorded. Full predecessor-pixel test NOT
   run; stated as not checked.
5. SIMBAD fresh cones: NOT run in this search (not checked, stated);
   Skydex (C6) + on-disk dedupe (C5) are the known-object checks frozen
   here. No candidate wording stronger than the checks actually passed.

## Skydex drafting (frozen)
Draft in skydex/muse_lmcdr4new/ only: novel foreground candidates first if
any pass C1-C7 (then entry id roman-lmc-gaia-dr4-new-foreground-candidates),
else a scoped search/limits entry (roman-lmc-gaia-dr4-new-match-search-limits)
with the population counts, controls, bulk model, and per-object tables for
C1-C4 passers with their C5-C7 outcomes. Credit EXACTLY:
discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by
Muse Ember 1.1 (AI agent) on the public products".
Staging proven: grep-before-sed planted-bad-file test in a scratch dry run,
offline validator, limits <=95 files / <4 MB total / <=500 KB per file /
<=150 KB per image / short_description <=120 chars; staging script fails if
either file-count or total-size limit is exceeded.

## Not checked unless logs say otherwise
SIMBAD/NED/VizieR fresh cones; Gaia epoch astrometry/photometry; DR4
vari/NSS/XP membership of candidates (dedupe via gaiadr4varlmc on-disk
tables only); Roman PMs; RVs; parallax zero-point correction; completeness
corrections (counts are cache-as-is matched counts); L2 pixels beyond the
C7 subset; DR4 sources outside the cached box.

## Amendments
### A1 — 2026-12-13T15:58Z (BEFORE any matching; coverage gap fill only)
Seen (script 00 log): Roman counts reproduce exactly (valid 745,251;
parentS 684,535; TierP 639,434; TierS 45,101). Cache coverage check FAILS
only on the west edge: both caches start at RA 79.573 while parentS starts
at RA 79.519 (need 79.463 with the 70-arcsec margin). Affected parentS rows
with RA<79.573: 7,167 (1.05%), Dec -69.750..-69.419. East/North/South
coverage passes. Per the frozen coverage clause: query the west gap box
RA [79.44,79.70] x Dec [-69.99,-69.14] for BOTH gaiadr4.gaia_source and
gaiadr3.gaia_source with CIRCLE tiles r=0.15 deg on a grid (RA centres
79.46,79.70 step ~0.24 deg; Dec centres step 0.20 deg), sequential ESA TAP
sync, generic UA, fresh Sirius canaries on both tables first (must return
>0 rows or stop NOT CHECKED), same 13 columns, MAXREC 500000 with a
>=490,000-row tile abort guard. Own caches saved as
work/muse_lmcdr4new/gaia/gaia_DR4_LMC_westfill.csv (and DR3); script 01
concatenates cache+fill and dedupes by source_id. No sample, tier, radius,
bulk, or candidate definition changes. Gap-fill tile queries are the only
new queries frozen by this amendment.

### A2 — 2026-12-13T16:10Z (AFTER seeing C1-C3 aggregates, BEFORE dedupe/pixel/claiming; plausibility flag only)
Seen: C1-C3 subset n=337. Top rows by parallax S/N carry implausibly small
formal errors for their magnitudes (e.g. G=21.40, parallax 25.89+-0.07 mas,
plx S/N 366; cache in-hull median parallax_error at G 21.0-21.5 is 6.34 mas,
at G 20.5-21.0 is 4.41 mas, at G 20.0-20.5 is 1.00 mas). A fresh ESA TAP
query for the top source_id (4658142210068314755) returns identical values,
so the cache is faithful and the tiny errors are DR4 crowded-field
solutions, not a transfer bug. 71% of the C1-C3 subset lacks BP photometry.
Amendment (diagnostic flag, stated wherever used; no C1-C3 threshold
changed): script 03 computes, per G bin ([18,19,20,20.5,21,21.5,22,23] on
in-hull DR4 cache rows), the median parallax_error and pmra_error; an
object is flagged ASTROMETRY-IMPLAUSIBLE if its parallax_error < 0.1x its
G-bin median OR its pmra_error < 0.1x its G-bin median. Claimed candidates
must pass C1-C7 AND not carry this flag; flagged objects are listed with
the flag and never claimed. The pixel subset (frozen top-20 rule) now
applies to C1-C6 passers without the flag. Population counts, controls,
and C1-C3 tallies are unchanged.

(none other; any later change dated here with reason and what was seen,
before use)
