# muse_kepvar4 RULES — frozen 2026-12-13T16:04Z before any DR4-to-Roman matching in this task

Task: Gaia DR4 variable-star tables x Roman Kepler tile (program 1087) —
Roman verification/characterisation of DR4 variables in that footprint,
dispositioning unexplained DR4 variables. Remainder of muse_gaia4var
(deep fields 1049/1062/1084, PR1105, no novel survivor) + parallel
muse_gaiadr4varlmc (LMC) extended to Kepler; distinct from muse_kepgaia4new
(all-source DR4-new matches x Kepler tile). Claim space is DR4 vari* tables
only. Nothing is sent to VSX or any index.

Machine rules (task brief, wave 11): at most 1 computing worker, launch only
while 1-minute load < 35, keep 1 core free, `nice -n 19 ionice -c3`,
OMP/OPENBLAS/MKL/NUMEXPR threads = 1 set before numpy/scipy import, <=~20 GB
per process. Folders only: code/muse_kepvar4/, work/muse_kepvar4/,
skydex/muse_kepvar4/. No git/PRs/submissions. Read-only external queries with
generic User-Agent `sky-kepvar4/1.0`, sequential, at most 4 concurrent per host
(in practice 1). ESA TAP gaiadr4 vari tables canary-sequential, cached.

## 0. Prior-work / novelty gate (checked 2026-12-13T15:56-16:03Z, before matching)
- Skydex index refresh state: work/skydex_index commit 718a119b 2026-12-13T13:57Z.
  `match.py --program 1087` lists 20 findings (flare candidates, WD variability
  limits, PM catalogue, transit recovery, etc.). NONE is a DR4 vari* table x
  Kepler census. Nearest: roman-commissioning-stellar-flare-candidates (Roman-native
  flares, not DR4), roman-wd-candidate-within-visit-variability-search-limits
  (pm WD candidates, not DR4 vari), roman-ucd-candidate-variability-search-limits
  (Roman-native UCD candidates). Disk check: no work/muse_* DR4-vari x 1087 folder.
- muse_gaia4var (read-only RULES/HANDOFF): DR4 vari x 1049/1062/1084 only; no 1087,
  no Kepler tile. Its Tier A (1084 light curves) / Tier B (visit coadds) methods
  do not exist for 1087 cadence (see sec.7). Reused: TAP query pattern, PM
  propagation, 0.3 arcsec radius, shifted controls, period precedence.
- muse_gaiadr4varlmc (read-only RULES): DR4 vari x LMC 1018/1006 only; no Kepler.
  Reused: table list, unknown-objects-first framing.
- muse_kepgaia4new (wave 10, parallel): at check time 2026-12-13T15:56Z its
  code/work/skydex folders exist (created 09:56 local) but contain NO RULES.md
  and no scripts on disk yet. Per brief its scope is all-source DR4-new matches
  (gaia_source vs DR3) in the Kepler tile. This task's claim space is DR4 vari*
  tables only; any DR4-new-but-not-variable object found here is listed as
  out-of-scope for kepgaia4new, not claimed here. If kepgaia4new RULES appear
  before matching finishes, overlap is re-checked and recorded by dated amendment.
- Verdict: NOT covered. Proceed. Skydex match.py per-object check (5 arcsec)
  is still run for every matched DR4 variable (sec.5).

