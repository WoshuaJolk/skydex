---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aoph-transient
name: Rubin LSSTCam AT 2026aoph
short_description: WIS-TNS AT 2026aoph (Other, i,r,z, 20 dets, 47.9 d, peak 22.58 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aoph (Report No. 338215, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141252767023216). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 20 epochs across i,r,z-LSST over 47.90 d (first 2026-10-30 07:12:03 UTC at i=22.963 AB; peak
  r=22.58 AB, flux ratio 1.61x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 52.098239 -26.846199
  cutouts:
  - src: findings/assets/rubin-at2026aoph-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aoph
coords:
  ra_deg: 52.098239
  dec_deg: -26.846199
  epoch_mjd: 61343.3
identifiers:
- AT 2026aoph
- TNS Report 338215
- LSST-AP-DO-171141252767023216
- ICRS 52.098239 -26.846199
summary_rows:
- label: WIS-TNS
  value: AT 2026aoph (Report No. 338215)
  dim: 'Category: Other · Filed 2026-12-20 UTC · First i=22.963 AB'
- label: Rubin/LSST
  value: 20 clean dets · i,r,z · 47.90 d
  dim: Peak r=22.58 AB (3374 nJy) · ratio 1.61x
- label: First epoch
  value: 2026-10-30 07:12:03 UTC
  dim: MJD 61343.3000 · internal LSST-AP-DO-171141252767023216
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aoph (Other) · 20 LSST i,r,z dets · 47.90 d · peak 22.58 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.30
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=8)
      color: '#db2777'
      style: points
      points:
      - - 0.0
        - 2369.54
        - 263.57
      - - 9.9404
        - 2519.31
        - 242.96
      - - 9.9409
        - 2928.53
        - 248.0
      - - 11.9365
        - 2506.05
        - 230.82
      - - 29.9245
        - 2614.6
        - 196.61
      - - 37.901
        - 2092.16
        - 199.28
      - - 37.9014
        - 2661.87
        - 212.54
      - - 47.905
        - 2384.99
        - 215.96
    - label: LSST r-band (n=10)
      color: '#ea580c'
      style: points
      points:
      - - 10.0255
        - 2570.33
        - 195.82
      - - 12.9844
        - 2480.21
        - 143.15
      - - 12.9849
        - 2521.31
        - 135.46
      - - 13.7671
        - 3373.98
        - 169.12
      - - 13.9621
        - 2701.4
        - 158.96
      - - 13.9842
        - 2932.09
        - 180.59
      - - 13.9846
        - 3031.91
        - 179.65
      - - 14.9677
        - 2643.51
        - 137.06
      - - 14.9681
        - 2687.79
        - 142.65
      - - 30.9235
        - 3222.38
        - 310.04
    - label: LSST z-band (n=2)
      color: '#2563eb'
      style: points
      points:
      - - 36.9262
        - 2161.72
        - 257.6
      - - 36.9266
        - 2503.73
        - 281.11
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aoph-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (20 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aoph (Report No. 338215).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aoph (Report No. 338215); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aoph; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aoph` (Report No. `338215`, https://www.wis-tns.org/object/2026aoph), filed `2026-12-20` UTC as `Other` at J2000 `RA = 52.098239`, `Dec = -26.846199` (`LSST-AP-DO-171141252767023216`).
- **Rubin/LSST Light Curve:** `20` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,r,z` spanning `47.90 d` from `2026-10-30 07:12:03` UTC (`i = 22.963 AB`) with peak `r = 22.58 AB` (`3374.0 nJy`, flux ratio `1.61x`). Full table in `findings/code/rubin-at2026aoph-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aoph-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
