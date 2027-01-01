---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aopl-transient
name: Rubin LSSTCam AT 2026aopl
short_description: WIS-TNS AT 2026aopl (Other, i,r,z, 6 dets, 16.01 d, peak 22.54 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aopl (Report No. 338219, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141188390748254). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 6 epochs across i,r,z-LSST over 16.01 d (first 2026-10-30 00:32:03 UTC at i=22.633 AB; peak
  i=22.54 AB, flux ratio 1.52x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 332.241086 -9.223098
  cutouts:
  - src: findings/assets/rubin-at2026aopl-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aopl
coords:
  ra_deg: 332.241086
  dec_deg: -9.223098
  epoch_mjd: 61343.0223
identifiers:
- AT 2026aopl
- TNS Report 338219
- LSST-AP-DO-171141188390748254
- ICRS 332.241086 -9.223098
summary_rows:
- label: WIS-TNS
  value: AT 2026aopl (Report No. 338219)
  dim: 'Category: Other · Filed 2026-12-20 UTC · First i=22.633 AB'
- label: Rubin/LSST
  value: 6 clean dets · i,r,z · 16.01 d
  dim: Peak i=22.54 AB (3499 nJy) · ratio 1.52x
- label: First epoch
  value: 2026-10-30 00:32:03 UTC
  dim: MJD 61343.0223 · internal LSST-AP-DO-171141188390748254
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aopl (Other) · 6 LSST i,r,z dets · 16.01 d · peak 22.54 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.02
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=3)
      color: '#db2777'
      style: points
      points:
      - - 0.0
        - 3211.57
        - 292.07
      - - 13.0326
        - 3499.05
        - 298.49
      - - 15.9963
        - 2588.98
        - 274.43
    - label: LSST r-band (n=2)
      color: '#ea580c'
      style: points
      points:
      - - 0.0119
        - 2808.42
        - 179.33
      - - 16.0088
        - 2297.32
        - 206.37
    - label: LSST z-band (n=1)
      color: '#2563eb'
      style: points
      points:
      - - 13.0585
        - 3462.09
        - 549.87
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aopl-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (6 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aopl (Report No. 338219).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aopl (Report No. 338219); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aopl; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aopl` (Report No. `338219`, https://www.wis-tns.org/object/2026aopl), filed `2026-12-20` UTC as `Other` at J2000 `RA = 332.241086`, `Dec = -9.223098` (`LSST-AP-DO-171141188390748254`).
- **Rubin/LSST Light Curve:** `6` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,r,z` spanning `16.01 d` from `2026-10-30 00:32:03` UTC (`i = 22.633 AB`) with peak `i = 22.54 AB` (`3499.1 nJy`, flux ratio `1.52x`). Full table in `findings/code/rubin-at2026aopl-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aopl-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
