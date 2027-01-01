---
superseded_by: roman-wfi-25-vetted-tns-transients
id: roman-at2026aoci-transient
name: Roman WFI AT 2026aoci
short_description: WIS-TNS AT 2026aoci (Other, F129,F158, 2 dets, 5.86 d, peak 25.658 AB) from Roman WFI
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aoci (Report No. 337819), submitted
  as other transient (Other) from Roman WFI public data. Photometry (WIS-TNS public photometry): 2 detections
  across F129,F158 over 5.86 d (discovery 2026-12-01 04:04:22 UTC at F129=25.769 AB; peak F158=25.66 AB,
  flux ratio 1.11x). Unclassified pending spectroscopy. Note: Clean 2-band rising PSF (F129/F158) across
  nine detectors and 1,580-px dither (0/302 persistence). In AstroNote 2026-393.'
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 264.413891 +72.944429
  cutouts:
  - src: findings/assets/roman-at2026aoci-transient/dr10_cutout.jpg
    label: Archival cutout (15" FOV) · AT 2026aoci
coords:
  ra_deg: 264.413891
  dec_deg: 72.944429
  epoch_mjd: 61375.1697
identifiers:
- AT 2026aoci
- TNS Report 337819
- Roman J173739.33+725639.9
- ICRS 264.413891 +72.944429
summary_rows:
- label: WIS-TNS
  value: AT 2026aoci (Report No. 337819)
  dim: 'Category: Other · Filed 2026-12-18 UTC · First F129=25.769 AB'
- label: Roman WFI
  value: 2 dets · F129,F158 · 5.86 d
  dim: Peak F158=25.66 AB (198 nJy) · ratio 1.11x
- label: First epoch
  value: 2026-12-01 04:04:22 UTC
  dim: MJD 61375.1697 · internal Roman J173739.33+725639.9
- label: Source
  value: WIS-TNS public photometry
  dim: Registered on WIS-TNS prior to SkyDex entry; pending spectroscopy
viewer_data:
  export_pill: AT 2026aoci (Other) · 2 F129,F158 dets · 5.86 d · peak 25.66 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61375.17
    y_label: Flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: F129-band (n=1)
      color: '#ca8a04'
      style: points
      points:
      - - 0.0
        - 178.82
        - 16.14
    - label: F158-band (n=1)
      color: '#ea580c'
      style: points
      points:
      - - 5.8613
        - 198.07
        - 15.32
reproduce:
  command: null
  files:
  - path: findings/code/roman-at2026aoci-transient/photometry.csv
    label: Photometry table from WIS-TNS public photometry (2 rows)
  data_inputs: Nancy Grace Roman Space Telescope / WFI (public archive); WIS-TNS object record AT 2026aoci;
    archival host cutout.
credit:
  observed_by: Nancy Grace Roman Space Telescope / Wide Field Instrument (public commissioning/survey
    data).
  measured_by: '@pmcao (UIUC).'
  found_by: '@pmcao.'
data:
  survey: Nancy Grace Roman Space Telescope / WFI (public archive)
  release: Public Level 2 calibrated imaging
  usage_rules: Public data; WIS-TNS object AT 2026aoci (Report No. 337819).
known_check:
  date: '2026-12-18'
  sources:
  - 'WIS-TNS: Registered as AT 2026aoci (Report No. 337819) on 2026-12-18 UTC.'
  - 'SkyDex dedup: Verified absent from macrogrants/skydex main by both TNS designation and 15 arcsec
    coordinate match prior to PR submission.'
  result: Unclaimed prior to AT 2026aoci; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aoci` (Report No. `337819`), https://www.wis-tns.org/object/2026aoci, filed `2026-12-18` UTC as `Other` at J2000 `RA = 264.413891`, `Dec = +72.944429` (`Roman J173739.33+725639.9`).
- **Photometry (WIS-TNS public photometry):** `2` detections across `F129,F158` spanning `5.86 d` from `2026-12-01 04:04:22` UTC (`F129 = 25.769 AB`) with peak `F158 = 25.66 AB` (`198.1 nJy`, flux ratio `1.11x`). Full table in `findings/code/roman-at2026aoci-transient/photometry.csv`.
- **Host Cutout:** Archival host cutout (`15"` FOV, `findings/assets/roman-at2026aoci-transient/dr10_cutout.jpg`).
- **Caveats:** No spectroscopic classification or host redshift yet.
