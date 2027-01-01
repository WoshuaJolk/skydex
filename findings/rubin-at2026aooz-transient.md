---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aooz-transient
name: Rubin LSSTCam AT 2026aooz
short_description: WIS-TNS AT 2026aooz (Other, i,r, 9 dets, 27.1 d, peak 22.532 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aooz (Report No. 338207, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171198413188628680). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 9 epochs across i,r-LSST over 27.10 d (first 2026-11-12 05:21:49 UTC at r=23.531 AB; peak i=22.53
  AB, flux ratio 2.51x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker, Swift LSXPS,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 59.241136 -48.871163
  cutouts:
  - src: findings/assets/rubin-at2026aooz-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aooz
coords:
  ra_deg: 59.241136
  dec_deg: -48.871163
  epoch_mjd: 61356.2235
identifiers:
- AT 2026aooz
- TNS Report 338207
- LSST-AP-DO-171198413188628680
- ICRS 59.241136 -48.871163
summary_rows:
- label: WIS-TNS
  value: AT 2026aooz (Report No. 338207)
  dim: 'Category: Other · Filed 2026-12-20 UTC · First r=23.531 AB'
- label: Rubin/LSST
  value: 9 clean dets · i,r · 27.10 d
  dim: Peak i=22.53 AB (3524 nJy) · ratio 2.51x
- label: First epoch
  value: 2026-11-12 05:21:49 UTC
  dim: MJD 61356.2235 · internal LSST-AP-DO-171198413188628680
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aooz (Other) · 9 LSST i,r dets · 27.10 d · peak 22.53 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61356.22
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=5)
      color: '#db2777'
      style: points
      points:
      - - 15.0423
        - 3231.59
        - 359.54
      - - 15.0425
        - 3524.21
        - 379.5
      - - 16.9295
        - 3278.28
        - 231.72
      - - 18.9395
        - 3279.88
        - 218.15
      - - 27.0998
        - 3019.2
        - 241.21
    - label: LSST r-band (n=4)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 1405.0
        - 122.86
      - - 1.9816
        - 2156.23
        - 156.03
      - - 17.9362
        - 2824.27
        - 184.89
      - - 23.9389
        - 2331.57
        - 145.48
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aooz-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (9 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aooz (Report No. 338207).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aooz (Report No. 338207); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aooz; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aooz` (Report No. `338207`, https://www.wis-tns.org/object/2026aooz), filed `2026-12-20` UTC as `Other` at J2000 `RA = 59.241136`, `Dec = -48.871163` (`LSST-AP-DO-171198413188628680`).
- **Rubin/LSST Light Curve:** `9` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,r` spanning `27.10 d` from `2026-11-12 05:21:49` UTC (`r = 23.531 AB`) with peak `i = 22.53 AB` (`3524.2 nJy`, flux ratio `2.51x`). Full table in `findings/code/rubin-at2026aooz-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aooz-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
