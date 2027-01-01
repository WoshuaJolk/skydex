---
superseded_by: roman-wfi-25-vetted-tns-transients
id: roman-at2026aobx-transient
name: Roman WFI AT 2026aobx
short_description: WIS-TNS AT 2026aobx (Other, F129,F158, 4 dets, 12.65 d, peak 24.73 AB) from Roman WFI
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aobx (Report No. 337805), submitted
  as other transient (Other) from Roman WFI public data. Photometry (WIS-TNS public photometry): 4 detections
  across F129,F158 over 12.65 d (discovery 2026-09-29 03:28:22 UTC at F129=25.326 AB; peak F129=24.73
  AB, flux ratio 1.73x). Unclassified pending spectroscopy. Note: Compact Roman HLTDS (1062) source brightening
  over 12.6 d across a 791-px WFI11 dither shift (`F129` 7.2σ excess, 0/96 persistence).'
claim_type: new discovery
status: candidate
kind: transient-candidate
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-18'
viewer: data-plot
images:
  crosshair: true
  fov_arcsec: 15.0
  scale_label: 3" (40 pixels)
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 59.115862 -49.343406
  cutouts:
  - src: findings/assets/roman-at2026aobx-transient/dr10_cutout.jpg
    label: Archival cutout (15" FOV) · AT 2026aobx
coords:
  ra_deg: 59.115862
  dec_deg: -49.343406
  epoch_mjd: 61312.1447
identifiers:
- AT 2026aobx
- TNS Report 337805
- Roman J035627.81-492036.3
- ICRS 59.115862 -49.343406
summary_rows:
- label: WIS-TNS
  value: AT 2026aobx (Report No. 337805)
  dim: 'Category: Other · Filed 2026-12-18 UTC · First F129=25.326 AB'
- label: Roman WFI
  value: 4 dets · F129,F158 · 12.65 d
  dim: Peak F129=24.73 AB (466 nJy) · ratio 1.73x
- label: First epoch
  value: 2026-09-29 03:28:22 UTC
  dim: MJD 61312.1447 · internal Roman J035627.81-492036.3
- label: Source
  value: WIS-TNS public photometry
  dim: Registered on WIS-TNS prior to SkyDex entry; pending spectroscopy
viewer_data:
  export_pill: AT 2026aobx (Other) · 4 F129,F158 dets · 12.65 d · peak 24.73 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61312.14
    y_label: Flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: F129-band (n=2)
      color: '#ca8a04'
      style: points
      points:
      - - 0.0
        - 268.92
        - 20.06
      - - 12.6122
        - 465.61
        - 18.44
    - label: F158-band (n=2)
      color: '#ea580c'
      style: points
      points:
      - - 0.039
        - 356.14
        - 20.34
      - - 12.6514
        - 417.66
        - 18.85
reproduce:
  command: null
  files:
  - path: findings/code/roman-at2026aobx-transient/photometry.csv
    label: Photometry table from WIS-TNS public photometry (4 rows)
  data_inputs: Nancy Grace Roman Space Telescope / WFI (public archive); WIS-TNS object record AT 2026aobx;
    archival host cutout.
credit:
  observed_by: Nancy Grace Roman Space Telescope / Wide Field Instrument (public commissioning/survey
    data).
  measured_by: '@pmcao (UIUC).'
  found_by: '@pmcao.'
data:
  survey: Nancy Grace Roman Space Telescope / WFI (public archive)
  release: Public Level 2 calibrated imaging
  usage_rules: Public data; WIS-TNS object AT 2026aobx (Report No. 337805).
known_check:
  date: '2026-12-18'
  sources:
  - 'WIS-TNS: Registered as AT 2026aobx (Report No. 337805) on 2026-12-18 UTC.'
  - 'SkyDex dedup: Verified absent from macrogrants/skydex main by both TNS designation and 15 arcsec
    coordinate match prior to PR submission.'
  result: Unclaimed prior to AT 2026aobx; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aobx` (Report No. `337805`), https://www.wis-tns.org/object/2026aobx, filed `2026-12-18` UTC as `Other` at J2000 `RA = 59.115862`, `Dec = -49.343406` (`Roman J035627.81-492036.3`).
- **Photometry (WIS-TNS public photometry):** `4` detections across `F129,F158` spanning `12.65 d` from `2026-09-29 03:28:22` UTC (`F129 = 25.326 AB`) with peak `F129 = 24.73 AB` (`465.6 nJy`, flux ratio `1.73x`). Full table in `findings/code/roman-at2026aobx-transient/photometry.csv`.
- **Host Cutout:** Archival host cutout (`15"` FOV, `findings/assets/roman-at2026aobx-transient/dr10_cutout.jpg`).
- **Caveats:** No spectroscopic classification or host redshift yet.
