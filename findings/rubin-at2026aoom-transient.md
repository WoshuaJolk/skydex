---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aoom-transient
name: Rubin LSSTCam AT 2026aoom
short_description: WIS-TNS AT 2026aoom (PSN, i,r,z, 14 dets, 14.03 d, peak 22.871 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aoom (Report No. 338193, submitted
  as possible supernova (PSN)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171145616597450767). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 14 epochs across i,r,z-LSST over 14.03 d (first 2026-10-31 04:26:35 UTC at r=23.370 AB; peak
  z=22.87 AB, flux ratio 3.67x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 62.039428 -48.912583
  cutouts:
  - src: findings/assets/rubin-at2026aoom-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aoom
coords:
  ra_deg: 62.039428
  dec_deg: -48.912583
  epoch_mjd: 61344.1851
identifiers:
- AT 2026aoom
- TNS Report 338193
- LSST-AP-DO-171145616597450767
- ICRS 62.039428 -48.912583
summary_rows:
- label: WIS-TNS
  value: AT 2026aoom (Report No. 338193)
  dim: 'Category: PSN · Filed 2026-12-19 UTC · First r=23.370 AB'
- label: Rubin/LSST
  value: 14 clean dets · i,r,z · 14.03 d
  dim: Peak z=22.87 AB (2581 nJy) · ratio 3.67x
- label: First epoch
  value: 2026-10-31 04:26:35 UTC
  dim: MJD 61344.1851 · internal LSST-AP-DO-171145616597450767
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aoom (PSN) · 14 LSST i,r,z dets · 14.03 d · peak 22.87 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61344.19
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=4)
      color: '#db2777'
      style: points
      points:
      - - 5.0438
        - 2074.49
        - 322.61
      - - 9.0335
        - 1597.47
        - 225.41
      - - 11.065
        - 1508.55
        - 192.95
      - - 13.0446
        - 1772.63
        - 271.37
    - label: LSST r-band (n=8)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 1628.79
        - 148.58
      - - 4.9173
        - 1764.02
        - 291.08
      - - 5.0013
        - 1622.26
        - 244.62
      - - 5.0017
        - 1569.51
        - 252.61
      - - 6.0389
        - 1280.59
        - 132.49
      - - 6.0393
        - 1267.47
        - 131.69
      - - 12.0384
        - 702.83
        - 107.1
      - - 12.0388
        - 753.15
        - 115.52
    - label: LSST z-band (n=2)
      color: '#2563eb'
      style: points
      points:
      - - 6.0453
        - 2580.64
        - 408.82
      - - 14.0265
        - 1950.95
        - 360.05
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aoom-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (14 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aoom (Report No. 338193).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aoom (Report No. 338193); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aoom; classified as PSN pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aoom` (Report No. `338193`, https://www.wis-tns.org/object/2026aoom), filed `2026-12-19` UTC as `PSN` at J2000 `RA = 62.039428`, `Dec = -48.912583` (`LSST-AP-DO-171145616597450767`).
- **Rubin/LSST Light Curve:** `14` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,r,z` spanning `14.03 d` from `2026-10-31 04:26:35` UTC (`r = 23.370 AB`) with peak `z = 22.87 AB` (`2580.6 nJy`, flux ratio `3.67x`). Full table in `findings/code/rubin-at2026aoom-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aoom-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
