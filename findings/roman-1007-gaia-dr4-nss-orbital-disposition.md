---
superseded_by: roman-wfi-commissioning-archival-null-and-crossmatch-limits
id: roman-1007-gaia-dr4-nss-orbital-disposition
name: 'Gaia DR4 NSS orbital systems in the Roman program-1007 footprint: disposition and characterization'
short_description: 'Gaia DR4 NSS orbital systems in Roman 1007 footprint: disposition and one-night characterization'
claim: 'Tables and gates only; no new object and no Roman orbital claim. In the expanded program-1007 box (RA 293.55–295.30, Dec 45.80–46.90) Gaia DR4 nss_two_body_orbit joined to gaiadr4.gaia_source gives 211 primary NSS systems (one per source_id); 86 lie inside the actual 1007 detector footprint (4.555 deg2 summed, F213 _0001 polygons), of which 77 have a Roman L4 detection within 2.5 arcsec in the targeted _0001 cells (8 filters, one night 2026-11-14/15) and 9 have none. 70 detected systems meet the frozen finalist rule (>=3 filters) and 12 were SIMBAD-cone checked (cap 12; 0 NOT CHECKED). Shifted controls (60 arcsec): REAL: 77/86 detected, 86 in footprint; DEC+60as: 0/86 detected, 84 in footprint; DEC-60as: 0/86 detected, 82 in footprint; RA+60as: 0/86 detected, 84 in footprint. Roman adds one-night photometric characterization only and cannot confirm or refute any DR4 orbit.'
claim_type: measurement
status: candidate
kind: roman-1007-gaia-dr4-nss-disposition
moving: false
discoverer: "@pmcao"
discovered_date: '2026-12-13'
viewer: figure
images:
  cutout: null
  cutouts: []
  cutout_label: null
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/roman-1007-gaia-dr4-nss-orbital-disposition/fig1_map.png
  figure_caption: 'Program-1007 detector polygons (F213 _0001 s_region, grey) with Gaia DR4 NSS primary systems PM-propagated to 2026.87: box-only (grey dots), in-footprint with no Roman detection (orange x), in-footprint Roman-detected (blue dots), SIMBAD finalists within cap (red stars).'
coords:
  ra_deg: 294.21531
  dec_deg: 46.43928
  epoch_mjd: 61358.79837
identifiers:
- Roman program 1007 (WFI Bandpass Uniformity), 17 pointings x 8 filters, 2026-11-14/15
- Gaia DR4 gaiadr4.nss_two_body_orbit (main table only) joined to gaiadr4.gaia_source
summary_rows:
- label: NSS systems in expanded box (primary per source)
  value: 211
  dim: 'RA 293.55-295.30, Dec 45.80-46.90; all DR4 two-body-orbit solutions kept in tables (n_solutions per source)'
- label: inside actual 1007 footprint
  value: 86
  dim: 'F213 _0001 detector polygons (306 polygons, 17 exposures), summed area 4.555 deg2; PM-propagated positions'
- label: in-footprint, Roman detected (<=2.5as, targeted _0001 cells)
  value: 77
  dim: 'one night only; characterization is photometric, not orbital'
- label: in-footprint, no Roman detection
  value: 9
  dim: 'nearest targeted-cell row >2.5as (or no row); see disposition table'
- label: SIMBAD finalists (>=3 filters, cap 12)
  value: '12 checked of 70 eligible'
  dim: '30as cone, 2as identity; NOT CHECKED rows recorded per row in tables'
- label: shifted controls (60as)
  value: 'REAL: 77/86 detected, 86 in footprint; DEC+60as: 0/86 detected, 84 in footprint; DEC-60as: 0/86 detected, 82 in footprint; RA+60as: 0/86 detected, 84 in footprint'
  dim: 'identical footprint+match pipeline at shifted positions (S1/S2); S3 box-only spillover in tables'
viewer_data:
  export_pill: '1007 DR4 NSS: 211 in box, 86 in footprint, 77 Roman-detected (one night)'
reproduce:
  command: sh findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/run_all.sh
  files:
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/run_all.sh
    label: 'Commands in order, with the load gate (wait >=40, never >=48, 1 worker)'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/gated_run.py
    label: 'Load-gated single-worker launcher'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/common.py
    label: 'TAP client, load gate, PM propagation, separations'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/nsslib.py
    label: 'Polygon parsing / point-in-polygon / edge distance'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/00_audit.py
    label: 'Bucket census of program 1007 + visit-index rows'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/01a_probe.py
    label: 'DR4 NSS schema probe (tables/columns, canaries; no box counts)'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/01_gaia_nss.py
    label: 'Gaia DR4 box + NSS join, primary-system selection'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/02_footprint.py
    label: 'Actual detector footprint from L2 _wcs s_region polygons'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/03_roman.py
    label: 'Targeted Roman L4 cells, matching, characterization, disposition'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/04_controls_planted.py
    label: '60-arcsec shifted controls, box-only S3, planted P1/P2'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/05_simbad.py
    label: 'SIMBAD finalist cones + Skydex cones, canary-gated'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/06_figs_entry.py
    label: 'Figures, tables bundle, summary numbers and this entry'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/RULES.md
    label: 'Frozen dated rules 2026-12-13 with Amendments A1 (schema/dedup mechanics)'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/HANDOFF.md
    label: 'Handover note with counts, gates and what was not checked'
  - path: findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/tables.txt
    label: 'Disposition table, characterization, shifted/planted results, SIMBAD/Skydex logs'
  - path: findings/assets/roman-1007-gaia-dr4-nss-orbital-disposition/fig1_map.png
    label: 'Footprint map: box cohort vs in-footprint categories, SIMBAD finalists starred'
  - path: findings/assets/roman-1007-gaia-dr4-nss-orbital-disposition/fig2_funnel_char.png
    label: 'Disposition funnel, filters-per-system histogram, Gaia G vs Roman F146'
  - path: findings/assets/roman-1007-gaia-dr4-nss-orbital-disposition/fig3_shifted.png
    label: 'Shifted-position controls: real vs 60-arcsec shifts'
  repo: null
  data_inputs: 'Roman program 1007 public L2 _wcs (footprint) and L4 per-detector catalogues via the STScI public bucket (anonymous HTTPS; targeted _0001 cells only, sibling muse_1007brightflux slim cache read-only where a needed cell already existed, logged in exposures_used.csv); Gaia DR4 via ESA TAP (gaiadr4.nss_two_body_orbit + gaiadr4.gaia_source, canary-gated); SIMBAD Harvard TAP mirror cones (generic client name, canary-gated); Skydex index via match.py. Release visit index work/transients/followup/CT1_third_roman_visits.csv for per-filter exposure mapping. Frozen RULES.md dated 2026-12-13 with Amendment A1.'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1007 (WFI Bandpass Uniformity, 17 pointings x 8 filters, 2026-11-14/15), public products via STScI; Gaia DR4 (ESA TAP)'
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman WFI commissioning (public release) + Gaia DR4
  release: program 1007 L2/L4 as listed 2026-12-13; Gaia DR4 TAP queried 2026-12-13
  usage_rules: Public NASA mission data via STScI; Gaia DR4 via ESA. Cite the missions and archives.
