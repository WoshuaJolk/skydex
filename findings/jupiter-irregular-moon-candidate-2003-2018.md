---
id: jupiter-irregular-moon-candidate-2003-2018
name: Second possible new moon of Jupiter, followed from 2003 to 2018
short_description: A faint dot circling Jupiter backwards 23 million km out, reported once in 2018 and now given an orbit
claim: Added-up images from the Blanco 4-metre telescope and CFHT show an object of about magnitude 24 on nine nights in
  2003, 2009, 2017 and 2018. One Jupiter-centred orbit fits those and a two-night tracklet, jw8120c, from April 2018, with
  a 23.01 million km, e 0.227 and i 165.2 degrees. Owen Colegrove found the two nights of 2009, where the earlier orbit
  predicted. I found no earlier published orbit.
claim_type: archival candidate
status: candidate
kind: Irregular satellite of Jupiter
uat:
- Jovian satellites
- Irregular satellites
- Astrometry
moving: true
discoverer: Paul Friend (@paulamihc)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutouts:
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2018/2003-02-28.webp
    label: CFHT · 28th Feb 2003 · 3 exposures
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2018/2003-03-25.webp
    label: CFHT · 25th Mar 2003 · 3 exposures
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2018/2009-08-22.webp
    label: CFHT · 22nd Aug 2009 · 4 exposures
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2018/2009-09-15.webp
    label: CFHT · 15th Sep 2009 · 4 exposures
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2018/2017-03-24.webp
    label: Blanco · 24th Mar 2017 · 9 exposures
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2018/2017-03-26.webp
    label: Blanco · 26th Mar 2017 · 9 exposures
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2018/2018-05-11.webp
    label: Blanco · 11th May 2018 · 6 exposures
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2018/2018-05-12.webp
    label: Blanco · 12th May 2018 · 6 exposures
  crosshair: false
  fov_arcsec: 20
  scale_label: 20 arcsec across · N up, E left · ring marks the fitted orbit
coords:
  ra_deg: 199.67677
  dec_deg: -6.26173
  epoch_mjd: 57838.28818
identifiers:
- jw8120c
summary_rows:
- label: orbit round Jupiter
  value: a 23.01 million km · e 0.227 · i 165.2°
  dim: retrograde, about two years a lap
- label: seen
  value: 11 nights over 15 years
  dim: 28th February 2003 to 12th May 2018, four of them found by others
- label: brightness
  value: about magnitude 24
  dim: roughly 2 to 3 km across if as dark as similar moons
- label: 2009 test
  value: within 0.1 arcsec of the prediction
  dim: two nights found by Owen Colegrove, signal-to-noise about 18 to 22
viewer_data:
  plot:
    mode: scatter
    x_label: East residual (arcsec)
    y_label: North residual (arcsec)
    series:
    - label: 2003 CFHT
      color: '#be185d'
      points:
      - - 0.02
        - 0.06
      - - -0.12
        - -0.08
      - - 0.02
        - 0.05
    - label: 2009 CFHT
      color: '#7c3aed'
      points:
      - - 0.02
        - 0.03
      - - -0.03
        - -0.02
    - label: 2017 Blanco
      color: '#0f766e'
      points:
      - - -0.06
        - 0.15
      - - 0.09
        - -0.01
    - label: April 2018, tracklet jw8120c
      color: '#1d4ed8'
      points:
      - - 0.08
        - 0.17
      - - 0.32
        - -0.21
      - - -0.09
        - -0.02
      - - -0.41
        - 0.17
    - label: May 2018 Blanco
      color: '#d97706'
      points:
      - - -0.06
        - 0.03
      - - 0.08
        - 0.07
reproduce:
  command: python3 findings/code/jupiter-irregular-moon-candidate-2003-2018/moon_fit.py findings/code/jupiter-irregular-moon-candidate-2003-2018/positions.csv
  files:
  - path: findings/code/jupiter-irregular-moon-candidate-2003-2018/moon_fit.py
    label: Jupiter-centred fit, then each year left out in turn
  - path: findings/code/jupiter-irregular-moon-candidate-2003-2018/positions.csv
    label: Every position used, with errors, exposures and signal-to-noise
  data_inputs: CFHT MegaCam images from the Canadian Astronomy Data Centre; Blanco DECam images from NOIRLab Astro Data
    Lab; tracklet jw8120c from the MPC Isolated Tracklet File; Gaia DR3; JPL DE421
credit:
  observed_by: CFHT MegaCam programmes led by B. Gladman and S. Sheppard in 2003; CFHT MegaCam programme 09BD94 led by B.
    Gladman in 2009; the DECam observers on the Blanco telescope in March 2017 and May 2018; the Cerro Tololo observers
    who reported tracklet jw8120c in April 2018
  measured_by: Paul Friend, with analysis by Claude (Anthropic); the 2009 positions by Owen Colegrove (@emrgnt-cmplxty);
    tracklet jw8120c by its observers
  found_by: Reported on two nights by the observers behind jw8120c (station 807). Linked into an orbit by Paul Friend, with
    analysis by Claude (Anthropic), in a stacked search of public images. Found on two nights of 2009 by Owen Colegrove
    (@emrgnt-cmplxty)
data:
  survey: Blanco DECam; CFHT MegaCam
  release: public images from NOIRLab and CADC
  usage_rules: Public archive data. Credit the original observers, Cerro Tololo Inter-American Observatory, NOIRLab, CFHT
    and the Canadian Astronomy Data Centre.
