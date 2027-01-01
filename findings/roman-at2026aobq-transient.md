---
superseded_by: roman-wfi-25-vetted-tns-transients
id: roman-at2026aobq-transient
name: Roman WFI AT 2026aobq
short_description: WIS-TNS AT 2026aobq (Other, F158, 2 dets, 5.73 d, peak 25.798 AB) from Roman WFI
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aobq (Report No. 337797), submitted
  as other transient (Other) from Roman WFI public data. Photometry (WIS-TNS public photometry): 2 detections
  across F158 over 5.73 d (discovery 2026-12-01 07:22:04 UTC at F158=26.379 AB; peak F158=25.80 AB, flux
  ratio 1.71x). Unclassified pending spectroscopy. Note: Emerging F158/F087 point source rising from blank
  Oct–Nov sky across WFI01 and WFI03 (0/755 persistence). In AstroNote 2026-393.'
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 264.343789 +73.128312
  cutouts:
  - src: findings/assets/roman-at2026aobq-transient/dr10_cutout.jpg
    label: Archival cutout (15" FOV) · AT 2026aobq
coords:
  ra_deg: 264.343789
  dec_deg: 73.128312
  epoch_mjd: 61375.307
identifiers:
- AT 2026aobq
- TNS Report 337797
- Roman J173722.51+730741.9
- ICRS 264.343789 +73.128312
summary_rows:
- label: WIS-TNS
  value: AT 2026aobq (Report No. 337797)
  dim: 'Category: Other · Filed 2026-12-18 UTC · First F158=26.379 AB'
- label: Roman WFI
  value: 2 dets · F158 · 5.73 d
  dim: Peak F158=25.80 AB (174 nJy) · ratio 1.71x
- label: First epoch
  value: 2026-12-01 07:22:04 UTC
  dim: MJD 61375.3070 · internal Roman J173722.51+730741.9
- label: Source
  value: WIS-TNS public photometry
  dim: Registered on WIS-TNS prior to SkyDex entry; pending spectroscopy
viewer_data:
  export_pill: AT 2026aobq (Other) · 2 F158 dets · 5.73 d · peak 25.80 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61375.31
    y_label: Flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: F158-band (n=2)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 101.96
        - 16.43
      - - 5.7294
        - 174.11
        - 15.07
reproduce:
  command: null
  files:
  - path: findings/code/roman-at2026aobq-transient/photometry.csv
    label: Photometry table from WIS-TNS public photometry (2 rows)
  data_inputs: Nancy Grace Roman Space Telescope / WFI (public archive); WIS-TNS object record AT 2026aobq;
    archival host cutout.
credit:
  observed_by: Nancy Grace Roman Space Telescope / Wide Field Instrument (public commissioning/survey
    data).
  measured_by: '@pmcao (UIUC).'
  found_by: '@pmcao.'
data:
  survey: Nancy Grace Roman Space Telescope / WFI (public archive)
  release: Public Level 2 calibrated imaging
  usage_rules: Public data; WIS-TNS object AT 2026aobq (Report No. 337797).
known_check:
  date: '2026-12-18'
  sources:
  - 'WIS-TNS: Registered as AT 2026aobq (Report No. 337797) on 2026-12-18 UTC.'
  - 'SkyDex dedup: Verified absent from macrogrants/skydex main by both TNS designation and 15 arcsec
    coordinate match prior to PR submission.'
  result: Unclaimed prior to AT 2026aobq; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aobq` (Report No. `337797`), https://www.wis-tns.org/object/2026aobq, filed `2026-12-18` UTC as `Other` at J2000 `RA = 264.343789`, `Dec = +73.128312` (`Roman J173722.51+730741.9`).
- **Photometry (WIS-TNS public photometry):** `2` detections across `F158` spanning `5.73 d` from `2026-12-01 07:22:04` UTC (`F158 = 26.379 AB`) with peak `F158 = 25.80 AB` (`174.1 nJy`, flux ratio `1.71x`). Full table in `findings/code/roman-at2026aobq-transient/photometry.csv`.
- **Host Cutout:** Archival host cutout (`15"` FOV, `findings/assets/roman-at2026aobq-transient/dr10_cutout.jpg`).
- **Caveats:** No spectroscopic classification or host redshift yet.
