# muse_kepxp4 RULES — frozen 2026-12-13 16:02 UTC, BEFORE any Gaia matching/classification count for 1087

Search: Gaia DR4 XP classifications (AP-XP/GSP-Phot in gaiadr4.ap_xp + DSC
ap_class) x Roman Kepler tile (program 1087, F146 only): bright point sources
classified WD-like / subdwarf-like / giant-like / dwarf-like / unclassified,
novel stellar-class outliers with Roman characterisation. Remainder of
muse_gaia4xp (deep fields 1049/1062/1084) to Kepler; method read-only from
work/muse_gaia4xp/RULES.md (frozen 2026-12-13 05:38 UTC + A1-A4) and
work/muse_bulgegaia4xp/RULES.md (wave-10 bulge analogue, frozen 2026-12-13
16:05 UTC-drive later same day; read before freeze). Class cuts, parallax
tiers, shifted controls and pixel criteria mirror gaia4xp unless an
adaptation for the single-filter 1087 footprint is stated here, dated,
before unblinding.

## Novelty gate (done first, 2026-12-13 ~16:00 UTC, on disk + Skydex index)
- Skydex index commit 732db32d60d003694e5d988e3ccd8bb70e2dcbb2
  (2026-12-13T15:44:33Z, 864 findings): `code/skydex/match.py --program 1087`
  lists 20 entries — PM batch, flares, WD forced photometry/IR excess,
  transit recovery, trapezoid/comet/coverage audits, and ONE single-object
  DR4 entry `gaia-dr4-2080412755816404224-accelerating-white-dwarf`
  (295.602784,+46.336754, inside tile; dedupe target below). No Kepler-tile
  AP-XP classification entry.
- muse_gaia4xp (RULES/HANDOFF/draft read): XP classification of 1049/1062/1084
  ONLY. No 1087 rows.
- muse_gaiadr4lmcxp (RULES read): XP outliers x LMC 1018/1006 cone only.
- muse_kepgaia4new (wave-10 RULES read fully 2026-12-13): DR4-new vs DR3
  MATCH EXISTENCE x 1087 (parallax/PM support, tiers); no AP-XP join, no
  stellar-class classification. Distinct scope; its sample/footprint
  definitions are reused read-only below.
- muse_kepnss4 (wave-11 RULES read): DR4 NSS/BH/exoplanet orbital tables
  x 1087; no AP-XP classification. Distinct.
- muse_bulgegaia4xp (RULES/HANDOFF read): same method applied to bulge 1054
  only; no Kepler/1087 content.
Verdict: Kepler 1087 AP-XP classification NOT substantively covered. Proceed.
No Gaia matching/classification count was taken before this gate or freeze.

## Machine / access (frozen)
1 computing worker; launch only while 1-min load <35 (task brief; keep 1 core
free), nothing started at load >=40 observed; nice -n 19 ionice -c3;
OMP/OPENBLAS/MKL/NUMEXPR=1 set in os.environ before numpy in every script;
<=~20 GB/process. ESA TAP sequential only (1 request at a time, >=0.5 s
spacing), generic UA sky-kepxp4/1.0, results cached under
work/muse_kepxp4/. No Roman bucket bulk re-download (pm L4 cache read-only;
L2 _cal only for pixel-set exposures, deleted after verdicts). No git/PRs/
submissions/external reports. Folders ONLY code/muse_kepxp4,
work/muse_kepxp4, skydex/muse_kepxp4.

