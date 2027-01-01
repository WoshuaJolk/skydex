---
superseded_by: roman-wfi-commissioning-archival-null-and-crossmatch-limits
id: roman-program-1054-bulge-microlens-gaia-dr4-source-measurement
name: "Roman 1054 known bulge microlensing events x Gaia DR4: per-event source characterization and gated anomalies"
short_description: "335 known 2026 bulge microlens groups x Gaia DR4 sources: Tier-A verdicts, shifted controls, planted test"
claim: "Frozen per-event characterization of known 2026 bulge microlensing events in Roman program 1054 against Gaia DR4. Sample (deduped by the on-disk bulge2 group column): 335 groups from 424 bulge2 rows (the 178 bulge known_alerts are a subset), of which Tier A (predicted Roman same-filter change >=0.10 mag) = 33 groups and Tier B = 302. The 2019 Gaia alert event OGLE-2019-BLG-0140 (Gaia19axw) is NOT in the sample and is not re-claimed; its source was used only as a TAP must-return canary (by-id and cone both pass). Roman baseline photometry is the on-disk bulge2 known_recovery/known_pixel products (read-only reuse). Gaia DR4: per-group 5 arcsec cones on gaiadr4.gaia_source (368 cones incl. 33 Tier-A +60 arcsec Dec shifted controls), TAP_SCHEMA inventory before cones, candidates propagated ref_epoch->2026.75, PRIMARY = nearest propagated <=1.0 arcsec; NSS two-body/multiple-orbit presence queried by source_id for primaries. Tier A verdicts: {'NO-ROMAN-SOURCE': 10, 'NO-DR4-COUNTERPART': 7, 'CONSISTENT_SINGLE': 7, 'AMBIGUOUS-DR4': 4, 'ANOMALY_CANDIDATE_CROWDED': 3, 'ANOMALY_CANDIDATE': 2}. Tier B verdicts: {'NO-ROMAN-SOURCE': 92, 'CONSISTENT_SINGLE': 62, 'NO-DR4-COUNTERPART': 57, 'AMBIGUOUS-DR4': 43, 'ANOMALY_CANDIDATE': 34, 'ANOMALY_CANDIDATE_CROWDED': 14}. Ensemble median G-ref_F213 = 2.470 mag (n=121). Shifted Tier-A controls give 13 PRIMARY matches (chance rate, see tables). Planted synthetic pipeline test: PASS. ANOMALY_CANDIDATE (Tier A, uncrowded) rows are listed in Evidence; ANOMALY_CANDIDATE_CROWDED rows are segregated and never headline. No new object, lens mass, lens distance, or binary-orbit claim is made: every event is a known OGLE/KMT 2026 event."
claim_type: measurement
status: candidate
kind: bulge-microlens-gaia-dr4-source-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-program-1054-bulge-microlens-gaia-dr4-source-measurement/fig_obs_vs_pred.png
  figure_caption: "Tier A: Roman F213 E3->E5 observed dm versus the bulge2 single-star lens prediction for the same pair. Red X = frozen ROMAN_LENS_INCONSISTENT gate fired. Group numbers annotate points; groups without both obs and pred are in the verdict table."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1054 (bulge/bulge2 on-disk known-event products)
- Gaia DR4 gaiadr4.gaia_source, gaiadr4.nss_two_body_orbit, gaiadr4.nss_multiple_orbits via ESA TAP
summary_rows:
- label: "Sample (frozen)"
  value: "335 groups (Tier A pred>=0.10 mag: 33; Tier B: 302)"
  dim: "bulge2 known_events 424 rows deduped by group; bulge known_alerts 178 all subset; Gaia19axw/OGLE-2019-BLG-0140 excluded (canary only)"
- label: "Tier A verdicts"
  value: "{'NO-ROMAN-SOURCE': 10, 'NO-DR4-COUNTERPART': 7, 'CONSISTENT_SINGLE': 7, 'AMBIGUOUS-DR4': 4, 'ANOMALY_CANDIDATE_CROWDED': 3, 'ANOMALY_CANDIDATE': 2}"
  dim: "Hierarchy in RULES: NO-ROMAN-SOURCE > AMBIGUOUS-DR4 > NO-DR4 > ANOMALY_CANDIDATE_CROWDED > ANOMALY_CANDIDATE > CONSISTENT_SINGLE"
