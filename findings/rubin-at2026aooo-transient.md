---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aooo-transient
name: Rubin LSSTCam AT 2026aooo
short_description: WIS-TNS AT 2026aooo (Other, g,i,r, 10 dets, 31.94 d, peak 22.618 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aooo (Report No. 338195, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141211982659686). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 10 epochs across g,i,r-LSST over 31.94 d (first 2026-10-30 02:39:14 UTC at g=23.385 AB; peak
  i=22.62 AB, flux ratio 2.17x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 9.660265 -43.247968
  cutouts:
  - src: findings/assets/rubin-at2026aooo-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aooo
coords:
  ra_deg: 9.660265
  dec_deg: -43.247968
  epoch_mjd: 61343.1106
identifiers:
- AT 2026aooo
- TNS Report 338195
- LSST-AP-DO-171141211982659686
- ICRS 9.660265 -43.247968
summary_rows:
- label: WIS-TNS
  value: AT 2026aooo (Report No. 338195)
  dim: 'Category: Other · Filed 2026-12-19 UTC · First g=23.385 AB'
- label: Rubin/LSST
  value: 10 clean dets · g,i,r · 31.94 d
  dim: Peak i=22.62 AB (3259 nJy) · ratio 2.17x
- label: First epoch
  value: 2026-10-30 02:39:14 UTC
  dim: MJD 61343.1106 · internal LSST-AP-DO-171141211982659686
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aooo (Other) · 10 LSST g,i,r dets · 31.94 d · peak 22.62 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.11
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=2)
      color: '#16a34a'
      style: points
      points:
      - - 0.0
        - 1606.84
        - 176.24
      - - 0.0003
        - 1500.53
        - 172.63
    - label: LSST i-band (n=5)
      color: '#db2777'
      style: points
      points:
      - - 0.0021
        - 2953.96
        - 350.69
      - - 0.0026
        - 3014.51
        - 341.29
      - - 0.0028
        - 3258.52
        - 331.22
      - - 14.0031
        - 2554.51
        - 238.89
      - - 31.9417
        - 1761.44
        - 166.61
    - label: LSST r-band (n=3)
      color: '#ea580c'
      style: points
      points:
      - - 0.9967
        - 2573.51
        - 211.6
      - - 6.9834
        - 2135.82
        - 153.19
      - - 12.9782
        - 1638.3
        - 182.67
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aooo-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (10 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aooo (Report No. 338195).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aooo (Report No. 338195); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aooo; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aooo` (Report No. `338195`, https://www.wis-tns.org/object/2026aooo), filed `2026-12-19` UTC as `Other` at J2000 `RA = 9.660265`, `Dec = -43.247968` (`LSST-AP-DO-171141211982659686`).
- **Rubin/LSST Light Curve:** `10` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r` spanning `31.94 d` from `2026-10-30 02:39:14` UTC (`g = 23.385 AB`) with peak `i = 22.62 AB` (`3258.5 nJy`, flux ratio `2.17x`). Full table in `findings/code/rubin-at2026aooo-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aooo-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
