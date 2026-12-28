---
id: saturn-irregular-moon-candidate-b-2005-2023
name: Second possible new moon of Saturn, seen from 2005 to 2023
short_description: A faint dot circling Saturn backwards 20 million km out, found by adding up public pictures from two
  telescopes
claim: Added-up images from CFHT and Subaru show an unlisted object of about magnitude 26.5 on 14 nights between January
  2005 and October 2023. One Saturn-centred orbit fits every measured position, with a 20.04 million km, e 0.312 and i 169.2
  degrees, so it is probably an irregular moon that has not been announced.
claim_type: archival candidate
status: candidate
kind: Irregular satellite of Saturn
uat:
- Saturnian satellites
- Irregular satellites
- Astrometry
moving: true
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-27'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/saturn-irregular-moon-candidate-b-2005-2023/2004-2007.webp
    label: Subaru · Feb 2003 to Feb 2007 · 38 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-b-2005-2023/2019-07-04.webp
    label: CFHT · 4th Jul 2019 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-b-2005-2023/2020-06-27.webp
    label: CFHT · 27th Jun 2020 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-b-2005-2023/2020-06-28.webp
    label: CFHT · 28th Jun 2020 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-b-2005-2023/2021-07-08.webp
    label: CFHT · 8th Jul 2021 · 41 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-b-2005-2023/2023-10-16.webp
    label: CFHT · 16th Oct 2023 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-b-2005-2023/2023-10-18.webp
    label: CFHT · 18th Oct 2023 · 44 exposures
  crosshair: false
  fov_arcsec: 26
  scale_label: 26 arcsec across · N up, E left · ring marks the fitted orbit
coords:
  ra_deg: 333.38546
  dec_deg: -13.08428
  epoch_mjd: 60233.3104
summary_rows:
- label: orbit round Saturn
  value: a 20.04 million km · e 0.312 · i 169.2°
  dim: retrograde, about 2.9 years a lap
- label: seen
  value: 14 nights over nearly 19 years
  dim: 5th January 2005 to 18th October 2023, two telescopes
- label: brightness
  value: about magnitude 26.5
  dim: roughly 2 to 3 km across if as dark as similar moons
- label: 2023 test
  value: signal-to-noise 7.6 where predicted
  dim: best of 357 wrong positions reached 4.1
viewer_data:
  plot:
    mode: scatter
    x_label: East residual (arcsec)
    y_label: North residual (arcsec)
    series:
    - label: 2005 to 2007 Subaru stacks
      color: '#be185d'
      points:
      - - 0.06
        - 0.2
      - - 0.09
        - -0.21
      - - 0.04
        - -0.04
      - - -0.16
        - -0.18
      - - 0.05
        - -0.02
    - label: 2019 CFHT stack
      color: '#d97706'
      points:
      - - -0.04
        - 0.01
    - label: 2020 CFHT stacks
      color: '#0f766e'
      points:
      - - -0.02
        - -0.01
      - - 0.12
        - 0.01
      - - 0.08
        - -0.13
      - - -0.21
        - 0.14
    - label: 2021 CFHT stack
      color: '#7c3aed'
      points:
      - - 0.19
        - 0.03
    - label: 2023 CFHT stacks
      color: '#1d4ed8'
      points:
      - - -0.1
        - 0.27
      - - 0.01
        - -0.04
      - - -0.08
        - 0.09
reproduce:
  command: python3 findings/code/saturn-irregular-moon-candidate-b-2005-2023/moon_fit.py findings/code/saturn-irregular-moon-candidate-b-2005-2023/positions.csv
  files:
  - path: findings/code/saturn-irregular-moon-candidate-b-2005-2023/moon_fit.py
    label: Saturn-centred fit, then each season left out in turn
  - path: findings/code/saturn-irregular-moon-candidate-b-2005-2023/positions.csv
    label: Every position used, with errors, exposures and signal-to-noise
  data_inputs: CFHT MegaCam and Subaru Suprime-Cam images from the Canadian Astronomy Data Centre; Gaia DR3; JPL DE421
credit:
  observed_by: CFHT MegaCam programmes led by M. Alexandersen, E. Ashton and J.-M. Petit in 2019-21; the CFHT Saturn moon
    teams in 2023; Subaru Suprime-Cam observers in 2003-07 (station 568)
  measured_by: Paul Friend, with analysis by Claude (Anthropic)
  found_by: Paul Friend, with analysis by Claude (Anthropic), in a stacked search of public images
data:
  survey: CFHT MegaCam; Subaru Suprime-Cam
  release: public images from CADC
  usage_rules: Public archive data. Credit the original observers, CFHT, the Subaru Telescope and the Canadian Astronomy
    Data Centre.
known_check:
  date: '2026-12-27'
  sources:
  - Minor Planet Center ephemerides for all 268 listed irregular moons of Saturn, on 2nd July 2019, 28th June 2020 and 13th
    October 2023
  - MPC Isolated Tracklet File, along the whole path from 2004 (27th December 2026)
  - Skydex repository, by position (27th December 2026)
  - Jovian Moon Hunt repository, github.com/thunkii/jovian-moon-hunt, by position (27th December 2026)
  - Minor Planet Mailing List archive, Saturn moon threads (27th December 2026)
  result: No match. The nearest listed moon was over 1,000 arcsec away on at least one of the three dates.