known_check:
  date: '2026-12-13'
  sources:
  - 'Gaia DR4 (this entry, ESA TAP): gaiadr4.nss_two_body_orbit joined to gaiadr4.gaia_source in the expanded box; canaries logged in tables.txt'
  - 'SIMBAD Harvard TAP mirror: 30as cones per cap finalist (2as identity), canary-gated; failures NOT CHECKED per row'
  - 'Skydex index: match.py --program 1007 and 10as cones per cap finalist; outcomes in tables.txt'
  result: 'Subjects are catalogued DR4 NSS systems by construction. SIMBAD/Skydex outcomes are identity checks only and do not confirm or refute any orbit; per-row outcomes in the SIMBAD-finalists table below and tables.txt.'
reported_to: not yet
---

## Evidence
This entry dispositions Gaia DR4 non-single-star orbital systems against Roman program 1007. It starts from the DR4 side: every primary NSS system in the expanded box (one row per source_id, Orbital-containing solution types preferred per frozen Amendment A1, all solutions retained in tables.txt) is tested against the actual detector footprint, then against targeted Roman L4 catalogue cells. No new Roman object is claimed and no orbit is tested with Roman data: program 1007 spans a single night (2026-11-14/15), so Roman contributes a one-epoch, eight-filter photometric characterization (detections, PSF/aperture magnitudes, sharpness/extended/flags) and nothing orbital.

**Footprint coverage.** The footprint is real geometry, not the box: s_region polygons from the L2 _wcs.asdf of every F213 _0001 exposure (17 exposures × 18 detectors). 86 of 211 box systems fall inside at PM-propagated (2026.87) positions; 125 are box-only. Edge cases (within 2 arcsec of a polygon edge) are flagged in tables.txt; the _0002–_0004 subpixel exposures shift footprints by only ~0.1 arcsec (sibling visit-index check) and are not used.

**Roman characterization.** Targeted cells are the containing detector (plus 0.02-degree neighbours) of each in-footprint system, for the matched per-filter _0001 exposure of that pointing: 2144 cells. A system is Roman-detected if any cell has a row within 2.5 arcsec at S/N>=5 (no flag cut at match stage). 77 systems are detected, 9 in-footprint systems are not. Per-filter medians, MAD scatter, sharpness and extended/saturation fractions are in tables.txt (characterization_filter.csv section); Figure 2 shows filters-per-system and Gaia G versus Roman F146 descriptively (no zero-point or variability claim is made from a single night).

**Shifted controls.** The identical footprint+match pipeline at 60-arcsec shifted positions gives: REAL: 77/86 detected, 86 in footprint; DEC+60as: 0/86 detected, 84 in footprint; DEC-60as: 0/86 detected, 82 in footprint; RA+60as: 0/86 detected, 84 in footprint. These counts are the chance-match context for the detected fraction; they do not promote or demote any catalogued NSS system. Box-only systems matched in the downloaded cells at their true positions (S3 edge-spillover check): S3 box-only cohort n=125 matched_in_downloaded_cells=0 (edge spillover check; disposition unchanged).

**Planted tests (run before finalists were tabled).** P1 planted positions: 20/20 IN-FOOTPRINT+ROMAN-DETECTED (required >=19/20) P2 magnitude planting: 70/70 recover +0.50mag within 0.05 (required >=90% of n>=3 systems).

## Disposition table (one row per primary NSS system)

