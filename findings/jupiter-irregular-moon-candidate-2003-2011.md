---
id: jupiter-irregular-moon-candidate-2003-2011
name: Possible new moon of Jupiter, followed from 2003 to 2011
short_description: A faint dot circling Jupiter backwards 23 million km out, reported once in 2010 and now given an orbit
claim: Added-up CFHT images show an object of about magnitude 24.4 on 13 nights in 2003, 2010 and 2011. One Jupiter-centred
  orbit fits all 17 measured positions, with a 23.07 million km, e 0.280 and i 140.1 degrees. One night of it was already
  in the MPC Isolated Tracklet File as S039419; I found no published orbit or announcement.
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
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2011/2003.webp
    label: CFHT · Feb to Apr 2003 · 25 exposures
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2011/2010-09-08.webp
    label: CFHT · 8th Sep 2010 · 30 exposures
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2011/2011-08-05.webp
    label: CFHT · 5th Aug 2011 · 12 exposures
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2011/2011-09.webp
    label: CFHT · 31st Aug to 5th Sep 2011 · 15 exposures
  crosshair: false
  fov_arcsec: 20
  scale_label: 20 arcsec across · N up, E left · ring marks the fitted orbit
coords:
  ra_deg: 359.177436
  dec_deg: -1.010315
  epoch_mjd: 55447.49981
identifiers:
- S039419
summary_rows:
- label: orbit round Jupiter
  value: a 23.07 million km · e 0.280 · i 140.1°
  dim: retrograde, about two years a lap
- label: seen
  value: 13 nights over 8.5 years
  dim: 25th February 2003 to 5th September 2011
- label: brightness
  value: about magnitude 24.4
  dim: roughly 2 km across if as dark as similar moons
- label: 2003 test
  value: signal-to-noise 7.1 where predicted
  dim: best of 60 scrambled searches reached 5.3
viewer_data:
  plot:
    mode: scatter
    x_label: East residual (arcsec)
    y_label: North residual (arcsec)
    series:
    - label: 2003 CFHT stacks
      color: '#be185d'
      points:
      - - 0.1
        - 0.01
      - - 0.01
        - 0.1
      - - -0.14
        - -0.01
      - - 0.0
        - 0.07
      - - 0.51
        - -0.48
      - - -0.24
        - -0.17
    - label: 2010 CFHT stacks
      color: '#0f766e'
      points:
      - - 0.04
        - -0.02
      - - 0.08
        - -0.03
      - - 0.03
        - -0.02
      - - -0.14
        - 0.07
    - label: 2011 CFHT stacks
      color: '#1d4ed8'
      points:
      - - -0.19
        - 0.07
      - - 0.01
        - 0.0
      - - -0.1
        - -0.01
      - - 0.39
        - 0.47
      - - -0.14
        - 0.04
      - - -0.36
        - -0.66
      - - 0.32
        - -0.16
reproduce:
  command: python3 findings/code/jupiter-irregular-moon-candidate-2003-2011/moon_fit.py findings/code/jupiter-irregular-moon-candidate-2003-2011/positions.csv
  files:
  - path: findings/code/jupiter-irregular-moon-candidate-2003-2011/moon_fit.py
    label: Jupiter-centred fit, then each year left out in turn
  - path: findings/code/jupiter-irregular-moon-candidate-2003-2011/positions.csv
    label: Every position measured, with errors, exposures and signal-to-noise
  data_inputs: CFHT MegaCam images from the Canadian Astronomy Data Centre; Gaia DR3; JPL DE421
credit:
  observed_by: CFHT MegaCam programmes led by B. Gladman and S. Sheppard in 2003 and C. Veillet in 2010 and 2011; the observers
    who reported tracklet S039419
  measured_by: Paul Friend, with analysis by Claude (Anthropic)
  found_by: Reported on one night by the observers behind S039419 (station 568). Linked into an orbit by Paul Friend, with
    analysis by Claude (Anthropic), in a stacked search of public images
data:
  survey: CFHT MegaCam
  release: public images from CADC
  usage_rules: Public archive data. Credit the original observers, CFHT and the Canadian Astronomy Data Centre.
known_check:
  date: '2026-12-28'
  sources:
  - Minor Planet Center natural satellite ephemerides and orbits for the 115 published moons of Jupiter (28th December 2026)
  - MPC Isolated Tracklet File, along the whole path from 2003 to 2026 (file of 26th December 2026)
  - MPC "Where Are My Observations" service, by position at the exposure times used, codes T14 and 568 (28th December 2026)
  - Skydex repository, by position (28th December 2026)
  - Repositories thunkii/jovian-moon-hunt and adonis-singh/jovian-candidate, by position (28th December 2026)
  - MoonSearch candidates list, by orbit (28th December 2026)
  - Minor Planet Mailing List archive, Jupiter moon threads (28th December 2026)
  result: 'No published moon or other candidate matches. One earlier report does: tracklet S039419 in the Isolated Tracklet
    File, five positions on 8th September 2010, within about 0.8 arcsec of this orbit.'
