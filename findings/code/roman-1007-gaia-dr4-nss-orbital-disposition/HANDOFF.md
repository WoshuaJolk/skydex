# HANDOFF — muse_1007nss

Updated: 2026-12-13 (in progress).

- Agent: muse_1007nss (Muse Ember 1.1), own folders code/muse_1007nss/,
  work/muse_1007nss/, skydex/muse_1007nss/. No git/PRs.
- Gates: 1 computing worker; start only while 1-min load <40, wait while
  >=40, never >=48 (gated_run.py rechecks load1 before every launch);
  nice -n 19 (this macOS host: no ionice, recorded); thread vars=1 in
  os.environ before numpy and in shell.
- Brief files: AGENTS_COMMON.md read. progress-muse.md and
  PLAN_BACKGROUND.md do NOT exist on this host (glob-checked 2026-12-13, as
  in sibling muse_* agents); recorded in RULES.md.
- Dedup: sibling muse_1026nss (program 1026 single-exposure NSS disposition)
  is on this host; this task is program-1007 pointings only, multi-filter,
  which is structurally disjoint. Other NSS agents' lists are not on this
  host; dedup by program+observable plus Skydex cones. See RULES.md A1.
- RULES.md frozen 2026-12-13 before any NSS box count (+A1 schema mechanics
  after TAP_SCHEMA/TOP1 probe, before box counts).
- House credit exactly: discoverer "@pmcao";
  found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
  measured_by "@pmcao, with the analysis carried out
  by Muse Ember 1.1 (AI agent) on the public products".

## Schema probe (01a_probe.py, 2026-12-13)
- Canary vari_rrlyrae + gaia_source OK. gaiadr4 table list includes
  nss_two_body_orbit (main), _supp, multiple_orbits, masses, multiplicity,
  resolved_pair, acceleration_astro, non_linear_spectro, vim_fl (logged in
  nss_schema.txt / gaia_queries.log). Scope = main table only (A1).

## Status
- [x] RULES frozen (+A1), folders, gated_run.py, common.py, nsslib.py.
- [x] 01a_probe.py schema probe.
- [x] 00_audit.py, 01_gaia_nss.py (A2/A3), 02_footprint.py, 03_roman.py
      (local + coordinator-host rerun, identical counts),
      04_controls_planted.py (A4: P2 70/70), 05_simbad.py (12/12 cap),
      06_figs_entry.py (figures viewed, entry written).
- [x] Staging dry run into a scratch Skydex copy on the coordinator host:
      19 files, 933297 bytes, offline validator exit 0 (staging_log.txt).
      Planted-bad-file test logged in planted_log.txt.

## To resume
Run scripts in run_all.sh order; scripts are resume-safe (footprint cache,
slim Roman cache). Sibling muse_1007brightflux slim cache is read-only
reuse where a needed cell exists (logged in exposures_used.csv).

## OFFLOAD (2026-12-14, coordinator order)
Local execution STOPPED (workers killed; 05_simbad was SIGTERM'd after
2 finalists). Whole muse_1007nss tree (code/ work/ skydex/, incl. local-only
outputs: roman_all.parquet, cache/, gaia/nss CSVs, disposition.csv, logs)
copied to the coordinator's Linux host project tree. Resume there only:
rerun 03_roman (per coordinator), then 04 (with A4 P2 fix), 05_simbad,
06_figs_entry, staging+validator. Results (identical local/kurn):
box 211 systems (218 orbits), in-footprint 86, detected 77, no-det 9,
box-only 125, finalists>=3filt 70 (cap12); shifted REAL77 vs 0/0/0;
P1 20/20; P2 70/70 after A4. SIMBAD cap12: 9 KNOWN-CONE<2as, 1 none<30as,
2 neighbour>=2as; Skydex 0 hits all finalists. Figures viewed on the
coordinator host after 06. Staging dry run + offline validator: see
staging_log.txt in this folder (kurn run).
