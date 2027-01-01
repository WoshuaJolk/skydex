---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aooj-transient
name: Rubin LSSTCam AT 2026aooj
short_description: WIS-TNS AT 2026aooj (Other, g,i,r,z, 11 dets, 27.08 d, peak 22.544 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aooj (Report No. 338190, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171145616600596543). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 11 epochs across g,i,r,z-LSST over 27.08 d (first 2026-10-31 04:26:35 UTC at r=22.945 AB; peak
  z=22.54 AB, flux ratio 3.10x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 58.137959 -47.669180
  cutouts:
  - src: findings/assets/rubin-at2026aooj-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aooj
coords:
  ra_deg: 58.137959
  dec_deg: -47.66918
  epoch_mjd: 61344.1851
identifiers:
- AT 2026aooj
- TNS Report 338190
- LSST-AP-DO-171145616600596543
- ICRS 58.137959 -47.669180
summary_rows:
- label: WIS-TNS
  value: AT 2026aooj (Report No. 338190)
  dim: 'Category: Other · Filed 2026-12-19 UTC · First r=22.945 AB'
- label: Rubin/LSST
  value: 11 clean dets · g,i,r,z · 27.08 d
  dim: Peak z=22.54 AB (3487 nJy) · ratio 3.10x
- label: First epoch
  value: 2026-10-31 04:26:35 UTC
  dim: MJD 61344.1851 · internal LSST-AP-DO-171145616600596543
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aooj (Other) · 11 LSST g,i,r,z dets · 27.08 d · peak 22.54 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61344.19
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=1)
      color: '#16a34a'
      style: points
      points:
      - - 11.0563
        - 1126.45
        - 107.6
    - label: LSST i-band (n=3)
      color: '#db2777'
      style: points
      points:
      - - 11.0524
        - 2736.68
        - 248.36
      - - 27.0806
        - 2561.71
        - 370.93
      - - 27.0809
        - 3025.81
        - 378.94
    - label: LSST r-band (n=6)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 2410.19
        - 199.3
      - - 6.0389
        - 2491.56
        - 183.93
      - - 8.1413
        - 2857.52
        - 188.4
      - - 8.16
        - 2845.82
        - 211.76
      - - 8.1604
        - 2888.41
        - 206.59
      - - 14.0199
        - 2610.24
        - 180.21
    - label: LSST z-band (n=1)
      color: '#2563eb'
      style: points
      points:
      - - 6.0448
        - 3486.79
        - 390.01
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aooj-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (11 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aooj (Report No. 338190).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aooj (Report No. 338190); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aooj; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aooj` (Report No. `338190`, https://www.wis-tns.org/object/2026aooj), filed `2026-12-19` UTC as `Other` at J2000 `RA = 58.137959`, `Dec = -47.669180` (`LSST-AP-DO-171145616600596543`).
- **Rubin/LSST Light Curve:** `11` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r,z` spanning `27.08 d` from `2026-10-31 04:26:35` UTC (`r = 22.945 AB`) with peak `z = 22.54 AB` (`3486.8 nJy`, flux ratio `3.10x`). Full table in `findings/code/rubin-at2026aooj-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aooj-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