known_check:
  date: '2026-12-31'
  sources:
  - Minor Planet Center natural satellite ephemerides and orbits for the 115 published moons of Jupiter (28th December 2026)
  - MPC Isolated Tracklet File, along the path (file of 26th December 2026)
  - MPC "Where Are My Observations" service, for jw8120c (31st December 2026)
  - Skydex repository, including MoonSearch I, II and III (31st December 2026)
  - Repository thunkii/jovian-moon-hunt, by position (version of 30th December 2026, read 31st December 2026)
  - Minor Planet Mailing List archive (31st December 2026)
  result: 'No published moon or other candidate matches. One earlier report does: tracklet jw8120c in the Isolated Tracklet
    File, four positions on 12th and 13th April 2018.'
reported_to: not yet
---

## Plain-language summary

This looks like a small moon of Jupiter that isn't on the official list. Observers at Cerro Tololo reported it to the Minor Planet Center from two nights in April 2018, but I can't find any sign that anybody gave it an orbit. I found it separately in public pictures from 2017 and 2018, and one orbit round Jupiter joins them all. That orbit also led to it in pictures from 2003. After I posted this page, Owen Colegrove found it in pictures from 2009, right where the orbit said it would be. So this page isn't the first sighting. As far as I can tell, it's the first orbit.

## Methods

I used public pictures from the Dark Energy Camera on the Blanco 4-metre telescope in Chile and from MegaCam on the Canada-France-Hawaii Telescope (CFHT). I calibrated them against Gaia DR3, removed or masked the stars, and added exposures together along the paths that moons of Jupiter could follow.

I paired moving dots from 24th and 26th March 2017 with dots from 11th and 12th May 2018, keeping only pairs that one orbit round Jupiter could join. I then compared each joined orbit with the unlinked sightings in the Isolated Tracklet File, and looked for this one in 2003.

The two 2009 positions are Owen Colegrove's, from the follow-up on this page. I checked them by measuring the same eight exposures separately.

## Results

| Mid-time (UTC) | Source | Exposures | Signal-to-noise | Miss from the fitted orbit, east and north (arcsec) |
|---|---|---|---|---|
| 28th February 2003, 10:40 | CFHT | 3 | 8.3 | +0.02, +0.06 |
| 25th March 2003, 09:36 | CFHT | 3 | 4.7 | -0.12, -0.08 |
| 27th March 2003, 10:09 | CFHT | 3 | 3.7 | +0.02, +0.05 |
| 22nd August 2009, 07:49 | CFHT | 4 (Owen Colegrove) | 21.6 | +0.02, +0.03 |
| 15th September 2009, 08:14 | CFHT | 4 (Owen Colegrove) | 18.4 | -0.03, -0.02 |
| 24th March 2017, 07:08 | Blanco | 9 | 7.5 | -0.06, +0.15 |
| 26th March 2017, 06:54 | Blanco | 9 | 17.7 | +0.09, -0.01 |
| 12th April 2018, 04:37 | tracklet jw8120c | not known | not given | +0.08, +0.17 |
| 12th April 2018, 04:41 | tracklet jw8120c | not known | not given | +0.32, -0.21 |
| 13th April 2018, 04:15 | tracklet jw8120c | not known | not given | -0.09, -0.02 |
| 13th April 2018, 04:42 | tracklet jw8120c | not known | not given | -0.41, +0.17 |
| 11th May 2018, 03:39 | Blanco | 6 | 4.3 | -0.06, +0.03 |
| 12th May 2018, 03:39 | Blanco | 6 | 10.1 | +0.08, +0.07 |

- **Whole fit:** chi-squared 8.7 for 20 degrees of freedom, using 13 positions.
- **2009:** the orbit from the first 11 positions misses these two by 0.06 arcsec or less, when it was only good to about 0.6. My own measurements put the dot within 0.02 arcsec of the same predicted places, at signal-to-noise 18.1 and 17.2, and it shows in all eight single exposures.
- **2017:** the dot shows in all nine single exposures of 26th March, at signal-to-noise 4 to 8 each.
- **2003:** a combined score of 7.9 along the predicted path. The next best place reached 3.8, and the best of 200 scrambled searches reached 7.2.
- **Leaving years out:** without any one of the four years, the rest predict it to within 2.5 arcsec for 2003 and 0.6 arcsec for the others.

## Discussion

The two best nights, 26th March 2017 and 12th May 2018, are strong on their own. The night of 11th May 2018 is weak, and a residual about 7 arcsec away is nearly as bright. The 2003 score was only a little above the best scrambled search. The 2009 nights settle that: without 2003, the orbit from 2017 and 2018 misses them by about 10 to 12 arcsec, and with it by less than 0.1.

The first sighting belongs to whoever reported jw8120c. I can't see every report the Center holds. If somebody has already linked this object, that link comes first and I'll correct this page.

I haven't submitted any positions to the Minor Planet Center. Checks in other pictures would be very welcome.

## Acknowledgements

Thank you to the observers who took these pictures and reported the first sighting, and to the Blanco telescope, CFHT, NOIRLab and the Canadian Astronomy Data Centre for keeping the images public. This page uses services provided by the Astro Data Lab at NOIRLab. Thank you to Owen Colegrove for finding the 2009 nights and checking the 2003 ones, in the follow-up on this page. Thank you also to the Jovian Moon Hunt and MoonSearch teams, whose open lists made it possible to check this against theirs.
