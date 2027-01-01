# RULES — muse_1007nss (Gaia DR4 NSS orbital systems in the program-1007 pointings × Roman)

Frozen: 2026-12-13, BEFORE any Gaia DR4 NSS query for this footprint has
succeeded, before any NSS source has been counted in the box, and before any
NSS source has been matched to a program-1007 catalogue in this search.
Seen before this freeze (recorded, not used to tune gates): AGENTS_COMMON.md
(project root); the sibling muse_1007brightflux audit facts for program 1007
(544 exposures = 17 pointings × 8 filters × 4 subpixel exposures, 2026-11-14/15,
visit centres RA 294.06–294.78, Dec 46.29–46.42; expanded Gaia box
RA 293.55–295.30, Dec 45.80–46.90 used there) and that sibling's RULES.md
(match radius 2.5 arcsec, PM propagation to 2026.87, _0001 census amendment);
Skydex folder listing on this host (no muse_1007nss*, no NSS agent folders);
the muse_1007brightflux cache listing (partial _0001 slim catalogues on disk,
not read for NSS positions — no NSS source list existed yet).
progress-muse.md and PLAN_BACKGROUND.md do NOT exist on this host
(glob-checked 2026-12-13, as recorded by every sibling muse_* agent).
Topic from the task prompt: "DR4 NSS orbital systems in 1007 pointings x
Roman: disposition table, footprint coverage, Roman characterization,
SIMBAD finalists, shifted controls. No claim beyond tables+gates."
Amendments: appended dated, with reason and what had already been seen.
No frozen gate is loosened after seeing survivors.

## Dedup vs NSS agents (checked first, 2026-12-13)
- Task prompt: dedup against the other NSS agents; "yours 1007 pointings cone".
- On this host `code/*nss*`, `work/*nss*`, `skydex/*nss*` contain no other
  NSS agent (checked 2026-12-13; the empty `code/muse_gaiadr4epochvar/`
  directory is not an NSS disposition agent and holds no files), and
  `progress-muse.md` / `PLAN_BACKGROUND.md` are absent (above). The other NSS
  agents' object lists are therefore NOT available row-by-row here; dedup is
  by (program 1007 pointings) + observable (Gaia DR4 NSS orbital solutions ×
  Roman program-1007 coverage/characterization) plus a Skydex position index
  cone (10 arcsec) per finalist, any hit reported as REPEAT-SKYDEX.
- Distinct from muse_1007brightflux (same 1007 exposures, observable =
  saturated-flux recovery of G<13 Gaia stars, no NSS selection): a star can
  appear in both entries; that is a repeat measurement, reported if it occurs
  in the bright sample, not re-claimed as new. This entry uses NSS orbital
  sources ONLY as subjects; bright-flux residuals are not recomputed here.
- Distinct from any NSS agent working another program/cone: subjects here are
  restricted to the program-1007 actual detector footprint (sec. Footprint).

## Question
For Gaia DR4 non-single-star (NSS) orbital solutions whose source lies in the
actual program-1007 detector footprint (17 pointings × 18 detectors, all
8 filters): what is the disposition of each such system (box cohort →
in-footprint → Roman-detected or not), what does Roman characterize about it
(detections per filter, PSF/aperture magnitudes, sharpness/extended/flags over
the single 2026-11-14/15 night; NO orbital-period claim from Roman data, which
span one night), and what do shifted-position controls say about chance
Roman matches? Deliverable is tables + gates only. No new-object claim for any
row: every subject is a catalogued Gaia DR4 NSS source. "Candidate" language
is not used for NSS sources themselves; finalists are SIMBAD-checked only.

## Data and exposure selection (frozen, position-blind to outcomes)
- Gaia DR4 via ESA TAP (generic UA `nss1007/1.0`, 1 concurrent request,
  canary first; a canary failure = Gaia NOT CHECKED, no sample invented,
  retries logged in `gaia_queries.log`): expanded box RA 293.55–295.30,
  Dec 45.80–46.90 (the muse_1007brightflux box, >0.4 deg beyond the mosaic).
  (a) `gaiadr4.gaia_source` columns probed on one canary row first (missing
  columns recorded): source_id, ra, dec, ref_epoch, pmra, pmdec,
  phot_g_mean_mag, bp_rp (or BP−RP difference), phot_variable_flag, ruwe.
  (b) NSS orbital table(s): names/columns probed from TAP schema metadata
  (table names containing `nss`), never guessed column-by-column; the probed
  schema (Amendment A1, mechanics only, before any box count) fixes the exact
  table/column names used by 01_nss.py. If no DR4 NSS orbital table exists,
  the entry is a scoped stop: disposition table with the NOT-CHECKED reason,
  no Roman matching (recorded, not invented).