- label: "Tier B verdicts"
  value: "{'NO-ROMAN-SOURCE': 92, 'CONSISTENT_SINGLE': 62, 'NO-DR4-COUNTERPART': 57, 'AMBIGUOUS-DR4': 43, 'ANOMALY_CANDIDATE': 34, 'ANOMALY_CANDIDATE_CROWDED': 14}"
  dim: "Baseline-only tier: same DR4/Roman flags, no lens-consistency headline (predicted change <0.10 mag)"
- label: "DR4 primaries"
  value: "199 of 335 groups; Tier A 19/33"
  dim: "5 arcsec cones, propagated to 2026.75, PRIMARY <=1.0 arcsec; median sep 0.17054378268131348 arcsec"
- label: "Controls + planted test"
  value: "shifted(+60as Dec) Tier-A primaries=13/33; planted PASS"
  dim: "Synthetic propagated source recovered and RUWE decoy flagged by the identical matcher/flag code (planted_test.json in tables.txt)"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1054; data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia DR4 products served by ESA Gaia TAP (gea.esac.esa.int), queried read-only. Roman bulge2 known-event products are earlier bulge products in this repository, used read-only."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1054; Gaia DR4 (ESA TAP)
  release: Roman first public commissioning release; Gaia DR4 release 2026-12-02
viewer_data:
  export_pill: "Measurement: per-event DR4 characterization of known Roman bulge microlens sources; no lens-mass claim"
reproduce:
  command: "sh run_all.sh (attached code bundle) runs in order: 00_inventory.py, 01_sample.py, 02_cones.py, 03_match.py, 04_nss.py, 05_verdicts.py, 06_figs.py, 07_entry.py. Staged files: roman-program-1054-bulge-microlens-gaia-dr4-source-measurement.md (this entry), assets fig_obs_vs_pred.png and fig_verdicts_GF213.png, code tables.txt, taplib.py, matchlib.py, 00_inventory.py 01_sample.py 02_cones.py 03_match.py 04_nss.py 05_verdicts.py 06_figs.py 07_entry.py, run_all.sh, and RULES.md (frozen 2026-12-13T21:44Z with Amendments A1 schema and A2 parallel-cones). Query caches: every TAP ADQL sent is concatenated in tables.txt (ADQL section) with a per-cone row-count manifest; the cone/NSS CSV caches themselves are regenerated deterministically by 00/02/04 into the work folder from those ADQL texts (same cones, same by-id batches). Read-only inputs not staged: work/bulge2/known_events.csv, work/bulge2/known_recovery.csv, work/bulge2/known_pixel.csv, work/bulge/known_alerts.csv."
  data_inputs: "On-disk bulge/bulge2 known-event products named in the command; Gaia DR4 TAP tables named in the claim, queried read-only 2026-12-13."
---

## Evidence

Novelty gate (on disk, in RULES.md): muse_bulgesn searched 1054 for single-cluster brightenings (0 passers); muse_bulgecross censused known-variable recovery (OGLE/VSX/VIVACE variables, not microlens events); muse_gaiadr4alert dispositioned DR4 science alerts including Gaia19axw = OGLE-2019-BLG-0140 as DISPOSITIONED-KNOWN - that 2019 alert event is excluded here and never re-claimed (used only as a must-return TAP canary, both by-id and cone PASS). The PFAC microlens search (PR850) is program 1084, a different field. This entry is the remaining join: known 2026 bulge microlens event x Roman baseline (bulge2 products) x DR4 source astrometry/photometry/binarity, with a frozen per-event verdict. Rules were frozen 2026-12-13T21:44Z before any DR4 matching; Amendment A1 (21:46Z) dropped gaia_source columns absent in DR4 (astrometric_excess_noise_sig, duplicated_source, non_single_star) and corrected the NSS table names, before cones. Amendment A2 made the identical cone queries 4-way parallel (TAP politeness cap).

## Measured

