---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aopi-transient
name: Rubin LSSTCam AT 2026aopi
short_description: WIS-TNS AT 2026aopi (Other, g,i,r, 5 dets, 24.96 d, peak 23.413 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aopi (Report No. 338216, submitted
  as other transient (Other)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171171984710303813). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 5 epochs across g,i,r-LSST over 24.96 d (first 2026-11-06 02:15:16 UTC at r=24.192 AB; peak
  i=23.41 AB, flux ratio 2.88x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 11.512986 -44.374768
  cutouts:
  - src: findings/assets/rubin-at2026aopi-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aopi
coords:
  ra_deg: 11.512986
  dec_deg: -44.374768
  epoch_mjd: 61350.0939
identifiers:
- AT 2026aopi
- TNS Report 338216
- LSST-AP-DO-171171984710303813
- ICRS 11.512986 -44.374768
summary_rows:
- label: WIS-TNS
  value: AT 2026aopi (Report No. 338216)
  dim: 'Category: Other · Filed 2026-12-20 UTC · First r=24.192 AB'
- label: Rubin/LSST
  value: 5 clean dets · g,i,r · 24.96 d
  dim: Peak i=23.41 AB (1566 nJy) · ratio 2.88x
- label: First epoch
  value: 2026-11-06 02:15:16 UTC
  dim: MJD 61350.0939 · internal LSST-AP-DO-171171984710303813
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aopi (Other) · 5 LSST g,i,r dets · 24.96 d · peak 23.41 AB
  plot:
    mode: timeseries
    x_label: Days since MJD 61350.09
    y_label: Difference flux (nJy)
    y_ref: 0
    legend_pos: top-right
    series:
    - label: LSST g-band (n=1)
      color: '#16a34a'
      style: points
      points:
      - - 24.9556
        - 542.84
        - 99.0
    - label: LSST i-band (n=2)
      color: '#db2777'
      style: points
      points:
      - - 3.0052
        - 1565.54
        - 260.91
      - - 24.9579
        - 825.22
        - 146.1
    - label: LSST r-band (n=2)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 764.08
        - 112.71
      - - 21.9647
        - 1170.13
        - 160.21
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aopi-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (5 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aopi (Report No. 338216).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aopi (Report No. 338216); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aopi; classified as Other pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aopi` (Report No. `338216`, https://www.wis-tns.org/object/2026aopi), filed `2026-12-20` UTC as `Other` at J2000 `RA = 11.512986`, `Dec = -44.374768` (`LSST-AP-DO-171171984710303813`).
- **Rubin/LSST Light Curve:** `5` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `g,i,r` spanning `24.96 d` from `2026-11-06 02:15:16` UTC (`r = 24.192 AB`) with peak `i = 23.41 AB` (`1565.5 nJy`, flux ratio `2.88x`). Full table in `findings/code/rubin-at2026aopi-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aopi-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
