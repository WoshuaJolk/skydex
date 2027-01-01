---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aool-transient
name: Rubin LSSTCam AT 2026aool
short_description: WIS-TNS AT 2026aool (PSN, i,r,z, 23 dets, 37.96 d, peak 22.703 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aool (Report No. 338192, submitted
  as possible supernova (PSN)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171185213382590497). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 23 epochs across i,r,z-LSST over 37.96 d (first 2026-11-09 05:46:16 UTC at i=23.055 AB; peak
  i=22.70 AB, flux ratio 2.11x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
  Swift LSXPS, or Astrogeo RFC matches prior to submission. Caveat: unclassified pending spectroscopy.'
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
  scale_label: 3" (40 DR10 pixels)
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 54.603331 -27.688944
  cutouts:
  - src: findings/assets/rubin-at2026aool-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aool
coords:
  ra_deg: 54.603331
  dec_deg: -27.688944
  epoch_mjd: 61353.2405
identifiers:
- AT 2026aool
- TNS Report 338192
- LSST-AP-DO-171185213382590497
- ICRS 54.603331 -27.688944
summary_rows:
- label: WIS-TNS
  value: AT 2026aool (Report No. 338192)
  dim: 'Category: PSN · Filed 2026-12-19 UTC · First i=23.055 AB'
- label: Rubin/LSST
  value: 23 clean dets · i,r,z · 37.96 d
  dim: Peak i=22.70 AB (3011 nJy) · ratio 2.11x
- label: First epoch
  value: 2026-11-09 05:46:16 UTC
  dim: MJD 61353.2405 · internal LSST-AP-DO-171185213382590497
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aool (PSN) · 23 LSST i,r,z dets · 37.96 d · peak 22.70 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61353.24
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=15)
      color: '#db2777'
      style: points
      points:
      - - 0.0
        - 2176.92
        - 229.93
      - - 0.0005
        - 2630.0
        - 245.15
      - - 1.9956
        - 2549.54
        - 234.17
      - - 1.996
        - 2655.3
        - 213.24
      - - 3.9959
        - 2836.51
        - 290.61
      - - 18.0241
        - 3011.09
        - 343.49
      - - 18.0243
        - 2432.39
        - 354.2
      - - 19.984
        - 2441.24
        - 203.04
      - - 19.9846
        - 2441.69
        - 197.86
      - - 27.9606
        - 2450.91
        - 198.52
      - - 27.961
        - 2409.02
        - 216.39
      - - 30.0657
        - 2500.6
        - 243.95
      - - 35.905
        - 2166.16
        - 244.82
      - - 35.9155
        - 1912.25
        - 244.59
      - - 37.9645
        - 2303.64
        - 222.6
    - label: LSST r-band (n=7)
      color: '#ea580c'
      style: points
      points:
      - - 3.044
        - 1633.15
        - 138.31
      - - 3.0444
        - 1649.3
        - 128.11
      - - 4.0221
        - 1786.38
        - 169.76
      - - 5.0273
        - 2251.11
        - 146.46
      - - 26.9838
        - 1425.03
        - 116.08
      - - 28.968
        - 1635.01
        - 173.6
      - - 28.9684
        - 1797.35
        - 153.86
    - label: LSST z-band (n=1)
      color: '#2563eb'
      style: points
      points:
      - - 26.9862
        - 2441.33
        - 290.05
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aool-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (23 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aool (Report No. 338192).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aool (Report No. 338192); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aool; classified as PSN pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aool` (Report No. `338192`, https://www.wis-tns.org/object/2026aool), filed `2026-12-19` UTC as `PSN` at J2000 `RA = 54.603331`, `Dec = -27.688944` (`LSST-AP-DO-171185213382590497`).
- **Rubin/LSST Light Curve:** `23` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,r,z` spanning `37.96 d` from `2026-11-09 05:46:16` UTC (`i = 23.055 AB`) with peak `i = 22.70 AB` (`3011.1 nJy`, flux ratio `2.11x`). Full table in `findings/code/rubin-at2026aool-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aool-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
