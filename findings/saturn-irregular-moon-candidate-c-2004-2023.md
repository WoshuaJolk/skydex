---
id: saturn-irregular-moon-candidate-c-2004-2023
name: Third possible new moon of Saturn, seen from 2004 to 2023
short_description: A faint dot circling Saturn backwards 22 million km out, found by adding up public pictures from two
  telescopes
claim: Added-up images from CFHT and Subaru show an unlisted object of about magnitude 26.5 on nine nights between December
  2004 and September 2023. One Saturn-centred orbit fits every measured position, with a 21.91 million km, e 0.472 and i
  171.1 degrees, so it is probably an irregular moon that has not been announced.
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
  - src: findings/assets/saturn-irregular-moon-candidate-c-2004-2023/2003-2007.webp
    label: Subaru · Feb 2003 to Feb 2007 · 38 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-c-2004-2023/2005-01-05.webp
    label: Subaru · 5th Jan 2005 · 7 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-c-2004-2023/2019-07.webp
    label: CFHT · 3rd and 4th Jul 2019 · 88 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-c-2004-2023/2020-06-24.webp
    label: CFHT · 24th Jun 2020 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-c-2004-2023/2020-06-29.webp
    label: CFHT · 29th Jun 2020 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-c-2004-2023/2020-07-24.webp
    label: CFHT · 24th Jul 2020 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-c-2004-2023/2021-07-08.webp
    label: CFHT · 8th Jul 2021 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-c-2004-2023/2023-09-15.webp
    label: CFHT · 15th Sep 2023 · 46 exposures
  crosshair: false
  fov_arcsec: 26
  scale_label: 26 arcsec across · N up, E left · ring marks the fitted orbit
coords:
  ra_deg: 336.02635
  dec_deg: -11.80448
  epoch_mjd: 60202.31894
summary_rows:
- label: orbit round Saturn
  value: a 21.91 million km · e 0.472 · i 171.1°
  dim: retrograde, about 3.3 years a lap
- label: seen
  value: nine nights over nearly 19 years
  dim: 12th December 2004 to 15th September 2023, two telescopes
- label: brightness
  value: about magnitude 26.5
  dim: roughly 2 to 3 km across if as dark as similar moons
- label: Subaru test
  value: signal-to-noise 7.9 where predicted
  dim: best of the wrong positions reached 3.7
viewer_data:
  plot:
    mode: scatter
    x_label: East residual (arcsec)
    y_label: North residual (arcsec)
    series:
    - label: 2004 and 2005 Subaru stacks
      color: '#be185d'
      points:
      - - 0.15
        - 0.12
      - - -0.06
        - -0.12
    - label: 2019 CFHT stacks
      color: '#d97706'
      points:
      - - 0.02
        - -0.3
      - - -0.19
        - 0.07
    - label: 2020 CFHT stacks
      color: '#0f766e'
      points:
      - - 0.09
        - 0.12
      - - 0.05
        - 0.04
      - - -0.12
        - 0.03
    - label: 2021 CFHT stack
      color: '#7c3aed'
      points:
      - - -0.03
        - 0.05
    - label: 2023 CFHT stack
      color: '#1d4ed8'
      points:
      - - 0.13
        - 0.01
reproduce:
  command: python3 findings/code/saturn-irregular-moon-candidate-c-2004-2023/moon_fit.py findings/code/saturn-irregular-moon-candidate-c-2004-2023/positions.csv
  files:
  - path: findings/code/saturn-irregular-moon-candidate-c-2004-2023/moon_fit.py
    label: Saturn-centred fit, then each season left out in turn
  - path: findings/code/saturn-irregular-moon-candidate-c-2004-2023/positions.csv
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

