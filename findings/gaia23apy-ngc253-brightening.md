---
id: gaia23apy-ngc253-brightening
name: Gaia23apy, a slowly brightening blue star toward NGC 253
short_description: A blue star toward the galaxy NGC 253 rose slowly to a peak in 2023 and does not move
claim: Hubble images show the blue star Gaia23apy 1.1 mag brighter in F814W in September 2025 than in 2006, with no motion over 14 years. Its listing as a cataclysmic variable is doubtful; a luminous variable star in NGC 253 is a candidate. No spectrum is known.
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
  - src: findings/assets/gaia23apy-ngc253-brightening/hubble2006.webp
    label: Hubble F814W · Sep 2006
  - src: findings/assets/gaia23apy-ngc253-brightening/hubble2025.webp
    label: Hubble F814W · Sep 2025
  cutout_label: Same filter and stretch (N up, E left)
  crosshair: false
  fov_arcsec: 1.6
  scale_label: 1.6″ field
  figure: findings/assets/gaia23apy-ngc253-brightening/figure.webp
  figure_caption: Hubble images of 2006 and 2025 in the same filter, and the brightness measured by Gaia. NASA/ESA/STScI; Gaia Science Alerts.
coords:
  ra_deg: 11.942578
  dec_deg: -25.225967
identifiers:
- Gaia23apy
- AT 2022aeji
- Gaia DR4 2345531466262300416
summary_rows:
- label: F814W, September 2006
  value: 21.23 AB
  dim: Hubble
- label: F814W, November 2020
  value: 21.05 AB
  dim: Hubble
- label: F814W, September 2025
  value: 20.10 AB
  dim: Hubble
- label: Gaia, brightest
  value: G = 18.72
  dim: 20 May 2023, one measurement
- label: Motion on the sky
  value: 0.02 ± 0.17 mas/yr
  dim: Hubble, 2006 to 2020
reproduce:
  files:
  - path: findings/code/gaia23apy-ngc253-brightening/photometry.csv
    label: Hubble and Gaia brightness
  data_inputs: HST programmes 10915, 15938 and 17809, JWST programme 10046 (MAST), Gaia Science Alerts, Gaia DR4
credit:
  observed_by: 'NASA, ESA and CSA via STScI/MAST: HST 10915 (Julianne Dalcanton), 15938 (Burcin Mutlu-Pakdil) and 17809 (David Thilker), JWST 10046 (Adam Leroy); Gaia Science Alerts and ESA Gaia DR4'
  measured_by: Craig Vander Galien
  found_by: Gaia Science Alerts (the variable); Craig Vander Galien (@CraigVG, the Hubble measurements)
data:
  survey: HST, JWST MIRI, Gaia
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
  result: Gaia reported the brightening, and the lists that copy the Transient Name Server call it a cataclysmic variable. No spectrum or paper on it was found. The Transient Name Server, ADS and SIMBAD could not be read directly.
reported_to: not yet
---

## Plain-language summary

The Gaia satellite saw a star-like source toward the galaxy NGC 253 become brighter from 2021 until May 2023. It was listed as a small double star in our own galaxy. Hubble had already photographed a blue star at that place in 2006, and photographed it again in 2020 and 2025. The star has not moved, lies in a group of young stars of NGC 253, and rose over about two years. This would fit a very luminous, unstable star in NGC 253. A spectrum is needed to know.

## Measurement

| Telescope | Date | Brightness |
|---|---|---|
| Hubble F814W | 9 Sep 2006 | 21.23 AB |
| Hubble F814W | 5 Nov 2020 | 21.05 AB |
| Hubble F814W | 2 Sep 2025 | 20.10 AB |
| Gaia G | 2014 to 2017 | 20.48, median |
| Gaia G | 20 May 2023 | 18.72, brightest, one measurement |
| Webb F1000W | 2026 | not seen, below 16 µJy |

Corrected for the two cameras, the star was 1.12 ± 0.08 mag brighter in 2025 than in 2006. The 2025 value comes from one exposure. Between 2006 and 2020 it moved by 0.02 ± 0.17 mas per year, which is no motion.

## What it means and what is uncertain

At the distance of NGC 253 (3.56 Mpc) the peak corresponds to absolute magnitude about -9.0. In 2025 the star was brighter and slightly redder than in 2006, as expected for a luminous blue variable. No colour was measured at the peak itself.

A cataclysmic variable in our own galaxy would normally show a motion. A distant active galaxy behind NGC 253 would normally be seen by Webb at 10 µm, and nothing is there. Neither argument is a proof.

Another slowly brightening source in the same galaxy, Gaia22cbg, was also listed as a cataclysmic variable. It is bright in the infrared, and this one is not.

A spectrum would settle whether the star belongs to NGC 253.

## Data

NASA, ESA and CSA via STScI/MAST, [Gaia Science Alerts](https://gsaweb.ast.cam.ac.uk/alerts/alert/Gaia23apy/) and ESA Gaia DR4.

## AI disclosure

OpenAI Codex found the case and made the first measurements. Google Gemini reviewed it with separate code and added the 2006 images. Claude organised the work and wrote this text. Craig Vander Galien is responsible.
