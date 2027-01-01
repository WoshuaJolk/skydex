---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aopj-transient
name: Rubin LSSTCam AT 2026aopj
short_description: WIS-TNS AT 2026aopj (Other, g,i,r, 9 dets, 45.97 d, peak 23.177 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aopj (Report No. 338217, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141212156198928). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 9 epochs across g,i,r-LSST over 45.97 d (first 2026-10-30 02:39:37 UTC at g=23.549 AB; peak
  i=23.18 AB, flux ratio 1.47x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 7.913684 -45.529068
  cutouts:
  - src: findings/assets/rubin-at2026aopj-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aopj
coords:
  ra_deg: 7.913684
  dec_deg: -45.529068
  epoch_mjd: 61343.1109
identifiers:
- AT 2026aopj
- TNS Report 338217
- LSST-AP-DO-171141212156198928
- ICRS 7.913684 -45.529068
summary_rows:
- label: WIS-TNS
  value: AT 2026aopj (Report No. 338217)
  dim: 'Category: Other · Filed 2026-12-20 UTC · First g=23.549 AB'
- label: Rubin/LSST
  value: 9 clean dets · g,i,r · 45.97 d
  dim: Peak i=23.18 AB (1946 nJy) · ratio 1.47x
- label: First epoch
  value: 2026-10-30 02:39:37 UTC
  dim: MJD 61343.1109 · internal LSST-AP-DO-171141212156198928
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aopj (Other) · 9 LSST g,i,r dets · 45.97 d · peak 23.18 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.11
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=5)
      color: '#16a34a'
      style: points
      points:
      - - 0.0
        - 1381.59
        - 143.79
      - - 0.0002
        - 1342.33
        - 140.19
      - - 9.001
        - 1711.68
        - 164.54
      - - 9.9859
        - 1384.59
        - 131.11
      - - 11.9904
        - 1574.04
        - 145.07
    - label: LSST i-band (n=2)
      color: '#db2777'
      style: points
      points:
      - - 31.9414
        - 1329.34
        - 157.54
      - - 45.974
        - 1946.19
        - 355.99
    - label: LSST r-band (n=2)
      color: '#ea580c'
      style: points
      points:
      - - 6.9831
        - 1326.57
        - 133.47
      - - 8.9907
        - 1598.11
        - 242.94
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aopj-transient/photometry.csv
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
  usage_rules: Public data; WIS-TNS certificate AT 2026aopj (Report No. 338217).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aopj (Report No. 338217); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aopj; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aopj` (Report No. `338217`, https://www.wis-tns.org/object/2026aopj), filed `2026-12-20` UTC as `Other` at J2000 `RA = 7.913684`, `Dec = -45.529068` (`LSST-AP-DO-171141212156198928`).
- **Rubin/LSST Light Curve:** `9` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r` spanning `45.97 d` from `2026-10-30 02:39:37` UTC (`g = 23.549 AB`) with peak `i = 23.18 AB` (`1946.2 nJy`, flux ratio `1.47x`). Full table in `findings/code/rubin-at2026aopj-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aopj-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
