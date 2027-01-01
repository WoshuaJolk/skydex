---
superseded_by: rubin-lsstcam-20-vetted-tns-transients
id: rubin-at2026aonj-transient
name: Rubin LSSTCam AT 2026aonj
short_description: WIS-TNS AT 2026aonj (Other, g,r, 15 dets, 3.04 d, peak 23.55 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aonj (Report No. 338134, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171303968958316580). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 15 epochs across g,r-LSST over 3.04 d (first 2026-12-06 06:53:46 UTC at r=23.599 AB; peak r=23.55
  AB, flux ratio 1.80x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker, Swift LSXPS,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 149.343923 +0.811905
  cutouts:
  - src: findings/assets/rubin-at2026aonj-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aonj
coords:
  ra_deg: 149.343923
  dec_deg: 0.811905
  epoch_mjd: 61380.2873
identifiers:
- AT 2026aonj
- TNS Report 338134
- LSST-AP-DO-171303968958316580
- ICRS 149.343923 +0.811905
summary_rows:
- label: WIS-TNS
  value: AT 2026aonj (Report No. 338134)
  dim: 'Category: Other · Filed 2026-12-19 UTC · First r=23.599 AB'
- label: Rubin/LSST
  value: 15 clean dets · g,r · 3.04 d
  dim: Peak r=23.55 AB (1381 nJy) · ratio 1.80x
- label: First epoch
  value: 2026-12-06 06:53:46 UTC
  dim: MJD 61380.2873 · internal LSST-AP-DO-171303968958316580
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aonj (Other) · 15 LSST g,r dets · 3.04 d · peak 23.55 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61380.29
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=8)
      color: '#16a34a'
      style: points
      points:
      - - 0.0038
        - 1289.46
        - 212.95
      - - 0.9975
        - 997.11
        - 162.25
      - - 1.0381
        - 767.63
        - 110.04
      - - 1.9966
        - 1007.57
        - 140.84
      - - 1.9971
        - 1203.3
        - 132.62
      - - 1.9976
        - 983.22
        - 128.24
      - - 3.0433
        - 838.14
        - 110.95
      - - 3.0438
        - 931.92
        - 108.95
    - label: LSST r-band (n=7)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 1319.0
        - 194.85
      - - 0.0009
        - 1217.28
        - 177.04
      - - 2.0005
        - 1380.68
        - 174.22
      - - 2.0029
        - 1165.69
        - 207.16
      - - 2.0054
        - 1006.62
        - 165.89
      - - 2.0063
        - 1036.7
        - 157.22
      - - 2.0078
        - 1016.79
        - 147.23
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aonj-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (15 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aonj (Report No. 338134).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aonj (Report No. 338134); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aonj; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aonj` (Report No. `338134`, https://www.wis-tns.org/object/2026aonj), filed `2026-12-19` UTC as `Other` at J2000 `RA = 149.343923`, `Dec = +0.811905` (`LSST-AP-DO-171303968958316580`).
- **Rubin/LSST Light Curve:** `15` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,r` spanning `3.04 d` from `2026-12-06 06:53:46` UTC (`r = 23.599 AB`) with peak `r = 23.55 AB` (`1380.7 nJy`, flux ratio `1.80x`). Full table in `findings/code/rubin-at2026aonj-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aonj-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
