---
id: rubin-long-plateau-hendrik
name: 'Rubin 170587117094174806 and 170587117029687466: two faint transients with almost constant light for six months'
short_description: Two Rubin transients near 23 mag, nearly flat from June to December 2026, on tiny Euclid galaxies
claim: Rubin 170587117094174806 and 170587117029687466 were first detected in late June 2026 and were still visible in late December. The first one stayed at i = 22.9 and r = 23.3 within the errors. The second one faded slowly, by about 0.5 mag in r. Euclid images from 2024/25 show only very faint galaxies at both positions, about 27.1 and 26.1 mag. Distant superluminous supernovae stretched by time dilation are possible, as are nearer supernovae with dense gas around them. The redshifts are unknown.
claim_type: new discovery
status: candidate
kind: transient
uat:
- Transient sources
- Supernovae
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutout: findings/assets/rubin-long-plateau-hendrik/a2.webp
  cutouts:
  - src: findings/assets/rubin-long-plateau-hendrik/a1.webp
    label: J0403 before, stacked Rubin templates, 6 arcsec wide
  - src: findings/assets/rubin-long-plateau-hendrik/a2.webp
    label: J0403 since June 2026, stacked Rubin exposures, 6 arcsec wide
  - src: findings/assets/rubin-long-plateau-hendrik/b1.webp
    label: J0401 before, 6 arcsec wide
  - src: findings/assets/rubin-long-plateau-hendrik/b2.webp
    label: J0401 since June 2026, 6 arcsec wide
  - src: findings/assets/rubin-long-plateau-hendrik/f1.webp
    label: J0403, Euclid 2024/25 before the outburst, 60 arcsec wide, north up
  cutout_label: J0403 since June 2026, stacked Rubin exposures, 6 arcsec wide
  crosshair: false
  survey: auto
coords:
  ra_deg: 60.9537
  dec_deg: -49.91767
  epoch_mjd: 61400.0
identifiers:
- Rubin 170587117094174806
- Rubin 170587117029687466
summary_rows:
- label: J0403
  value: i 22.9, r 23.3, nearly constant
  dim: RA 60.95370, Dec -49.91767
- label: J0401
  value: i 23.4, slow fading in r
  dim: RA 60.27254, Dec -48.16890
- label: Seen
  value: late June to late December 2026
  dim: no data from mid July to late October
- label: Hosts
  value: 27.1 and 26.1 mag in Euclid, 0.12 and 0.27 arcsec away
viewer_data:
  export_pill: Rubin
  plot:
    mode: scatter
    x_label: Year
    y_label: Difference flux (microjansky)
    series:
    - label: J0403 i
      color: '#b8862b'
      style: points
      points:
      - - 2026.483
        - 2.7781
      - - 2026.8272
        - 2.5157
      - - 2026.8272
        - 2.4166
      - - 2026.8439
        - 2.7066999999999997
      - - 2026.8548
        - 2.4833000000000003
      - - 2026.8603
        - 2.8263000000000003
      - - 2026.9042
        - 2.4455
      - - 2026.9042
        - 2.8664
      - - 2026.9094
        - 2.1825
      - - 2026.9149
        - 2.3841
      - - 2026.9372
        - 2.7298
      - - 2026.9532
        - 3.1184000000000003
      - - 2026.983
        - 2.4829
      - - 2026.9859
        - 2.5159000000000002
    - label: J0403 r
      color: '#c2513f'
      style: points
      points:
      - - 2026.5186
        - 1.7655
      - - 2026.8301
        - 1.6545999999999998
      - - 2026.8436
        - 1.7732999999999999
      - - 2026.8438
        - 2.0086
      - - 2026.8438
        - 1.9088
      - - 2026.8466
        - 1.7555999999999998
      - - 2026.8524
        - 1.8645999999999998
      - - 2026.863
        - 1.4664000000000001
      - - 2026.8685
        - 1.7077
      - - 2026.9286
        - 1.4482000000000002
      - - 2026.934
        - 1.6499000000000001
      - - 2026.9509
        - 2.0082999999999998
    - label: J0401 i
      color: '#5f8f6e'
      style: points
      points:
      - - 2026.483
        - 2.0867
      - - 2026.8272
        - 1.5535999999999999
      - - 2026.8439
        - 1.9261
      - - 2026.8548
        - 1.4177
      - - 2026.8603
        - 1.7705
      - - 2026.9094
        - 1.6536
      - - 2026.9149
        - 1.7546
      - - 2026.9532
        - 1.8235
      - - 2026.9643
        - 1.7306
      - - 2026.9644
        - 1.9304000000000001
      - - 2026.9721
        - 1.3097999999999999
      - - 2026.9833
        - 1.0615
      - - 2026.9859
        - 1.7642
      - - 2026.9859
        - 1.8177999999999999
      - - 2026.9861
        - 1.4904000000000002
    - label: J0401 r
      color: '#8a5a9e'
      style: points
      points:
      - - 2026.5186
        - 1.5199
      - - 2026.5186
        - 1.5123
      - - 2026.8301
        - 0.8468
      - - 2026.8436
        - 1.1267
      - - 2026.8438
        - 1.6439000000000001
      - - 2026.8438
        - 0.8589
      - - 2026.8466
        - 0.9187000000000001
      - - 2026.8524
        - 1.0791
      - - 2026.863
        - 0.8493999999999999
      - - 2026.8685
        - 0.8777999999999999
      - - 2026.9286
        - 0.8953
      - - 2026.9286
        - 0.9186
      - - 2026.9509
        - 0.7351
