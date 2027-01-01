---
superseded_by: roman-wfi-25-vetted-tns-transients
id: roman-at2026aobt-transient
name: Roman WFI AT 2026aobt
short_description: WIS-TNS AT 2026aobt (Other, F087,F106,F129,F146,F158,F184, 10 dets, 66.52 d, peak 21.94
  AB) from Roman WFI
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aobt (Report No. 337800), submitted
  as other transient (Other) from Roman WFI public data. Photometry (WIS-TNS public photometry): 10 detections
  across F087,F106,F129,F146,F158,F184 over 66.52 d (discovery 2026-10-01 07:49:32 UTC at F184=23.483
  AB; peak F146=21.94 AB, flux ratio 15.49x). Unclassified pending spectroscopy. Note: Crisp 6-band varying/fading
  point source across Oct–Dec 2026 on multiple detectors/roll angles (0/747 persistence). Persistent core.'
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 264.636087 +73.132831
  cutouts:
  - src: findings/assets/roman-at2026aobt-transient/dr10_cutout.jpg
    label: Archival cutout (15" FOV) · AT 2026aobt
coords:
  ra_deg: 264.636087
  dec_deg: 73.132831
  epoch_mjd: 61314.3261
identifiers:
- AT 2026aobt
- TNS Report 337800
- Roman J173832.66+730758.2
- ICRS 264.636087 +73.132831
summary_rows:
- label: WIS-TNS
  value: AT 2026aobt (Report No. 337800)
  dim: 'Category: Other · Filed 2026-12-18 UTC · First F184=23.483 AB'
- label: Roman WFI
  value: 10 dets · F087,F106,F129,F146,F158,F184 · 66.52 d
  dim: Peak F146=21.94 AB (6082 nJy) · ratio 15.49x
- label: First epoch
  value: 2026-10-01 07:49:32 UTC
  dim: MJD 61314.3261 · internal Roman J173832.66+730758.2
- label: Source
  value: WIS-TNS public photometry
  dim: Registered on WIS-TNS prior to SkyDex entry; pending spectroscopy
viewer_data:
  export_pill: AT 2026aobt (Other) · 10 F087,F106,F129,F146,F158,F184 dets · 66.52 d · peak 21.94 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61314.33
    y_label: Flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: F087-band (n=2)
      color: '#0d9488'
      style: points
      points:
      - - 12.8704
        - 598.72
        - 11.58
      - - 66.5213
        - 392.67
        - 12.66
    - label: F106-band (n=2)
      color: '#16a34a'
      style: points
      points:
      - - 9.1891
        - 1776.75
        - 32.73
      - - 60.7952
        - 1141.9
        - 21.04
    - label: F129-band (n=2)
      color: '#ca8a04'
      style: points
      points:
      - - 5.6966
        - 2218.33
        - 40.86
      - - 60.8559
        - 1636.92
        - 30.15
    - label: F146-band (n=1)
      color: '#9333ea'
      style: points
      points:
      - - 4.2565
        - 6081.72
        - 112.03
    - label: F158-band (n=2)
      color: '#ea580c'
      style: points
      points:
      - - 0.0441
        - 2253.34
        - 41.51
      - - 35.9019
        - 2589.56
        - 47.7
    - label: F184-band (n=1)
      color: '#db2777'
      style: points
      points:
      - - 0.0
        - 1468.34
        - 27.05
reproduce:
  command: null
  files:
  - path: findings/code/roman-at2026aobt-transient/photometry.csv
    label: Photometry table from WIS-TNS public photometry (10 rows)
  data_inputs: Nancy Grace Roman Space Telescope / WFI (public archive); WIS-TNS object record AT 2026aobt;
    archival host cutout.
credit:
  observed_by: Nancy Grace Roman Space Telescope / Wide Field Instrument (public commissioning/survey
    data).
  measured_by: '@pmcao (UIUC).'
  found_by: '@pmcao.'
data:
  survey: Nancy Grace Roman Space Telescope / WFI (public archive)
  release: Public Level 2 calibrated imaging
  usage_rules: Public data; WIS-TNS object AT 2026aobt (Report No. 337800).
known_check:
  date: '2026-12-18'
  sources:
  - 'WIS-TNS: Registered as AT 2026aobt (Report No. 337800) on 2026-12-18 UTC.'
  - 'SkyDex dedup: Verified absent from macrogrants/skydex main by both TNS designation and 15 arcsec
    coordinate match prior to PR submission.'
  result: Unclaimed prior to AT 2026aobt; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aobt` (Report No. `337800`), https://www.wis-tns.org/object/2026aobt, filed `2026-12-18` UTC as `Other` at J2000 `RA = 264.636087`, `Dec = +73.132831` (`Roman J173832.66+730758.2`).
- **Photometry (WIS-TNS public photometry):** `10` detections across `F087,F106,F129,F146,F158,F184` spanning `66.52 d` from `2026-10-01 07:49:32` UTC (`F184 = 23.483 AB`) with peak `F146 = 21.94 AB` (`6081.7 nJy`, flux ratio `15.49x`). Full table in `findings/code/roman-at2026aobt-transient/photometry.csv`.
- **Host Cutout:** Archival host cutout (`15"` FOV, `findings/assets/roman-at2026aobt-transient/dr10_cutout.jpg`).
- **Caveats:** No spectroscopic classification or host redshift yet.
