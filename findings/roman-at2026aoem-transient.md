---
superseded_by: roman-wfi-25-vetted-tns-transients
id: roman-at2026aoem-transient
name: Roman WFI AT 2026aoem
short_description: WIS-TNS AT 2026aoem (Other, F062,F087,F106, 3 dets, 0.11 d, peak 24.645 AB) from Roman
  WFI
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aoem (Report No. 337885), submitted
  as other transient (Other) from Roman WFI public data. Photometry (WIS-TNS public photometry): 3 detections
  across F062,F087,F106 over 0.11 d (discovery 2026-10-11 17:24:15 UTC at F062=24.645 AB; peak F062=24.64
  AB, flux ratio 3.08x). Unclassified pending spectroscopy. Note: Bluer-when-brighter brightening (F062/F087/F106)
  between Sep 29 and Oct 11 (0/96 persistence); rises above WFI18→17 galaxy controls at `+3.01σ` (F062)
  and `+2.33σ` (F087).'
claim_type: new discovery
status: candidate
kind: transient-candidate
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-19'
viewer: data-plot
images:
  crosshair: true
  fov_arcsec: 15.0
  scale_label: 3" (40 pixels)
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 59.307300 -49.570550
  cutouts:
  - src: findings/assets/roman-at2026aoem-transient/dr10_cutout.jpg
    label: Archival cutout (15" FOV) · AT 2026aoem
coords:
  ra_deg: 59.3073
  dec_deg: -49.57055
  epoch_mjd: 61324.7252
identifiers:
- AT 2026aoem
- TNS Report 337885
- Roman J035713.75-493414.0
- ICRS 59.307300 -49.570550
summary_rows:
- label: WIS-TNS
  value: AT 2026aoem (Report No. 337885)
  dim: 'Category: Other · Filed 2026-12-19 UTC · First F062=24.645 AB'
- label: Roman WFI
  value: 3 dets · F062,F087,F106 · 0.11 d
  dim: Peak F062=24.64 AB (504 nJy) · ratio 3.08x
- label: First epoch
  value: 2026-10-11 17:24:15 UTC
  dim: MJD 61324.7252 · internal Roman J035713.75-493414.0
- label: Source
  value: WIS-TNS public photometry
  dim: Registered on WIS-TNS prior to SkyDex entry; pending spectroscopy
viewer_data:
  export_pill: AT 2026aoem (Other) · 3 F062,F087,F106 dets · 0.11 d · peak 24.64 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61324.73
    y_label: Flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: F062-band (n=1)
      color: '#2563eb'
      style: points
      points:
      - - 0.0
        - 503.53
        - 31.54
    - label: F087-band (n=1)
      color: '#0d9488'
      style: points
      points:
      - - 0.1075
        - 338.86
        - 29.96
    - label: F106-band (n=1)
      color: '#16a34a'
      style: points
      points:
      - - 0.0079
        - 163.54
        - 31.48
reproduce:
  command: null
  files:
  - path: findings/code/roman-at2026aoem-transient/photometry.csv
    label: Photometry table from WIS-TNS public photometry (3 rows)
  data_inputs: Nancy Grace Roman Space Telescope / WFI (public archive); WIS-TNS object record AT 2026aoem;
    archival host cutout.
credit:
  observed_by: Nancy Grace Roman Space Telescope / Wide Field Instrument (public commissioning/survey
    data).
  measured_by: '@pmcao (UIUC).'
  found_by: '@pmcao.'
data:
  survey: Nancy Grace Roman Space Telescope / WFI (public archive)
  release: Public Level 2 calibrated imaging
  usage_rules: Public data; WIS-TNS object AT 2026aoem (Report No. 337885).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered as AT 2026aoem (Report No. 337885) on 2026-12-19 UTC.'
  - 'SkyDex dedup: Verified absent from macrogrants/skydex main by both TNS designation and 15 arcsec
    coordinate match prior to PR submission.'
  result: Unclaimed prior to AT 2026aoem; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aoem` (Report No. `337885`), https://www.wis-tns.org/object/2026aoem, filed `2026-12-19` UTC as `Other` at J2000 `RA = 59.307300`, `Dec = -49.570550` (`Roman J035713.75-493414.0`).
- **Photometry (WIS-TNS public photometry):** `3` detections across `F062,F087,F106` spanning `0.11 d` from `2026-10-11 17:24:15` UTC (`F062 = 24.645 AB`) with peak `F062 = 24.64 AB` (`503.5 nJy`, flux ratio `3.08x`). Full table in `findings/code/roman-at2026aoem-transient/photometry.csv`.
- **Host Cutout:** Archival host cutout (`15"` FOV, `findings/assets/roman-at2026aoem-transient/dr10_cutout.jpg`).
- **Caveats:** No spectroscopic classification or host redshift yet.