| source_id | RA_p | Dec_p | G | solution_type | period (d) | ecc | n_filt | n_det | F146 | category | char |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2080482158185702784 | 295.22809 | 46.78490 | 9.90 | EclipsingBinary | 1.333 | 0.000 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080060327978110336 | 294.75239 | 46.04017 | 10.00 | Orbital | 1285.153 | 0.329 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080071250073023616 | 294.95283 | 46.02731 | 10.04 | Orbital | 769.905 | 0.475 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128011576252540800 | 293.71769 | 45.87822 | 10.67 | SB1 | 49.418 | 0.615 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128201482527051392 | 294.02578 | 46.85499 | 11.28 | OrbitalAlternative | 1684.892 | 0.330 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128066826712468096 | 293.68529 | 46.09565 | 11.67 | AstroSpectroSB1 | 775.091 | 0.835 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080051634964207488 | 294.64797 | 45.85216 | 11.84 | OrbitalPoorlyConstrained | 3345.938 | 0.458 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080057300019249792 | 294.70791 | 45.86887 | 12.02 | AstroSpectroSB1 | 1434.878 | 0.527 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080485220503020288 | 295.09107 | 46.82620 | 12.03 | AstroSpectroSB1 | 792.882 | 0.054 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128063768695712256 | 293.58087 | 46.08309 | 12.14 | Orbital | 1382.839 | 0.278 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080482020746749056 | 295.16906 | 46.79129 | 12.19 | Orbital | 1360.002 | 0.173 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080058330811399936 | 294.83184 | 45.90961 | 12.23 | Orbital | 926.179 | 0.067 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2127999069308043904 | 294.28758 | 45.83810 | 12.30 | Orbital | 329.916 | 0.269 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128098227210441344 | 294.28704 | 46.00402 | 12.36 | Orbital | 126.461 | 0.414 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080059670841194752 | 294.73148 | 45.96806 | 12.43 | Orbital | 588.131 | 0.495 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128067578324016128 | 293.78446 | 46.12638 | 12.44 | AstroSpectroSB1 | 207.264 | 0.570 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080486350073782272 | 295.00201 | 46.85962 | 12.47 | Orbital | 1899.616 | 0.178 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080477897578146944 | 294.98371 | 46.71341 | 12.67 | Orbital | 367.609 | 0.206 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128520031659714176 | 294.62844 | 46.82545 | 12.78 | Orbital | 1279.387 | 0.285 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080065378859201792 | 295.12556 | 45.85790 | 12.82 | Orbital | 827.115 | 0.132 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128060465858184192 | 293.64133 | 46.03662 | 12.87 | Orbital | 3156.156 | 0.366 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128020578504677760 | 293.82268 | 46.11032 | 12.94 | Orbital | 42.037 | 0.412 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080069295869904640 | 295.03070 | 45.88657 | 13.09 | Orbital | 1220.843 | 0.349 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128017554847172352 | 293.89683 | 45.99155 | 13.14 | Orbital | 168.477 | 0.626 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128058236777784832 | 293.59061 | 45.93167 | 13.16 | Orbital | 982.553 | 0.368 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080020298882532480 | 295.23932 | 45.91077 | 13.22 | Orbital | 305.763 | 0.117 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080065241420238336 | 295.12253 | 45.83278 | 13.26 | Orbital | 1087.114 | 0.806 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080069433308885120 | 295.03468 | 45.93035 | 13.31 | Orbital | 2039.711 | 0.406 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080083623880769408 | 294.82643 | 46.05153 | 13.36 | Orbital | 1148.528 | 0.277 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128001371410443136 | 294.07860 | 45.87943 | 13.45 | SB1 | 32.466 | 0.635 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128093043191632128 | 294.29338 | 45.89655 | 13.46 | Orbital | 1196.862 | 0.143 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128020750303384704 | 293.87569 | 46.12306 | 13.51 | Orbital | 741.949 | 0.102 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080483571235561088 | 295.06138 | 46.77430 | 13.51 | Orbital | 1101.896 | 0.047 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128020922102070400 | 293.84956 | 46.11878 | 13.51 | Orbital | 1410.931 | 0.412 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080065997334474368 | 295.09179 | 45.84279 | 13.58 | EclipsingBinary | 0.726 | 0.000 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080065756816350848 | 295.15912 | 45.88671 | 13.60 | Orbital | 1582.599 | 0.666 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080484086631611264 | 294.95922 | 46.76259 | 13.66 | Orbital | 390.065 | 0.205 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080046893320457472 | 294.95404 | 45.91930 | 13.83 | OrbitalPoorlyConstrained | 2925.098 | 0.307 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080062561361040384 | 294.58096 | 46.03837 | 13.87 | Orbital | 136.911 | 0.261 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080068093279255552 | 295.22981 | 46.01444 | 13.88 | Orbital | 654.163 | 0.599 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080063729592203392 | 294.68254 | 46.10157 | 14.09 | Orbital | 660.019 | 0.406 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080066444011664640 | 295.08776 | 45.90151 | 14.12 | EclipsingBinary | 11.108 | 0.000 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080041739359175424 | 295.09870 | 45.80417 | 14.13 | Orbital | 2028.410 | 0.418 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128200795332233856 | 293.98784 | 46.77819 | 14.21 | Orbital | 28.447 | 0.522 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080020882998120960 | 295.28902 | 45.96259 | 14.21 | Orbital | 1019.997 | 0.263 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128101182149575808 | 294.50141 | 46.06326 | 14.22 | Orbital | 863.494 | 0.709 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128095963769382272 | 294.25525 | 45.89310 | 14.24 | Orbital | 502.820 | 0.646 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080067234285141376 | 295.22439 | 45.92011 | 14.31 | Orbital | 1065.721 | 0.634 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128010270582494592 | 293.81054 | 45.80230 | 14.38 | OrbitalPoorlyConstrained | 2662.850 | 0.172 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080084929550950272 | 294.94673 | 46.13752 | 14.42 | Orbital | 944.175 | 0.524 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128098437670597760 | 294.28558 | 46.01569 | 14.44 | Orbital | 312.166 | 0.279 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080466975481239168 | 295.29764 | 46.62091 | 14.45 | Orbital | 1201.654 | 0.200 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080479207548793600 | 295.18313 | 46.67131 | 14.46 | Orbital | 515.530 | 0.074 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080042495273418752 | 295.08280 | 45.81858 | 14.46 | Orbital | 1961.076 | 0.596 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080062286483138944 | 294.61129 | 46.02287 | 14.47 | Orbital | 78.495 | 0.247 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080057235602956544 | 294.71205 | 45.86228 | 14.59 | Orbital | 2343.002 | 0.705 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080055929931488384 | 294.50540 | 45.94576 | 14.61 | Orbital | 2262.029 | 0.677 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128060160923155200 | 293.57040 | 46.01461 | 14.66 | Orbital | 633.681 | 0.328 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080082661808135680 | 294.90043 | 46.03466 | 14.70 | Orbital | 1820.416 | 0.210 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128010030064278528 | 293.69170 | 45.84782 | 14.70 | Orbital | 1501.325 | 0.155 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080453472103872640 | 295.29919 | 46.30617 | 14.71 | OrbitalPoorlyConstrained | 1798.227 | 0.432 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080055723773072128 | 294.56537 | 45.93555 | 14.72 | Orbital | 969.197 | 0.204 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128002986318167936 | 294.09226 | 45.90917 | 14.74 | Orbital | 250.083 | 0.292 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080060362337857408 | 294.76845 | 46.04484 | 14.75 | Orbital | 1199.423 | 0.225 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080054211944560384 | 294.57262 | 45.83403 | 14.76 | Orbital | 2315.722 | 0.118 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128195091615510912 | 293.58350 | 46.81261 | 14.78 | Orbital | 585.927 | 0.560 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080020711199404928 | 295.26016 | 45.92560 | 14.84 | Orbital | 1306.115 | 0.083 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080063557793504896 | 294.68987 | 46.08036 | 14.91 | Orbital | 1183.434 | 0.346 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080019955285157248 | 295.29458 | 45.87801 | 14.97 | OrbitalPoorlyConstrained | 2451.855 | 0.243 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080506214303216640 | 295.23576 | 46.87483 | 15.01 | Orbital | 951.249 | 0.280 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2127999034948301440 | 294.26077 | 45.84867 | 15.03 | Orbital | 1633.048 | 0.596 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080485632819910400 | 295.16786 | 46.86902 | 15.03 | EclipsingBinary | 0.365 | 0.000 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128216154135172864 | 293.63705 | 46.86916 | 15.04 | Orbital | 582.887 | 0.104 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2127998966228827008 | 294.28574 | 45.83123 | 15.05 | Orbital | 319.739 | 0.599 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128214741086482432 | 293.77588 | 46.79308 | 15.06 | Orbital | 1565.578 | 0.135 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128016936371844352 | 293.89574 | 45.91543 | 15.06 | OrbitalPoorlyConstrained | 532.112 | 0.855 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128518004435197824 | 294.77950 | 46.83278 | 15.07 | Orbital | 1244.976 | 0.239 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080058335113271296 | 294.84404 | 45.91014 | 15.09 | Orbital | 1095.211 | 0.270 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128014702988937600 | 294.06075 | 45.91635 | 15.13 | OrbitalPoorlyConstrained | 3193.857 | 0.302 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080068917912966144 | 295.20303 | 46.02317 | 15.16 | OrbitalPoorlyConstrained | 2189.986 | 0.619 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080070223582882688 | 295.00122 | 45.99049 | 15.17 | OrbitalPoorlyConstrained | 3404.560 | 0.596 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128018035883459072 | 293.82594 | 45.96445 | 15.17 | Orbital | 506.769 | 0.244 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128012503965607808 | 294.01022 | 45.82207 | 15.18 | EclipsingBinary | 0.318 | 0.000 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080062664440261888 | 294.57574 | 46.06338 | 15.18 | Orbital | 1163.764 | 0.294 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080509134880967936 | 295.19268 | 46.89455 | 15.25 | Orbital | 1594.634 | 0.413 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080070292302387968 | 295.04253 | 46.00123 | 15.34 | Orbital | 952.970 | 0.365 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080072560045459840 | 295.07460 | 46.11843 | 15.39 | Orbital | 469.122 | 0.579 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128017211249744896 | 293.85051 | 45.94975 | 15.40 | Orbital | 558.139 | 0.204 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080485220503021696 | 295.10234 | 46.82073 | 15.47 | Orbital | 839.307 | 0.256 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080482712242084352 | 295.06605 | 46.68649 | 15.47 | Orbital | 432.636 | 0.482 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128012607044833152 | 294.01812 | 45.83778 | 15.48 | Orbital | 1184.208 | 0.438 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080018683974808064 | 295.23118 | 45.86611 | 15.48 | Orbital | 2317.042 | 0.167 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128519138306523392 | 294.68363 | 46.78750 | 15.52 | Orbital | 1288.253 | 0.095 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080066821968798336 | 295.09042 | 45.92152 | 15.63 | OrbitalPoorlyConstrained | 5032.703 | 0.801 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128018070243204352 | 293.82164 | 45.98040 | 15.69 | Orbital | 760.598 | 0.208 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080069089711610240 | 295.12540 | 46.03070 | 15.74 | Orbital | 1056.133 | 0.467 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080482334285032192 | 295.23739 | 46.81963 | 15.76 | Orbital | 1699.969 | 0.520 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080068093279250304 | 295.22947 | 46.00362 | 15.77 | OrbitalPoorlyConstrained | 2015.027 | 0.245 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080077782725624704 | 295.29126 | 46.24446 | 15.81 | OrbitalPoorlyConstrained | 1791.106 | 0.588 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080059125387273728 | 294.82396 | 45.97828 | 15.87 | Orbital | 554.216 | 0.321 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128009888325174528 | 293.73372 | 45.84643 | 15.92 | OrbitalPoorlyConstrained | 1664.561 | 0.865 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080483502516093824 | 295.09762 | 46.78280 | 15.94 | Orbital | 1589.627 | 0.410 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128101358248459136 | 294.51135 | 46.10416 | 15.94 | Orbital | 443.052 | 0.198 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080074930867211264 | 295.22336 | 46.06107 | 15.97 | Orbital | 1573.519 | 0.163 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128109570225774720 | 294.10026 | 46.04908 | 15.99 | EclipsingBinary | 2.482 | 0.000 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128060092203680512 | 293.59314 | 45.99571 | 16.00 | Orbital | 1295.421 | 0.683 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080068986632439296 | 295.17413 | 46.04929 | 16.00 | Orbital | 1621.619 | 0.141 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080045793808833664 | 295.00622 | 45.86898 | 16.01 | Orbital | 1448.303 | 0.680 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080058678710643712 | 294.78540 | 45.94061 | 16.09 | Orbital | 861.252 | 0.374 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128094761178651776 | 294.45596 | 46.00896 | 16.15 | Orbital | 1809.373 | 0.498 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080486010776995968 | 295.05603 | 46.83428 | 16.22 | Orbital | 840.232 | 0.263 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080481264833180544 | 295.29364 | 46.75652 | 16.25 | Orbital | 1122.308 | 0.425 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128058236777783168 | 293.59330 | 45.92395 | 16.29 | EclipsingBinary | 0.444 | 0.000 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128099468462752768 | 294.24154 | 46.07527 | 16.38 | Orbital | 963.603 | 0.171 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080054276362021376 | 294.55066 | 45.83822 | 16.48 | Orbital | 1236.664 | 0.440 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128092802673471616 | 294.34083 | 45.86690 | 16.50 | OrbitalPoorlyConstrained | 2162.153 | 0.189 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128518760343176832 | 294.72190 | 46.74483 | 16.71 | Orbital | 1316.621 | 0.121 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128065207504596480 | 293.74473 | 46.01328 | 16.80 | EclipsingBinary | 0.317 | 0.000 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080052700116060160 | 294.55449 | 45.81054 | 16.80 | Orbital | 1307.872 | 0.148 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128191208965119488 | 293.75588 | 46.75144 | 17.01 | Orbital | 1620.947 | 0.522 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128015355824011776 | 294.08718 | 45.99209 | 17.06 | EclipsingBinary | 0.376 | 0.000 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080073384678919040 | 295.04558 | 46.13826 | 17.08 | EclipsingBinary | 0.336 | 0.000 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128094623739684992 | 294.44125 | 45.98337 | 17.12 | Orbital | 1530.351 | 0.311 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2128059095771277824 | 293.64708 | 45.97069 | 17.42 | Orbital | 1181.267 | 0.336 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080069291568196096 | 295.03456 | 45.89434 | 17.85 | EclipsingBinary | 0.269 | 0.000 | 0 | 0 | — | BOX-ONLY-OUTSIDE-FOOTPRINT | nan |
| 2080098536007525120 | 294.93343 | 46.46082 | 10.70 | AstroSpectroSB1 | 884.033 | 0.027 | 0 | 0 | — | IN-FOOTPRINT-NO-ROMAN-DETECTION | nan |
| 2128120359184082944 | 294.26345 | 46.32376 | 10.81 | OrbitalPoorlyConstrained | 4144.632 | 0.604 | 0 | 0 | — | IN-FOOTPRINT-NO-ROMAN-DETECTION | nan |
| 2128121080738613888 | 294.26114 | 46.38692 | 11.06 | AstroSpectroSB1 | 645.856 | 0.197 | 0 | 0 | — | IN-FOOTPRINT-NO-ROMAN-DETECTION | nan |
| 2128157742579607296 | 294.28459 | 46.72313 | 11.37 | AstroSpectroSB1 | 3921.381 | 0.166 | 0 | 0 | — | IN-FOOTPRINT-NO-ROMAN-DETECTION | nan |
| 2080476355690467456 | 295.01294 | 46.63393 | 13.91 | OrbitalPoorlyConstrained | 4588.545 | 0.436 | 0 | 0 | — | IN-FOOTPRINT-NO-ROMAN-DETECTION | nan |
| 2128070056527853568 | 293.56815 | 46.15249 | 14.43 | OrbitalPoorlyConstrained | 3098.280 | 0.287 | 0 | 0 | — | IN-FOOTPRINT-NO-ROMAN-DETECTION | nan |
| 2128125375705878528 | 294.11674 | 46.46181 | 14.87 | OrbitalPoorlyConstrained | 3395.484 | 0.537 | 0 | 0 | — | IN-FOOTPRINT-NO-ROMAN-DETECTION | nan |
| 2080095993386740480 | 294.83293 | 46.31939 | 15.48 | OrbitalPoorlyConstrained | 1760.035 | 0.460 | 0 | 0 | — | IN-FOOTPRINT-NO-ROMAN-DETECTION | nan |
| 2080094996954449920 | 294.96815 | 46.38721 | 16.28 | OrbitalPoorlyConstrained | 3310.002 | 0.355 | 0 | 0 | — | IN-FOOTPRINT-NO-ROMAN-DETECTION | nan |
| 2080091011220721792 | 294.71901 | 46.31595 | 10.90 | OrbitalAlternative | 106.555 | 0.890 | 1 | 1 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128144479720487424 | 294.33947 | 46.40933 | 11.04 | SB1 | 5.268 | 0.552 | 3 | 13 | 11.69 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080457595272452352 | 295.19255 | 46.37175 | 11.22 | SB1 | 1155.521 | 0.613 | 1 | 1 | 11.34 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080080527202375936 | 295.19962 | 46.23697 | 11.68 | Orbital | 210.253 | 0.123 | 1 | 1 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128514912058685056 | 294.76826 | 46.64135 | 11.79 | Orbital | 2271.407 | 0.410 | 1 | 2 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128118362018716672 | 294.20703 | 46.24054 | 12.20 | Orbital | 414.576 | 0.428 | 6 | 20 | 12.65 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128136229082643072 | 294.76421 | 46.46202 | 12.44 | AstroSpectroSB1 | 293.197 | 0.367 | 3 | 3 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128102801357490048 | 294.55856 | 46.13994 | 12.56 | SB1 | 2.601 | 0.150 | 4 | 6 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128169699768179456 | 293.65852 | 46.44395 | 12.61 | Orbital | 655.805 | 0.073 | 7 | 30 | 13.22 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080079122755311232 | 295.11601 | 46.21134 | 12.80 | Orbital | 2706.012 | 0.612 | 2 | 2 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080090186590849024 | 294.72692 | 46.24171 | 12.94 | Orbital | 38.826 | 0.383 | 3 | 10 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080097951891912448 | 294.89478 | 46.40077 | 12.95 | AstroSpectroSB1 | 1259.623 | 0.182 | 1 | 2 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128147125420433280 | 294.41215 | 46.54666 | 13.26 | Orbital | 499.071 | 0.548 | 7 | 75 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080087643970202624 | 294.77741 | 46.17323 | 13.27 | Orbital | 567.176 | 0.151 | 7 | 12 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128183512383602432 | 293.56944 | 46.61159 | 13.29 | Orbital | 848.685 | 0.078 | 5 | 8 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128121939732075136 | 294.24063 | 46.41174 | 13.36 | Orbital | 3298.702 | 0.523 | 8 | 72 | 13.45 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080475324898288256 | 294.86402 | 46.57016 | 13.45 | Orbital | 68.625 | 0.338 | 7 | 23 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128130667108138240 | 294.59860 | 46.40827 | 13.46 | Orbital | 670.503 | 0.253 | 6 | 24 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128518244953290880 | 294.66044 | 46.69068 | 13.48 | EclipsingBinary | 0.436 | 0.000 | 5 | 8 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128127196772138496 | 294.59106 | 46.25535 | 13.62 | Orbital | 1054.556 | 0.205 | 6 | 21 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080081459217535872 | 295.09468 | 46.25821 | 13.73 | Orbital | 1414.265 | 0.330 | 6 | 9 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128176159399665792 | 293.78306 | 46.59618 | 13.73 | Orbital | 1369.342 | 0.052 | 8 | 48 | 13.99 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128143139690928896 | 294.63247 | 46.70201 | 13.76 | Orbital | 1703.360 | 0.697 | 7 | 14 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128140768868898560 | 294.55821 | 46.55719 | 13.83 | Orbital | 68.022 | 0.644 | 7 | 41 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128117507325676672 | 293.97201 | 46.32226 | 13.85 | Orbital | 984.524 | 0.251 | 8 | 88 | 13.92 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080458866582827520 | 295.24749 | 46.41598 | 13.86 | SB1 | 0.423 | 0.372 | 7 | 12 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080472198161316864 | 295.12775 | 46.54773 | 14.01 | Orbital | 268.907 | 0.245 | 7 | 7 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080477420842349312 | 294.94611 | 46.66005 | 14.03 | OrbitalPoorlyConstrained | 1885.572 | 0.670 | 7 | 7 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080474843861959808 | 294.93356 | 46.58640 | 14.03 | Orbital | 1049.982 | 0.084 | 8 | 15 | 14.37 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080456697619605120 | 295.19750 | 46.33558 | 14.14 | Orbital | 980.149 | 0.653 | 8 | 14 | 14.22 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128178186624697344 | 293.85926 | 46.66784 | 14.30 | Orbital | 2515.841 | 0.491 | 8 | 28 | 14.30 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080476321330726144 | 295.01624 | 46.60996 | 14.34 | Orbital | 482.968 | 0.013 | 7 | 12 | — | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080080600224106752 | 295.16046 | 46.23461 | 14.37 | Orbital | 5712.160 | 0.891 | 8 | 8 | 13.89 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080458488625686528 | 295.16257 | 46.47096 | 14.37 | Orbital | 776.622 | 0.314 | 8 | 16 | 15.29 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128137642132747008 | 294.66713 | 46.54426 | 14.42 | OrbitalPoorlyConstrained | 1818.344 | 0.946 | 1 | 1 | 14.47 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128199661460863872 | 294.04766 | 46.70952 | 14.46 | Orbital | 1238.741 | 0.083 | 8 | 22 | 14.41 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128139600637877120 | 294.71232 | 46.61915 | 14.46 | Orbital | 1820.620 | 0.089 | 8 | 32 | 14.70 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128171452114982016 | 293.98527 | 46.47254 | 14.77 | Orbital | 1061.928 | 0.037 | 8 | 112 | 14.91 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080477214683914368 | 294.94187 | 46.63262 | 14.78 | Orbital | 1070.459 | 0.297 | 8 | 16 | 14.65 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128067857504660352 | 293.75000 | 46.15059 | 14.80 | OrbitalPoorlyConstrained | 2180.910 | 0.491 | 5 | 5 | 14.75 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128148190574964480 | 294.33525 | 46.58220 | 14.94 | EclipsingBinary | 0.544 | 0.000 | 8 | 101 | 15.19 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080092076376664704 | 295.02766 | 46.28391 | 14.94 | Orbital | 761.271 | 0.143 | 8 | 24 | 14.87 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128143998684377472 | 294.57903 | 46.71976 | 14.97 | Orbital | 1377.910 | 0.525 | 8 | 16 | 15.09 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128516286448271744 | 294.85175 | 46.72361 | 15.11 | Orbital | 185.402 | 0.298 | 8 | 8 | 14.88 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080085754184711424 | 294.93826 | 46.21569 | 15.14 | Orbital | 307.769 | 0.516 | 8 | 16 | 15.09 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080098845245168640 | 294.91424 | 46.47872 | 15.18 | Orbital | 2015.535 | 0.255 | 8 | 24 | 14.70 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080087850128630144 | 294.76105 | 46.18489 | 15.20 | EclipsingBinary | 0.284 | 0.000 | 8 | 16 | 15.16 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128123279761786624 | 294.06334 | 46.38541 | 15.31 | Orbital | 730.024 | 0.449 | 8 | 80 | 15.46 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080098467288046208 | 294.94242 | 46.44795 | 15.37 | Orbital | 487.006 | 0.212 | 8 | 22 | 14.56 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128177465069757568 | 293.86776 | 46.60663 | 15.38 | EclipsingBinary | 0.380 | 0.000 | 8 | 80 | 15.54 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128072805306994304 | 293.62755 | 46.30019 | 15.38 | Orbital | 1933.241 | 0.434 | 8 | 64 | 15.15 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080092729211588224 | 294.87231 | 46.26863 | 15.39 | Orbital | 1939.218 | 0.401 | 8 | 16 | 15.28 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080460687649036544 | 295.23091 | 46.56041 | 15.44 | Orbital | 1030.105 | 0.440 | 8 | 8 | 14.72 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080080806382661376 | 295.15023 | 46.27327 | 15.45 | Orbital | 1390.693 | 0.503 | 8 | 8 | 14.30 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2080471442247001088 | 295.01650 | 46.51799 | 15.66 | Orbital | 978.996 | 0.040 | 8 | 30 | 15.64 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080078710438432896 | 295.14581 | 46.14558 | 15.86 | Orbital | 1451.718 | 0.275 | 8 | 8 | 15.70 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128114827266014464 | 293.93978 | 46.17839 | 15.89 | Orbital | 1937.100 | 0.125 | 8 | 8 | 15.83 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128070159607088128 | 293.62269 | 46.15300 | 15.96 | OrbitalAlternative | 509.010 | 0.345 | 8 | 15 | 13.94 | IN-FOOTPRINT-ROMAN-DETECTED | EXTENDED-LEANING+SAT-FLAGGED |
| 2128068647779625856 | 293.73563 | 46.17267 | 15.99 | Orbital | 1549.285 | 0.744 | 8 | 24 | 15.04 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128021059541029248 | 293.85831 | 46.13858 | 16.00 | Orbital | 495.917 | 0.311 | 8 | 8 | 15.69 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080099635519244416 | 294.85125 | 46.50628 | 16.01 | Orbital | 651.288 | 0.467 | 8 | 32 | 15.75 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128149771114813824 | 294.17255 | 46.59880 | 16.01 | Orbital | 901.401 | 0.769 | 8 | 102 | 15.53 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128128605521037824 | 294.56499 | 46.32732 | 16.11 | Orbital | 428.135 | 0.177 | 8 | 72 | 15.64 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128167157147526016 | 293.69323 | 46.36085 | 16.17 | Orbital | 1391.341 | 0.546 | 8 | 68 | 14.86 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080476046452803200 | 294.88023 | 46.64798 | 16.33 | Orbital | 509.674 | 0.318 | 8 | 8 | 16.00 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080474019227363712 | 294.94342 | 46.51026 | 16.38 | Orbital | 1323.895 | 0.511 | 8 | 32 | 16.39 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128199524021938560 | 294.10121 | 46.72170 | 16.76 | EclipsingBinary | 0.316 | 0.000 | 8 | 16 | 16.35 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128144509780155264 | 294.34841 | 46.41746 | 16.90 | Orbital | 1105.720 | 0.806 | 8 | 88 | 16.14 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128178908178757120 | 293.74861 | 46.69214 | 16.90 | Orbital | 1294.248 | 0.382 | 8 | 16 | 16.31 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128106374773021312 | 294.25581 | 46.21988 | 16.96 | EclipsingBinary | 0.389 | 0.000 | 8 | 24 | 17.12 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE |
| 2080088125006476544 | 294.69730 | 46.15978 | 17.04 | Orbital | 1224.052 | 0.334 | 8 | 8 | 16.12 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128174544492007168 | 293.89381 | 46.60058 | 17.14 | EclipsingBinary | 0.331 | 0.000 | 8 | 72 | 16.67 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2128144239202550144 | 294.57539 | 46.73559 | 17.25 | EclipsingBinary | 0.426 | 0.000 | 8 | 16 | 17.48 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE |
| 2080091732779239168 | 294.98182 | 46.25448 | 17.41 | Orbital | 546.739 | 0.205 | 8 | 24 | 15.88 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE+SAT-FLAGGED |
| 2080098123690634112 | 294.90703 | 46.44230 | 17.49 | EclipsingBinary | 0.396 | 0.000 | 8 | 8 | 17.57 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE |
| 2128164064774144128 | 293.75776 | 46.35526 | 17.71 | EclipsingBinary | 0.273 | 0.000 | 8 | 78 | 17.19 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE |
| 2080090422808090112 | 294.73489 | 46.29378 | 17.95 | EclipsingBinary | 0.244 | 0.000 | 8 | 32 | 17.10 | IN-FOOTPRINT-ROMAN-DETECTED | POINT-LIKE |

