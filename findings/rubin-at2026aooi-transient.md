---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aooi-transient
name: Rubin LSSTCam AT 2026aooi
short_description: WIS-TNS AT 2026aooi (Other, g,i,r,z, 24 dets, 49.05 d, peak 22.789 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aooi (Report No. 338189, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171145616589062245). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 24 epochs across g,i,r,z-LSST over 49.05 d (first 2026-10-31 04:26:35 UTC at r=23.232 AB; peak
  z=22.79 AB, flux ratio 3.77x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 60.757629 -48.477175
  cutouts:
  - src: findings/assets/rubin-at2026aooi-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aooi
coords:
  ra_deg: 60.757629
  dec_deg: -48.477175
  epoch_mjd: 61344.1851
identifiers:
- AT 2026aooi
- TNS Report 338189
- LSST-AP-DO-171145616589062245
- ICRS 60.757629 -48.477175
summary_rows:
- label: WIS-TNS
  value: AT 2026aooi (Report No. 338189)
  dim: 'Category: Other · Filed 2026-12-19 UTC · First r=23.232 AB'
- label: Rubin/LSST
  value: 24 clean dets · g,i,r,z · 49.05 d
  dim: Peak z=22.79 AB (2782 nJy) · ratio 3.77x
- label: First epoch
  value: 2026-10-31 04:26:35 UTC
  dim: MJD 61344.1851 · internal LSST-AP-DO-171145616589062245
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aooi (Other) · 24 LSST g,i,r,z dets · 49.05 d · peak 22.79 AB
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
      - - 9.0308
        - 967.75
        - 104.88
      - - 11.0563
        - 918.29
        - 97.2
      - - 11.0568
        - 759.63
        - 101.8
      - - 28.9658
        - 737.25
        - 114.66
      - - 30.9756
        - 784.26
        - 87.26
      - - 39.1287
        - 850.72
        - 92.56
      - - 44.9682
        - 923.9
        - 114.2
    - label: LSST i-band (n=6)
      color: '#db2777'
      style: points
      points:
      - - 5.0438
        - 2548.36
        - 322.82
      - - 9.0335
        - 2356.1
        - 230.19
      - - 27.0809
        - 2653.75
        - 357.38
      - - 28.9679
        - 1947.08
        - 197.97
      - - 49.0272
        - 1781.77
        - 205.06
      - - 49.0469
        - 1826.26
        - 210.02
    - label: LSST r-band (n=10)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 1849.76
        - 148.01
      - - 6.0389
        - 1655.84
        - 134.53
      - - 6.0393
        - 1898.92
        - 140.85
      - - 8.1413
        - 1746.11
        - 161.56
      - - 12.0384
        - 1562.73
        - 108.08
      - - 14.0199
        - 1523.79
        - 136.49
      - - 29.9746
        - 1619.18
        - 175.45
      - - 29.9751
        - 1450.16
        - 169.94
      - - 35.9777
        - 1328.92
        - 116.51
      - - 37.9695
        - 1402.15
        - 153.49
    - label: LSST z-band (n=1)
      color: '#2563eb'
      style: points
      points:
      - - 8.1474
        - 2782.14
        - 423.08
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aooi-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (24 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aooi (Report No. 338189).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aooi (Report No. 338189); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aooi; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aooi` (Report No. `338189`, https://www.wis-tns.org/object/2026aooi), filed `2026-12-19` UTC as `Other` at J2000 `RA = 60.757629`, `Dec = -48.477175` (`LSST-AP-DO-171145616589062245`).
- **Rubin/LSST Light Curve:** `24` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r,z` spanning `49.05 d` from `2026-10-31 04:26:35` UTC (`r = 23.232 AB`) with peak `z = 22.79 AB` (`2782.1 nJy`, flux ratio `3.77x`). Full table in `findings/code/rubin-at2026aooi-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aooi-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
