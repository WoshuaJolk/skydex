---
id: sn-2008bk-webb-2026-source
name: Faint light at the place of supernova 2008bk
short_description: Webb sees a faint source where a star in the galaxy NGC 7793 exploded in 2008
claim: NIRCam F150W images of 4 November 2026 show a 160 ± 30 nJy source 7 mas from the 2011 Hubble position of SN 2008bk, inside the 16 mas position error. Candidate late light of the supernova or a companion star; a chance star is possible.
claim_type: candidate
status: candidate
kind: supernova-late-emission-candidate
uat:
- Type II supernovae
- Supernova remnants
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutouts:
  - src: findings/assets/sn-2008bk-webb-2026-source/hubble2011.webp
    label: Hubble WFC3 F555W · May 2011
  - src: findings/assets/sn-2008bk-webb-2026-source/webb2026.webp
    label: Webb NIRCam F150W · 4 Nov 2026
  cutout_label: Same field, different filters (N up, E left)
  crosshair: false
  fov_arcsec: 1.05
  scale_label: 1.05″ field
  figure: findings/assets/sn-2008bk-webb-2026-source/figure.webp
  figure_caption: The supernova position in Hubble images of 2011 and 2017 and on two Webb detectors in 2026. The circle is the 40.7 mas search radius. NASA/ESA/CSA/STScI.
coords:
  ra_deg: 359.460405
  dec_deg: -32.555779
identifiers:
- SN 2008bk
- NGC 7793
summary_rows:
- label: F150W
  value: 160 ± 30 nJy
  dim: 4 November 2026; a second reduction gives 182 ± 30 nJy
- label: distance from the supernova
  value: 7 mas
  dim: position error 16 mas
- label: chance match
  value: 2.7%
  dim: 12 of 447 comparable places show a source in at least one of five filters
- label: F360M
  value: not detected
  dim: 90% of 654 nJy test sources recovered
- label: Hubble, 2011 to 2017
  value: 0.5 to 0.7 mag fainter
  dim: F555W; 0.3 to 0.4 mag in F814W, range over reductions
reproduce:
  files:
  - path: findings/code/sn-2008bk-webb-2026-source/photometry.csv
    label: Brightness and limits in every filter
  data_inputs: JWST programme 10046 and HST programmes 12196, 12285 and 14668 (MAST)
credit:
  observed_by: 'NASA, ESA and CSA via STScI/MAST: JWST 10046 (Adam Leroy); HST 12196 (David Radburn-Smith), 12285 (Roberto Soria) and 14668 (Alex Filippenko)'
  measured_by: Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: JWST NIRCam and MIRI, HST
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
  result: No published Webb measurement of SN 2008bk was found, and no published brightness of the central source in the 2017 Hubble images. ADS and SIMBAD could not be searched. A thesis of October 2026 that studies SN 2008bk (doi 10.17034/32631630) could not be opened.
reported_to: not yet
---

## Plain-language summary

In 2008 a red star of about eight solar masses exploded in the galaxy NGC 7793, some 12 million light-years away. Webb photographed the galaxy in November 2026, and a faint point of light lies at the place of the explosion. It may be the last light of the supernova, a companion star that survived, or light from the explosion reflected by dust. It could also be an unrelated star: about one comparable place in 37 shows a source by chance.

## Measurement

The position comes from Hubble images of 2011, where the supernova sits inside its light echo. Stars common to both telescopes carry it into the Webb images with an error of 16 mas. (The catalogue position of the supernova is 1.2 arcsec off.) The F150W source is 7 mas away and appears on two NIRCam detectors with the same brightness.

| Filter | Date | Result |
|---|---|---|
| F150W | 4 Nov 2026 | 160 ± 30 nJy |
| F187N | 3 and 4 Nov 2026 | 897 ± 238 nJy, below our threshold |
| F300M | 4 Nov 2026 | not detected, limit 604 nJy |
| F335M | 3 Nov 2026 | not detected, limit 727 nJy |
| F360M | 3 and 4 Nov 2026 | not detected, limit 654 nJy |
| F770W, F1000W | 9 Nov 2026 | not detected, limits about 2.9 and 3.7 µJy |
| F1130W, F2100W | 9 Nov 2026 | not detected, limits about 16 and 67 µJy |

The NIRCam limits are the brightness at which 90% of artificial sources were recovered. The MIRI limits are estimates from comparison places in the same images.

Hubble shows the central source fading between May 2011 and May 2017, from 24.00 to 24.71 mag (AB) in F555W and from 24.32 to 24.79 in F814W.

## What it means and what is uncertain

The Hubble fading shows that part of the 2011 light came from the supernova or its echo. What was left in 2017 may be supernova light, a star, or both. Continuing the fading to 2026 gives about the F150W brightness that Webb measured, but a constant companion star fits as well. The light echo known from 2011 should now lie well outside the source, but other dust could make a closer one.

The infrared limits show no sign of bright warm dust. Very cold dust or dust behind thick material would escape them. The F187N filter covers a hydrogen line, and the excess there is too weak to claim it.

F150W images at another orientation would show whether the source is fading. A spectrum near 1.9 µm could tell hydrogen emission from starlight.

## Data

NASA, ESA and CSA via STScI/MAST. The position rests on the identification by [Van Dyk (2013)](https://arxiv.org/abs/1305.6639). The vanished star was described by [Mattila et al. (2010)](https://arxiv.org/abs/1011.5494) and [Van Dyk et al. (2012)](https://arxiv.org/abs/1011.5873).

## Corrections

**27 December 2026:** Three NIRCam dates in the table and in `photometry.csv` were wrong: we had given 4 November 2026 for F187N, F335M and F360M. The UTC dates are now taken from the exposure headers. The measured values, the limits, the F150W and F300M dates and the MIRI dates are unchanged.

## AI disclosure

OpenAI Codex found and measured the candidate. Google Gemini reviewed it with separate code and added the MIRI limits. Claude organised the work. Craig Vander Galien is responsible.