- Positions PM-propagated to epoch 2026.87 (Roman night 2026-11-14.5) before
  footprint/match tests, exactly as the sibling: ra_p/dec_p linear (no
  radial-velocity perspective term; stated limitation).
- Footprint (actual, not box): download L2 `_wcs.asdf` for exposure _0001 of
  each of the 17 F213 visits × 18 detectors (306 small files), read
  `wcsinfo.s_region` polygons per detector. A source is IN-FOOTPRINT iff its
  PM-propagated position lies inside >=1 polygon (point-in-polygon,
  shapely-free ray casting implemented in 02_footprint.py; polygon vertices
  parsed from the s_region string, schema probed on the first file and
  recorded). Footprint area = sum of polygon areas (planar deg2, cos(dec)
  factor stated). Pointing assignment: nearest of the 17 F213 visit centres
  within the footprint-containing visit (the visit whose detector polygon
  contains the source).
- Roman catalogues (targeted, download-minimal): for each in-footprint NSS
  source, the L4 `_cat.parquet` files of exposure _0001 only (Amendment-A1
  precedent of muse_1007brightflux: _0002–_0004 are near-duplicate subpixel
  exposures) for every (visit-of-containing-detector, filter, detector) cell
  whose polygon contains >=1 in-footprint NSS source, all 8 filters
  (F062 F087 F106 F129 F146 F158 F184 F213). Files downloaded one at a time,
  slimmed to the sec. Matching columns, raw deleted; slim cached under
  work/muse_1007nss/cache/catcompact/. If the sibling muse_1007brightflux
  slim cache already holds a needed file, it is read read-only and the reuse
  is logged per file (no sibling file is modified); missing files are
  downloaded fresh by 03_roman.py. Actual containment is decided by the
  2.5 arcsec catalogue match, never by the polygon buffer (no buffer is used).
- Skydex: local index via `code/skydex/match.py --program 1007` and 10 arcsec
  cones per finalist (sec. SIMBAD/finalists).

## Samples (frozen)
- BOX cohort: every Gaia DR4 NSS orbital solution whose gaia_source position
  is in the expanded box (source-level deduplication in sec. Disposition).
- IN-FOOTPRINT cohort: BOX sources with PM position inside >=1 detector
  polygon of any 1007 _0001 F213 visit.
- ROMAN-DETECTED: >=1 Roman detection within 2.5 arcsec in any downloaded
  cell. Per-filter characterization requires >=1 detection in that filter.
- FINALISTS (for SIMBAD only, frozen): IN-FOOTPRINT + ROMAN-DETECTED +
  >=3 filters with >=1 detection each. Ranking (frozen): n_filters_with_det
  descending, then Gaia G ascending, then NSS period ascending (period column
  if probed; else G then source_id). Cap 12. Finalists below the cap
  threshold are listed as NOT-SIMBAD-CHECKED (cap), never silently dropped.

## Matching and Roman characterization (frozen)
- Per slim catalogue file, nearest Roman detection to the PM-propagated Gaia
  position within 2.5 arcsec (same radius as muse_1007brightflux; achieved
  separation distribution reported). One row per (source, detector-exposure);
  duplicates across overlapping detectors in the same exposure-file set:
  nearest kept, duplicates counted.
- NO sharpness/extended/flag cut at match stage. Detected iff psf_flux > 0
  finite and S/N >= 5 (psf_flux/psf_flux_err >= 5 where the error exists,
  else psf_flux > 0 only, recorded). Flags recorded: sharpness, is_extended,
  image_flags, psf_flags, nn_distance, det (from filename).
- Slim columns kept: ra_psf, dec_psf, x_psf, y_psf, psf_flux, psf_flux_err,
  aper02_flux, aper08_flux, aper16_flux, sharpness, is_extended, image_flags,
  image_flags2, psf_flags, warning_flags, label, nn_distance, det.
