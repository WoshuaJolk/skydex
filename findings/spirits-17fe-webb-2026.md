---
id: spirits-17fe-webb-2026
name: Webb sees a red source at the outburst SPIRITS 17fe
short_description: Nearly ten years after an infrared outburst in the galaxy NGC 7793, a red point of light shines at the same place
claim: Webb images of November 2026 show a red point source 4 mas from the 2018 Hubble position of the infrared transient SPIRITS 17fe (position error 35 mas). At 3.6 µm it is about 12 to 14 times fainter than the 2017 peak. Candidate late light of the transient.
claim_type: candidate
status: candidate
kind: transient-remnant-candidate
uat:
- Transient sources
- Infrared sources
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutouts:
  - src: findings/assets/spirits-17fe-webb-2026/hubble2016.webp
    label: Hubble WFC3 F160W · Apr 2016, before
  - src: findings/assets/spirits-17fe-webb-2026/webb2026.webp
    label: Webb NIRCam F150W · Nov 2026
  cutout_label: Same field (N up, E left)
  crosshair: false
  fov_arcsec: 2.46
  scale_label: 2.5″ field
  figure: findings/assets/spirits-17fe-webb-2026/figure.webp
  figure_caption: The place in Hubble images before and during the outburst, the change between them, and in Webb's image of November 2026. NASA/ESA/CSA/STScI.
coords:
  ra_deg: 359.436581
  dec_deg: -32.582949
identifiers:
- SPIRITS 17fe
- NGC 7793
summary_rows:
- label: distance from the outburst
  value: 4 mas
  dim: position error 35 mas
- label: 3.6 µm
  value: 5.1 µJy
  dim: November 2026, F360M; the 2017 peak was 69 µJy
- label: 1.5 µm
  value: 2.0 µJy
  dim: November 2026, F150W
- label: before the outburst
  value: no source
  dim: Hubble F160W, April 2016, 0.29 ± 0.47 µJy
- label: chance match
  value: 4.6%
  dim: 23 of 500 comparable places show a source in at least one filter; 3 of 500 one as bright
reproduce:
  files:
  - path: findings/code/spirits-17fe-webb-2026/photometry.csv
    label: Brightness in every filter
  data_inputs: JWST programme 10046 and HST programmes 14258 and 15330 (MAST)
credit:
  observed_by: 'NASA, ESA and CSA via STScI/MAST: JWST 10046 (Adam Leroy); HST 14258 (Howard Bond) and 15330 (Daniela Calzetti)'
  measured_by: Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: JWST NIRCam and MIRI, HST WFC3
  release: Public calibrated exposures, MAST
  usage_rules: Public archival data. Credit the observing programmes.
known_check:
  date: '2026-12-26'
  sources:
  - Skydex
  - arXiv
  - Crossref
  - DataCite
  - STScI programme pages
  result: The transient and its 2018 Hubble counterpart are in Bond et al. (2022). No published Webb measurement was found. ADS and SIMBAD could not be searched.
reported_to: not yet
---

## Plain-language summary

In 2017 the Spitzer telescope saw a star-like source flare up in infrared light in the galaxy NGC 7793. Such outbursts are rare, and some may be two stars merging. Webb photographed the galaxy in November 2026, and a red point of light shines at the same place. It is much fainter than the outburst was. It may be what the outburst left behind, still glowing, or a star that was there all along.

## Measurement

Subtracting the 2016 Hubble image from the one of January 2018 leaves the outburst alone. Its position, carried into Webb's images with nearby stars, falls 4 mas from the Webb source. The position error is 35 mas.

| Filter | Date | Brightness |
|---|---|---|
| Hubble F160W | 18 Apr 2016 | 0.29 ± 0.47 µJy |
| Hubble F160W | 16 Jan 2018 | 2.43 ± 0.49 µJy |
| Webb F150W | 10 Nov 2026 | 2.0 µJy |
| Webb F300M | 10 Nov 2026 | 4.2 µJy |
| Webb F335M | 7 Nov 2026 | 5.1 µJy |
| Webb F360M | 8 Nov 2026 | 5.1 µJy |
| Webb F770W, F1000W | 9 Nov 2026 | about 6 to 8 and 6 to 9 µJy |

Two separate reductions agree within about 12% in the NIRCam filters. The MIRI values depend on the method. F1130W and F2100W show no secure source.

Spitzer measured 69 µJy at 3.6 µm at the peak in March 2017. Webb's F360M value is 12 to 14 times lower.

## What it means and what is uncertain

The position and the fading at 3.6 µm favour a link with the outburst. The 2016 image speaks against a steady star of today's brightness. In a test with artificial stars, such a star would have been missed in about 2% of trials. A fainter star, a variable one or a companion could still supply part of the light, or a chance neighbour could supply all of it.

The source is red, and it shines out to 10 µm. This fits warm dust, but the data do not prove a merger, a temperature or a dust mass. At 1.5 to 1.6 µm the light in 2026 is similar to that of 2018, so no fading is claimed there.

A second Webb image in the same filters would show whether the source is still fading.

## Data

NASA, ESA and CSA via STScI/MAST. [Bond et al. (2022)](https://arxiv.org/abs/2202.11040) describe the outburst, its Hubble counterpart and the Spitzer light curve.

## Corrections

**27 December 2026:** The NIRCam dates in the table and in `photometry.csv` were wrong: we had given 4 November 2026 for every filter. The UTC dates are now taken from the exposure headers. The F187N value, listed only in the file, combines exposures of 7 and 8 November. The brightness values, the images and the MIRI dates are unchanged.

## AI disclosure

Google Gemini found and measured the source. OpenAI Codex reviewed it with separate code and corrected several values. Claude organised the work. Craig Vander Galien is responsible.
