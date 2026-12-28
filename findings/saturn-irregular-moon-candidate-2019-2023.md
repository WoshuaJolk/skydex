---
id: saturn-irregular-moon-candidate-2019-2023
name: Faint moon of Saturn (Sr385319), followed from 2004 to 2023
short_description: A faint moon of Saturn first reported by a CFHT team in 2024, followed here through nearly 19 years of public pictures
claim: Sr385319, reported to the Minor Planet Center by a CFHT team in December 2024 from four nights in 2023, was found separately here in the same public images. Added-up CFHT and Subaru images extend it to 17 nights from December 2004 to September 2023 on one Saturn-centred orbit, with a 17.95 million km, e 0.100 and i 165.7 degrees.
claim_type: confirmation
status: candidate
kind: Irregular satellite of Saturn
uat:
- Saturnian satellites
- Irregular satellites
- Astrometry
moving: true
discoverer: CFHT Saturn moon team, who reported it first as Sr385319; found separately and followed over nearly 19 years by Paul Friend (@paulamihc)
discovered_date: '2024-12-11'
identifiers:
- Sr385319
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/saturn-irregular-moon-candidate-2019-2023/2004-2007.webp
    label: Subaru · Dec 2004 to Feb 2007 · 35 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-2019-2023/2019-07-01.webp
    label: CFHT · 1st Jul 2019 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-2019-2023/2019-07-02.webp
    label: CFHT · 2nd Jul 2019 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-2019-2023/2019-08.webp
    label: CFHT · 23rd to 27th Aug 2019 · 141 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-2019-2023/2020-06-28.webp
    label: CFHT · 28th Jun 2020 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-2019-2023/2023-08-15.webp
    label: CFHT · 15th Aug 2023 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-2019-2023/2023-08-21.webp
    label: CFHT · 21st Aug 2023 · 44 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-2019-2023/2023-09-15.webp
    label: CFHT · 15th Sep 2023 · 45 exposures
  - src: findings/assets/saturn-irregular-moon-candidate-2019-2023/2023-09-18.webp
    label: CFHT · 18th Sep 2023 · 45 exposures
  crosshair: false
  fov_arcsec: 26
  scale_label: 26 arcsec across · N up, E left · ring marks the fitted orbit
coords:
  ra_deg: 336.60707
  dec_deg: -11.87207
  epoch_mjd: 60171.5106
summary_rows:
- label: orbit round Saturn
  value: a 17.95 million km · e 0.100 · i 165.7°
  dim: period about 898 days, retrograde
- label: seen
  value: 17 nights over nearly 19 years
  dim: 12th December 2004 to 18th September 2023, two telescopes
- label: brightness
  value: about magnitude 26.5
  dim: roughly 2 to 3 km across if as dark as similar moons
- label: blind test
  value: signal-to-noise 5.6 on 2nd July 2019
  dim: at the pixel fixed by the other nights; none of 2,847 random spots reached it
viewer_data:
  plot:
    mode: scatter
    x_label: East residual (arcsec)
    y_label: North residual (arcsec)
    series:
    - label: 2004 to 2007 Subaru stacks
      color: '#be185d'
      points:
      - - 0
        - 0.12
      - - -0.06
        - -0.02
      - - 0.04
        - -0.05
      - - 0.05
        - 0.06
      - - 0.09
        - -0.18
    - label: 2019 CFHT stacks
      color: '#d97706'
      points:
      - - -0.07
        - 0.27
      - - -0.01
        - 0.09
      - - 0.12
        - -0.02
      - - -0.15
        - -0.36
    - label: 2020 CFHT stacks
      color: '#0f766e'
      points:
      - - 0
        - -0.14
      - - -0.01
        - 0.04
      - - 0
        - 0.23
      - - -0.2
        - -0.14
    - label: 2023 CFHT stacks
      color: '#1d4ed8'
      points:
      - - -0.02
        - -0.17
      - - 0.09
        - 0.19
      - - -0.07
        - 0.16
      - - 0.06
        - 0.04
reproduce:
  command: python3 findings/code/saturn-irregular-moon-candidate-2019-2023/moon_fit.py findings/code/saturn-irregular-moon-candidate-2019-2023/positions.csv
  files:
  - path: findings/code/saturn-irregular-moon-candidate-2019-2023/moon_fit.py
    label: Saturn-centred fit, then each season left out in turn
  - path: findings/code/saturn-irregular-moon-candidate-2019-2023/positions.csv
    label: Every position used, with errors, exposures and signal-to-noise
  data_inputs: CFHT MegaCam and Subaru Suprime-Cam images from the Canadian Astronomy Data Centre; Gaia DR3; JPL DE421