## Roman bright point sample (frozen; adapted gaia4xp + kepgaia4new sample)
Source (read-only): work/pm/kepler1087/roman/*_f146.parquet (988 L4
per-exposure catalogues, program 1087 F146 only; dates 2026-10-09,
2026-10-10, 2026-11-03 per work/pm/kepler1087/plan.txt) with per-detection
MJD from work/pm/kepler1087/footprint_det.csv (exp -> mjd).
Per-detection cuts: F146 AB = 31.4-2.5*log10(psf_flux) finite and <=20.0;
S/N = psf_flux/psf_flux_err >= 10; is_extended == False;
0.3 <= sharpness <= 1.3; finite ra_psf/dec_psf. No image_flags cut
(OTHER_BAD_PIXEL lesson, AGENTS_COMMON).
Clustering: detections linked within 1.0 arcsec (tangent-plane pairs);
a cluster is a sample source iff >=3 detections. Sample magnitude =
median F146 of detections; position = median ra_psf/dec_psf; epoch =
median MJD of its detections.
Bright-point cuts (gaia4xp analogue, stated): sample sources kept iff
15.0 <= median F146 <= 20.0 AND nearest other sample source >= 2.0 arcsec
(nn_arcsec, gaia4xp isolation cut; computed before the nn cut so the cut
is on the full clustered population). <15 excluded as saturation-risk
(gaia4xp lower bound). Roman colour: 1087 is single-filter F146 — NO
Roman colour exists; colour consistency is neutral/inapplicable (stated,
bulgegaia4xp precedent for missing colour), NOT CHECKED as a colour test.
Recorded per source: n_det, n_dates (distinct MJD days), n_detectors,
median sharpness, snmax, best (highest S/N) detection exp/det/x_psf/y_psf
(for pixel stamps), nn_arcsec, epoch_mjd.
Footprint: cones work/pm/kepler1087/cones.csv (314 cones r=0.5 deg,
145.5 deg2 covered >=once). Sample is inside the cone union by construction.

## Gaia DR4 retrieval (frozen; canary-sequential, cached)
Canary FIRST (sequential, must PASS before any empty/count trusted):
(a) gaia4xp bright control source_id 3836258810193119360 returns 1
gaia_source row, 1 ap_xp row, 1 ap_class row;
(b) Kepler cone (290.7,+44.5,r=0.1deg) gaia_source TOP 20 returns 20 rows,
and a 2-arcsec round-trip on a returned row. If canary fails: STOP, record,
branch NOT CHECKED.
Bulk: CIRCLE cones r=0.5 deg at the 314 cones.csv centres, columns
source_id,ra,dec,ref_epoch,parallax,parallax_error,pmra,pmra_error,pmdec,
pmdec_error,phot_g_mean_mag,phot_bp_mean_mag,phot_rp_mean_mag,bp_rp,ruwe;
cache each cone CSV under work/muse_kepxp4/gaia/ (existing non-empty cone
cache resumed/skipped), merge dedupe by source_id, clipped to the cone
union footprint implicitly by construction. Max 3 attempts/cone, timeout
600 s TAP sync; a cone failing all attempts is logged FAILED and excluded;
completeness = succeeded/314 stated in every count. No box queries
(known 60 s server cap, gaia4xp A1/kepgaia4new).
AP-XP join: for unique matched source_ids (real + both shifted controls),
fetch gaiadr4.ap_xp (teff/logg/mh/feh_gspphot + lower/upper, absmag_g_gspphot,
radius_gspphot, distance_gspphot, libname_gspphot) and gaiadr4.ap_class
(classprob_dsc_combmod_star/galaxy/quasar) by source_id IN-lists, chunk 500
sequential, split-on-failure to 200 then 100 (retrieval only, pre-stated;
splits recorded in log). Cached under work/muse_kepxp4/.
XP-classifiable iff ap_xp row exists with finite teff_gspphot+logg_gspphot.
No per-source XP coefficient/spectrum table exists in gaiadr4 TAP (gaia4xp
inventory); full XP spectra NOT CHECKED, stated. No metallicity/distance
claimed from mh/feh/distance_gspphot (recorded only).

## Matching (frozen; PM propagation to Roman epoch mandatory)
Propagate each Gaia source from its ref_epoch (per-row if finite else
2017.5) to the Roman source epoch (per-source median MJD -> year
2000+(mjd-51544.5)/365.25; linear PM, cos(dec) RA term; gaia4xp
05_match.py method). Nearest neighbour; match iff propagated sep < 2.0".
Controls: identical matching with Roman positions shifted +60" in RA and
-60" in Dec (two shifted controls, gaia4xp). Report real vs shifted match
counts AND class counts per control. Units sanity recorded (median
propagated sep of real matches).

## Classification (frozen; EXACTLY gaia4xp clauses, first match wins)
Parallax tier: P3 iff parallax/parallax_error >= 3 (MG then usable);
MG = G + 5*log10(parallax_mas/1000) + 5, only if P3 (HR tiers reported
per object: plxsn, MG, P3/noP3). T=teff_gspphot, g=logg_gspphot, bp=bp_rp.
1. WD-like: g>=7.0; OR (P3 AND MG>=7.0 AND bp<1.5 AND g>=6.0)
2. Giant-like: g<=3.5; OR (P3 AND MG<=-0.5 AND bp>=0.7)
3. Subdwarf-like: (P3 AND 5.5<=MG<7.0 AND bp>=0.7)
   OR (not P3 AND 5.0<=g<6.5 AND T<=7500 AND bp>=0.7)
4. Dwarf-like: (P3 AND 2.5<=MG<5.5) OR (not P3 AND 3.5<g<=5.0)
5. Unclassified: everything else, incl. no ap_xp row / non-finite T,g.
P(class) cuts (stated): claimed subset additionally requires DSC combmod
galaxy<=0.5 AND quasar<=0.5 when ap_class present (gaia4xp rule);
classprob_dsc_combmod_star recorded, no star-probability cut.
Supplementary diagnostics pre-stated now (gaia4xp A3, moved before
unblinding): hr_wd_candidate = P3 AND MG>=7.0 AND bp_rp<1.5;
hr_subdwarf_candidate = P3 AND 5.5<=MG<7.0 AND bp>=0.7. Diagnostics do NOT
replace frozen xp_class; frozen WD-like may be zero because GSP-Phot
logg max in gaia4xp sample was 5.43 (method failure mode stated per-object
where the supplementary flag disagrees, e.g. known wdseq WDs mislabelled).
"Like" classes are XP-proxy classes, not proven spectral types.

## Claimed subset + Roman consistency (frozen adaptation)
Roman colour: none in 1087 (single filter F146) => roman_consistent=True
(neutral) for all XP-classifiable objects; discrepant count = 0 by
construction and colour test recorded NOT APPLICABLE/NOT CHECKED, never a pass.
Claimed-unusual (pre-pixel/pre-dedupe) = xp_class in {WD-like,
subdwarf-like, giant-like} AND XP-classifiable AND NOT
(ap_class galaxy>0.5 or quasar>0.5 when present).
Claimed novelty subset additionally requires non-overlap in dedupe below
and pixel PASS for individually-claimed objects (giant-like census objects
are not individually pixel-claimed, gaia4xp rule).

## Pixel criteria (frozen; needed stamps only, capped)
Pixel set (cap 30, ranked, after dedupe): (i) all strong supplementary HR
WD diagnostics (P3 AND MG>=10 AND bp_rp<=1.0) non-overlapping, ranked by
plxsn desc; then (ii) top non-overlapping subdwarf-like by plxsn desc
until cap 30; then (iii) if still <30, top non-overlapping frozen
WD-like by plxsn (gaia4xp A4 scope, bulgegaia4xp precedent).
Per-object pixel test on the best-detection F146 L2 _cal.asdf exposure
(downloaded per needed exposure, deleted after verdicts recorded):
source present at catalogue position in the stamp; centroid offset
<=0.30"; aperture growth (r=0.4/r=0.2 arcsec) within 0.60-1.30x the
same-exposure growth of a nearby brighter star (>200 px away in stamp,
brightest usable); no spike: mean surface brightness in a wedge toward
the brightest brighter neighbour within the stamp >3x the opposite wedge
= FAIL (gaia4xp wedge test, bulgegaia4xp adaptation); and no catalogue
neighbour within 1.2" (11 px) brighter than flux/6.3 (blend contaminant). FAIL removes from pixel-verified subset (flagged, retained in
tables). If the L2 file/coverage is unavailable: PIXEL_NOT_CHECKED, not pass.
Latent statement: claims rest on the pooled multi-exposure Roman catalogue
(>=3 detections, dates recorded), not a single date; single-date sources
in the pixel set additionally get the predecessor-exposure same
detector/pixel bright-star check or are not claimed (AGENTS_COMMON
2026-12-12 latent rule). Stamps rendered only for the pixel set.

## Dedupe (frozen, read-only, <2 arcsec on ra/dec where present)
Against: muse_wdseq passers_*.parquet + passers_gaia_*.parquet;
muse_metalpoorstars final_claims.csv + gaia_passers*.csv + box_passers.csv;
muse_bluecompact candidates.csv + passed_candidates.csv + point_tier.csv;
muse_gaia4xp classified_unique_dedupe.parquet (deep fields, expect 0);
pm Kepler lists work/pm/kepler1087/products/kepler_candidates.csv (804)
+ kepler_confirmed_all.csv + list_known.csv; Skydex DR4 object
2080412755816404224 at (295.602784,+46.336754); muse_kepgaia4new and
muse_kepnss4 candidate outputs IF present on disk at dedupe time
(re-checked then; absence recorded). Geographically disjoint lists are
expected 0 and recorded as such, not as evidence. Any <2" overlap:
overlap_<list> / overlap_any_prior, never re-claimed. Skydex:
code/skydex/match.py --csv 2" on claimed + pixel-verified subsets; hits flagged.

## Draft rule (frozen)
Draft skydex/muse_kepxp4/ : novel-class candidates first if a pixel-verified,
non-overlapping claimed subset survives; else scoped limits entry.
Staging: if-grep leftover-path test (`if grep ...; then exit 1; fi`) proven
with planted bad file in scratch dry-run; <=95 files, <4 MB total,
<=500 KB/file, <=150 KB/image enforced (stage script fails if exceeded);
offline validator exit 0 recorded. No "null" in title.
Credit (Muse Ember wave, per task brief): discoverer
"@pmcao"; found_by "@pmcao,
with Muse Ember 1.1 (AI agent)"; measured_by "@pmcao,
with the analysis carried out by Muse Ember 1.1 (AI agent) on the public
products".
Amendments: dated entries appended below; none at freeze time.

## Amendment A1 (2026-12-13 16:44 UTC, retrieval only, before any matching/classification)
First cone-fetch pass: many 0.5-deg cones returned exactly 50,000 rows =
ESA TAP default MAXREC truncation (verified: cone 0 true COUNT(*)=61,373;
MAXREC=100000/200000 returns all 61,373 rows). Cones cached at exactly
50,000 rows are therefore truncated and are refetched with MAXREC=200000;
uncached/failed cones (incl. cone 59, which failed 3 attempts with HTTP 503)
are fetched/refetched with MAXREC=200000 and 4 attempts. Cones cached with
<50,000 rows are complete and reused. No sample, cut, class or match change;
completeness = succeeded cones/314 with per-cone row counts in
gaia_cone_status.csv, and any cone still at exactly 50,000 after refetch
would be flagged truncated in HANDOFF (none expected).

## Amendment A2 (2026-12-13 ~17:25 UTC, retrieval retry only, before matching)
Cones 184/269/276 FAILED after 4 attempts in the main fetch (HTTP 503).
A single extra retry pass (02b_retry_failed.py, 4 attempts each, same
MAXREC=200000) recovered all three (17,038 / 14,664 / 25,870 rows).
Final cone completeness 314/314 (254 ok + 57 cached-complete + 3 ok_retry);
union rebuilt 11,569,903 unique Gaia DR4 rows. No other change.

## Amendment A3 (2026-12-13, AP-XP retrieval retry only, before classification)
Main AP-XP fetch (chunk 500 GET): HTTP 414 URI-too-long at 500 ids (250-id
splits succeed); 4 ap_xp and 1 ap_class 125-id subchunks FAILED after
503 retries. Before any classification count, all requested ids absent
from each fetched table are retried in 100-id chunks (04b_retry_missing.py,
4 attempts); legitimately absent ids (no ap_xp row, mostly G>=20 red
sources) return empty and remain absent. No cut/class change.

## Amendment A4 (2026-12-13, pixel implementation bugfix; frozen criteria unchanged)
First pixel run (09_pixel.py) used the brightest catalogue star >200px away
as the growth reference; in L2 that star is typically saturated, giving
NaN/anomalous reference growth for 29/30 objects (candidate growths
1.3-1.5 and centroid offsets <=0.08 arcsec were unaffected; the single PASS
used a saturated reference growth of 3.24). Those verdicts are SUPERSEDED.
Fix (implementation only, criteria identical): reference = brightest
unsaturated star (catalogue mag 16.5-19.5) >200px away, peak-validated
(<=4px) in the chosen array orientation, growth finite in [0.5,6] and
centroid <=0.30 arcsec; first star passing those checks is used and
recorded per object. Pixel set and PASS/FAIL thresholds unchanged.

## Amendment A5 (2026-12-13 ~19:20 UTC, supplementary dedupe disclosed)
The main dedupe glob (07_dedupe.py) missed muse_kepnss4 outputs because
they use roman_ra/gaia_ra column names and matches_all.csv filenames.
A supplementary check (07b_kepnss_dedupe.py) was run against
flagged_positions.csv (749 rows), matches_all.csv (23,867) and
pixel_subset.csv (7): pixel set overlap 0 by source_id and by <2as
position; claimed-unusual census overlap 9 unique rows (source_id or
<2as). overlap_kepnss4 is added to classified_unique_dedupe and folded
into overlap_any_prior before restaging; pixel set unchanged (0 overlaps).
This is recorded here rather than silently absorbed.