- Per (source, filter): n_det, median PSF mag and aper02 mag
  (AB = 31.4 − 2.5 log10 flux_nJy), MAD scatter, sharpness median, extended
  fraction, separation median, saturated-bit fraction if the flag algebra is
  present in the probed schema (sibling: (image_flags & 2)!=0).
- Per source: n_filters_with_det (of 8), G (Gaia), G−F146-like colour proxy
  stated only descriptively (median Roman F146 mag − G where both exist;
  no zero-point claim, no variability claim: one night).
- Characterization labels (descriptive, not discovery gates):
  POINT-LIKE if extended fraction <= 0.5 and median sharpness in [0.3, 1.3]
  over all detections; EXTENDED-LEANING otherwise; SAT-FLAGGED if saturated-bit
  fraction >= 0.5 where available.

## Disposition table (frozen categories, one row per source_id)
- ALL solutions for a source are kept in `nss_orbits.csv`. The disposition
  row picks ONE primary solution by this frozen priority (mechanics after
  the A1 schema probe, before counts): (1) solution type containing
  "Orbital" preferred over spectroscopic-only types if a type column exists;
  (2) then the smallest `nss_solution_id` if such a column exists; else the
  first row in TAP return order. n_solutions per source is tabled, so the
  choice is auditable.
- Categories (first match wins):
  1. BOX-ONLY-OUTSIDE-FOOTPRINT — in box, PM position in no polygon.
  2. IN-FOOTPRINT-NO-ROMAN-DETECTION — in >=1 polygon, no 2.5 arcsec match.
  3. IN-FOOTPRINT-ROMAN-DETECTED — >=1 match (characterization labels above
     appended descriptively).
  4. NSS-SCHEMA-UNAVAILABLE / GAIA-NOT-CHECKED — scoped-stop rows (no source).
- No category asserts binarity is confirmed/refuted by Roman: Roman adds a
  single-night photometric characterization only. Orbital parameters
  (period, eccentricity, semi-amplitudes, solution type) are tabled exactly
  as published in DR4, attributed to DR4, never re-fit here.

## Controls (frozen): shifted positions
- S1 Dec shifts +60 arcsec and −60 arcsec, S2 RA shift +60 arcsec/cos(dec):
  the full frozen pipeline (footprint containment + Roman match in the same
  downloaded cells) rerun at shifted positions for the IN-FOOTPRINT cohort.
  Report per shift: n_in_footprint, n_roman_detected, median separation.
  Real vs shifted counts are the chance-match estimate; no source is promoted
  or demoted by controls (subjects are catalogued NSS sources regardless).
- S3 Box-margin control: NSS sources in the box but outside all polygons
  (category 1) matched against the same Roman cells at their true positions
  — expected ~0 matches inside the cells they do not occupy; reported as a
  footprint-boundary sanity count (matches here, if any, are listed, not hidden).

## Planted test (frozen, before finalists are tabled)
- P1 Position planting: 20 synthetic NSS entries placed exactly at the
  PM positions of 20 real in-footprint control stars (Gaia box stars with a
  Roman detection, chosen by source_id order from the gaia_box sibling cache
  read-only — no, fresh: from this search's own 01_nss.py gaia_source box
  query, G in [15,18), deterministic first 20 by source_id with a Roman
  detection in the downloaded cells). Pipeline must return IN-FOOTPRINT +
  ROMAN-DETECTED for >= 19/20; else the match pipeline's power is reported
  as lacking and finalist gates are not applied.
- P2 Magnitude planting: on real matched rows of the IN-FOOTPRINT cohort,
  add +0.50 mag (flux ×10^-0.2) to the planted copies' psf_flux/aper fluxes;
  the characterization median for each planted copy must recover the planted
  offset within 0.05 mag for >= 90% of copies with >=3 detections.
- P3 Staging planted-bad-file test in a scratch dry run (sec. Deliverables).

