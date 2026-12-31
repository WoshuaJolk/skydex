---
id: jupiter-irregular-moon-candidate-2003-2011
name: Possible new moon of Jupiter, followed from 2003 to 2018
short_description: A faint dot circling Jupiter backwards 23 million km out, reported once in 2010 and now given an orbit
claim: Added-up images from CFHT and the Blanco 4-metre telescope show an object of about magnitude 24.5 on 16 nights in
  2003, 2010, 2011 and 2018. One Jupiter-centred orbit fits all 20 measured positions, with a 23.07 million km, e 0.280
  and i 140.1 degrees. One night of it was already in the MPC Isolated Tracklet File as S039419, and the jovian-moon-hunt
  catalogue matches that to a candidate listed by Ashton, Beaudoin and Gladman in 2020. I found no earlier published orbit.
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
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2011/2018-05-11.webp
    label: Blanco · 11th May 2018 · 10 exposures
  - src: findings/assets/jupiter-irregular-moon-candidate-2003-2011/2018-05-12.webp
    label: Blanco · 12th May 2018 · 8 exposures
  crosshair: false
  fov_arcsec: 20
  scale_label: 20 arcsec across · N up, E left · ring marks the fitted orbit
coords:
  ra_deg: 359.177436
  dec_deg: -1.010315
  epoch_mjd: 55447.49981
identifiers:
- S039419
- j03r94a19
summary_rows:
- label: orbit round Jupiter
  value: a 23.07 million km · e 0.280 · i 140.1°
  dim: retrograde, about two years a lap
- label: seen
  value: 16 nights over 15 years
  dim: 25th February 2003 to 12th May 2018, two telescopes
- label: brightness
  value: about magnitude 24.5
  dim: roughly 2 km across if as dark as similar moons
- label: 2018 test
  value: within 0.2 arcsec of the prediction
  dim: signal-to-noise 8.9 and 10.6 on two nights
viewer_data:
  plot:
    mode: scatter
    x_label: East residual (arcsec)
    y_label: North residual (arcsec)
    series:
    - label: 2003 CFHT stacks
      color: '#be185d'
      points:
      - - 0.03
        - -0.01
      - - -0.06
        - 0.08
      - - -0.2
        - -0.03
      - - -0.0
        - 0.03
      - - -0.06
        - 0.05
      - - 0.45
        - -0.5
      - - -0.3
        - -0.19
    - label: 2010 CFHT stacks
      color: '#0f766e'
      points:
      - - 0.01
        - -0.03
      - - 0.05
        - -0.04
      - - -0.01
        - -0.04
      - - -0.17
        - 0.05
    - label: 2011 CFHT stacks
      color: '#1d4ed8'
      points:
      - - -0.18
        - 0.09
      - - 0.01
        - 0.02
      - - -0.1
        - 0.01
      - - 0.38
        - 0.49
      - - -0.15
        - 0.06
      - - -0.36
        - -0.64
      - - 0.31
        - -0.14
    - label: 2018 Blanco stacks
      color: '#d97706'
      points:
      - - -0.06
        - 0.0
      - - -0.08
        - 0.06
reproduce:
  command: python3 findings/code/jupiter-irregular-moon-candidate-2003-2011/moon_fit.py findings/code/jupiter-irregular-moon-candidate-2003-2011/positions.csv
  files:
  - path: findings/code/jupiter-irregular-moon-candidate-2003-2011/moon_fit.py
    label: Jupiter-centred fit, then each year left out in turn
  - path: findings/code/jupiter-irregular-moon-candidate-2003-2011/positions.csv
    label: Every position measured, with errors, exposures and signal-to-noise
  data_inputs: CFHT MegaCam images from the Canadian Astronomy Data Centre; Blanco DECam images from NOIRLab Astro Data
    Lab; Gaia DR3; JPL DE421
credit:
  observed_by: CFHT MegaCam programmes led by B. Gladman and S. Sheppard in 2003 and C. Veillet in 2010 and 2011; the DECam
    observers on the Blanco telescope in May 2018; the CFHT observers whose engineering pictures caught it on 5th March
    2003
  measured_by: Paul Friend, with analysis by Claude (Anthropic)
  found_by: First listed from one night by E. Ashton, M. Beaudoin and B. Gladman (2020), tracklet S039419, a match made
    by Maia K (@thunkii). Linked into an orbit by Paul Friend, with analysis by Claude (Anthropic), in a stacked search
    of public images
