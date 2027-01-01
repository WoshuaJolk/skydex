---
id: two-supernova-candidates-palomar-1954-1955
name: "Possible unrecorded supernovae of 1954 in NGC 337A and 1955 in NGC 3344"
batch_count: 2
short_description: "Two star-like objects on 1950s sky photographs of nearby galaxies, since faded: possible missed supernovae"
claim: "Palomar plates show a star-like object in NGC 337A on 7 September 1954 (red about 17, blue about 20) and another in NGC 3344 on 24 March and 12 April 1955 (red about 18.5, blue about 19), both much fainter in later images. They are candidate unrecorded supernovae, unconfirmed: there is no spectrum, and one of the two could be a chance lookalike."
claim_type: new candidate
kind: supernova candidates on archival photographic plates
uat:
  - Supernovae
  - Transient sources
  - Photographic photometry
moving: false
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-27"
viewer: figure
images:
  cutout: null
  cutouts:
    - src: findings/assets/two-supernova-candidates-palomar-1954-1955/a-ngc337a-1954.webp
      label: "NGC 337A, 1954-09-07, red plate"
    - src: findings/assets/two-supernova-candidates-palomar-1954-1955/b-ngc337a-2010s.webp
      label: "NGC 337A, 2010s, r (Legacy Surveys)"
    - src: findings/assets/two-supernova-candidates-palomar-1954-1955/c-ngc3344-1955.webp
      label: "NGC 3344, 1955-04-12, blue plate"
    - src: findings/assets/two-supernova-candidates-palomar-1954-1955/d-ngc3344-2010s.webp
      label: "NGC 3344, 2010s, r (Legacy Surveys)"
  fov_arcsec: 60
  figure: findings/assets/two-supernova-candidates-palomar-1954-1955/figure.webp
  figure_caption: "Each place then and later. North is up, east left; each picture is 50 arcseconds wide."
coords:
  ra_deg: 15.3987
  dec_deg: -7.5806
  epoch_mjd: null
identifiers:
  - "USNO-A2.0 0750-00245610"
  - "USNO-A2.0 1125-06167859"
summary_rows:
  - label: "NGC 337A"
    value: "RA 15.3987, Dec -7.5806"
    dim: "7 September 1954; red 16.9 to 17.7, blue 19.7 to 20.4"
  - label: "NGC 3344"
    value: "RA 160.9063, Dec +24.8708"
    dim: "24 March and 12 April 1955; red 17.9 to 19.0, blue 18.5 to 19.6"
  - label: "chance lookalikes expected"
    value: "about 0.25"
    dim: "from the same search over 95 square degrees outside galaxies"
reproduce:
  command: "python3 findings/code/two-supernova-candidates-palomar-1954-1955/verify.py"
  files:
    - path: findings/code/two-supernova-candidates-palomar-1954-1955/verify.py
      label: "Recomputes the fades and the chance of lookalikes (standard library)"
    - path: findings/code/two-supernova-candidates-palomar-1954-1955/measurements.csv
      label: "Brightness, position and sharpness on ten plates"
    - path: findings/code/two-supernova-candidates-palomar-1954-1955/measure.py
      label: "Downloads the plates and makes measurements.csv"
  data_inputs: "Digitized Sky Survey plates (STScI); Pan-STARRS1 comparison stars (VizieR II/349); Legacy Surveys DR10; Hubble images (MAST)"
credit:
  observed_by: "Palomar Observatory Sky Survey (National Geographic Society and Palomar Observatory), digitised by STScI; UK Schmidt Telescope and second Palomar survey; Legacy Surveys; NASA/ESA Hubble"
  measured_by: "Matt, with an AI agent (Claude), from public scans"
  found_by: "Matt, with an AI agent (Claude)"
data:
  survey: "First Palomar Observatory Sky Survey (Digitized Sky Survey)"
  release: "DSS1 and DSS2; Legacy Surveys DR10"
  usage_rules: "Public data, with acknowledgement. The Digitized Sky Surveys were produced at the Space Telescope Science Institute under U.S. Government grant NAG W-2166."
known_check:
  date: "2026-12-28"
  sources:
    - "Asiago supernova catalogue"
    - "AAVSO Variable Star Index"
    - "Gaia DR3"
    - "IMCCE SkyBoT (asteroids, both dates)"
    - "Solano et al. 2022 list of vanished sources"
    - "Skydex, by name and position"
  result: "No earlier report found. Both objects are listed as ordinary sources in USNO-A2.0, a separate scan of the same plates. The Skydex entry ngc3344-lbv-eruption is a different star, 3.8 arcminutes away. SIMBAD (read 2026-12-30) has nothing within 30 arcseconds of either object, and no paper title on the two galaxies names a supernova of 1954 or 1955. Not checked: Transient Name Server, NASA ADS."
reported_to: "not yet"
---

## Plain-language summary
Photographs from the 1950s show a point of light in each of two nearby galaxies that has since faded or vanished. They may be exploding stars that nobody noticed, but that is not proven.

## Introduction
The first Palomar survey photographed each field once in red and once in blue on the same night. A supernova caught months after its peak could easily have been overlooked.

## Methods
We compared plates of 2,919 nearby galaxies with later images and kept star-like objects seen on both the red and the blue plate and gone later. The search re-found eight known supernovae. As a control, the same search ran over 95 square degrees outside the galaxies, against 8 square degrees of galaxy area.

## Results
| | NGC 337A | NGC 3344 |
|---|---|---|
| Red / blue, 1950s | 16.9 / 20.1 | 17.9 / 18.5, then 18.4 / 18.8 |
| Later plates | 19.9 (1988) / 21.3 (1982) | about 20 or fainter / fainter than 21.6 (1997) |
| Absolute red magnitude, rough | −14 | −11.4 |

These are one method's values; others differ by up to about 0.7, and colours are good to about 1 magnitude. Both objects are as sharp as nearby stars. No known asteroid was at either place, and neither moved between exposures. Either brightness could fit a supernova several months old.

A group of young stars lies at the NGC 337A place today. At the NGC 3344 place, Hubble ultraviolet images of 2021 show nothing.

## Discussion
The control predicts about 0.25 unrelated lookalikes in the galaxy area. So one of the two could be chance (about 1 in 5), but both being chance is unlikely (about 1 in 40). It does not cover lookalikes found only inside galaxies: NGC 337A could be a stellar merger, and NGC 3344 an outburst of a massive star. NGC 337A was seen on one night only. A spectrum or hydrogen-alpha image showing a young remnant would be the best test. A weaker third candidate, in NGC 1325A, is left out.

## Corrections
- 2027-01-01: Checked SIMBAD (South African copy, read 2026-12-30), which was not readable before. It has nothing within 30 arcseconds of either object. The result does not change.