credit:
  observed_by: CFHT MegaCam programmes led by M. Alexandersen, E. Ashton and J.-M. Petit in 2019-20; the CFHT Saturn moon
    teams in 2023; Subaru Suprime-Cam observers in 2004-07 (station 568)
  measured_by: Paul Friend, with analysis by Claude (Anthropic)
  found_by: The CFHT Saturn moon team, who reported it to the Minor Planet Center as Sr385319. Found separately by Paul Friend, with
    analysis by Claude (Anthropic), in a stacked search of public images
data:
  survey: CFHT MegaCam; Subaru Suprime-Cam
  release: public images from CADC
  usage_rules: Public archive data. Credit the original observers, CFHT, the Subaru Telescope and the Canadian Astronomy
    Data Centre.
known_check:
  date: '2026-12-27'
  sources:
  - Minor Planet Center ephemerides for all 268 listed irregular moons of Saturn, on 2nd July 2019, 28th June 2020 and 15th
    September 2023
  - MPC Isolated Tracklet File, along the whole path from 2004 (27th December 2026)
  - Skydex repository, by position (27th December 2026)
  - Jovian Moon Hunt repository, github.com/thunkii/jovian-moon-hunt, by position (27th December 2026)
  - Saturn candidates S-1567BD and S-D9FEAB, by orbit
  - Minor Planet Mailing List archive, Saturn moon threads (27th December 2026)
  - Minor Planet Center observation lookup (WAMO), by name and position (28th December 2026)
  result: Already reported. A CFHT team's tracklet Sr385319 matches this object to within 0.6 arcsec at each of its eight positions. It
    isn't in the public Isolated Tracklet File, whose format has no room for names longer than seven characters, so the first
    checks missed it.
reported_to: Reported first by the CFHT team, 11th December 2024. The extra nights here have not been sent to the Minor Planet Center.
---

## Plain-language summary

**Correction, 28th December 2026:** I first posted this as a possible new moon. It isn't my discovery. A team using the Canada-France-Hawaii Telescope had already reported it to the Minor Planet Center as Sr385319, on 11th and 13th December 2024. The 2023 nights here are the same four. The other 13 nights, from 2004 to 2020, are what this entry adds, and one orbit fits all 17. Thank you to [thunkii](https://github.com/thunkii), who spotted the earlier reports and pointed them out on 28th December 2026.

This is a small moon of Saturn that isn't on the official list yet, though a professional team had already reported it. It's too faint to see in any single picture. It shows up when dozens of pictures from one night are lined up on Saturn's motion and added together. I found it separately in pictures from 2023, then in 2020, then in 2019 at the place the orbit predicted. It's also in pictures from another telescope, Subaru, taken between 2004 and 2007.

## Introduction

Teams using the Canada-France-Hawaii Telescope (CFHT) photographed the sky around Saturn on many nights between 2019 and 2023, and found most of Saturn's known moons that way. The pictures are public. I searched them again for anything faint moving with Saturn that isn't listed.

## Methods

I calibrated about 45 exposures from each night against Gaia DR3, removed the stars, and added the exposures together along Saturn's motion and a grid of small extra drifts. I linked the leftover dots from four nights in August and September 2023 with Saturn-centred orbits. I then used that orbit to look in 2020, and the 2020 and 2023 orbit to look in nine nights from 2019.

To see how often chance would give the same answer, I repeated the 2019 search at 300 deliberately wrong positions, and added fake moons of the same brightness.

Last, I used the orbit from 2019 to 2023 to look in Subaru Suprime-Cam pictures from December 2004 to February 2007. I added up 35 exposures from ten nights along the predicted path, and repeated that at 1,000 wrong positions.

## Results

| Night (UTC) | Telescope | Exposures | Signal-to-noise | Miss from the fitted orbit, east and north (arcsec) |
|---|---|---|---|---|
| 12th December 2004 | Subaru | 6 | 3.2 | +0.00, +0.12 |
| 13th December 2004 | Subaru | 3 | 2.7 | -0.06, -0.02 |
| 5th January 2006 | Subaru | 3 | 3.4 | +0.04, -0.05 |
| 1st February 2006 | Subaru | 3 | 4.2 | +0.05, +0.06 |
| 20th February 2007 | Subaru | 5 | 3.3 | +0.09, -0.18 |
| 1st July 2019 | CFHT | 44 | 5.0 | -0.07, +0.27 |
| 2nd July 2019 | CFHT | 44 | 5.4 | -0.01, +0.09 |
| 26th August 2019 | CFHT | 52 | 2.5 | +0.12, -0.02 |
| 27th August 2019 | CFHT | 44 | 3.2 | -0.15, -0.36 |
| 27th June 2020 | CFHT | 44 | 3.9 | +0.00, -0.14 |
| 28th June 2020 | CFHT | 44 | 8.1 | -0.01, +0.04 |
| 20th July 2020 | CFHT | 46 | 4.1 | +0.00, +0.23 |
| 16th August 2020 | CFHT | 29 | 2.7 | -0.20, -0.14 |
| 15th August 2023 | CFHT | 44 | 9.9 | -0.02, -0.17 |
| 21st August 2023 | CFHT | 44 | 6.5 | +0.09, +0.19 |
| 15th September 2023 | CFHT | 45 | 6.7 | -0.07, +0.16 |
| 18th September 2023 | CFHT | 45 | 7.3 | +0.06, +0.04 |