## SIMBAD finalists (frozen)
- Fresh SIMBAD cones via Harvard TAP mirror (sibling pattern, generic UA
  `nss1007/1.0`, canary first: a known-object cone that must return rows;
  canary failure = SIMBAD NOT CHECKED per row, recorded, never a pass).
  Query radius 30 arcsec, identity radius 2 arcsec; nearest SIMBAD object
  id/type/min-sep tabled per finalist. A <2 arcsec SIMBAD object =
  KNOWN-SIMBAD-CONE (identity noted; the NSS disposition itself is unchanged
  — SIMBAD here only records prior catalogue identity, it does not confirm
  or refute the DR4 orbit).
- Skydex 10 arcsec cone per finalist; hit = REPEAT-SKYDEX (tabled).
- Latent/persistence note: subjects are catalogued Gaia NSS sources with
  multi-filter detections in 1007, not faint single-date claims; the latent
  test is not a gate. Stated in the entry. Pixel vetting is NOT run (no new
  Roman object is claimed; stamps would add no orbital information) —
  recorded as not run, with reason.

## Machine gates (brief, binding)
1 computing worker; start only while 1-min load < 40, wait while >= 40,
NEVER start at >= 48 (gated_run.py / run_all.sh recheck load1 before every
launch; on this macOS host load1 = os.getloadavg()[0], no /proc, no ionice —
nice -n 19 only, recorded). OMP/OPENBLAS/MKL/NUMEXPR = 1 in os.environ before
numpy and in shell. Own folders only (code/work/skydex muse_1007nss/).
Bucket/Gaia/SIMBAD read-only public queries, generic UA, no personal details,
<=4 concurrent requests to any non-bucket host (this design uses 1).
Raw catalogues deleted after slimming.