Categories: BOX-ONLY-OUTSIDE-FOOTPRINT (in expanded box, in no detector polygon); IN-FOOTPRINT-NO-ROMAN-DETECTION; IN-FOOTPRINT-ROMAN-DETECTED (char labels POINT-LIKE / EXTENDED-LEANING, +SAT-FLAGGED where saturated-bit fraction >=0.5). Orbital parameters are DR4 table values exactly as published, attributed to DR4; they are not refit here. n_solutions, errors, semi-amplitudes, significance and gof are in tables.txt.

## SIMBAD finalists

Frozen finalist rule: in-footprint, Roman-detected, >=3 filters with a detection; ranked by n_filters descending, then Gaia G ascending, then period ascending; cap 12. 70 systems are eligible, 12 checked. SIMBAD is a Harvard-mirror 30-arcsec cone with 2-arcsec identity; a hit records prior catalogue identity only.

| source_id | RA_p | Dec_p | rank | n_in_30as | min_sep (as) | SIMBAD verdict | Skydex verdict |
|---|---|---|---|---|---|---|---|
| 2128121939732075136 | 294.24063 | 46.41174 | 1 | 4 | 0.1 | KNOWN-SIMBAD-CONE<2as: 2MASS J19365773+4624422(*,0.1as); 2MASS J19365801+4624543(*,12.5as); 2MASS J19365661+4624456(*,12.6as); UCAC4 683-072555(*,23.8as) | no-hit |
| 2128176159399665792 | 293.78306 | 46.59618 | 2 | 2 | 0.0 | KNOWN-SIMBAD-CONE<2as: 2MASS J19350792+4635462(*,0.0as); 2MASS J19350539+4635335(*,29.2as) | no-hit |
| 2128117507325676672 | 293.97201 | 46.32226 | 3 | 1 | 0.1 | KNOWN-SIMBAD-CONE<2as: UCAC4 682-069470(*,0.1as) | no-hit |
| 2080474843861959808 | 294.93356 | 46.58640 | 4 | 1 | 0.3 | KNOWN-SIMBAD-CONE<2as: 2MASS J19394407+4635112(*,0.3as) | no-hit |
| 2080456697619605120 | 295.19750 | 46.33558 | 5 | 1 | 0.2 | KNOWN-SIMBAD-CONE<2as: UCAC4 682-070539(*,0.2as) | no-hit |
| 2128178186624697344 | 293.85926 | 46.66784 | 6 | 2 | 0.3 | KNOWN-SIMBAD-CONE<2as: UCAC4 684-068770(*,0.3as); UCAC4 684-068766(*,19.8as) | no-hit |
| 2080080600224106752 | 295.16046 | 46.23461 | 7 | 0 | — | pass (no SIMBAD<30as) | no-hit |
| 2080458488625686528 | 295.16257 | 46.47096 | 8 | 1 | 0.1 | KNOWN-SIMBAD-CONE<2as: 2MASS J19403902+4628155(*,0.1as) | no-hit |
| 2128199661460863872 | 294.04766 | 46.70952 | 9 | 2 | 0.1 | KNOWN-SIMBAD-CONE<2as: 2MASS J19361143+4642344(*,0.1as); UCAC4 684-068896(RG*,18.7as) | no-hit |
| 2128139600637877120 | 294.71232 | 46.61915 | 10 | 3 | 0.1 | KNOWN-SIMBAD-CONE<2as: 2MASS J19385094+4637091(*,0.1as); UCAC4 684-069411(*,21.5as); 2MASS J19384825+4637160(*,28.7as) | no-hit |
| 2128171452114982016 | 293.98527 | 46.47254 | 11 | 1 | 16.0 | neighbour>=2as: UCAC4 683-072345(*,16.0as) | no-hit |
| 2080477214683914368 | 294.94187 | 46.63262 | 12 | 1 | 8.2 | neighbour>=2as: 2MASS J19394529+4637547(*,8.2as) | no-hit |