data:
  survey: CFHT MegaCam; Blanco DECam
  release: public images from CADC and NOIRLab
  usage_rules: Public archive data. Credit the original observers, CFHT, the Canadian Astronomy Data Centre, Cerro Tololo
    Inter-American Observatory and NOIRLab.
known_check:
  date: '2026-12-28'
  sources:
  - Minor Planet Center natural satellite ephemerides and orbits for the 115 published moons of Jupiter (28th December 2026)
  - MPC Isolated Tracklet File, along the whole path from 2003 to 2026 (file of 26th December 2026)
  - MPC "Where Are My Observations" service, by position at the exposure times used, codes T14, 568 and W84 (28th December
    2026)
  - Skydex repository, by position (28th December 2026)
  - Repositories thunkii/jovian-moon-hunt and adonis-singh/jovian-candidate, by position (28th December 2026). thunkii added
    this object to that catalogue later the same day, with credit to this page
  - MoonSearch candidates list, by orbit (28th December 2026)
  - Minor Planet Mailing List archive, Jupiter moon threads (28th December 2026)
  result: 'No published moon or other candidate matches. One earlier report does: tracklet S039419 in the Isolated Tracklet
    File, five positions on 8th September 2010, within about 0.8 arcsec of this orbit. The jovian-moon-hunt catalogue matches
    it to j03r94a19 in Ashton, Beaudoin and Gladman (2020).'
reported_to: not yet
---

## Plain-language summary

This looks like a small moon of Jupiter that isn't on the official list. A Canadian team, Ashton, Beaudoin and Gladman, listed it in 2020 as a likely moon from one night in September 2010, but I can't find any sign that it was followed further. By adding up public pictures I found it again in 2003, 2011 and 2018, and one orbit round Jupiter fits all four years. The 2018 pictures come from a different telescope, in Chile. So this page isn't the first sighting. As far as I can tell, it's the first orbit.

## Methods

I used public MegaCam pictures taken around Jupiter with the Canada-France-Hawaii Telescope (CFHT). I calibrated each exposure against Gaia DR3, removed or masked the stars, and added exposures together along the paths that moons of Jupiter could follow.

A dot turned up on 5th August 2011. It was one of several from that night that I followed up, and the only one that held. Picking the best of several raises the odds of a chance match, so the real tests are the ones made afterwards, in 2003 and 2018. I carried every orbit that fitted this dot forward to five nights from 31st August to 5th September 2011, then back to 8th September 2010. That gave an orbit from 2010 and 2011 alone.

The first big test was 2003. The orbit was good enough to predict a thin strip of sky, with a one-sigma size of about 91 by 2.5 arcsec, before I had looked at any 2003 picture. I searched that strip in 25 exposures from nine nights, then repeated the search 60 times with the pictures deliberately scrambled.

The second test came after this page was first posted. The 2003 to 2011 orbit gave a place in May 2018 to a fraction of an arcsecond. I added up 18 exposures from the Dark Energy Camera (DECam) on the Blanco 4-metre telescope in Chile, taken on two nights, along the predicted motion. My quicker orbit calculation, used to find the dots, was about 1.7 arcsec out by then. The full calculation, fitted without 2018, is the one compared below.

The fitted orbit then picked out one more night, 5th March 2003. CFHT had taken a run of short focus-test pictures that happened to include the right place. I added up ten of them.

## Results