reported_to: not yet
---

## Plain-language summary

This looks like another small moon of Saturn that isn't on the official list. It's a different object from [the one posted earlier on 27th December 2026](https://skydex.org/saturn-irregular-moon-candidate-2019-2023). It's too faint to see in a single picture, and shows up only when many pictures are lined up on its motion and added together. One orbit puts it in the right place from 2005 to 2023.

## Methods

I used public pictures taken around Saturn with the Canada-France-Hawaii Telescope (CFHT). For each night I calibrated the exposures against Gaia DR3, removed the stars, and added the exposures together along Saturn's motion and a grid of small extra drifts. Dots on four nights in June, July and August 2020 fitted one orbit round Saturn.

I then followed that orbit into other years: a search of July 2019 and July 2021 first, and then August and October 2023, where the orbit gave the place to about 1 arcsec. Last, I looked in Subaru Suprime-Cam pictures from 2003 to 2007. Each time I repeated the same measurement at deliberately wrong positions, to see how often chance would do as well.

## Results

| Night (UTC) | Telescope | Exposures | Signal-to-noise | Miss from the fitted orbit, east and north (arcsec) |
|---|---|---|---|---|
| 5th January 2005 | Subaru | 2 | 2.7 | +0.06, +0.20 |
| 5th January 2006 | Subaru | 2 | 2.6 | +0.09, -0.21 |
| 6th January 2006 | Subaru | 2 | 2.7 | +0.04, -0.04 |
| 1st February 2006 | Subaru | 2 | 2.7 | -0.16, -0.18 |
| 17th January 2007 | Subaru | 3 | 3.4 | +0.05, -0.02 |
| 4th July 2019 | CFHT | 44 | 4.1 | -0.04, +0.01 |
| 27th June 2020 | CFHT | 44 | 7.2 | -0.02, -0.01 |
| 28th June 2020 | CFHT | 44 | 6.8 | +0.12, +0.01 |
| 20th July 2020 | CFHT | 46 | 7.4 | +0.08, -0.13 |
| 16th August 2020 | CFHT | 29 | 5.3 | -0.21, +0.14 |
| 8th July 2021 | CFHT | 41 | 5.7 | +0.19, +0.03 |
| 21st August 2023 | CFHT | 23 | 4.9 | -0.10, +0.27 |
| 16th October 2023 | CFHT | 44 | 4.5 | +0.01, -0.04 |
| 18th October 2023 | CFHT | 44 | 4.5 | -0.08, +0.09 |

- **Whole fit:** chi-squared 7.5 for 22 degrees of freedom, using 14 positions.
- **2023:** three nights together give signal-to-noise 7.6 at the predicted place. The best of 357 wrong positions reached 4.1.
- **2003 to 2007:** 38 Subaru exposures from 15 nights together give 6.5 in the same test as the controls. The best of 1,000 wrong positions reached 3.8.
- **Leaving years out:** without the 2020 nights that found it, the rest predict all four 2020 places to within about 0.2 arcsec. Without the Subaru nights, the rest predict those to within 0.9 arcsec.

### Further checks, 28th December 2026

- **False alarms in the first search:** linking three of the 2020 nights ranked this object first of 928 links. Three scrambled repeats gave nothing as strong.
- **Splitting each night in two:** I divided each night's exposures into two halves, removed the stars separately, and measured both. On 21st August, 16th October and 18th October 2023 together the halves give 5.0 and 4.5. None of 870 wrong positions passed 3 in both halves.
- **An orbit round the Sun instead:** the best one I could find misses the four 2020 nights alone by chi-squared 286 for 2 degrees of freedom.
- **Does the fit finish?** Yes. It settles in three steps, and letting it run on changes nothing.
- **Error margins:** the scatter round the orbit is smaller than the stated errors allow, so those errors are about 1.7 times too large. They come from a deliberately cautious formula.

## Discussion

The Subaru nights are weak one at a time, with signal-to-noise of 2.6 to 3.4, so the case there rests on the total. Ten more Subaru nights were too weak to measure and aren't in the fit. The 2021 position came from a search over a wide strip, and on its own it could be chance: the best wrong position there did almost as well. It counts because the 2023 places it led to then held up. On 3rd July 2019, 22nd and 24th to 28th August 2019 and 27th and 28th October 2019 the spot was hidden by stars. A signal on 13th October 2023 is left out because a star sits beside the path.

The object is about twice as bright in the Subaru stacks as in the CFHT ones. Saturn being closer explains part of that. I haven't explained the rest, though the uncertainty is large.

The teams that took the CFHT pictures may already know about this object. A mailing list post in April 2025 mentioned ten candidate moons fainter than magnitude 26 that had been submitted but not announced. I can't see that list. If this is one of them, the discovery is theirs.

No positions have been submitted to the Minor Planet Center. On 27th December 2026 I asked the Center how it would like a moon found by adding exposures together to be reported.

## Acknowledgements

Thank you to the observing teams at CFHT and the Subaru Telescope, and to the Canadian Astronomy Data Centre for keeping the images public.
