---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aopd-transient
name: Rubin LSSTCam AT 2026aopd
short_description: WIS-TNS AT 2026aopd (Other, g,i,r, 10 dets, 39.01 d, peak 22.773 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aopd (Report No. 338211, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141218255241295). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 10 epochs across g,i,r-LSST over 39.01 d (first 2026-10-30 03:23:28 UTC at g=22.773 AB; peak
  g=22.77 AB, flux ratio 2.06x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
  Swift LSXPS, or Astrogeo RFC matches prior to submission. Caveat: unclassified pending spectroscopy.'
claim_type: new discovery
status: candidate
kind: transient-candidate
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-20'
viewer: data-plot
images:
  crosshair: true
  fov_arcsec: 15.0
  scale_label: 3" (40 DR10 pixels)
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 59.488973 -48.371254
  cutouts:
  - src: findings/assets/rubin-at2026aopd-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aopd
coords:
  ra_deg: 59.488973
  dec_deg: -48.371254
  epoch_mjd: 61343.1413
identifiers:
- AT 2026aopd
- TNS Report 338211
- LSST-AP-DO-171141218255241295
- ICRS 59.488973 -48.371254
summary_rows:
- label: WIS-TNS
  value: AT 2026aopd (Report No. 338211)
  dim: 'Category: Other · Filed 2026-12-20 UTC · First g=22.773 AB'
- label: Rubin/LSST
  value: 10 clean dets · g,i,r · 39.01 d
  dim: Peak g=22.77 AB (2823 nJy) · ratio 2.06x
- label: First epoch
  value: 2026-10-30 03:23:28 UTC
  dim: MJD 61343.1413 · internal LSST-AP-DO-171141218255241295
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aopd (Other) · 10 LSST g,i,r dets · 39.01 d · peak 22.77 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.14
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=3)
      color: '#16a34a'
      style: points
      points:
      - - 0.0
        - 2822.88
        - 244.27
      - - 10.0746
        - 2086.13
        - 137.92
      - - 12.1001
        - 1539.96
        - 116.03
    - label: LSST i-band (n=2)
      color: '#db2777'
      style: points
      points:
      - - 12.0963
        - 2511.67
        - 236.72
      - - 30.0117
        - 2254.58
        - 227.89
    - label: LSST r-band (n=5)
      color: '#ea580c'
      style: points
      points:
      - - 1.0438
        - 2097.94
        - 175.31
      - - 13.0822
        - 1467.37
        - 135.74
      - - 15.0638
        - 2002.83
        - 165.33
      - - 37.021
        - 1369.75
        - 154.01
      - - 39.0133
        - 1567.8
        - 183.2
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aopd-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (10 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aopd (Report No. 338211).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aopd (Report No. 338211); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aopd; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aopd` (Report No. `338211`, https://www.wis-tns.org/object/2026aopd), filed `2026-12-20` UTC as `Other` at J2000 `RA = 59.488973`, `Dec = -48.371254` (`LSST-AP-DO-171141218255241295`).
- **Rubin/LSST Light Curve:** `10` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r` spanning `39.01 d` from `2026-10-30 03:23:28` UTC (`g = 22.773 AB`) with peak `g = 22.77 AB` (`2822.9 nJy`, flux ratio `2.06x`). Full table in `findings/code/rubin-at2026aopd-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aopd-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