## 1. Roman Kepler tile 1087 inventory (step 0, seen before freezing; 00_stepzero.py)
- Program 1087 plan (work/pm/kepler1087/plan.txt): 988 exposures, 17,784
  exposure-detector footprints; dates 2026-10-09 (227), 2026-10-10 (127),
  2026-11-03 (634); area >=once 145.5 deg2, >=twice 98.7 deg2 (1-arcmin grid).
  Single filter F146 in the pm per-exposure catalogues (988 files
  work/pm/kepler1087/roman/*_f146.parquet).
- Roman master (read-only, pm product): work/pm/kepler1087/obj.parquet —
  11,205,030 rows, one per PS1 first-epoch object with a Roman detection
  within 1.0 arcsec (code/pm/42-44). Columns used: rra/rdec (Roman mean
  position), mag (weighted-mean Roman F146 AB mag), n_exp, n_good, snr
  (minimum), sharp, ext, fwhm, rnn, iflag/pflag, trms/tn (per-exposure tie
  quality), ndate (1 or 2 date-blocks: <=2026.81 vs >2026.81), tR (Roman
  epoch), idx (PS1 row), objID, PS1 grizY mean mags, DR3 Gaia g_id/G/bp_rp
  (pm's own DR3 cross-id, descriptive only).
  KNOWN LIMIT (stated wherever counts appear): obj.parquet is PS1-anchored;
  Roman sources with no PS1 first-epoch object (nDetections>=5, PS1 depth
  i~21.5-22) are absent. DR4 variables fainter than that may show
  "no Roman counterpart" for catalogue-selection reasons, not astrophysics.
  A per-exposure L4 check (sec.7 V0b) is run for the top unexplained subset to
  test this case-by-case; the master-match denominator remains obj.parquet.
- Per-exposure Roman light curves (read-only): work/pm/kepler1087/match/m_*.parquet
  (24 files; per-exposure Roman detections matched to PS1 objects, columns
  incl. idx, ie, det, rra/rdec, mag, snr, tR). Used for Tier V1 (sec.7) for
  matched objects only. Exposure-level dates from tR; ie indexes the 988
  exposures (mapping to exposure ids recorded if pixel check triggers).
- pm cones: work/pm/kepler1087/cones.csv — 314 cones r=0.5 deg, all with
  ncov>0, RA 279.17-302.69, Dec 36.34-52.73. These are the TAP query tiles
  (sec.2). Footprint membership is decided by the Roman master match, not cones.

## 2. DR4 TAP inventory + queries (ESA, canary-sequential, cached)
Service: ESA Gaia TAP sync, POST, generic UA sky-kepvar4/1.0, sequential,
timeout 240 s, 3 tries. Schema/table list reused read-only from the cached
muse_gaia4var inventory (120 gaiadr4 tables, 19 vari*); a fresh canary is run
in THIS task before main queries:
- K1 Sirius-field 0.1-deg cone in gaiadr4.gaia_source: must return rows.
- K2 vari_summary cone at a pm cone centre inside the tile: must return rows.
  (Algol/M13 canaries from gaia4var are NOT re-run; that inventory is cached
  evidence, and any empty main query after 3 tries is NOT_CHECKED, never empty.)
Searched set (only vari* space; gaia_source is join partner only):
- gaiadr4.vari_summary — PRIMARY denominator (range/trimmed/std, in_vari_* flags).
- gaiadr4.vari_classifier_result — classifier_best_class_name/prob.
- Period tables: vari_rrlyrae, vari_cepheid, vari_eclipsing_binary,
  vari_long_period_variable, vari_short_timescale, vari_rotation_modulation.
- Presence-only tables: vari_flaring_star, vari_yso, vari_agn,
  vari_pms_oscillator (queried by flag-positive source_id only).
Excluded (sibling scope, stated not searched): vari_microlensing,
vari_planetary_transit, vari_compact_companion, vari_rad_vel_statistics,
vari_classifier_feature / vari_gvd_classifier_feature / vari_unsupervised
(feature tables; presence captured by vari_summary flags), all NSS/SSO/XP/spec
tables (kepnss4/kepxp4/gaiadr4* siblings), gaia_source non-vari rows
(kepgaia4new scope).
Query geometry: vari_summary JOIN gaia_source in the 314 pm cones (r=0.5 deg),
sequential, each ADQL+CSV cached in work/muse_kepvar4/raw/ with dated query log;
dedupe by source_id (cone overlaps). Period/classifier/presence tables then
fetched by source_id IN-lists restricted to vari_summary flag-positive ids,
chunked by 250 (gaia4var amendment 2026-12-13T05:58Z pattern: summary flags
verified exact there; cross-checked here by flag-vs-table counts, recorded).
Any table/cone failing after 3 tries = NOT_CHECKED for that unit.

## 3. Footprint, propagation, matching (frozen)
- TAP superset = union of the 314 cones. "In footprint" = matched to the Roman
  obj master (sec.1) at the propagated position. DR4 rows in cones but with no
  master match are dispositioned (sec.6) not silently dropped.
- Gaia DR4 positions propagated per-row from ref_epoch (fallback 2017.5) to the
  Roman median epoch = median tR over obj.parquet rows with n_good>0 (computed
  in 01_match.py before matching counts are taken; value logged).
  ra += pmra*dt/3.6e6/cos(dec), dec += pmdec*dt/3.6e6, dt in years (pmra
  already includes cos(dec)).
- Primary tier: pm-ok rows, nearest neighbour in tangent plane (cos(dec_med)
  scaled KDTree on 3D unit vectors acceptable equivalent — implementation must
  use angular metric, verified by a known-pair check in-log), radius 0.3 arcsec
  to obj rra/rdec. Separation distribution reported a posteriori.
- Secondary tier (separate counts): no-PM rows matched at catalogue position,
  0.3 arcsec, flagged unpropagated. 0.3-2 arcsec = near-miss diagnostics only.
- Many-to-one counted/flagged; headline counts use unique DR4 source_ids.
- Controls: propagated positions shifted +10 arcsec in RA and +10 arcsec in Dec
  (separately), matched identically; +60/-60 arcsec RA shifts as density check.
  Real vs control counts at every stage.

## 4. Period assembly (frozen precedence, first finite positive wins)
rrlyrae pf (else p1_o) > cepheid pf (else p1_o) > eclipsing 1/frequency >
long_period 1/model_phot_frequency > short_timescale 1/frequency >
rotation best_rotation_period. Period source table recorded per row. Period is
DR4's, inherited and stated as such; Roman data here do NOT re-derive periods
(sec.7). Missing period = missing (stated).

## 5. Prior-known / explained disposition (frozen; on-disk + Skydex only)
A DR4 vari row is "explained/prior-known" (flagged, never headline-unexplained) if:
(a) Skydex match.py hit within 5 arcsec at the propagated position (index date
    and commit logged; hits listed per object);
(b) exact source_id in an on-disk DR3 vari list covering this sky area, if one
    is found on disk at inventory (checked and recorded either way — pm
    gaia_all.parquet is DR3 gaia_source, NOT a vari list; presence of g_id
    there is recorded as "DR3 source known" descriptive flag, not explained);
(c) the object is in a DR4 period/classifier table with a confident class
    (classifier_best_class_prob >= 0.9) — still listed, tier labelled
    "DR4-classified", not "unexplained".
"Unexplained DR4 variable" (headline subset, highlighted first) = primary-tier
DR4 vari_summary row, in a specific vari_* presence/period table OR with a
classifier class, NOT (a), NOT (b), and classifier prob < 0.9 or no classifier
class — i.e. DR4 asserts variability but neither DR4's own classifier nor any
prior on-disk/index list explains what it is. VSX/SIMBAD/OGLE are NOT queried
in this task (Kepler field; "nothing to VSX" brief; recorded as not checked).
Unexplained means unexplained by those checks only — stated everywhere.

## 6. Per-object disposition table (frozen columns)
One row per unique DR4 vari_summary source_id in the cone union:
source_id; DR4 flags/tables present; classifier class+prob; period+source;
G, BP-RP, pmra/pmdec, parallax (if tabled); propagated coords; Roman match
tier (primary/secondary/near/none), separation, master idx/objID; Roman
characterisation: F146 mag, n_exp, n_good, ndate, snr_min, sharp, ext, rnn,
PS1 g/r/i/z/y mags where present (colours g-i, i-z descriptive only — no Roman
colour exists, F146 single filter); Skydex/DR3 flags (sec.5); Roman
verification tier (sec.7); final verdict enum:
  VERIFIED_VAR (V2), SUGGESTIVE (V1-pass-weak), COUNTERPART_ONLY (V0),
  UNCONFIRMED (V0/V1 fail at stated sensitivity), NO_COUNTERPART,
  UNEXPLAINED_* (prefix when sec.5 unexplained holds, any Roman tier).
Sorting for headline tables: unexplained first, then VERIFIED, by
classifier prob desc (missing last), G asc, source_id asc.

## 7. Roman verification tiers (frozen; cadence stated honestly)
1087 cadence: 3 dates (2026-10-09, 10-10, 11-03), F146 only, typically 1
exposure per date per sky position (mosaic overlaps give a few repeats).
Therefore Roman CANNOT confirm DR4 periods here, cannot measure amplitudes
of sub-day variables from date medians, and single-epoch Roman photometry
verifies NOTHING about variability. What Roman can do: (i) confirm a flux
change between the Oct and Nov date-blocks (or within-date repeats over
hours) for long-period / large-amplitude variables; (ii) refute nothing —
a fail is "unconfirmed at stated sensitivity".
- V0 Counterpart: primary match in obj with n_good>=1. Characterisation only.
- V0b Per-exposure L4 check (top unexplained subset only, sec.9 triggers):
  nearest Roman L4 per-exposure detection (work/pm/kepler1087/roman/*.parquet)
  within 0.6 arcsec of propagated position in any exposure; records whether a
  Roman source exists despite no obj row (PS1-anchor miss). Catalogue-level,
  no pixel claim.
- V1 Per-exposure scatter (from pm match/m_*.parquet for the object's idx):
  good points: snr>=5 (min per point as stored), sharp in [0.3,1.3] if stored,
  mag finite. Require >=3 good points spanning >=2 date-blocks.
  Compute per-point mag errors from flux errors if stored, else from snr
  (sigma_mag ~ 1.0857/snr). Tests: chi2_const/dof; fractional range
  (max-min flux)/median flux; date-block median difference in mag with errors.
  VERIFIED_VAR (V2) iff ALL: n_good>=4 spanning >=2 blocks; chi2/dof >= 5;
  date-block (or extreme-pair) mag difference >= 0.15 mag AND >= 5 sigma
  (errors from snr, with a 0.02 mag floor added in quadrature per point);
  the same test at the +10 arcsec shifted position (extracted identically
  from match files at the shifted idx neighbour — or, if no shifted idx,
  recorded not-checked) does NOT pass V2.
  SUGGESTIVE (V1) iff chi2/dof>=5 and range>=0.15 mag but n_good<4 or
  significance 3-5 sigma. Everything else = UNCONFIRMED at stated sensitivity.
  Ensemble guard: median date-block mag offset over ALL matched DR4 objects
  is tabulated; if |median offset| >= 0.05 mag the offset is subtracted and
  both versions reported (guards epoch-scale systematics like EDFS F062).
- Explicit non-claims: no Roman period, no Roman amplitude for P<2 d classes
  (eclipsing/short-timescale/RR/rotation short-P), no variability claim from
  V0 alone, Tier-B-style visit-coadd claims (falsified in gaia4var) not used.
- Refutation language: never "refuted" from 1087 cadence. Fail = unconfirmed.

## 8. Claim-ready / headline rules (frozen; all required for a claimed new object)
1. Primary-tier match (0.3 arcsec, PM-propagated), unique source_id.
2. Unexplained under sec.5 (not Skydex, not on-disk DR3 vari, classifier <0.9/no class).
3. VERIFIED_VAR (V2) under sec.7, shifted control not passing.
4. obj ext==False (point-like; recorded) and F146 mag not in saturated regime
   without comment (mag < 17 flagged, reported separately).
5. Pixel check (sec.9) passed, or honestly recorded not-run (then wording
   stays "candidate (catalogue-level, not pixel-checked)").
Otherwise listed with tier numbers; classifications inherited from DR4, stated.

## 9. Pixel checks, latent statement, triggers (frozen)
Triggers: (a) every claim-ready candidate (sec.8); (b) V0b unmatched subset =
top 20 unexplained/no-counterpart by sec.6 ranking (L4 catalogue check only).
Pixel pass iff L2 cal cutout aperture flux at high/low date-blocks agrees in
sign/magnitude (within 50%) with catalogue V2 difference, single point source
at catalogue position. L2 read via ranged reads, deleted after measurement.
Latent (persistence) statement per claim: claims rest on multi-date,
multi-exposure catalogues (Oct + Nov blocks, >=4 exposures) — the
single-date/single-visit latent failure mode (AGENTS_COMMON 2026-12-12) does
not apply; still, for each candidate the preceding-exposure same-pixel check
is run on the extreme exposures if L2 is retrieved, else stated
"latent test not applicable (multi-epoch catalogue claim); pixel latent
check not run because L2 not retrieved". If pixel retrieval fails, stated
not pixel-checked. No retained cal images.

## 10. Controls summary (frozen)
+10 arcsec RA/Dec shifted matches at every stage (sec.3); +/-60 arcsec density
shifts; V1 shifted-position test (sec.7); pm injection/scramble baselines are
NOT inherited as Roman-variability efficiencies (different statistic) — instead
the shifted-control V2 pass count is the false-positive control, reported beside
real. Real-vs-control counts at each cut in final tables.

## 11. Outputs, draft rule, credit, limits (frozen)
Tables in work/muse_kepvar4/results/ (inventory summary, cone query log summary,
per-object disposition, counts by DR4 table/class/tier, controls, V1 results,
unexplained ranked list, skydex hits); figures (footprint+matches map,
separation histogram, V1 diagnostic plane) only from final tables, viewed
non-blank. HANDOFF.md kept current from the start.
Draft in skydex/muse_kepvar4/:
- if >=1 claim-ready candidate: candidate entry (DR4 class inherited/stated,
  Roman V2 evidence per object, latent statement);
- else: scoped limits/disposition entry leading with the unexplained table
  (coordinator decides publication). Title wording avoids "null result".
Staging: proven if-grep-then-exit leftover-path test with planted bad file in a
scratch dry run; offline validator (scripts/check_finding.py --offline);
limits <=95 files, <4 MB total, <=500 KB/file, <=150 KB/image,
short_description <=120 chars; staging script fails if limits exceeded.
Credit (Muse Ember 1.1 wave form, as in recent muse_* entries):
discoverer "@pmcao";
found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
measured_by "@pmcao, with the analysis carried out by
Muse Ember 1.1 (AI agent) on the public products".
No git/PRs/submissions by this agent. Nothing to VSX.

## Amendments
- 2026-12-13T18:40Z (V1 ensemble correction implementation; aggregate offset seen):
  uncorrected V1 ensemble Oct->Nov block median = -0.229 mag (n=35,333 objects
  with both blocks), exceeding the frozen 0.05 guard, so uncorrected V2/V1
  counts (V2=9,711, V1=94,070) are systematic-dominated and NOT used for any
  claim. Per-exposure median residuals are a biased estimator here (most
  objects have 1-2 points; object medians sit in the Nov block), so the frozen
  guard is implemented as alternating-median ensemble offsets: iterate
  obj_mag_i = median_j(mag_ij - off_ie_j), off_ie = median_i(mag_ij - obj_mag_i)
  5 times, estimated from good points of objects spanning BOTH date-blocks
  only (single-block objects have residuals ~0 by construction against their
  own median and dilute the estimator to zero — seen in the offset check:
  per-block median residual 0.000 despite the -0.229 paired difference;
  a first all-points run was killed before writing any output for this
  reason), anchored median(off)=0 each iteration, then mag_corr = mag - off_ie
  applied to all points.
  All V1/V2 criteria (sec.7) are then applied unchanged to mag_corr; both
  uncorrected and corrected counts are reported. No threshold changes.
  Adjudication of the corrected test (same date; diagnostic seen before any
  corrected pass count): both-block objects (35,047 idx) span only 269 of 988
  exposures (126 Oct + 143 Nov). Per-exposure alternating-median offsets from
  those objects remove the median block diff (-0.227 -> -0.011 mag) but the
  corrected diff scatter remains MAD-std 0.146 mag at snr>100 (0.189 at
  snr 20-100), i.e. ~0.10 mag per point systematic, versus ~0.01-0.02 mag
  photon noise at those snr. The frozen 0.02 mag floor therefore understates
  V2 errors by ~5x. Headline VERIFIED_VAR uses mag_corr with per-point
  sigma = sqrt(sigma_snr^2 + 0.10^2) (empirical floor, all other frozen V2
  criteria unchanged); the 0.02-floor corrected count and the uncorrected
  count are reported beside it and neither is promoted (gaia4var Tier-B
  adjudication precedent). Exposures outside the 269 have no estimable offset
  (offset 0 applied); they occur only in single-block objects, which cannot
  pass V2 by construction.
  Adjudication of headline V2 passers (2026-12-13T19:05Z, after V2 counts seen;
  no cut loosened): the 110 UNEXPLAINED_VERIFIED_VAR and 812 VERIFIED_VAR
  primary objects are NOT promoted to candidates. Point-level inspection
  (11_v2points.py) of the top 12 by blockdiff significance shows each is
  driven by a single outlier point (e.g. mag 21.7 against 15.6 in the other
  points, at x=4084 edge; mag 22.7 against 15.8; mag 22.0 at x=3.4 edge).
  Brightest-point exposures concentrate (ie351 for 19/110 objects, ie236 for
  8) and faintest-point exposures likewise (ie225 for 18/110); the sparse
  per-exposure offsets (269 exposures estimable, off range -0.66..+1.67 mag)
  themselves inject corrected outliers (e.g. ie351 raw 15.60 -> corrected
  14.37). All 922 primary V2 objects have obj ext=True (baseline primary
  ext fraction is 0.941 under pm's any-exposure definition, so ext also
  fails to select point-like objects here), 30% are brighter than F146 17,
  718/922 have exactly the minimum 4 good points, and they cluster in two
  Dec bands (quartiles 41.9/42.6 and ~50.3). Frozen sec.8 point-like rule
  therefore gives claim-ready = 0 regardless; pixel checks are not run
  (nothing is claimed; catalogue point-level evidence is decisive).
  Latent statement: no claim rests on a single date/visit; latent test
  not applicable to any claimed source because nothing is claimed.
  The draft is the scoped limits/disposition entry.
  V0b trigger fix (same date, before any V0b target was taken): the frozen
  "unexplained/no-counterpart" intersection is empty by construction
  (unexplained requires primary match; no-counterpart requires none), so V0b
  targets become the top 20 unmatched-tier rows in specific DR4 period tables
  (rrlyrae/cepheid/eclipsing/long_period/short_timescale) ranked by G ascending
  — the same L4 nearest-detection check, aimed at the subset it can inform.
- 2026-12-13T17:52Z (classifier fetch scope; flag counts seen after matching,
  no threshold change): in_vari_classifier_result covers 1,901,865 of 2,794,094
  rows (flag_counts.csv). Fetching classifier for all flag-positive ids at
  10k/chunk is ~190 sequential TAP queries. Classifier rows are therefore
  fetched for flag-positive ids in the matched universe only (primary +
  secondary + near; ~526k ids) — the universe where class/confidence enters
  the unexplained definition and headline tiers. All period tables
  (rrlyrae 1,187; cepheid 57; eclipsing 29,939; long_period 18,341;
  short_timescale 54,978; rotation 224,556 flag-positive) and presence tables
  (flaring 1,488; yso 1,961; agn 14,675; pms_oscillator 1) are fetched for ALL
  flag-positive ids. Unmatched rows' classifier class = "not fetched
  (matched-universe scope)" in the disposition table, stated wherever used.
- 2026-12-13T17:25Z (by-id chunk size; retrieval scale seen, no threshold/table
  change): the cone-union vari_summary universe is 2,794,094 unique rows (seen
  at retrieval completion, before by-id fetches). Chunk size for by-id IN-list
  fetches raised 250 -> 10000 ids to keep the fetch count feasible at this
  scale; scope remains ALL vari_summary flag-positive ids per table (as frozen
  in sec.2), tables/columns unchanged. Primary match count (748,618) was seen
  in aggregate before this amendment; no cut depends on it.
- 2026-12-13T16:12Z (query geometry, before main retrieval completed and before
  any matching; thresholds/tables/footprint unchanged): the 314-cone (r=0.5deg)
  sequential plan ran ~30 s/cone (3 cones done in ~2 min, cached as
  cone_000..002, retained but superseded) projecting ~3 h. Timing tests at
  2026-12-13T16:10Z: r=1.0deg cone 31 s / 27,817 rows; r=2.0deg 62 s / 109,361
  rows (no MAXREC truncation) — cost is per-query overhead dominated.
  Geometry changed to a grid of r=2.0deg CIRCLE tiles, step 2.6deg physical
  (RA step scaled by 1/cos(dec)), covering RA 279-303, Dec 36.5-53; dedupe by
  source_id; footprint still decided by Roman master match. The 3 small-cone
  caches are not used in the denominator (avoid double-weighting); they remain
  in raw/ as timing evidence.

## Not checked (unless logs say otherwise)
VSX/SIMBAD/OGLE/Kepler-K2 variable catalogues (not queried); DR4 epoch
photometry; feature tables beyond summary flags; NSS/planet/micro/compact
vari tables (sibling scope); Roman periods/amplitudes (cadence forbids);
Roman-only (non-PS1-anchored) completeness beyond V0b top-20 check;
per-exposure L4 extraction for all objects (only triggers in sec.9).
