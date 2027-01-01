---
superseded_by: rubin-lsstcam-20-vetted-tns-transients
id: rubin-at2026aoni-transient
name: Rubin LSSTCam AT 2026aoni
short_description: WIS-TNS AT 2026aoni (Other, g,i,r, 6 dets, 16.0 d, peak 23.004 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aoni (Report No. 338133, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171273152287998008). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 6 epochs across g,i,r-LSST over 16.00 d (first 2026-11-29 03:37:22 UTC at g=23.004 AB; peak
  g=23.00 AB, flux ratio 1.67x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 64.141360 -48.231811
  cutouts:
  - src: findings/assets/rubin-at2026aoni-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aoni
coords:
  ra_deg: 64.14136
  dec_deg: -48.231811
  epoch_mjd: 61373.151
identifiers:
- AT 2026aoni
- TNS Report 338133
- LSST-AP-DO-171273152287998008
- ICRS 64.141360 -48.231811
summary_rows:
- label: WIS-TNS
  value: AT 2026aoni (Report No. 338133)
  dim: 'Category: Other · Filed 2026-12-19 UTC · First g=23.004 AB'
- label: Rubin/LSST
  value: 6 clean dets · g,i,r · 16.00 d
  dim: Peak g=23.00 AB (2283 nJy) · ratio 1.67x
- label: First epoch
  value: 2026-11-29 03:37:22 UTC
  dim: MJD 61373.1510 · internal LSST-AP-DO-171273152287998008
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aoni (Other) · 6 LSST g,i,r dets · 16.00 d · peak 23.00 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61373.15
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=2)
      color: '#16a34a'
      style: points
      points:
      - - 0.0
        - 2283.16
        - 138.47
      - - 16.0028
        - 1370.38
        - 139.5
    - label: LSST i-band (n=2)
      color: '#db2777'
      style: points
      points:
      - - 0.0033
        - 1754.87
        - 251.12
      - - 10.1727
        - 2008.0
        - 254.18
    - label: LSST r-band (n=2)
      color: '#ea580c'
      style: points
      points:
      - - 1.0092
        - 1524.23
        - 202.84
      - - 7.0119
        - 1852.23
        - 156.06
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aoni-transient/photometry.csv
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
  usage_rules: Public data; WIS-TNS certificate AT 2026aoni (Report No. 338133).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aoni (Report No. 338133); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aoni; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aoni` (Report No. `338133`, https://www.wis-tns.org/object/2026aoni), filed `2026-12-19` UTC as `Other` at J2000 `RA = 64.141360`, `Dec = -48.231811` (`LSST-AP-DO-171273152287998008`).
- **Rubin/LSST Light Curve:** `6` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r` spanning `16.00 d` from `2026-11-29 03:37:22` UTC (`g = 23.004 AB`) with peak `g = 23.00 AB` (`2283.2 nJy`, flux ratio `1.67x`). Full table in `findings/code/rubin-at2026aoni-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aoni-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