| Mid-time (UTC) | Exposures | Signal-to-noise | Miss from the fitted orbit, east and north (arcsec) |
|---|---|---|---|
| 25th February 2003, 11:07 | 3 | 3.6 | +0.03, -0.01 |
| 27th February 2003, 08:15 | 3 | 4.1 | -0.06, +0.08 |
| 28th February 2003, 10:25 | 3 | 2.7 | -0.20, -0.03 |
| 5th March 2003, 08:10 | 10 | 5.6 | -0.00, +0.03 |
| 12th March 2003, 09:50 | 3 | 3.7 | -0.06, +0.05 |
| 25th March 2003, 09:20 | 3 | 2.4 | +0.45, -0.50 |
| 25th April 2003, 07:52 | 3 | 2.9 | -0.30, -0.19 |
| 8th September 2010, 10:25 | 8 | 12.4 | +0.01, -0.03 |
| 8th September 2010, 11:12 | 7 | 11.7 | +0.05, -0.04 |
| 8th September 2010, 11:59 | 8 | 10.7 | -0.01, -0.04 |
| 8th September 2010, 12:49 | 7 | 9.9 | -0.17, +0.05 |
| 4th August 2011, 13:38 | 6 | 2.7 | -0.18, +0.09 |
| 5th August 2011, 13:22 | 6 | 6.1 | +0.01, +0.02 |
| 5th August 2011, 14:24 | 6 | 5.4 | -0.10, +0.01 |
| 1st September 2011, 13:58 | 3 | 4.0 | +0.38, +0.49 |
| 3rd September 2011, 12:11 | 4 | 5.2 | -0.15, +0.06 |
| 4th September 2011, 13:15 | 3 | 3.0 | -0.36, -0.64 |
| 5th September 2011, 14:12 | 2 | 3.4 | +0.31, -0.14 |
| 11th May 2018, 04:08 | 10 | 8.9 | -0.06, +0.00 |
| 12th May 2018, 03:50 | 8 | 10.6 | -0.08, +0.06 |

- **Whole fit:** chi-squared 30.6 for 34 degrees of freedom, using 20 positions.
- **2018:** signal-to-noise 8.9 on 11th May and 10.6 on 12th May, both within 0.2 arcsec of where the 2003 to 2011 orbit put it. The next best spots within about half an arcminute reached 4.4 and 4.9.
- **2003:** signal-to-noise 7.1 inside the predicted strip. The next best spot reached 3.7, and the best of 60 scrambled searches reached 5.3.
- **5th March 2003:** signal-to-noise 5.6 from ten exposures, 0.3 arcsec from where the orbit fitted without that night put it.
- **2010:** signal-to-noise 23 from 30 exposures on one night.
- **September 2011:** 7.3 from 15 exposures. The best of 22 scrambled searches reached 6.7, so this step alone wasn't proof.
- **Leaving years out:** without any one of the four years, the rest predict it to within 1.6 arcsec.

## Discussion

The 2003 and September 2011 nights are weak one at a time, so the case there rests on the totals and on the predictions. The 2010 and 2018 sightings are strong on their own. Four more nights, 24th February, 27th March and 27th April 2003 and 31st August 2011, were too weak to measure and aren't in the fit. They are in the positions file.

Tracklet S039419 has five positions on 8th September 2010, under Maunakea's general code, 568. They sit within about 0.8 arcsec of this orbit. Its record number suggests it reached the Center on 28th August 2020. Maia K (@thunkii), who runs the [jovian-moon-hunt catalogue](https://github.com/thunkii/jovian-moon-hunt), matches it to the candidate j03r94a19 in a 2020 paper by [Ashton, Beaudoin and Gladman](https://arxiv.org/abs/2009.03382), who searched CFHT pictures from that night. The first sighting is theirs.

I can't see every report the Center holds. If somebody has already linked this object privately, that link comes first and I'll correct this page.

I haven't submitted any positions to the Minor Planet Center. The orbit is good to about 1 arcsec from 2001 to 2026, so anybody can check it in other pictures, and I'd welcome that.

**Update, 28th December 2026:** the 2018 sightings were added on the day the page was first posted. The page address still says 2011. Later that day I added the 5th March 2003 sighting and credited the first sighting to Ashton, Beaudoin and Gladman, after a comment from Maia K (@thunkii).

## Acknowledgements

Thank you to Maia K (@thunkii) for matching the first sighting and adding this object to the jovian-moon-hunt catalogue, to the observers who took these pictures, to CFHT and the Blanco telescope, and to the Canadian Astronomy Data Centre and NOIRLab for keeping the images public. This page uses services provided by the Astro Data Lab at NOIRLab.