## Measured
- Box cohort: 211 primary DR4 NSS systems (all solutions in tables.txt); 86 in actual footprint, 125 box-only.
- Footprint: 306 polygons over 17 F213 _0001 exposures, summed area 4.555 deg2 (planar, cos(dec) applied).
- Roman targeted cells: 2144 (exp, detector, filter) _0001 cells; 77 detected, 9 in-footprint undetected (2.5 arcsec, S/N>=5).
- Controls: REAL: 77/86 detected, 86 in footprint; DEC+60as: 0/86 detected, 84 in footprint; DEC-60as: 0/86 detected, 82 in footprint; RA+60as: 0/86 detected, 84 in footprint. S3 box-only cohort n=125 matched_in_downloaded_cells=0 (edge spillover check; disposition unchanged)
- Planted: P1 planted positions: 20/20 IN-FOOTPRINT+ROMAN-DETECTED (required >=19/20) P2 magnitude planting: 70/70 recover +0.50mag within 0.05 (required >=90% of n>=3 systems)
- Skydex program check (match.py --program 1007): skydex commit: 51d3e7915fcb47ef8aa18fd69fcd89dbcec514dc 2026-12-14T00:28:39Z

## Inferred
- The detected fraction among in-footprint NSS systems is a coverage/brightness statement about this one-night targeted census, read against the shifted-position counts — not a binary-confirmation rate. A non-detection means no targeted-cell row within 2.5 arcsec on 2026-11-14/15; it says nothing about the DR4 orbit.
- No period, eccentricity or multiplicity conclusion is drawn from Roman data, and DR4 completeness in this box is not assessed.

