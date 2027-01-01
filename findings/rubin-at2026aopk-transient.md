---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aopk-transient
name: Rubin LSSTCam AT 2026aopk
short_description: WIS-TNS AT 2026aopk (Other, i,r, 6 dets, 15.96 d, peak 21.976 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aopk (Report No. 338218, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141198345404547). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 6 epochs across i,r-LSST over 15.96 d (first 2026-10-30 01:22:28 UTC at r=22.834 AB; peak i=21.98
  AB, flux ratio 2.34x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker, Swift LSXPS,
  or Astrogeo RFC matches prior to submission. Caveat: unclassified pending spectroscopy.'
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 345.886362 -3.926314
  cutouts:
  - src: findings/assets/rubin-at2026aopk-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aopk
coords:
  ra_deg: 345.886362
  dec_deg: -3.926314
  epoch_mjd: 61343.0573
identifiers:
- AT 2026aopk
- TNS Report 338218
- LSST-AP-DO-171141198345404547
- ICRS 345.886362 -3.926314
summary_rows:
- label: WIS-TNS
  value: AT 2026aopk (Report No. 338218)
  dim: 'Category: Other · Filed 2026-12-20 UTC · First r=22.834 AB'
- label: Rubin/LSST
  value: 6 clean dets · i,r · 15.96 d
  dim: Peak i=21.98 AB (5884 nJy) · ratio 2.34x
- label: First epoch
  value: 2026-10-30 01:22:28 UTC
  dim: MJD 61343.0573 · internal LSST-AP-DO-171141198345404547
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aopk (Other) · 6 LSST i,r dets · 15.96 d · peak 21.98 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.06
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=4)
      color: '#db2777'
      style: points
      points:
      - - 0.0263
        - 5883.88
        - 334.09
      - - 12.9931
        - 3693.19
        - 304.59
      - - 15.9573
        - 3691.33
        - 295.11
      - - 15.9583
        - 3547.72
        - 295.97
    - label: LSST r-band (n=2)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 2668.73
        - 203.99
      - - 0.0004
        - 2518.3
        - 198.35
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aopk-transient/photometry.csv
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
  usage_rules: Public data; WIS-TNS certificate AT 2026aopk (Report No. 338218).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aopk (Report No. 338218); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aopk; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aopk` (Report No. `338218`, https://www.wis-tns.org/object/2026aopk), filed `2026-12-20` UTC as `Other` at J2000 `RA = 345.886362`, `Dec = -3.926314` (`LSST-AP-DO-171141198345404547`).
- **Rubin/LSST Light Curve:** `6` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,r` spanning `15.96 d` from `2026-10-30 01:22:28` UTC (`r = 22.834 AB`) with peak `i = 21.98 AB` (`5883.9 nJy`, flux ratio `2.34x`). Full table in `findings/code/rubin-at2026aopk-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aopk-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
