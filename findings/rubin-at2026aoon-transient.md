---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aoon-transient
name: Rubin LSSTCam AT 2026aoon
short_description: WIS-TNS AT 2026aoon (Other, g,i,r,z, 28 dets, 49.03 d, peak 22.371 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aoon (Report No. 338194, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171145616599548586). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 28 epochs across g,i,r,z-LSST over 49.03 d (first 2026-10-31 04:26:35 UTC at r=22.629 AB; peak
  i=22.37 AB, flux ratio 2.04x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 58.595099 -47.674889
  cutouts:
  - src: findings/assets/rubin-at2026aoon-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aoon
coords:
  ra_deg: 58.595099
  dec_deg: -47.674889
  epoch_mjd: 61344.1851
identifiers:
- AT 2026aoon
- TNS Report 338194
- LSST-AP-DO-171145616599548586
- ICRS 58.595099 -47.674889
summary_rows:
- label: WIS-TNS
  value: AT 2026aoon (Report No. 338194)
  dim: 'Category: Other · Filed 2026-12-19 UTC · First r=22.629 AB'
- label: Rubin/LSST
  value: 28 clean dets · g,i,r,z · 49.03 d
  dim: Peak i=22.37 AB (4088 nJy) · ratio 2.04x
- label: First epoch
  value: 2026-10-31 04:26:35 UTC
  dim: MJD 61344.1851 · internal LSST-AP-DO-171145616599548586
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aoon (Other) · 28 LSST g,i,r,z dets · 49.03 d · peak 22.37 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61344.19
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=7)
      color: '#16a34a'
      style: points
      points:
      - - 4.9041
        - 2839.67
        - 244.91
      - - 11.0563
        - 2430.3
        - 109.1
      - - 13.0419
        - 3053.58
        - 157.99
      - - 27.0831
        - 2646.53
        - 384.32
      - - 27.0833
        - 2006.87
        - 383.11
      - - 28.9652
        - 2836.42
        - 158.25
      - - 44.9682
        - 2206.19
        - 140.97
    - label: LSST i-band (n=8)
      color: '#db2777'
      style: points
      points:
      - - 5.0433
        - 4087.57
        - 321.14
      - - 9.033
        - 3460.39
        - 241.78
      - - 11.0524
        - 3481.54
        - 224.07
      - - 27.0806
        - 3200.22
        - 350.18
      - - 27.0809
        - 3288.17
        - 352.54
      - - 30.9779
        - 3123.06
        - 212.84
      - - 39.1381
        - 2854.69
        - 226.12
      - - 49.0272
        - 2744.39
        - 189.34
    - label: LSST r-band (n=8)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 3223.69
        - 170.03
      - - 4.9279
        - 2933.13
        - 305.19
      - - 5.0083
        - 3546.76
        - 255.01
      - - 5.0087
        - 3394.06
        - 243.35
      - - 6.0389
        - 3234.64
        - 160.47
      - - 8.1413
        - 3283.8
        - 164.98
      - - 14.0199
        - 3123.4
        - 155.46
      - - 44.1384
        - 2681.27
        - 246.4
    - label: LSST z-band (n=5)
      color: '#2563eb'
      style: points
      points:
      - - 0.0024
        - 3421.35
        - 382.0
      - - 6.0448
        - 3122.48
        - 351.65
      - - 8.1474
        - 2594.78
        - 442.88
      - - 14.026
        - 2761.46
        - 430.25
      - - 46.8669
        - 2855.24
        - 288.97
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aoon-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (28 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aoon (Report No. 338194).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aoon (Report No. 338194); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aoon; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aoon` (Report No. `338194`, https://www.wis-tns.org/object/2026aoon), filed `2026-12-19` UTC as `Other` at J2000 `RA = 58.595099`, `Dec = -47.674889` (`LSST-AP-DO-171145616599548586`).
- **Rubin/LSST Light Curve:** `28` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r,z` spanning `49.03 d` from `2026-10-31 04:26:35` UTC (`r = 22.629 AB`) with peak `i = 22.37 AB` (`4087.6 nJy`, flux ratio `2.04x`). Full table in `findings/code/rubin-at2026aoon-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aoon-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
