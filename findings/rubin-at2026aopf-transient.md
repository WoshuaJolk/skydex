---
superseded_by: rubin-lsstcam-28-alerce-tns-transients
id: rubin-at2026aopf-transient
name: Rubin LSSTCam AT 2026aopf
short_description: WIS-TNS AT 2026aopf (PSN, i,r, 8 dets, 15.97 d, peak 21.539 AB) in public Rubin/LSST
  alerts
claim: 'Candidate extragalactic transient registered on WIS-TNS as AT 2026aopf (Report No. 338213, submitted
  as possible supernova (PSN)) from public Vera C. Rubin Observatory / LSSTCam difference-imaging alerts
  via ALeRCE (LSST-AP-DO-171141198451834987). Clean positive detections (S/N >= 5, no negative/dipole/pixel/glint/SSObject
  flags): 8 epochs across i,r-LSST over 15.97 d (first 2026-10-30 01:23:06 UTC at r=22.438 AB; peak r=21.54
  AB, flux ratio 2.44x). Cross-checks yielded 0 Gaia DR4, VSX, Milliquas, IAU CPS SatChecker, Swift LSXPS,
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
  cutout_label: Legacy Survey DR10 host cutout (15" FOV); crosshair marks J2000 346.754821 -6.207736
  cutouts:
  - src: findings/assets/rubin-at2026aopf-transient/dr10_cutout.jpg
    label: Legacy Survey DR10 (15" FOV) · AT 2026aopf
coords:
  ra_deg: 346.754821
  dec_deg: -6.207736
  epoch_mjd: 61343.0577
identifiers:
- AT 2026aopf
- TNS Report 338213
- LSST-AP-DO-171141198451834987
- ICRS 346.754821 -6.207736
summary_rows:
- label: WIS-TNS
  value: AT 2026aopf (Report No. 338213)
  dim: 'Category: PSN · Filed 2026-12-20 UTC · First r=22.438 AB'
- label: Rubin/LSST
  value: 8 clean dets · i,r · 15.97 d
  dim: Peak r=21.54 AB (8796 nJy) · ratio 2.44x
- label: First epoch
  value: 2026-10-30 01:23:06 UTC
  dim: MJD 61343.0577 · internal LSST-AP-DO-171141198451834987
- label: Archival vet
  value: 0 Gaia DR4 / VSX / MQ / SAT / LSXPS / RFC
  dim: Unclaimed on live WIS-TNS API prior to submission; no spectrum
viewer_data:
  export_pill: AT 2026aopf (PSN) · 8 LSST i,r dets · 15.97 d · peak 21.54 AB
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
      - - 0.0259
        - 3603.52
        - 270.13
      - - 10.9644
        - 7906.13
        - 386.67
      - - 12.9913
        - 8459.22
        - 260.29
      - - 15.9569
        - 8303.57
        - 263.96
    - label: LSST r-band (n=4)
      color: '#ea580c'
      style: points
      points:
      - - 0.0
        - 3845.58
        - 159.6
      - - 0.0009
        - 3684.99
        - 158.09
      - - 10.9763
        - 8796.04
        - 304.49
      - - 15.9695
        - 8056.82
        - 206.24
reproduce:
  command: null
  files:
  - path: findings/code/rubin-at2026aopf-transient/photometry.csv
    label: Clean S/N >= 5 ALeRCE LSST difference-flux light curve (8 rows)
  data_inputs: Public Vera C. Rubin Observatory / LSSTCam alert stream via ALeRCE; Legacy Survey DR10
    cutout; WIS-TNS discovery certificate.
credit:
  observed_by: Vera C. Rubin Observatory / LSSTCam (public alert stream via ALeRCE).
  measured_by: '@pmcao (UIUC), Ayan Mitra (NCSA/UIUC).'
  found_by: '@pmcao.'
data:
  survey: Vera C. Rubin Observatory / LSST (ALeRCE alert broker)
  release: Public alert stream (difference imaging)
  usage_rules: Public data; WIS-TNS certificate AT 2026aopf (Report No. 338213).
known_check:
  date: '2026-12-20'
  sources:
  - 'WIS-TNS: Registered on 2026-12-20 UTC as AT 2026aopf (Report No. 338213); 0 matches within 15 arcsec
    on live API search prior to submission.'
  - 'Multi-catalog vet: 0 matches in Gaia DR4 (3-5 arcsec), VSX (15 arcsec), Milliquas/BZCAT (15 arcsec),
    IAU CPS SatChecker (0.1 deg), Swift LSXPS (30 arcsec), or Astrogeo RFC (15 arcsec).'
  result: Unclaimed prior to AT 2026aopf; classified as PSN pending spectroscopy.
---

## Discovery & Verification

- **WIS-TNS Registration:** `AT 2026aopf` (Report No. `338213`, https://www.wis-tns.org/object/2026aopf), filed `2026-12-20` UTC as `PSN` at J2000 `RA = 346.754821`, `Dec = -6.207736` (`LSST-AP-DO-171141198451834987`).
- **Rubin/LSST Light Curve:** `8` clean positive detections (`S/N >= 5`, zero negative/dipole/pixel/glint/solar-system flags) across `i,r` spanning `15.97 d` from `2026-10-30 01:23:06` UTC (`r = 22.438 AB`) with peak `r = 21.54 AB` (`8796.0 nJy`, flux ratio `2.44x`). Full table in `findings/code/rubin-at2026aopf-transient/photometry.csv`.
- **Host & Archival Vetting:** Visual cutout inspection in Legacy Survey DR10 (`15"` FOV, `findings/assets/rubin-at2026aopf-transient/dr10_cutout.jpg`). Zero archival counterparts in Gaia DR4, VSX, Milliquas, SatChecker, Swift LSXPS, or Astrogeo RFC at the time of submission.
- **Caveats:** No spectroscopic classification or host redshift yet.