- **Tier A ANOMALY_CANDIDATE rows (uncrowded, headline-gated):**
- group 266 KMT-2026-BLG-1706 KMT-2026-BLG-1706 verdict=ANOMALY_CANDIDATE sid=4057383453419432576 sep_prop=0.194as G=20.18 ref_F213=16.16 parallax=0.083(+/- 0.861) pm=(-2.22,-7.17) ruwe=1.02 ipd=3.0 nss=False bin=[nan] out=[G_F213_offset] lens_inc=False crowded=False pred_max=0.374 obsE3E5=0.009 predE3E5=0.102 sig=0.010 nn_d=1.375
- group 289 KMT-2026-BLG-1867 KMT-2026-BLG-1867 verdict=ANOMALY_CANDIDATE sid=4055955943699395840 sep_prop=0.314as G=19.96 ref_F213=16.29 parallax=4.710(+/- 0.770) pm=(-1.65,-6.21) ruwe=1.32 ipd=2.0 nss=False bin=[nan] out=[foreground_parallax;G_F213_offset] lens_inc=False crowded=False pred_max=0.181 obsE3E5=0.196 predE3E5=0.181 sig=0.010 nn_d=1.377
- **Tier A ANOMALY_CANDIDATE_CROWDED rows (segregated, nn_d<0.5 arcsec, never headline):**
- group 324 KMT-2026-BLG-2127 KMT-2026-BLG-2127 verdict=ANOMALY_CANDIDATE_CROWDED sid=4056549645841370368 sep_prop=0.242as G=18.10 ref_F213=nan parallax=-0.133(+/- 0.147) pm=(-8.28,-7.71) ruwe=0.99 ipd=25.0 nss=False bin=[ipd_multi>=20] out=[nan] lens_inc=False crowded=True pred_max=0.273 obsE3E5=nan predE3E5=0.024 sig=0.014 nn_d=0.270
- group 333 KMT-2026-BLG-2226 KMT-2026-BLG-2226 verdict=ANOMALY_CANDIDATE_CROWDED sid=4056557067402760320 sep_prop=0.213as G=17.64 ref_F213=14.77 parallax=0.275(+/- 0.141) pm=(-5.21,-7.75) ruwe=1.43 ipd=12.0 nss=False bin=[ruwe>1.4] out=[nan] lens_inc=False crowded=True pred_max=0.224 obsE3E5=nan predE3E5=nan sig=0.014 nn_d=0.142
- group 290 KMT-2026-BLG-1870 KMT-2026-BLG-1870 verdict=ANOMALY_CANDIDATE_CROWDED sid=4057386575837097216 sep_prop=0.640as G=19.02 ref_F213=17.86 parallax=-0.667(+/- 0.307) pm=(-4.11,-9.81) ruwe=1.14 ipd=5.0 nss=False bin=[nan] out=[G_F213_offset] lens_inc=False crowded=True pred_max=0.194 obsE3E5=-0.090 predE3E5=0.024 sig=0.016 nn_d=0.497
- **ROMAN_LENS_INCONSISTENT Tier A rows (flag retained; verdict precedence NO-DR4/AMBIGUOUS may supersede the ANOMALY label):**
- group 271 KMT-2026-BLG-1750 KMT-2026-BLG-1750 verdict=NO-DR4-COUNTERPART sid= sep_prop=nanas G=nan ref_F213=18.18 parallax=nan(+/- nan) pm=(nan,nan) ruwe=nan ipd=nan nss=False bin=[nan] out=[nan] lens_inc=True crowded=False pred_max=0.771 obsE3E5=0.046 predE3E5=0.207 sig=0.019 nn_d=0.965
- group 320 KMT-2026-BLG-2105 KMT-2026-BLG-2105 verdict=AMBIGUOUS-DR4 sid=4056375476110388864 sep_prop=0.378as G=19.59 ref_F213=18.03 parallax=-6.694(+/- 2.149) pm=(-26.00,6.28) ruwe=1.92 ipd=18.0 nss=False bin=[ruwe>1.4] out=[nan] lens_inc=True crowded=False pred_max=0.611 obsE3E5=0.164 predE3E5=0.611 sig=0.018 nn_d=0.643
- **Flags.** DR4_BINARY = RUWE>1.4 or ipd_frac_multi_peak>=20 or NSS orbit row for the primary source_id. DR4_OUTLIER = parallax>0.5 mas at >5 sigma, or total PM>30 mas/yr, or |G-ref_F213-median|>1.0 mag (median computed over primaries, threshold frozen). ROMAN_LENS_INCONSISTENT (Tier A only) = F213 E3->E5 |obs-pred|>0.15 mag and >5*sig213 with pred>=0.10 mag. Full per-event rows (Tier A headline table + Tier B master) are in tables.txt; figures show obs-vs-pred and verdict/G-F213 planes.
- **Not checked / limits.** No pixel re-extraction (Roman baseline is the on-disk bulge2 catalogue/pixel products; pixel cross-check column in tables where present). No dense light-curve refit and no lens-mass/distance claim. NSS supp tables, vari tables, RV and XP tables were not queried (binarity flag = gaia_source RUWE/ipd + the two main NSS orbit tables by source_id only). SIMBAD/NED/TNS were not queried: every event is already a known OGLE/KMT event, so no new-object disposition arises. Latent/persistence test is not applicable to this multi-epoch catalogue-level baseline (no single-date claim is made). Live validator not run by this agent (offline only in staging proof).
