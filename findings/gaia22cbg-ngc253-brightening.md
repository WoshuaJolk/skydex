---
id: gaia22cbg-ngc253-brightening
name: Gaia22cbg brightens slowly, with an infrared source at its place
short_description: A source toward the galaxy NGC 253 brightened slowly from 2021 and has a bright infrared counterpart
claim: Hubble images show Gaia22cbg 1.2 mag brighter in F814W in July 2025 than in November 2020, and Webb finds a compact mid-infrared source at its place. Its listing as a cataclysmic variable is doubtful; a luminous variable star in NGC 253 is a candidate.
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
  - src: findings/assets/gaia22cbg-ngc253-brightening/hubble2020.webp
    label: Hubble F814W · Nov 2020
  - src: findings/assets/gaia22cbg-ngc253-brightening/hubble2025.webp
    label: Hubble F814W · Jul 2025
  cutout_label: Same filter and stretch (N up, E left)
  crosshair: false
  fov_arcsec: 1.48
  scale_label: 1.5″ field
  figure: findings/assets/gaia22cbg-ngc253-brightening/figure.webp
  figure_caption: Hubble images of 2020 and 2025 in the same filter, and the brightness measured by Gaia. NASA/ESA/STScI; Gaia Science Alerts.
coords:
  ra_deg: 11.974232
  dec_deg: -25.208275
identifiers:
- Gaia22cbg
- AT 2022llt
- ZTF22abdtjkm
- Gaia DR3 2345531809858953216
summary_rows:
- label: F814W, November 2020
  value: 19.77 AB
  dim: Hubble
- label: F814W, July 2025
  value: 18.58 AB
  dim: Hubble
- label: Gaia, before 2022
  value: G = 19.93
  dim: median of 96 measurements
- label: Gaia, brightest
  value: G = 18.53
  dim: 6 February 2023
- label: 10 µm
  value: 350 to 440 µJy
  dim: Webb F1000W, 2026, range over two methods
reproduce:
  files:
  - path: findings/code/gaia22cbg-ngc253-brightening/photometry.csv
    label: Hubble, Gaia, ZTF and Webb brightness
  data_inputs: HST programmes 15938 and 17809, JWST programmes 2987 and 10046 (MAST), Gaia Science Alerts, ZTF alerts
credit:
  observed_by: 'NASA, ESA and CSA via STScI/MAST: HST 15938 (Burcin Mutlu-Pakdil) and 17809 (David Thilker), JWST 2987 and 10046 (Adam Leroy); Gaia Science Alerts; ZTF'
  measured_by: Craig Vander Galien
  found_by: Gaia Science Alerts (the variable); Craig Vander Galien (@CraigVG, the Hubble and Webb measurements)
data:
  survey: HST, JWST MIRI, Gaia, ZTF
  release: Public archives
  usage_rules: Public archival data. Credit the observing programmes, Gaia and ZTF.
known_check:
  date: '2026-12-26'
  sources:
  - Skydex
  - arXiv
  - Crossref
  - DataCite
  - VSX
  - Rochester supernova pages
  result: Gaia reported the brightening in May 2022, and the lists that copy the Transient Name Server call it a cataclysmic variable. No spectrum, paper or infrared measurement of it was found. The Transient Name Server, ADS and SIMBAD could not be read directly.
reported_to: not yet
---

## Plain-language summary

The Gaia satellite noticed in 2022 that a star-like source in the direction of the galaxy NGC 253 was getting brighter. It was listed as a small double star in our own galaxy. Older and newer images tell a slower story: it brightened over about two years and was still bright in 2025. Webb sees strong infrared light at the same place. This would fit a very luminous, unstable star in NGC 253. A spectrum is needed to know.

## Measurement

| Telescope | Date | Brightness |
|---|---|---|
| Hubble F814W | 5 Nov 2020 | 19.77 AB |
| Hubble F814W | 18 Jul 2025 | 18.58 AB |
| Gaia G | 2014 to 2021 | 19.93, median |
| Gaia G | 6 Feb 2023 | 18.53, brightest |
| Webb F770W | Nov 2023 | about 230 to 340 µJy |
| Webb F1000W, F1130W | 2026 | about 350 to 440 µJy each |

The Webb ranges come from two methods, since bright gas lies nearby. The infrared source agrees with the Hubble position within the errors of 0.05 to 0.1 arcsec. In a test on 498 comparable places, 3 showed a Webb source by chance.

## What it means and what is uncertain

At the distance of NGC 253 the source would have reached absolute magnitude -9.1 in F814W, as luminous as the brightest unstable stars. Its slow rise, its presence in older images and its detections by ZTF from 2022 to 2026 do not look like a short nova outburst.

Gaia measures no significant parallax or motion, but this cannot exclude a double star in our own galaxy. A compact star cluster with one variable member, or a galaxy in the background, is also possible. The infrared images were taken in different years and do not fix a temperature.

A spectrum would settle whether it belongs to NGC 253.

## Data

NASA, ESA and CSA via STScI/MAST, [Gaia Science Alerts](https://gsaweb.ast.cam.ac.uk/alerts/alert/Gaia22cbg/) and the Zwicky Transient Facility.

## AI disclosure

Google Gemini found and measured the source. OpenAI Codex reviewed it with separate code and rejected a firmer classification. Claude organised the work. Craig Vander Galien is responsible.
