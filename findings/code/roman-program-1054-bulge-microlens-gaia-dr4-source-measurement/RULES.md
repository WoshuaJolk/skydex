# RULES - muse_bulgemicrolensdr4 (Roman 1054 known bulge microlensing events x Gaia DR4 source characterization)
Frozen: 2026-12-13T21:44Z BEFORE any Gaia DR4 matching (step-zero Roman-product aggregates only: file counts below).
Amendments appended with date+reason; no amendment after seeing a per-event DR4 outcome changes a frozen gate.

## Novelty gate (done on disk 2026-12-13, before freeze)
- muse_bulgesn (PR1068): single-cluster >=30% brightenings in 1054, 0 passers. Observable != microlens-event source characterization.
- muse_bulgecross (PR908): OGLE/VSX/VIVACE known-VARIABLE recovery census in 1054. Microlensing events are not in its variable catalogues; no DR4 source fields.
- muse_gaiadr4alert: DR4 science ALERTS x Roman. Its 1054 alert Gaia19axw = OGLE-2019-BLG-0140 is a 2019 alert event, DISPOSITIONED-KNOWN there. NOT re-claimed here: 2019 alert events are excluded from the sample; Gaia19axw source_id 4063395376815938176 is used ONLY as a TAP must-return canary.
- PFAC microlens (PR850, muse_microlens): program 1084 symmetric bumps, different field. No 1054 events, no DR4.
- muse_gaiadr4bulgepm / bulgenew / bulgenss / bulgegaia4xp: DR4 astrometric-outlier / DR4-only / NSS / XP screens over the 1054 footprint (all Roman sources), NOT per-known-microlens-event source characterization with Roman lens-fit consistency. Overlap in cached tables is acknowledged; the per-event verdict join is the new measurement. No source is claimed as a new object here (all events are known OGLE/KMT events); disclosed in entry.
Proceed: distinct observable = (known 2026 bulge microlens event) x (Roman baseline photometry on disk) x (DR4 source astrometry/photometry/binarity of that event source).

## Sample (frozen, from on-disk Roman products only)
- Sources: work/bulge2/known_events.csv (424 rows) UNION work/bulge/known_alerts.csv (178 rows; step-zero: all 178 names already present in bulge2, so union = bulge2). No new external event list queried.
- Deduplication: bulge2 `group` column (335 unique groups). Representative row per group = row with largest pred_dm_max; all member names retained in `names` field. Representative position = that row ra/dec.
- Tier A (headline, Roman-testable): pred_dm_max >= 0.10 mag (step-zero count: 33 groups).
- Tier B: pred_dm_max < 0.10 mag (302 groups). Tier B rows are characterized the same way but get no lens-consistency verdict (Roman change too small to test); they are in the master table, counts summarised in entry.
- Exclusion: any 2019 (or earlier) Gaia-alert event, incl. OGLE-2019-BLG-0140/Gaia19axw, is NOT in sample (sample is 2026 OGLE/KMT lists only above). If a sample position falls within 2 arcsec of Gaia19axw it is flagged ALERT19-EXCLUDE and removed from headline counts (step-zero check required in 01).

## Roman baseline (on disk, read-only reuse, provenance stated)
- work/bulge2/known_recovery.csv: per-row Roman match (sep, ref_F213, nn_d = nearest-neighbour distance arcsec), in_master/in_sample, observed F213/F184/F062 epoch-pair dm (obs_F213_E3E5 etc.), sig213, A/B/C last-letter flags, recovered flag.
- work/bulge2/known_pixel.csv: pixel-level pair dm for the known-target subset, used only as a cross-check column for Tier A rows present there.
- Per group Roman row = representative-name row if present, else the in_master row of the group, else first row; choice recorded per group in master table (roman_row_name).
- Roman source present (frozen): in_master==True (bulge2 catalogue match, sep<=~0.5 arcsec by construction there).

## Gaia DR4 queries (cached in own work folder, reproduce lists every cache)
- Inventory first (00): TAP_SCHEMA columns for gaiadr4.gaia_source and gaiadr4.nss_two_body_orbit_main / nss_multiple_orbits_main (existence + columns). Column list below is intersected with inventory; any absent column is dropped by Amendment A1 BEFORE cones, never guessed.
- Canary (must-return, before cones): by-source_id query for 4063395376815938176 (Gaia19axw) and a 5 arcsec cone at (268.36420,-28.31992). Both must return that source_id; failure = TAP path broken, stop and record.
- Cones: per group, CIRCLE(ra,dec,5 arcsec) on gaiadr4.gaia_source, TOP 50, columns (if present): source_id, ra, dec, ref_epoch, pmra, pmdec, pmra_error, pmdec_error, parallax, parallax_error, phot_g_mean_mag, phot_bp_mean_mag, phot_rp_mean_mag, ruwe, astrometric_excess_noise, astrometric_excess_noise_sig, ipd_frac_multi_peak, ipd_frac_odd_win, duplicated_source, non_single_star.
- Shifted control cones: Tier A groups only, same query at dec+60 arcsec (33 cones).
- Propagation: each candidate propagated ref_epoch -> 2026.75: ra_p = ra + pmra*dt/(3600000*cos(dec)), dec_p = dec + pmdec*dt/3600000 (degrees; Gaia pmra already includes cos(dec)). Sep_prop and sep_raw (unpropagated, to event pos) both recorded.
- PRIMARY DR4 counterpart (frozen): smallest sep_prop <= 1.0 arcsec. AMBIGUOUS if a second candidate also has sep_prop <= 1.0 arcsec. NO-DR4 if none <=1.0.
- NSS by-id: for PRIMARY source_ids only, one batched query per NSS table (nss_two_body_orbit_main, nss_multiple_orbits_main if in inventory): source_id IN (...), cache full response. Presence = NSS_ORBIT flag. No NSS cone/box queries.