This looks like another small moon of Saturn that isn't on the official list. It's a different object from the two posted on 27th December 2026, [the first](https://skydex.org/saturn-irregular-moon-candidate-2019-2023) and [the second](https://skydex.org/saturn-irregular-moon-candidate-b-2005-2023). It's too faint to see in a single picture, and shows up only when many pictures are lined up on its motion and added together. One orbit puts it in the right place from 2004 to 2023.

## Methods

I used public pictures taken around Saturn with the Canada-France-Hawaii Telescope (CFHT). For each night I calibrated the exposures against Gaia DR3, removed the stars, and added the exposures together along Saturn's motion and a grid of small extra drifts. I then looked for dots on 24th June, 29th June and 24th July 2020 that fitted one orbit round Saturn, and followed the best 220 of those orbits into July 2021 and September 2023. One stood far above the rest.

That gave an orbit good to a fraction of an arcsecond in 2019 and about 12 arcsec in January 2005. I used it to look in pictures that had played no part in finding the object: CFHT in July 2019, and Subaru Suprime-Cam from 2003 to 2007. Each time I repeated the same measurement at deliberately wrong positions, to see how often chance would do as well.

## Results

| Night (UTC) | Telescope | Exposures | Signal-to-noise | Miss from the fitted orbit, east and north (arcsec) |
|---|---|---|---|---|
| 12th December 2004 | Subaru | 6 | 3.6 | +0.15, +0.12 |
| 5th January 2005 | Subaru | 7 | 6.0 | -0.06, -0.12 |
| 3rd July 2019 | CFHT | 44 | 3.6 | +0.02, -0.30 |
| 4th July 2019 | CFHT | 44 | 4.7 | -0.19, +0.07 |
| 24th June 2020 | CFHT | 44 | 4.9 | +0.09, +0.12 |
| 29th June 2020 | CFHT | 44 | 7.1 | +0.05, +0.04 |
| 24th July 2020 | CFHT | 44 | 5.5 | -0.12, +0.03 |
| 8th July 2021 | CFHT | 44 | 8.0 | -0.03, +0.05 |
| 15th September 2023 | CFHT | 46 | 8.4 | +0.13, +0.01 |

- **Whole fit:** chi-squared 6.3 for 12 degrees of freedom, using nine positions.
- **2003 to 2007, not used in the search:** 38 Subaru exposures from 11 nights together give signal-to-noise 7.9. The best of 100 wrong positions reached 3.7.
- **July 2019, not used in the search:** two nights together give 5.4 at the predicted place. The best of 355 wrong positions reached 3.4.
- **2021 and 2023:** measured again from freshly fetched pictures, these give 8.2 and 9.2. The best of about 400 wrong positions reached 3.3 and 2.7.
- **Leaving years out:** without the three 2020 nights that found it, the rest predict all three 2020 places to within about 1.1 arcsec.

### Further checks, 28th December 2026

- **False alarms in the first search:** linking three 2020 nights ranked this object third of 1,220 links. Eight scrambled repeats gave nothing as strong.
- **Splitting each night in two:** I divided each night's exposures into two halves, removed the stars separately, and measured both. All seven CFHT nights together give 10.6 and 11.1. None of 1,000 wrong positions passed 3 in both halves.
- **An orbit round the Sun instead:** the best one I could find misses the 2020 and 2023 nights by chi-squared 632 for 2 degrees of freedom.
- **Does the fit finish?** Yes. It settles in three steps, and letting it run on changes nothing.
- **Error margins:** the scatter round the orbit is smaller than the stated errors allow, so those errors are about 1.4 times too large. They come from a deliberately cautious formula.
- **Other nights:** I also checked 16th June 2020 and 22nd, 24th and 28th August 2019, which the page didn't mention. Stars cover the spot on all four, so they say nothing either way.

## Discussion

Most of the Subaru signal comes from 12th December 2004 and 5th January 2005, and only those two nights are in the fit. Signals on 1st February 2006 and 18th February 2007 lie within about 0.8 arcsec of the orbit, but they are two to three times too bright, so they may be partly leftover starlight and I left them out. The other seven Subaru nights were too weak to measure. July 2019 is a crowded Milky Way field, and stars hide part of the path on both nights.

The teams that took the CFHT pictures may already know about this object. A mailing list post in April 2025 mentioned ten candidate moons fainter than magnitude 26 that had been submitted but not announced. I can't see that list. If this is one of them, the discovery is theirs.

No positions have been submitted to the Minor Planet Center. On 27th December 2026 I asked the Center how it would like a moon found by adding exposures together to be reported.

## Acknowledgements

Thank you to the observing teams at CFHT and the Subaru Telescope, and to the Canadian Astronomy Data Centre for keeping the images public.