reproduce:
  command: python3 findings/code/rubin-long-plateau-hendrik/analyze.py
  files:
  - path: findings/code/rubin-long-plateau-hendrik/analyze.py
    label: Early and late magnitudes
  - path: findings/code/rubin-long-plateau-hendrik/rubin.csv
    label: Rubin fluxes per exposure
  - path: findings/code/rubin-long-plateau-hendrik/README.md
    label: What each file contains
  repo: null
  data_inputs: Rubin Observatory alerts and forced photometry through the Fink broker, Euclid Q1 images.
credit:
  observed_by: Vera C. Rubin Observatory, Fink, ESA Euclid
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archive data
  found_by: Hendrik (@Ginandstocks) with Claude, by searching recent Rubin alerts for objects that stay bright for unusually long
data:
  survey: Rubin LSST, Euclid
  release: Rubin alerts up to 27 December 2026, Euclid Q1
  usage_rules: public data; derived measurements and small cutouts only
known_check:
  date: '2026-12-27'
  sources:
  - Skydex main and pull requests, by position
  - AAVSO VSX (mirror copy, not up to date)
  - Transient Name Server (mirror copy, up to 25 December)
  - Zenodo
  result: No report found for either object. SIMBAD could not be queried.
reported_to: not yet
---

## Plain-language summary
Two new points of light appeared in June 2026 and have hardly faded since. Ordinary supernovae lose most of their light within such a time. Older deep images show only tiny, very faint galaxies at both places. These could be extremely bright explosions at a great distance, where the expansion of the universe makes everything look slower. They could also be unusual, slow supernovae closer to us.

## Evidence
- **Real and not moving.** Each object was measured on dozens of Rubin exposures in four bands, always at the same place.
- **New.** Both are missing in the Rubin templates and in Euclid images from 2024/25.
- **Slow.** The light changes little between late June and late December 2026.

Output of the script:
- J0403: 45 measurements, MJD 61217.4 to 61401.1
- J0403 g: June/July 23.92 (±0.13), October to December 24.19 (±0.06)
- J0403 r: June/July 23.28 (±0.13), October to December 23.35 (±0.03)
- J0403 i: June/July 22.85 (±0.09), October to December 22.88 (±0.03)
- J0403 z: October to December 22.67 (±0.06)
- J0401: 53 measurements, MJD 61217.4 to 61401.2
- J0401 g: June/July 24.40 (±0.17), October to December 24.64 (±0.11)
- J0401 r: June/July 23.45 (±0.10), October to December 23.99 (±0.05)
- J0401 i: June/July 23.15 (±0.11), October to December 23.35 (±0.04)
- J0401 z: October to December 23.31 (±0.08)

## Limits
- There are no data between mid July and late October, so a peak in between could have been missed.
- No spectrum and no redshift. At redshift 1.5 the brightness would be near -21.
- J0403 lies only 0.12 arcsec from the center of its faint galaxy, so an outburst of its nucleus is not excluded.

## Confidence
- **Real, new and long-lasting:** very high.
- **Distant superluminous supernovae:** possible.

## What would help now
A spectrum with an 8 meter telescope while both are still near 23 mag.
