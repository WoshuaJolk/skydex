# HANDOFF — muse_1007brightflux

Updated: 2026-12-13 (chain complete; staging in progress on the remote host).

- Agent: muse_1007brightflux (Muse Ember 1.1), own folders
  code/muse_1007brightflux/, work/muse_1007brightflux/,
  skydex/muse_1007brightflux/. No git/PRs.
- Gates: 1 computing worker; start only while 1-min load <40, never >=48
  (gated_run.py rechecks before every launch); nice -n 19 (macOS here, no
  ionice; recorded); thread vars=1 in os.environ before numpy and in shell.
- Brief files: AGENTS_COMMON.md read. progress-muse.md and
  PLAN_BACKGROUND.md do NOT exist on this host (glob-checked 2026-12-13, as
  in sibling muse_* agents); recorded in RULES.md. Dedup vs kepbrightflux
  (1087): that agent's folders/list are not on this host; dedup by program
  (1007 only) + observable + Skydex cone. See RULES.md.
- RULES.md frozen 2026-12-13 before any Gaia success / matched bright flux
  (Amendments A1 _0001 census, A2 per-pointing confirmation wording, both
  before any matched flux).
- House credit exactly: discoverer "@pmcao";
  found_by "@pmcao, with Muse Ember 1.1 (AI agent)";
  measured_by "@pmcao, with the analysis carried out
  by Muse Ember 1.1 (AI agent) on the public products".

## Audit facts (00_audit.py)
- Program 1007 "WFI Bandpass Uniformity": 544 exposures = 17 pointings ×
  8 filters (F062 F087 F106 F129 F146 F158 F184 F213) × 4 subpixel
  exposures; per-filter L4 per-detector cats 2448 files/filter (68 exp ×
  18 det); exposure times 66.41188 s (F146 60.08694 s); dates 2026-11-14/15.
  One night: no per-date replication; per-pointing splits used instead.
- Gaia DR4 box (02_gaia.py, canary PASS after intermittent ESA TAP 503s,
  retries logged in gaia_queries.log): RA 293.55–295.30, Dec 45.80–46.90,
  G<18: 8193 rows; G<13: 266; 15<=G<18: 7024. vari_summary lookup in
  progress/retried at first attempt (connection failures logged).

## Status
- [x] RULES frozen (+A1/A2/A3/A4 dated amendments), folders, gated_run.py,
      calcut/common/growthlib copied from muse_1026brightflux (read-only).
- [x] 00_audit.py done (audit.json, keys_L2/L3/L4.txt).
- [x] 01_download.py done: _0001 census, 2448 per-detector files slimmed
      (bucket read stalls survived by resume + 30 s read timeout), combined
      136 exposure-filter files; raws deleted.
- [x] 02_gaia.py done: box 8193 rows G<18 (266 G<13); vari_summary lookup
      for the 266 bright stars: 148 present (100-id chunks; the 5000-id
      chunk attempt failed with connection errors, logged).
- [x] 03_match.py done: 123577 matches, 3419 stars, 119 bright stars with
      >=1 detection; sep median 0.005 arcsec overall, 0.45 arcsec for
      bright matches. C5 displaced (+60 arcsec Dec): 61 bright stars get a
      chance match within 2.5 arcsec in this dense field (reported as the
      chance-match rate, not as ~0).
- [x] 04_gates.py done (Amendment A3 fit definition): all 8 filters valid,
      n_fit 790-920, sigma 0.014-0.036 mag. Bright (G<13) categories over
      912 star-filter rows incl. 147 NO-ROMAN-DETECTION rows:
      231 FLUX-LOSS-OUTLIER, 0 FLUX-EXCESS, 32 RECOVERED, 31 INTERMEDIATE,
      140 COLOUR-EXTRAPOLATED, 331 INSUFFICIENT-EPOCHS. Full gated table
      (all G<18): 558 rows (231 bright loss; rest G>=13 onset population).
      43 bright POINTING-OUTLIER rows.
- [x] 05_planted.py done BEFORE tabling: mag-offset planting delta>=0.30
      recovered >=98.6% in every filter, delta=0 false rate <=0.11%;
      synthetic clean recovered 1.000 at R30, saturated 0.388 with
      F65/F12=1.44. PASS.
- [x] 06_pixel.py done: cap 6 largest-resid FLUX-LOSS rows, 4 PASS-
      SATURATED-CORE / 2 FAIL (both F062, no DQ-saturated pixel in the
      3x3 at the catalogue position; stamps show the bright star and a
      saturated mask blob within a few px). All stamps viewed.
- [x] 07_figs_entry.py done and rerun after Amendment A4 (headline =
      G<13 rows with sep_med and EXTREME-CATALOGUE-FAILURE flag for
      resid>+3 mag; fig2 annotates above-plot counts 35-69/filter).
      All 4 figures viewed by the agent.
- [x] Skydex dedup: match.py cone 10 arcsec on all 266 bright stars:
      0 matches (index commit a43b032). --program 1007: one false-positive
      text hit only.
- [x] Staging + planted-bad-file test + offline validator done on the
      remote host (section below). No git/PR by this agent.

## Staging and validation (2026-12-13, remote host)
- Scratch checkout: depth-1 clone of the Skydex repo in a temp dir on the
  remote host (git https with global config disabled for the clone).
- Stage dry run: `staged 21 files, 868450 bytes; short description 83
  characters` (entry .md + 4 PNG figures + tables.txt + 15 code files
  incl. RULES.md/HANDOFF.md). Limits enforced in the stage script:
  <=95 files, <4 MB total, <=500 KB/file, <=150 KB/image, short<=120.
- Planted-bad-file test: an absolute-local-path line appended to a staged
  source script made the stage script exit 1 at the pre-sed if-grep
  leftover test; after restoring the file the stage rerun passed with the
  counts above (identical byte total).
- Offline validator: `scripts/check_finding.py --offline` on the staged
  entry exit 0. Internal dedup CLEAR (0 matches / 951 findings), viewer
  schema CLEAR (figure), code & calculations CLEAR (20 files, 771 KB),
  external catalogues SKIPPED (offline).
- Offload note: the chain was completed partly on the first host and the
  figure/entry step rerun gated on the remote host after transfer
  (folders verified by listing/du on the remote side); no local compute
  was used after the transfer order.

## To resume
Shipped chain is run_all.sh (00->07, gated). Scripts are resume-safe
(download skips existing slim files). Work tables kept here:
star_filter.csv, bright_measurements.csv, outlier_table.csv,
pointing_table.csv, pixel_vet.csv, planted_results.json,
controls_summary.json (full row dumps are rebuilt by run_all.sh; the entry
bundles summary tables only).
