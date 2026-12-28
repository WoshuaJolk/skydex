---
parent: 523727-2014-nw65-companion
id: independent-checks-gaia-wobble
title: "2014 NW65: the wobble holds up, but no wide, bright moon is seen"
kind: follow-up
author: "Naelis (@NaelisSegal)"
date: 2026-12-28
summary: "The Gaia wobble of 2014 NW65 holds up in our independent checks. Archive pictures make a bright, distant moon unlikely. A close moon is still possible, and Hubble could settle it."
images:
  figure: findings/followups/523727-2014-nw65-companion/assets/independent-checks-gaia-wobble/images.webp
  figure_caption: "Top: 2014 NW65 and an average star on the sharpest nights. Left: extra width by night. Right: chance that a moon would have been seen."
reproduce:
  command: python3 findings/followups/523727-2014-nw65-companion/code/independent-checks-gaia-wobble/wobble_checks.py
  files:
    - path: findings/followups/523727-2014-nw65-companion/code/independent-checks-gaia-wobble/make_passes.py
      label: Downloads the Gaia readings and builds passes.csv
    - path: findings/followups/523727-2014-nw65-companion/code/independent-checks-gaia-wobble/wobble_checks.py
      label: Sun orbit, moon orbit and planted moons
    - path: findings/followups/523727-2014-nw65-companion/code/independent-checks-gaia-wobble/scatter_compare.py
      label: Scatter of bodies with and without known moons
    - path: findings/followups/523727-2014-nw65-companion/code/independent-checks-gaia-wobble/star_check.py
      label: Faint stars at the 38 positions
    - path: findings/followups/523727-2014-nw65-companion/code/independent-checks-gaia-wobble/passes.csv
      label: 38 Gaia passes
    - path: findings/followups/523727-2014-nw65-companion/code/independent-checks-gaia-wobble/bodies.csv
      label: 100 distant bodies, scatter and known moons
    - path: findings/followups/523727-2014-nw65-companion/code/independent-checks-gaia-wobble/image_nights.csv
      label: Object width and limits, night by night
    - path: findings/followups/523727-2014-nw65-companion/code/independent-checks-gaia-wobble/image_moon_limits.csv
      label: Chance of seeing a moon, by distance and brightness
    - path: findings/followups/523727-2014-nw65-companion/code/independent-checks-gaia-wobble/brightness_limits_by_date.csv
      label: Brightness limits around each large Gaia shift
  data_inputs: "Gaia DR4 sso_observation, JPL Horizons, Legacy Survey DR10, Subaru HSC Legacy Archive, DECam (NOIRLab), CFHT, CTIO 0.9 m, Pan-STARRS, ZTF, MPC, Johnston's Archive"
evidence:
  - label: Reproduced
    value: "38 passes, -49.4 to +16.0 mas, reduced chi-square 12.27, from our own Gaia DR4 download"
  - label: Faint stars
    value: "No Legacy Survey DR10 source within 1 arcsec of any pass"
  - label: One round moon orbit
    value: "Best at 4.73 d, chi-square 83.5 for 27 degrees of freedom; about 2% of planted moons fit as badly at this body's own noise level"
  - label: Pictures, ten nights
    value: "A moon as bright as the main body: 95% chance of being seen at 4,000 km. One giving 20% of the light: 94% at 5,000 km. At 1,750 km or closer: 7% or less"
  - label: Brightness, 2014-2026
    value: "No confirmed outburst, but 4 of the 8 large-shift dates have no reading within 7 days"
---

## Summary

Tianjian Li found that 2014 NW65 wobbles in Gaia's data and suggested a moon. We checked it independently. **The wobble holds up. A bright moon far out is unlikely, but a close one is still possible.** Nothing here confirms a moon.

## What we found

- **The wobble isn't caused by a background star.** Deeper sky pictures show nothing close enough at any of Gaia's 38 passes.
- **No bright, distant moon shows up.** In the ten best nights of archive pictures, the object looks like a single star. A bright moon more than about 5,000 km out would very likely have shown. Closer in, the pictures get weaker, and below about 1,750 km they can't tell.
- **We found no confirmed outburst.** Dust from an outburst could also shift the position. But four of the eight dates with a large shift have no brightness reading within a week, so a short one could have been missed.
- **Gaia's readings are unusually messy, as they are for some known pairs.** Only one of 100 distant bodies is messier, and that one is a known close pair.

## What does not fit yet

A single moon on a round orbit doesn't match the wobble well. As the author noted, it would also need one body to be much darker than the other. So the orbit, and the moon itself, are still open.

## What would settle it

Two Hubble visits about a day apart, in late 2027. We found no Hubble picture of 2014 NW65 so far.

## Data and credits

Data: ESA Gaia DR4 (DPAC); DESI Legacy Imaging Surveys; NOIRLab; CFHT; Pan-STARRS; ZTF; MPC. This work is based in part on data from the Hyper Suprime-Cam Legacy Archive (HSCLA), which is operated by the Subaru Telescope. The original data in HSCLA was collected at the Subaru Telescope and retrieved from the HSC data archive system, which is operated by the Subaru Telescope and Astronomy Data Center at National Astronomical Observatory of Japan. The Subaru Telescope is honored and grateful for the opportunity of observing the Universe from Maunakea, which has the cultural, historical and natural significance in Hawaii. The table of 100 bodies was computed from the Gaia extract that Tianjian Li published with the entry. Claude (Anthropic) wrote the code and helped with the analysis and text.
