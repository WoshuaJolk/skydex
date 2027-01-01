---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aooe-transient
name: Rubin LSSTCam AT 2026aooe
short_description: WIS-TNS AT 2026aooe (PSN, g,i,r,z, 24 dets, 28.95 d, peak 22.673 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aooe (Report No. 338185, submitted
  as possible supernova (PSN)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141211974271059). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 24 epochs across g,i,r,z-LSST over 28.95 d (first 2026-10-30 02:39:14 UTC at g=24.339 AB; peak
  z=22.67 AB, flux ratio 7.26x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 9.966696 -45.017676
  cutouts:
  - src: findings/assets/rubin-at2026aooe-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aooe
coords:
  ra_deg: 9.966696
  dec_deg: -45.017676
  epoch_mjd: 61343.1106
identifiers:
- AT 2026aooe
- TNS Report 338185
- LSST-AP-DO-171141211974271059
- ICRS 9.966696 -45.017676
summary_rows:
- label: WIS-TNS
  value: AT 2026aooe (Report No. 338185)
  dim: 'Category: PSN · Filed 2026-12-19 UTC · First g=24.339 AB'
- label: Rubin/LSST
  value: 24 clean dets · g,i,r,z · 28.95 d
  dim: Peak z=22.67 AB (3097 nJy) · ratio 7.26x
- label: First epoch
  value: 2026-10-30 02:39:14 UTC
  dim: MJD 61343.1106 · internal LSST-AP-DO-171141211974271059
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aooe (PSN) · 24 LSST g,i,r,z dets · 28.95 d · peak 22.67 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61343.11
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=4)
      color: '#16a34a'
      style: points
      points:
      - - 0.0
        - 667.49
        - 128.25
      - - 0.0003
        - 684.73
        - 127.21
      - - 9.9862
        - 709.76
        - 118.81
      - - 14.0013
        - 426.62
        - 80.03
    - label: LSST i-band (n=8)
      color: '#db2777'
      style: points
      points:
      - - 0.0021
        - 2711.87
        - 291.12
      - - 0.0023
        - 2930.18
        - 302.28
      - - 0.0026
        - 2916.81
        - 290.58
      - - 0.0028
        - 2952.86
        - 289.58
      - - 11.9875
        - 1716.04
        - 300.64
      - - 11.988
        - 2018.54
        - 270.1
      - - 14.0031
        - 1999.17
        - 191.65
      - - 14.0036
        - 2203.77
        - 204.96
    - label: LSST r-band (n=7)
      color: '#ea580c'
      style: points
      points:
      - - 0.9962
        - 2596.41
        - 157.61
      - - 0.9967
        - 2670.67
        - 165.1
      - - 6.9834
        - 2035.22
        - 107.64
      - - 8.9909
        - 1999.73
        - 209.03
      - - 12.9778
        - 1865.38
        - 141.87
      - - 12.9782
        - 1842.98
        - 142.46
      - - 28.9476
        - 727.21
        - 141.87
    - label: LSST z-band (n=5)
      color: '#2563eb'
      style: points
      points:
      - - 0.9986
        - 3097.43
        - 314.67
      - - 0.999
        - 2485.7
        - 297.08
      - - 6.9889
        - 2750.14
        - 322.98
      - - 6.9894
        - 2556.24
        - 306.01
      - - 12.9759
        - 2140.87
        - 403.27
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aooe-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (24 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aooe (Report No. 338185).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aooe (Report No. 338185); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aooe; classified as PSN pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aooe` (Report No. `338185`, https://www.wis-tns.org/object/2026aooe), filed `2026-12-19` UTC as `PSN` at J2000 `RA = 9.966696`, `Dec = -45.017676` (`LSST-AP-DO-171141211974271059`).
- **Rubin/LSST Light Curve:** `24` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r,z` spanning `28.95 d` from `2026-10-30 02:39:14` UTC (`g = 24.339 AB`) with peak `z = 22.67 AB` (`3097.4 nJy`, flux ratio `7.26x`). Full table in `findings/code/rubin-at2026aooe-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aooe-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
