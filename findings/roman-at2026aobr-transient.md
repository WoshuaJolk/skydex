---
superseded_by: roman-wfi-25-vetted-tns-transients
id: roman-at2026aobr-transient
name: Roman WFI AT 2026aobr
short_description: WIS-TNS AT 2026aobr (Other, F129,F158,F184, 9 dets, 58.33 d, peak 24.161 AB) from Roman
  WFI
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aobr (Report No. 337798), submitted
  as other transient (Other) from Roman WFI public data. Photometry (WIS-TNS public photometry): 9 detections
  across F129,F158,F184 over 58.33 d (discovery 2026-10-03 22:09:50 UTC at F129=24.230 AB; peak F184=24.16
  AB, flux ratio 1.54x). Unclassified pending spectroscopy. Note: Isolated PSF fading monotonically over
  59 d across F129, F158, and F184 on three detectors (0/96 persistence). No pre-Oct 3 baseline.'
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 262.436541 +73.227817
  cutouts:
  - src: findings/assets/roman-at2026aobr-transient/dr10_cutout.jpg
    label: Archival cutout (15" FOV) · AT 2026aobr
coords:
  ra_deg: 262.436541
  dec_deg: 73.227817
  epoch_mjd: 61316.9235
identifiers:
- AT 2026aobr
- TNS Report 337798
- Roman J172944.77+731340.1
- ICRS 262.436541 +73.227817
summary_rows:
- label: WIS-TNS
  value: AT 2026aobr (Report No. 337798)
  dim: 'Category: Other · Filed 2026-12-18 UTC · First F129=24.230 AB'
- label: Roman WFI
  value: 9 dets · F129,F158,F184 · 58.33 d
  dim: Peak F184=24.16 AB (786 nJy) · ratio 1.54x
- label: First epoch
  value: 2026-10-03 22:09:50 UTC
  dim: MJD 61316.9235 · internal Roman J172944.77+731340.1
- label: Source
  value: WIS-TNS public photometry
  dim: Registered on WIS-TNS prior to SkyDex entry; pending spectroscopy
viewer_data:
  export_pill: AT 2026aobr (Other) · 9 F129,F158,F184 dets · 58.33 d · peak 24.16 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61316.92
    y_label: Flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: F129-band (n=3)
      color: '#ca8a04'
      style: points
      points:
      - - 0.0
        - 737.95
        - 13.59
      - - 3.121
        - 707.34
        - 13.03
      - - 58.2418
        - 509.13
        - 11.72
    - label: F158-band (n=3)
      color: '#ea580c'
      style: points
      points:
      - - 1.7933
        - 721.15
        - 13.28
      - - 3.2239
        - 709.29
        - 13.07
      - - 33.3576
        - 622.91
        - 12.62
    - label: F184-band (n=3)
      color: '#db2777'
      style: points
      points:
      - - 0.0409
        - 786.37
        - 21.73
      - - 3.162
        - 729.84
        - 20.84
      - - 58.3271
        - 511.95
        - 19.33
reproduce:
  command: null
  files:
  - path: findings/code/roman-at2026aobr-transient/photometry.csv
    label: Photometry table from WIS-TNS public photometry (9 rows)
  data_inputs: Nancy Grace Roman Space Telescope / WFI (public archive); WIS-TNS object record AT 2026aobr;
    archival host cutout.
credit:
  observed_by: Nancy Grace Roman Space Telescope / Wide Field Instrument (public commissioning/survey
    data).
  measured_by: '@pmcao (UIUC).'
  found_by: '@pmcao.'
data:
  survey: Nancy Grace Roman Space Telescope / WFI (public archive)
  release: Public Level 2 calibrated imaging
  usage_rules: Public data; WIS-TNS object AT 2026aobr (Report No. 337798).
known_check:
  date: '2026-12-18'
  sources:
  - 'WIS-TNS: Registered as AT 2026aobr (Report No. 337798) on 2026-12-18 UTC.'
  - 'SkyDex dedup: Verified absent from macrogrants/skydex main by both TNS designation and 15 arcsec
    coordinate match prior to PR submission.'
  result: Unclaimed prior to AT 2026aobr; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aobr` (Report No. `337798`), https://www.wis-tns.org/object/2026aobr, filed `2026-12-18` UTC as `Other` at J2000 `RA = 262.436541`, `Dec = +73.227817` (`Roman J172944.77+731340.1`).
- **Photometry (WIS-TNS public photometry):** `9` detections across `F129,F158,F184` spanning `58.33 d` from `2026-10-03 22:09:50` UTC (`F129 = 24.230 AB`) with peak `F184 = 24.16 AB` (`786.4 nJy`, flux ratio `1.54x`). Full table in `findings/code/roman-at2026aobr-transient/photometry.csv`.
- **Host Cutout:** Archival host cutout (`15"` FOV, `findings/assets/roman-at2026aobr-transient/dr10_cutout.jpg`).
- **Caveats:** No spectroscopic classification or host redshift yet.
