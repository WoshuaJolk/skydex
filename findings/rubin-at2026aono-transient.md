---
superseded_by: rubin-lsstcam-20-vetted-tns-transients
id: rubin-at2026aono-transient
name: Rubin LSSTCam AT 2026aono
short_description: WIS-TNS AT 2026aono (Other, i, 13 dets, 35.97 d, peak 22.35 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aono (Report No. 338168, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171202835221315588). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 13 epochs across i-LSST over 35.97 d (first 2026-11-13 08:01:44 UTC at i=22.350 AB; peak i=22.35
  AB, flux ratio 1.95x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker, Swift LSXPS,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 150.027123 +3.091327
  cutouts:
  - src: findings/assets/rubin-at2026aono-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aono
coords:
  ra_deg: 150.027123
  dec_deg: 3.091327
  epoch_mjd: 61357.3345
identifiers:
- AT 2026aono
- TNS Report 338168
- LSST-AP-DO-171202835221315588
- ICRS 150.027123 +3.091327
summary_rows:
- label: WIS-TNS
  value: AT 2026aono (Report No. 338168)
  dim: 'Category: Other · Filed 2026-12-19 UTC · First i=22.350 AB'
- label: Rubin/LSST
  value: 13 clean dets · i · 35.97 d
  dim: Peak i=22.35 AB (4170 nJy) · ratio 1.95x
- label: First epoch
  value: 2026-11-13 08:01:44 UTC
  dim: MJD 61357.3345 · internal LSST-AP-DO-171202835221315588
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aono (Other) · 13 LSST i dets · 35.97 d · peak 22.35 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61357.33
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST i-band (n=13)
      color: '#db2777'
      style: points
      points:
      - - 0.0
        - 4170.36
        - 350.45
      - - 23.928
        - 2508.12
        - 285.44
      - - 23.9723
        - 2134.05
        - 255.9
      - - 23.9738
        - 2459.42
        - 224.19
      - - 23.9758
        - 2402.05
        - 243.57
      - - 24.9652
        - 2270.07
        - 237.11
      - - 24.9686
        - 2720.08
        - 251.43
      - - 24.976
        - 2564.11
        - 256.57
      - - 25.9909
        - 2215.55
        - 178.16
      - - 35.9108
        - 2549.73
        - 260.29
      - - 35.9185
        - 2522.57
        - 239.23
      - - 35.9223
        - 2485.66
        - 273.6
      - - 35.9734
        - 2446.86
        - 217.3
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aono-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (13 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aono (Report No. 338168).
known_check:
  date: '2026-12-19'
  sources:
  - 'WIS-TNS: Registered on 2026-12-19 UTC as AT 2026aono (Report No. 338168); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aono; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aono` (Report No. `338168`, https://www.wis-tns.org/object/2026aono), filed `2026-12-19` UTC as `Other` at J2000 `RA = 150.027123`, `Dec = +3.091327` (`LSST-AP-DO-171202835221315588`).
- **Rubin/LSST Light Curve:** `13` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i` spanning `35.97 d` from `2026-11-13 08:01:44` UTC (`i = 22.350 AB`) with peak `i = 22.35 AB` (`4170.4 nJy`, flux ratio `1.95x`). Full table in `findings/code/rubin-at2026aono-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aono-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