## Confidence
Dispositions rest on (a) canary-gated TAP queries logged in tables.txt, (b) parsed s_region polygons from the _0001 _wcs files, and (c) targeted catalogue matches with achieved separations tabled per system. The main judgements are the frozen ones in RULES.md (2.5 arcsec radius from muse_1007brightflux; _0001-only census; primary-solution priority in Amendment A1); each is stated where it bites.

## Left out
- Other DR4 NSS tables (nss_two_body_orbit_supp, nss_multiple_orbits, nss_masses, nss_multiplicity, nss_resolved_pair, acceleration/non-linear/variability-induced-motion tables): not queried; scope is the main two-body-orbit table only (Amendment A1).
- NSS systems in the box with Gaia G>=18: outside the cohort (Amendment A3; the all-magnitude TAP box query failed after 8 attempts under server load, logged in tables.txt, so the G<18 parent was used). Any G>=18 NSS system in the footprint is therefore not dispositioned here; this is a stated coverage limit, not a non-detection.
- _0002–_0004 subpixel exposures: not used (near-duplicates, sibling census); a system whose only detection would be in those exposures could be missed — bounded by the shifted controls and stated here.
- Pixel vetting / L2 stamps: not run. No new Roman object is claimed, so stamps would confirm only that a catalogued star is on pixels; the latent/persistence test is likewise not a gate (subjects are catalogued multi-filter Gaia sources, not faint single-date claims).
- NED: not queried (SIMBAD only, per brief). Orbital refitting, radial-velocity or epoch-astrometry checks: not done.
- progress-muse.md and PLAN_BACKGROUND.md: not present on this host (checked 2026-12-13); dedup is by program+observable plus Skydex cones, and against sibling muse_1026nss (program 1026, single exposure) structurally by disjoint footprints (see RULES.md Amendment A1).

## Open questions
- If later Roman programs revisit these pointings at other epochs, the same frozen disposition can be extended to a multi-epoch characterization; orbital testing would still need the DR4 epoch astrometry/spectroscopy, not Roman photometry alone.
- Whether the _supp / multiple-orbits tables add systems in this footprint is a stated scope question for a follow-up, not assessed here.

## Reproduce
Code and rules are staged under findings/code/roman-1007-gaia-dr4-nss-orbital-disposition/ (run_all.sh lists the commands in order, 1 worker, load-gated: wait while 1-min load >=40, never start at >=48). Inputs: Roman program-1007 L2 _wcs and targeted L4 catalogues from the STScI public bucket, Gaia DR4 via ESA TAP, SIMBAD Harvard TAP, Skydex index. Python 3.12 with numpy, pandas, scipy, matplotlib, pyarrow and asdf. Raw catalogues are downloaded one at a time and deleted after slimming; tables.txt carries every resulting table.

## Corrections
None yet.