## Gated anomaly flags (frozen thresholds; applied only as below)
- DR4_BINARY if any: ruwe > 1.4; OR astrometric_excess_noise_sig > 5; OR ipd_frac_multi_peak >= 20; OR duplicated_source true; OR non_single_star true (if column exists); OR NSS_ORBIT present.
- DR4_OUTLIER if PRIMARY and any: parallax > 0.5 mas AND parallax/parallax_error > 5 (foreground-candidate flag, not a distance claim); OR total PM sqrt(pmra^2+pmdec^2) > 30 mas/yr (high-PM outlier vs bulge locus; locus itself not fitted here); OR |(G - ref_F213) - median_offset| > 1.0 mag where median_offset = median over all PRIMARY Tier-A+B rows with finite G and ref_F213 (ensemble statistic defined here, computed after cones; threshold frozen).
- ROMAN_LENS_INCONSISTENT (Tier A only, F213 E3->E5 pair only, the pair with published sig213): pred_F213_E3E5 >= 0.10 AND obs_F213_E3E5 finite AND |obs-pred| > 0.15 mag AND |obs-pred| > 5*sig213. Other pairs are diagnostic columns only (no per-pair sigma on disk).
- CROWDED if Roman nn_d < 0.5 arcsec (Roman neighbour inside the match radius; DR4/Roman attribution ambiguous).

## Per-event verdicts (frozen hierarchy, Tier A headline; Tier B same DR4/Roman flags, verdicts capped as stated)
1. ALERT19-EXCLUDE (position within 2 arcsec of Gaia19axw) - removed from counts.
2. NO-ROMAN-SOURCE: Roman source not present (in_master false/absent) - DR4 fields may still be listed but no source verdict.
3. AMBIGUOUS-DR4: >=2 candidates sep_prop<=1.0 arcsec.
4. NO-DR4-COUNTERPART: Roman source present, no DR4 primary.
5. ANOMALY_CANDIDATE_CROWDED: PRIMARY + Roman + nn_d<0.5 + (DR4_BINARY or DR4_OUTLIER or ROMAN_LENS_INCONSISTENT). Segregated, never headline.
6. ANOMALY_CANDIDATE: PRIMARY + Roman + nn_d>=0.5 + any flag above.
7. CONSISTENT_SINGLE: PRIMARY + Roman + nn_d>=0.5 + no flags (+ for Tier A, not ROMAN_LENS_INCONSISTENT).
Tier B verdicts use the same labels except ANOMALY_* requires a DR4 flag only (ROMAN_LENS never fires in Tier B by construction pred<0.10 for max pair, but E3E5 pred could still be <0.10; gate as frozen) and Tier B ANOMALY rows are labelled BASELINE-ONLY in a separate column, counted separately, not headline candidates.
No lens-mass, lens-distance, or event-newness claim anywhere. All events are known OGLE/KMT 2026 events.

## Controls / planted test (frozen)
- Shifted cones (+60 arcsec Dec, Tier A): PRIMARY rate there = chance-match control, reported beside real.
- Planted pipeline test: synthetic candidate rows (a fake source at a Tier A event position propagated backwards, plus a high-RUWE binary-flag decoy) run through the 03 matcher on a COPY of cone data; matcher must select the planted primary and fire DR4_BINARY on the decoy. Result logged; failure = fix matcher before verdicts.
- Staging planted-bad-file test: stage script must fail when a file containing a leftover local path is planted in the scratch draft (test in scratch copy only, plant removed after).

## Credit (exact, house)
discoverer: "@pmcao"
found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"

## Limits stated upfront
Roman epochs are 2026-09..2026-12 sparse clusters, not a dense microlens light curve; most events have pred change <0.1 mag in Roman window. Gaia DR4 in bulge is crowded (source confusion, 5-parameter completeness ~G20-21). NSS presence is orbit-model dependent. No pixel re-extraction in this task: Roman baseline is the on-disk bulge/bulge2 products (pixel cross-check column where present). Latent test: N/A to catalogue-level multi-epoch baseline claims (no single-date claim); if any ANOMALY verdict rested on one Roman date it would be downgraded - stated in 03 output per row (n212/n213 epoch counts from known_recovery).

## Amendment A1 (2026-12-13T21:46Z, after TAP_SCHEMA inventory, BEFORE any cone counts)
Inventory (00_inventory.py, canary PASS both by-id and cone for Gaia19axw 4063395376815938176):
- gaiadr4.gaia_source has NO astrometric_excess_noise_sig, NO duplicated_source, NO non_single_star columns. Those three DR4_BINARY components are DROPPED (not substituted).
- Correct NSS table names are gaiadr4.nss_two_body_orbit and gaiadr4.nss_multiple_orbits (no _main suffix; cf. muse_gaiadr4bulgenss cached ADQL). Frozen NSS by-id scope corrected to these two tables.
- Usable gaia_source columns = intersection in inventory_summary.json (17 cols incl. ruwe, astrometric_excess_noise, ipd_frac_multi_peak).

## Amendment A2 (2026-12-13T21:52Z, implementation only, before matching outcomes)
Cone queries are identical (same ADQL, same caches); execution changes from sequential to 4 concurrent TAP requests (AGENTS_COMMON download politeness cap: at most 4 concurrent requests to any one non-Roman host). First sequential cones took ~25 s each (server latency); no per-event DR4 outcome had been inspected (only canary + cone row-count log lines). Load gate checked before each batch of 4; abort >=27 load, resume from cache.