- **Whole fit:** chi-squared 11.9 for 28 degrees of freedom, using 17 positions.
- **2019 as a test:** the orbit from 2020 and 2023 alone missed the 2019 places by 12 to 19 arcsec, against an expected error of about 11 to 18.
- **2019 nights together:** signal-to-noise 8.0. The best of 300 wrong positions reached 5.4.
- **2004 to 2007 as a test:** the orbit from 2019 to 2023 alone predicts the Subaru places to within 0.2 arcsec. All 35 exposures together give signal-to-noise 8.4. The best of 1,000 wrong positions reached 4.1.
- **Blind test:** a mistake in my set-up left 2nd July 2019 out of the first 2019 search. After fixing it, and before looking at that night, I used the other nights to fix the exact spot. The object was there, within one 0.37 arcsec pixel, at signal-to-noise 5.6. None of 2,847 random spots on that night reached it.

### Further checks, 28th December 2026

- **False alarms in the first search:** linking three of the 2023 nights ranked this object third of 178 unlisted links. I repeated the search 16 times with the dots scrambled. Four of the 16 gave at least one chance link as strong. The first search wasn't enough by itself, and the case rests on the later nights the orbit predicted.
- **How exact the 2004 to 2007 prediction was:** the orbit from 2019 to 2023 alone had an uncertainty of about 1.2 to 3.3 arcsec on those dates. The object was within 0.2 arcsec of the predicted places, well inside that range.
- **Splitting each night in two:** I divided each night's exposures into two halves, removed the stars separately, and measured both. On 15th August and 18th September 2023 together the halves give 6.7 and 5.4. On 1st and 2nd July 2019 they give 4.1 and 3.3. None of 1,000 wrong positions passed 3 in both halves.
- **An orbit round the Sun instead:** the best one I could find misses the four 2023 nights alone by chi-squared 77 for 2 degrees of freedom, from 414 starting distances and speeds. The orbit round Saturn gives 11.9 for 28 with all 17 nights.
- **Does the fit finish?** Yes. It settles in three steps, and letting it run on changes nothing.
- **Error margins:** the scatter round the orbit is smaller than the stated errors allow, so those errors are about 1.5 times too large. They come from a deliberately cautious formula.
- **Other nights:** I also checked 29th October 2019, which the page didn't mention. Stars cover the spot, so it says nothing either way. I know of no clear, deep night where the object should have shown up and didn't.

## Discussion

The object goes round Saturn backwards at a distance shared by many of Saturn's small outer moons, so nothing about the orbit is unusual.

Several nights are weak on their own. 26th August 2019 and 16th August 2020 are below signal-to-noise 3, and I included them only because the orbit says where to look. Five of the ten Subaru nights were too weak to measure on their own, so they aren't in the table or the fit. On 29th August and 3rd September 2019 the spot was hidden by brighter stars. On 24th and 25th October 2019 there were only 14 and 19 exposures, which gave signal-to-noise of about 0 and 1 where roughly 2 was expected.

The first report of this object is the CFHT team's. Their tracklet Sr385319 covers four nights in August and September 2023, and all eight of its positions lie within 0.6 arcsec of the orbit here. The report dates come from the observation IDs the Center shows in its lookup tool, which have the time of the report built in. The Center doesn't show who sent it. thunkii identifies it as Edward Ashton's team.

I missed it because I relied on the public Isolated Tracklet File. That file's format has no room for names longer than seven characters, so this one isn't in it. The Center's own lookup tool does show it.

I haven't submitted any positions to the Minor Planet Center. Its guidance for archive pictures asks for positions from single exposures, and this object can't be seen in one. Other moons of Saturn found by adding exposures together have been announced, though, so on 27th December 2026 I asked the Center how moons found this way should be reported.

The object is about twice as bright in the Subaru stacks as in the CFHT ones. Saturn was closer in 2004 to 2007, which explains a factor of about 1.5. I haven't explained the rest, though the uncertainty is large.

## Acknowledgements

Thank you to thunkii for the correction, to the observing teams at CFHT and the Subaru Telescope, and to the Canadian Astronomy Data Centre for keeping the images public.
