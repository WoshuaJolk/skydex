---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aoog-transient
name: Rubin LSSTCam AT 2026aoog
short_description: WIS-TNS AT 2026aoog (Other, g,i,r,z, 43 dets, 47.95 d, peak 22.191 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aoog (Report No. 338187, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141211835858996). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 43 epochs across g,i,r,z-LSST over 47.95 d (first 2026-10-30 02:38:55 UTC at g=22.553 AB; peak
  i=22.19 AB, flux ratio 3.92x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 10.077238 -44.543904
  cutouts:
  - src: findings/assets/rubin-at2026aoog-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aoog
coords:
  ra_deg: 10.077238
  dec_deg: -44.543904
  epoch_mjd: 61343.1104
identifiers:
- AT 2026aoog
- TNS Report 338187
- LSST-AP-DO-171141211835858996
- ICRS 10.077238 -44.543904
summary_rows:
- label: WIS-TNS
  value: AT 2026aoog (Report No. 338187)
  dim: 'Category: Other · Filed 2026-12-19 UTC · First g=22.553 AB'
- label: Rubin/LSST
  value: 43 clean dets · g,i,r,z · 47.95 d
  dim: Peak i=22.19 AB (4828 nJy) · ratio 3.92x
- label: First epoch
  value: 2026-10-30 02:38:55 UTC
  dim: MJD 61343.1104 · internal LSST-AP-DO-171141211835858996
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aoog (Other) · 43 LSST g,i,r,z dets · 47.95 d · peak 22.19 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.11
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=18)
      color: '#16a34a'
      style: points
      points:
      - - 0.0
        - 3458.87
        - 165.67
      - - 0.0002
        - 3539.34
        - 161.96
      - - 0.0005
        - 3446.06
        - 159.02
      - - 0.0007
        - 3190.68
        - 158.02
      - - 9.986
        - 3093.41
        - 143.34
      - - 9.9864
        - 3022.38
        - 144.23
      - - 11.9903
        - 2733.71
        - 143.57
      - - 11.9909
        - 2703.79
        - 146.89
      - - 14.0011
        - 2429.4
        - 100.29
      - - 14.0015
        - 2463.27
        - 100.43
      - - 29.9336
        - 1626.01
        - 120.18
      - - 29.9342
        - 1561.43
        - 120.11
      - - 31.9392
        - 1411.97
        - 97.49
      - - 31.9396
        - 1404.66
        - 85.19
      - - 37.9671
        - 1341.07
        - 85.98
      - - 37.9676
        - 1231.85
        - 88.23
      - - 47.9508
        - 1343.14
        - 130.53
      - - 47.9512
        - 1340.97
        - 131.86
    - label: LSST i-band (n=14)
      color: '#db2777'
      style: points
      points:
      - - 9.9884
        - 3297.2
        - 252.5
      - - 9.9888
        - 3537.82
        - 254.79
      - - 11.9877
        - 4014.71
        - 313.56
      - - 14.0034
        - 3284.93
        - 206.56
      - - 14.0038
        - 3313.58
        - 208.3
      - - 28.137
        - 3546.84
        - 573.93
      - - 28.1375
        - 4828.03
        - 580.04
      - - 29.931
        - 3493.7
        - 216.96
      - - 29.9316
        - 3640.13
        - 234.12
      - - 31.9415
        - 3523.02
        - 153.21
      - - 31.9419
        - 3362.29
        - 142.48
      - - 37.9597
        - 3417.01
        - 143.33
      - - 37.9601
        - 3565.92
        - 147.92
      - - 47.9532
        - 4069.1
        - 174.93
    - label: LSST r-band (n=9)
      color: '#ea580c'
      style: points
      points:
      - - 0.9964
        - 3381.79
        - 173.25
      - - 0.9969
        - 3181.86
        - 179.07
      - - 6.9836
        - 3097.86
        - 124.05
      - - 6.984
        - 2811.58
        - 125.88
      - - 12.978
        - 2950.01
        - 154.93
      - - 12.9785
        - 3097.56
        - 157.16
      - - 28.9478
        - 2915.86
        - 163.36
      - - 28.9482
        - 3054.44
        - 161.81
      - - 30.9626
        - 3286.77
        - 384.82
    - label: LSST z-band (n=2)
      color: '#2563eb'
      style: points
      points:
      - - 6.9896
        - 2373.49
        - 300.04
      - - 47.9256
        - 3865.83
        - 318.57
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aoog-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (43 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aoog (Report No. 338187).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aoog (Report No. 338187); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aoog; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aoog` (Report No. `338187`, https://www.wis-tns.org/object/2026aoog), filed `2026-12-19` UTC as `Other` at J2000 `RA = 10.077238`, `Dec = -44.543904` (`LSST-AP-DO-171141211835858996`).
- **Rubin/LSST Light Curve:** `43` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r,z` spanning `47.95 d` from `2026-10-30 02:38:55` UTC (`g = 22.553 AB`) with peak `i = 22.19 AB` (`4828.0 nJy`, flux ratio `3.92x`). Full table in `findings/code/rubin-at2026aoog-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aoog-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
