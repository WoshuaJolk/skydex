---
id: gaia20bsc-ngc2403-brightening
name: Gaia20bsc, a slowly brightening blue star toward NGC 2403
short_description: A blue star toward the galaxy NGC 2403 brightened over about four years and does not move
claim: Hubble separates Gaia20bsc from a red neighbour 0.31 arcsec away and shows that the blue star brightened by 0.33 ± 0.06 mag in F814W between 2004 and 2018, before its peak in Gaia. A luminous blue variable in NGC 2403 is a candidate. No spectrum is known.
claim_type: candidate
status: candidate
kind: variable-star-candidate
uat:
- Variable stars
- Massive stars
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutouts:
  - src: findings/assets/gaia20bsc-ngc2403-brightening/hubble2004.webp
    label: Hubble F814W · Aug 2004
  - src: findings/assets/gaia20bsc-ngc2403-brightening/hubble2018.webp
    label: Hubble F814W · May 2018
  cutout_label: Same filter and stretch (N up, E left)
  crosshair: false
  fov_arcsec: 1.6
  scale_label: 1.6″ field
  figure: findings/assets/gaia20bsc-ngc2403-brightening/figure.webp
  figure_caption: Hubble images of 2004 and 2018 in the same filter, and the brightness measured by Gaia. NASA/ESA/STScI; Gaia Science Alerts.
coords:
  ra_deg: 114.237213
  dec_deg: 65.584512
identifiers:
- Gaia20bsc
- AT 2019aabm
- ZTF19aarsrcs
- Gaia DR4 1089775490971052544
summary_rows:
- label: F814W, August 2004
  value: 20.02 AB
  dim: Hubble
- label: F814W, May 2018
  value: 19.62 AB
  dim: Hubble
- label: Gaia, 2015 to 2017
  value: G = 19.53
  dim: median, includes the neighbour
- label: Gaia, brightest
  value: G = 18.68
  dim: January 2022, includes the neighbour
- label: Motion on the sky
  value: 0.07 ± 0.26 mas/yr
  dim: Gaia DR4
reproduce:
  files:
  - path: findings/code/gaia20bsc-ngc2403-brightening/photometry.csv
    label: Hubble and Gaia brightness
  data_inputs: HST programmes 10182 and 15166 (MAST), Gaia Science Alerts, Gaia DR4, ZTF alerts
credit:
  observed_by: 'NASA and ESA via STScI/MAST: HST 10182 and 15166 (Alex Filippenko); Gaia Science Alerts and ESA Gaia DR4; ZTF'
  measured_by: Craig Vander Galien
  found_by: Gaia Science Alerts (the variable); Craig Vander Galien (@CraigVG, the Hubble measurements)
data:
  survey: HST, Gaia, ZTF
  release: Public archives
  usage_rules: Public archival data. Credit the observing programmes and Gaia.
known_check:
  date: '2026-12-26'
  sources:
  - Skydex
  - arXiv
  - Crossref
  - DataCite
  - NED
  - VizieR catalogues
  - Rochester supernova pages
  result: Gaia and ZTF reported the variable, listed without a class. It was not found in the published lists of luminous variable stars of NGC 2403 that were checked, and no spectrum or paper on it was found. The Transient Name Server, ADS and SIMBAD could not be read directly.
reported_to: not yet
---

## Plain-language summary

The Gaia satellite saw a star-like source toward the nearby galaxy NGC 2403 become brighter from about 2018 to 2022, and then slowly fade. Nobody has said what it is. Hubble images show two stars very close together at that place. The blue one is the star that changed. It looks like a very luminous star in NGC 2403 going through a slow outburst. A spectrum is needed to know.

## Measurement

| Telescope | Date | Blue star | Red neighbour |
|---|---|---|---|
| Hubble F814W | 17 Aug 2004 | 20.02 AB | 20.43 AB |
| Hubble F814W | 30 May 2018 | 19.62 AB | 20.34 AB |
| Change, corrected for the two cameras | | 0.33 ± 0.06 mag brighter | 0.05 ± 0.06 mag, no change |

Gaia cannot separate the two stars. It measured G = 19.53 before 2018, 18.68 at the brightest in January 2022 and about 19.0 at the end of 2023.

The blue star shows no motion: 0.07 ± 0.26 mas per year in Gaia DR4, and 0.09 ± 0.18 mas per year between the Hubble images. An earlier Gaia release (DR3) listed a motion, which DR4 does not confirm.

In 2004 it was 0.35 mag brighter in the hydrogen filter F658N than other stars of its colour, a 3.7 sigma excess.

## What it means and what is uncertain

At the distance of NGC 2403 (3.18 Mpc) the peak corresponds to absolute magnitude about -8.8, neighbour included. The star became redder as it brightened, and it shows hydrogen emission. Both are typical of luminous blue variables, which are massive unstable stars.

A star of our own galaxy in front is unlikely, since almost none in this direction are both blue and motionless. A distant active galaxy behind NGC 2403 is not fully excluded: Gaia's automatic classification of variables gives that label, while Gaia's other classifier calls the source a star.

A spectrum that separates the two stars would settle it.

## Data

NASA and ESA via STScI/MAST, [Gaia Science Alerts](https://gsaweb.ast.cam.ac.uk/alerts/alert/Gaia20bsc/), ESA Gaia DR4 and the Zwicky Transient Facility.

## AI disclosure

OpenAI Codex found the case and made the first measurements. Google Gemini reviewed it with separate code and separated the two stars. Claude organised the work and wrote this text. Craig Vander Galien is responsible.
