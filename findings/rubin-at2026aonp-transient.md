---
superseded_by: rubin-lsstcam-20-vetted-tns-transients
id: rubin-at2026aonp-transient
name: Rubin LSSTCam AT 2026aonp
short_description: WIS-TNS AT 2026aonp (Other, i,r, 11 dets, 2.03 d, peak 22.98 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aonp (Report No. 338169, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171303967534350346). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 11 epochs across i,r-LSST over 2.03 d (first 2026-12-06 06:41:44 UTC at r=23.272 AB; peak i=22.98
  AB, flux ratio 2.12x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker, Swift LSXPS,
  or Astrogeo RFC matches prior to submission. Caveat: unclassified pending spectroscopy.'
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 151.325989 +2.080964
  cutouts:
  - src: findings/assets/rubin-at2026aonp-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aonp
coords:
  ra_deg: 151.325989
  dec_deg: 2.080964
  epoch_mjd: 61380.279
identifiers:
- AT 2026aonp
- TNS Report 338169
- LSST-AP-DO-171303967534350346
- ICRS 151.325989 +2.080964
summary_rows:
- label: WIS-TNS
  value: AT 2026aonp (Report No. 338169)
  dim: 'Category: Other · Filed 2026-12-19 UTC · First r=23.272 AB'
- label: Rubin/LSST
  value: 11 clean dets · i,r · 2.03 d
  dim: Peak i=22.98 AB (2333 nJy) · ratio 2.12x
- label: First epoch
  value: 2026-12-06 06:41:44 UTC
  dim: MJD 61380.2790 · internal LSST-AP-DO-171303967534350346
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aonp (Other) · 11 LSST i,r dets · 2.03 d · peak 22.98 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61380.28
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=3)
      color: '#db2777'
      style: points
      points:
      - - 2.0207
        - 2332.77
        - 233.03
      - - 2.0275
        - 2028.91
        - 229.3
      - - 2.0309
        - 2232.75
        - 241.92
    - label: LSST r-band (n=8)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 1782.88
        - 246.7
      - - 0.0079
        - 1431.73
        - 191.83
      - - 0.0093
        - 1396.68
        - 167.18
      - - 0.0162
        - 1423.6
        - 192.23
      - - 0.0187
        - 1358.85
        - 173.01
      - - 2.0093
        - 1310.48
        - 192.63
      - - 2.0123
        - 1100.02
        - 141.15
      - - 2.0128
        - 1153.59
        - 132.87
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aonp-transient/photometry.csv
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
  usage_rules: Public data; WIS-TNS certificate AT 2026aonp (Report No. 338169).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aonp (Report No. 338169); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aonp; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aonp` (Report No. `338169`, https://www.wis-tns.org/object/2026aonp), filed `2026-12-19` UTC as `Other` at J2000 `RA = 151.325989`, `Dec = +2.080964` (`LSST-AP-DO-171303967534350346`).
- **Rubin/LSST Light Curve:** `11` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,r` spanning `2.03 d` from `2026-12-06 06:41:44` UTC (`r = 23.272 AB`) with peak `i = 22.98 AB` (`2332.8 nJy`, flux ratio `2.12x`). Full table in `findings/code/rubin-at2026aonp-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aonp-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
