---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aook-transient
name: Rubin LSSTCam AT 2026aook
short_description: WIS-TNS AT 2026aook (Other, g,i,r,z, 31 dets, 31.94 d, peak 22.997 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aook (Report No. 338191, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141212079652903). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 31 epochs across g,i,r,z-LSST over 31.94 d (first 2026-10-30 02:39:37 UTC at g=23.421 AB; peak
  i=23.00 AB, flux ratio 2.51x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 11.221873 -44.373894
  cutouts:
  - src: findings/assets/rubin-at2026aook-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aook
coords:
  ra_deg: 11.221873
  dec_deg: -44.373894
  epoch_mjd: 61343.1109
identifiers:
- AT 2026aook
- TNS Report 338191
- LSST-AP-DO-171141212079652903
- ICRS 11.221873 -44.373894
summary_rows:
- label: WIS-TNS
  value: AT 2026aook (Report No. 338191)
  dim: 'Category: Other · Filed 2026-12-19 UTC · First g=23.421 AB'
- label: Rubin/LSST
  value: 31 clean dets · g,i,r,z · 31.94 d
  dim: Peak i=23.00 AB (2297 nJy) · ratio 2.51x
- label: First epoch
  value: 2026-10-30 02:39:37 UTC
  dim: MJD 61343.1109 · internal LSST-AP-DO-171141212079652903
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aook (Other) · 31 LSST g,i,r,z dets · 31.94 d · peak 23.00 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.11
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=8)
      color: '#16a34a'
      style: points
      points:
      - - 0.0
        - 1555.07
        - 143.67
      - - 0.0002
        - 1529.95
        - 144.84
      - - 9.9855
        - 1376.57
        - 135.38
      - - 9.9859
        - 1161.05
        - 138.76
      - - 11.9898
        - 1242.12
        - 134.87
      - - 11.9904
        - 1098.7
        - 140.33
      - - 16.0639
        - 1173.68
        - 199.01
      - - 16.0644
        - 913.21
        - 177.74
    - label: LSST i-band (n=11)
      color: '#db2777'
      style: points
      points:
      - - 0.0018
        - 2058.53
        - 309.0
      - - 0.0021
        - 2296.63
        - 307.43
      - - 0.0023
        - 1975.39
        - 291.7
      - - 0.0026
        - 2127.86
        - 287.93
      - - 1.1418
        - 2019.38
        - 297.7
      - - 9.9879
        - 1549.71
        - 249.1
      - - 9.9883
        - 2177.67
        - 264.43
      - - 11.9872
        - 1932.71
        - 309.32
      - - 29.9305
        - 1411.32
        - 213.45
      - - 29.9311
        - 1647.17
        - 232.5
      - - 31.941
        - 1076.61
        - 143.65
    - label: LSST r-band (n=9)
      color: '#ea580c'
      style: points
      points:
      - - 0.9959
        - 2067.49
        - 173.38
      - - 0.9964
        - 1798.07
        - 162.71
      - - 1.1688
        - 2094.85
        - 418.62
      - - 6.9831
        - 1922.23
        - 118.25
      - - 6.9835
        - 1642.91
        - 121.19
      - - 8.9907
        - 1791.71
        - 210.57
      - - 12.9775
        - 1800.0
        - 147.18
      - - 28.9473
        - 1174.0
        - 160.32
      - - 28.9478
        - 1226.27
        - 156.96
    - label: LSST z-band (n=3)
      color: '#2563eb'
      style: points
      points:
      - - 0.9983
        - 2022.75
        - 307.08
      - - 0.9987
        - 1862.63
        - 305.42
      - - 6.9887
        - 1762.74
        - 323.25
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aook-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (31 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aook (Report No. 338191).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aook (Report No. 338191); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aook; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aook` (Report No. `338191`, https://www.wis-tns.org/object/2026aook), filed `2026-12-19` UTC as `Other` at J2000 `RA = 11.221873`, `Dec = -44.373894` (`LSST-AP-DO-171141212079652903`).
- **Rubin/LSST Light Curve:** `31` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r,z` spanning `31.94 d` from `2026-10-30 02:39:37` UTC (`g = 23.421 AB`) with peak `i = 23.00 AB` (`2296.6 nJy`, flux ratio `2.51x`). Full table in `findings/code/rubin-at2026aook-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aook-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
