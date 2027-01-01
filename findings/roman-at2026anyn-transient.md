---
superseded_by: roman-wfi-25-vetted-tns-transients
id: roman-at2026anyn-transient
name: Roman WFI AT 2026anyn
short_description: WIS-TNS AT 2026anyn (Other, F087,F106,F129,F158, 4 dets, 5.87 d, peak 25.823 AB) from
  Roman WFI
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026anyn (Report No. 337601), submitted
  as other transient (Other) from Roman WFI public data. Photometry (WIS-TNS public photometry): 4 detections
  across F087,F106,F129,F158 over 5.87 d (discovery 2026-12-01 03:31:40 UTC at F106=26.310 AB; peak F087=25.82
  AB, flux ratio 1.92x). Unclassified pending spectroscopy. Note: Emerging December source across F087–F158
  on four detectors after an empty Oct–Nov baseline.'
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 263.022108 +72.981823
  cutouts:
  - src: findings/assets/roman-at2026anyn-transient/dr10_cutout.jpg
    label: Archival cutout (15" FOV) · AT 2026anyn
coords:
  ra_deg: 263.022108
  dec_deg: 72.981823
  epoch_mjd: 61375.147
identifiers:
- AT 2026anyn
- TNS Report 337601
- Roman J173205.31+725854.6
- ICRS 263.022108 +72.981823
summary_rows:
- label: WIS-TNS
  value: AT 2026anyn (Report No. 337601)
  dim: 'Category: Other · Filed 2026-12-18 UTC · First F106=26.310 AB'
- label: Roman WFI
  value: 4 dets · F087,F106,F129,F158 · 5.87 d
  dim: Peak F087=25.82 AB (170 nJy) · ratio 1.92x
- label: First epoch
  value: 2026-12-01 03:31:40 UTC
  dim: MJD 61375.1470 · internal Roman J173205.31+725854.6
- label: Source
  value: WIS-TNS public photometry
  dim: Registered on WIS-TNS prior to SkyDex entry; pending spectroscopy
viewer_data:
  export_pill: AT 2026anyn (Other) · 4 F087,F106,F129,F158 dets · 5.87 d · peak 25.82 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61375.15
    y_label: Flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: F087-band (n=1)
      color: '#0d9488'
      style: points
      points:
      - - 5.691
        - 170.19
        - 11.16
    - label: F106-band (n=1)
      color: '#16a34a'
      style: points
      points:
      - - 0.0
        - 108.68
        - 11.8
    - label: F129-band (n=1)
      color: '#ca8a04'
      style: points
      points:
      - - 0.02
        - 88.78
        - 10.24
    - label: F158-band (n=1)
      color: '#ea580c'
      style: points
      points:
      - - 5.867
        - 141.18
        - 14.55
reproduce:
  command: null
  files:
  - path: findings/code/roman-at2026anyn-transient/photometry.csv
    label: Photometry table from WIS-TNS public photometry (4 rows)
  data_inputs: Nancy Grace Roman Space Telescope / WFI (public archive); WIS-TNS object record AT 2026anyn;
    archival host cutout.
credit:
  observed_by: Nancy Grace Roman Space Telescope / Wide Field Instrument (public commissioning/survey
    data).
  measured_by: '@pmcao (UIUC).'
  found_by: '@pmcao.'
data:
  survey: Nancy Grace Roman Space Telescope / WFI (public archive)
  release: Public Level 2 calibrated imaging
  usage_rules: Public data; WIS-TNS object AT 2026anyn (Report No. 337601).
known_check:
  date: '2026-12-18'
  sources:
  - 'WIS-TNS: Registered as AT 2026anyn (Report No. 337601) on 2026-12-18 UTC.'
  - 'SkyDex dedup: Verified absent from macrogrants/skydex main by both TNS designation and 15 arcsec
    coordinate match prior to PR submission.'
  result: Unclaimed prior to AT 2026anyn; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026anyn` (Report No. `337601`), https://www.wis-tns.org/object/2026anyn, filed `2026-12-18` UTC as `Other` at J2000 `RA = 263.022108`, `Dec = +72.981823` (`Roman J173205.31+725854.6`).
- **Photometry (WIS-TNS public photometry):** `4` detections across `F087,F106,F129,F158` spanning `5.87 d` from `2026-12-01 03:31:40` UTC (`F106 = 26.310 AB`) with peak `F087 = 25.82 AB` (`170.2 nJy`, flux ratio `1.92x`). Full table in `findings/code/roman-at2026anyn-transient/photometry.csv`.
- **Host Cutout:** Archival host cutout (`15"` FOV, `findings/assets/roman-at2026anyn-transient/dr10_cutout.jpg`).
- **Caveats:** No spectroscopic classification or host redshift yet.