reported_to: not yet
---

## Plain-language summary

This looks like a small moon of Jupiter that isn't on the official list. Somebody reported it to the Minor Planet Center from one night in September 2010, but I can't find any sign that it was followed further. By adding up public pictures I found it again in 2011 and in 2003, and one orbit round Jupiter fits all three years. So this page isn't the first sighting. As far as I can tell, it's the first orbit.

## Methods

I used public MegaCam pictures taken around Jupiter with the Canada-France-Hawaii Telescope (CFHT). I calibrated each exposure against Gaia DR3, removed or masked the stars, and added exposures together along the paths that moons of Jupiter could follow.

A dot turned up on 5th August 2011. I carried every orbit that fitted it forward to five nights from 31st August to 5th September 2011, then back to 8th September 2010. That gave an orbit from 2010 and 2011 alone.

The main test was 2003. The orbit was good enough to predict a thin strip of sky, with a one-sigma size of about 91 by 2.5 arcsec, before I had looked at any 2003 picture. I searched that strip in 25 exposures from nine nights, then repeated the search 60 times with the pictures deliberately scrambled.

## Results

| Mid-time (UTC) | Exposures | Signal-to-noise | Miss from the fitted orbit, east and north (arcsec) |
|---|---|---|---|
| 25th February 2003, 11:07 | 3 | 3.6 | +0.10, +0.01 |
| 27th February 2003, 08:15 | 3 | 4.1 | +0.01, +0.10 |
| 28th February 2003, 10:25 | 3 | 2.7 | -0.14, -0.01 |
| 12th March 2003, 09:50 | 3 | 3.7 | +0.00, +0.07 |
| 25th March 2003, 09:20 | 3 | 2.4 | +0.51, -0.48 |
| 25th April 2003, 07:52 | 3 | 2.9 | -0.24, -0.17 |
| 8th September 2010, 10:25 | 8 | 12.4 | +0.04, -0.02 |
| 8th September 2010, 11:12 | 7 | 11.7 | +0.08, -0.03 |
| 8th September 2010, 11:59 | 8 | 10.7 | +0.03, -0.02 |
| 8th September 2010, 12:49 | 7 | 9.9 | -0.14, +0.07 |
| 4th August 2011, 13:38 | 6 | 2.7 | -0.19, +0.07 |
| 5th August 2011, 13:22 | 6 | 6.1 | +0.01, +0.00 |
| 5th August 2011, 14:24 | 6 | 5.4 | -0.10, -0.01 |
| 1st September 2011, 13:58 | 3 | 4.0 | +0.39, +0.47 |
| 3rd September 2011, 12:11 | 4 | 5.2 | -0.14, +0.04 |
| 4th September 2011, 13:15 | 3 | 3.0 | -0.36, -0.66 |
| 5th September 2011, 14:12 | 2 | 3.4 | +0.32, -0.16 |

- **Whole fit:** chi-squared 27.6 for 28 degrees of freedom, using 17 positions.
- **2003:** signal-to-noise 7.1 inside the predicted strip. The next best spot reached 3.7, and the best of 60 scrambled searches reached 5.3.
- **2010:** signal-to-noise 23 from 30 exposures on one night.
- **September 2011:** 7.3 from 15 exposures. The best of 22 scrambled searches reached 6.7, so this step alone wasn't proof.
- **Leaving years out:** without 2003, the rest predict those places to about 8 arcsec. Without 2010, they predict it to about 2 arcsec. Without 2011, they predict it to within 1.8 arcsec.

## Discussion

The 2003 and September 2011 nights are weak one at a time, so the case there rests on the totals and on the predictions. Four more nights, 24th February, 27th March and 27th April 2003 and 31st August 2011, were too weak to measure and aren't in the fit. They are in the positions file.

Tracklet S039419 has five positions on 8th September 2010, under Maunakea's general code, 568. They sit within about 0.8 arcsec of this orbit. Its record number suggests it reached the Center on 28th August 2020. A paper from that same season by [Ashton, Beaudoin and Gladman](https://arxiv.org/abs/2009.03382) searched CFHT pictures from the same night and reported 52 candidate moons, most without orbits. It seems likely that the tracklet is one of theirs, though I haven't confirmed it. The first sighting belongs to whoever reported it.

I can't see every report the Center holds. If somebody has already linked this object privately, that link comes first and I'll correct this page.

No positions have been submitted to the Minor Planet Center. The orbit is good to about 1 arcsec from 2001 to 2026, so a check in pictures from another telescope would be simple and very welcome.

## Acknowledgements

Thank you to the observers who took these pictures and reported the first sighting, to CFHT, and to the Canadian Astronomy Data Centre for keeping the images public.