## Deliverables (frozen)
- Tables in work/muse_1007nss/: audit.json, exposures_used.csv,
  gaia_box.csv (this search's own query), nss_orbits.csv (all solutions),
  footprint.csv (polygons/area/pointings), disposition.csv (one row/source),
  roman_matches.csv, characterization.csv (per source-filter + per source),
  shifted_controls.csv, planted_results.txt, simbad_finalists.csv,
  summary_numbers.txt, gaia_queries.log, simbad_queries.log.
- Figures (PNG <=150 KB each, every one viewed): (1) footprint map — box,
  detector polygons (one pointing shown hatched/full set light), BOX cohort
  (grey) vs IN-FOOTPRINT (coloured by category); (2) disposition funnel +
  Roman characterization: n_filters histogram and per-filter median mag vs
  Gaia G for detected sources; (3) shifted-control bars (real vs S1/S2 counts).
- Draft entry skydex/muse_1007nss/<id>/ with claim:/reproduce: naming ALL
  staged files, images.figure set, staging limits stated
  (<=95 files, <4 MB total, <=500 KB/file, <=150 KB/image,
  short_description <=120); stage script fails on limits, if-grep
  leftover-path test proven by planted bad file in scratch dry run;
  offline validator exit 0 logged. House credit EXACTLY:
  discoverer "@pmcao";
  found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
  measured_by "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products".
- HANDOFF.md in work/muse_1007nss/ kept current. No git/PRs.

## Not checked / limitations (to state in entry)
Single night (2026-11-14/15): Roman cannot confirm/refute any NSS orbit, period
or eccentricity; characterization is one-night photometry in 8 filters over
<=17 overlapping pointings (_0001 census: normally 1 detection/filter/pointing).
PM propagation is linear (no radial-velocity perspective). Other NSS agents'
lists not on this host (dedup by program+cone+Skydex). Pixel vetting not run
(no new Roman object claimed). NED not queried (not in prompt; SIMBAD only).
Gaia DR4 NSS completeness/selection is DR4's, tabled as published, not assessed.
Footprint from _0001 F213 s_region only; _0002–_0004 subpixel exposures shift
footprints by ~0.1 arcsec (sibling visit-index check) — boundary sources within
0.1 arcsec of an edge are flagged EDGE in disposition.csv (mechanics: distance
to nearest polygon vertex segment < 0.1 arcsec is NOT computed; instead EDGE =
in-footprint in _0001 polygons but within 2 arcsec of a polygon edge, computed
by point-to-segment distance — amendment-proof descriptive flag, no gate).

## Amendments
- A1 (2026-12-13, mechanics only; seen by then: TAP_SCHEMA table list and
  TOP1 schema of gaiadr4.nss_two_body_orbit from 01a_probe.py — one worldwide
  sample row printed to the log, no box count, no footprint source seen):
  science table = `gaiadr4.nss_two_body_orbit` (main table only; `_supp`,
  `nss_multiple_orbits`, `nss_masses`, `nss_multiplicity`,
  `nss_resolved_pair`, `nss_acceleration_astro`, `nss_non_linear_spectro`,
  `nss_vim_fl` and validation tables are out of scope and stated as such).
  Columns selected: nss: solution_id, source_id, solution_type, subtype,
  significance, gof, flags, period, period_error, t_periastron,
  eccentricity, eccentricity_error, inclination, semi_major_axis,
  semi_amplitude_primary, semi_amplitude_primary_error,
  semi_amplitude_secondary, center_of_mass_velocity, mass_function,
  rv_n_obs_primary, rv_n_good_obs_primary, rv_n_good_obs_secondary,
  astrometric_n_good_obs_al; joined gaiadr4.gaia_source: source_id, ra, dec,
  ref_epoch, pmra, pmdec, parallax, phot_g_mean_mag, phot_bp_mean_mag,
  phot_rp_mean_mag, bp_rp, ruwe, phot_variable_flag. Primary-solution
  priority per source: (1) solution_type containing "Orbital" first,
  (2) solution_id ascending. Column `solution_id` (not nss_solution_id).
  Dedup update (same date, no gate change): sibling `muse_1026nss` exists on
  this host (program-1026 single F146 exposure, 1.0 arcsec primary match,
  cap-40 SIMBAD finalists = all in-footprint systems); this task differs by
  program (1007, 17 pointings × 8 filters), match radius (2.5 arcsec,
  muse_1007brightflux precedent), and finalist rule (>=3 filters, cap 12).
  No source can be in both footprints' subject lists as the same row
  (disjoint pointings), so dedup is structural plus Skydex cones.
- A2 (2026-12-14, mechanics only; seen by then: the JOIN query in
  01_gaia_nss.py timed out at the TAP 600 s client timeout at 00:16Z and
  five retries failed HTTP 503/connection errors — logged in run_all.log;
  NO NSS box rows were returned or seen): query strategy changes to
  (1) gaiadr4.gaia_source in the box (no magnitude cut) source_id list,
  (2) gaiadr4.nss_two_body_orbit WHERE source_id IN (chunks of 2000) via
  POST (long query strings), then join locally in pandas on source_id.
  Same box, same columns, same primary-solution rule. Also: 01a_probe.py
  candidate list trimmed to the schema-probed main table (the guessed
  nss_non_single_star / nss_binary_membership tables do not exist and
  each burned six retries), and common.Logger now appends to the existing
  log instead of overwriting. No gate changed.
- A3 (2026-12-14, mechanics + stated limitation; seen by then: the
  all-magnitude gaia_source box query failed all 8 attempts (server
  timeouts/503s, 00:28–01:04Z, logged) — NO box rows returned): the box
  parent is the G<18 gaia_source box (sibling muse_1007brightflux recipe,
  same expanded box), queried fresh in this script; if that query fails
  after retries, the sibling's cached gaia_box.csv (same box, same cut,
  read-only) is used and the reuse is logged. NSS IN-chunks then run on
  the G<18 ids. LIMITATION added to the entry: NSS systems in the box
  with G>=18 are outside this cohort (DR4 NSS solutions needing
  astrometry/RV are overwhelmingly brighter, but this is stated, not
  assumed away); G<18 parents are the frozen planted-control parent too.
  No gate on the G<18 cohort changed.
- A4 (2026-12-14, mechanics bug fix, before any re-run of 04; seen by then:
  local P2 run reported a uniform planted_offset 0.2500 for all 70 systems,
  i.e. the planted flux factor was 10^-0.1 not 10^-0.2 — arithmetic check:
  -2.5*log10(10^-0.1)=0.25 mag): planted flux factor corrected to
  10^(-0.4*0.5)=10^-0.2 for a +0.50 mag planting. The frozen P2 gate
  (+0.50 mag recovered within 0.05 mag for >=90%) is unchanged; the local
  04 output is superseded by the kurn re-run. Local execution was then
  stopped by coordinator order and the whole muse_1007nss tree offloaded
  to the kurn host; remaining steps (03 rerun, 04, 05, 06, staging) run
  there only, gated (wait load>=40, never>=48, 1 worker).
