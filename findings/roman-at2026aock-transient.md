---
superseded_by: roman-wfi-25-vetted-tns-transients
id: roman-at2026aock-transient
name: Roman WFI AT 2026aock
short_description: WIS-TNS AT 2026aock (Other, F062,F158, 6 dets, 44.68 d, peak 21.987 AB) from Roman
  WFI
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aock (Report No. 337821), submitted
  as other transient (Other) from Roman WFI public data. Photometry (WIS-TNS public photometry): 6 detections
  across F062,F158 over 44.68 d (discovery 2026-10-24 10:44:16 UTC at F062=22.136 AB; peak F062=21.99
  AB, flux ratio 6.29x). Unclassified pending spectroscopy. Note: 43.2σ F062 decline on WFI08 (0/6 persistence),
  independently co-detected by Rubin LSSTCam (`OID 171202835237044249`, 15 alerts over 25 d).'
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 149.882914 +2.379343
  cutouts:
  - src: findings/assets/roman-at2026aock-transient/dr10_cutout.jpg
    label: Archival cutout (15" FOV) · AT 2026aock
coords:
  ra_deg: 149.882914
  dec_deg: 2.379343
  epoch_mjd: 61337.4474
identifiers:
- AT 2026aock
- TNS Report 337821
- Roman J095931.90+022245.6
- ICRS 149.882914 +2.379343
summary_rows:
- label: WIS-TNS
  value: AT 2026aock (Report No. 337821)
  dim: 'Category: Other · Filed 2026-12-18 UTC · First F062=22.136 AB'
- label: Roman WFI
  value: 6 dets · F062,F158 · 44.68 d
  dim: Peak F062=21.99 AB (5824 nJy) · ratio 6.29x
- label: First epoch
  value: 2026-10-24 10:44:16 UTC
  dim: MJD 61337.4474 · internal Roman J095931.90+022245.6
- label: Source
  value: WIS-TNS public photometry
  dim: Registered on WIS-TNS prior to SkyDex entry; pending spectroscopy
viewer_data:
  export_pill: AT 2026aock (Other) · 6 F062,F158 dets · 44.68 d · peak 21.99 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61337.45
    y_label: Flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: F062-band (n=3)
      color: '#2563eb'
      style: points
      points:
      - - 0.0
        - 5077.22
        - 112.23
      - - 18.5906
        - 5824.07
        - 107.29
      - - 44.6692
        - 1349.04
        - 80.77
    - label: F158-band (n=3)
      color: '#ea580c'
      style: points
      points:
      - - 0.0166
        - 1400.96
        - 116.13
      - - 18.6111
        - 1156.71
        - 67.12
      - - 44.6847
        - 926.46
        - 88.75
reproduce:
  command: null
  files:
  - path: findings/code/roman-at2026aock-transient/photometry.csv
    label: Photometry table from WIS-TNS public photometry (6 rows)
  data_inputs: Nancy Grace Roman Space Telescope / WFI (public archive); WIS-TNS object record AT 2026aock;
    archival host cutout.
credit:
  observed_by: Nancy Grace Roman Space Telescope / Wide Field Instrument (public commissioning/survey
    data).
  measured_by: '@pmcao (UIUC).'
  found_by: '@pmcao.'
data:
  survey: Nancy Grace Roman Space Telescope / WFI (public archive)
  release: Public Level 2 calibrated imaging
  usage_rules: Public data; WIS-TNS object AT 2026aock (Report No. 337821).
known_check:
  date: '2026-12-18'
  sources:
  - 'WIS-TNS: Registered as AT 2026aock (Report No. 337821) on 2026-12-18 UTC.'
  - 'SkyDex dedup: Verified absent from macrogrants/skydex main by both TNS designation and 15 arcsec
    coordinate match prior to PR submission.'
  result: Unclaimed prior to AT 2026aock; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aock` (Report No. `337821`), https://www.wis-tns.org/object/2026aock, filed `2026-12-18` UTC as `Other` at J2000 `RA = 149.882914`, `Dec = +2.379343` (`Roman J095931.90+022245.6`).
- **Photometry (WIS-TNS public photometry):** `6` detections across `F062,F158` spanning `44.68 d` from `2026-10-24 10:44:16` UTC (`F062 = 22.136 AB`) with peak `F062 = 21.99 AB` (`5824.1 nJy`, flux ratio `6.29x`). Full table in `findings/code/roman-at2026aock-transient/photometry.csv`.
- **Host Cutout:** Archival host cutout (`15"` FOV, `findings/assets/roman-at2026aock-transient/dr10_cutout.jpg`).
- **Caveats:** No spectroscopic classification or host redshift yet.
