---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aopb-transient
name: Rubin LSSTCam AT 2026aopb
short_description: WIS-TNS AT 2026aopb (PSN, g,i,r, 12 dets, 31.94 d, peak 23.054 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aopb (Report No. 338209, submitted
  as possible supernova (PSN)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141211881472065). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 12 epochs across g,i,r-LSST over 31.94 d (first 2026-10-30 02:38:55 UTC at g=23.181 AB; peak
  r=23.05 AB, flux ratio 2.01x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 8.478974 -44.449867
  cutouts:
  - src: findings/assets/rubin-at2026aopb-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aopb
coords:
  ra_deg: 8.478974
  dec_deg: -44.449867
  epoch_mjd: 61343.1104
identifiers:
- AT 2026aopb
- TNS Report 338209
- LSST-AP-DO-171141211881472065
- ICRS 8.478974 -44.449867
summary_rows:
- label: WIS-TNS
  value: AT 2026aopb (Report No. 338209)
  dim: 'Category: PSN · Filed 2026-12-20 UTC · First g=23.181 AB'
- label: Rubin/LSST
  value: 12 clean dets · g,i,r · 31.94 d
  dim: Peak r=23.05 AB (2181 nJy) · ratio 2.01x
- label: First epoch
  value: 2026-10-30 02:38:55 UTC
  dim: MJD 61343.1104 · internal LSST-AP-DO-171141211881472065
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aopb (PSN) · 12 LSST g,i,r dets · 31.94 d · peak 23.05 AB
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
        - 1939.82
        - 144.41
      - - 0.0002
        - 1815.86
        - 143.71
      - - 0.0005
        - 1851.26
        - 144.42
      - - 0.0007
        - 1876.14
        - 140.55
      - - 9.0015
        - 1609.74
        - 164.83
      - - 9.986
        - 1181.67
        - 134.98
      - - 14.0011
        - 1082.61
        - 93.71
      - - 14.0015
        - 1086.53
        - 91.34
    - label: LSST i-band (n=2)
      color: '#db2777'
      style: points
      points:
      - - 14.0034
        - 1879.46
        - 204.51
      - - 31.9415
        - 1688.0
        - 143.76
    - label: LSST r-band (n=2)
      color: '#ea580c'
      style: points
      points:
      - - 6.9836
        - 1799.83
        - 120.04
      - - 9.0309
        - 2180.56
        - 197.08
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aopb-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (12 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aopb (Report No. 338209).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aopb (Report No. 338209); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aopb; classified as PSN pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aopb` (Report No. `338209`, https://www.wis-tns.org/object/2026aopb), filed `2026-12-20` UTC as `PSN` at J2000 `RA = 8.478974`, `Dec = -44.449867` (`LSST-AP-DO-171141211881472065`).
- **Rubin/LSST Light Curve:** `12` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r` spanning `31.94 d` from `2026-10-30 02:38:55` UTC (`g = 23.181 AB`) with peak `r = 23.05 AB` (`2180.6 nJy`, flux ratio `2.01x`). Full table in `findings/code/rubin-at2026aopb-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aopb-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
