---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aoof-transient
name: Rubin LSSTCam AT 2026aoof
short_description: WIS-TNS AT 2026aoof (PSN, g,i,r,z, 19 dets, 31.94 d, peak 22.643 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aoof (Report No. 338186, submitted
  as possible supernova (PSN)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141211851063409). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 19 epochs across g,i,r,z-LSST over 31.94 d (first 2026-10-30 02:38:55 UTC at g=23.485 AB; peak
  i=22.64 AB, flux ratio 4.12x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 9.805487 -43.784383
  cutouts:
  - src: findings/assets/rubin-at2026aoof-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aoof
coords:
  ra_deg: 9.805487
  dec_deg: -43.784383
  epoch_mjd: 61343.1104
identifiers:
- AT 2026aoof
- TNS Report 338186
- LSST-AP-DO-171141211851063409
- ICRS 9.805487 -43.784383
summary_rows:
- label: WIS-TNS
  value: AT 2026aoof (Report No. 338186)
  dim: 'Category: PSN · Filed 2026-12-19 UTC · First g=23.485 AB'
- label: Rubin/LSST
  value: 19 clean dets · g,i,r,z · 31.94 d
  dim: Peak i=22.64 AB (3182 nJy) · ratio 4.12x
- label: First epoch
  value: 2026-10-30 02:38:55 UTC
  dim: MJD 61343.1104 · internal LSST-AP-DO-171141211851063409
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aoof (PSN) · 19 LSST g,i,r,z dets · 31.94 d · peak 22.64 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.11
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=4)
      color: '#16a34a'
      style: points
      points:
      - - 0.0
        - 1465.45
        - 136.69
      - - 0.0002
        - 1395.42
        - 129.81
      - - 0.0005
        - 1183.12
        - 130.91
      - - 0.0007
        - 1313.18
        - 132.45
    - label: LSST i-band (n=7)
      color: '#db2777'
      style: points
      points:
      - - 0.0023
        - 2697.74
        - 299.06
      - - 0.0026
        - 3182.0
        - 297.86
      - - 0.0028
        - 2852.22
        - 292.11
      - - 9.9888
        - 2210.83
        - 257.93
      - - 14.0034
        - 2193.36
        - 207.0
      - - 14.0038
        - 2013.72
        - 201.04
      - - 31.9415
        - 771.86
        - 145.97
    - label: LSST r-band (n=7)
      color: '#ea580c'
      style: points
      points:
      - - 0.9964
        - 2926.29
        - 161.45
      - - 0.9969
        - 2646.53
        - 166.68
      - - 6.9836
        - 1974.07
        - 113.24
      - - 6.984
        - 2049.68
        - 118.14
      - - 8.9912
        - 2242.97
        - 213.38
      - - 12.978
        - 1609.95
        - 144.71
      - - 12.9785
        - 1550.81
        - 146.96
    - label: LSST z-band (n=1)
      color: '#2563eb'
      style: points
      points:
      - - 6.9896
        - 2590.09
        - 308.53
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aoof-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (19 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aoof (Report No. 338186).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aoof (Report No. 338186); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aoof; classified as PSN pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aoof` (Report No. `338186`, https://www.wis-tns.org/object/2026aoof), filed `2026-12-19` UTC as `PSN` at J2000 `RA = 9.805487`, `Dec = -43.784383` (`LSST-AP-DO-171141211851063409`).
- **Rubin/LSST Light Curve:** `19` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r,z` spanning `31.94 d` from `2026-10-30 02:38:55` UTC (`g = 23.485 AB`) with peak `i = 22.64 AB` (`3182.0 nJy`, flux ratio `4.12x`). Full table in `findings/code/rubin-at2026aoof-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aoof-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
