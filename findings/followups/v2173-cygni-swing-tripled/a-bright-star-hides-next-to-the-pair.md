---
parent: v2173-cygni-swing-tripled
id: a-bright-star-hides-next-to-the-pair
title: "V2173 Cygni: a bright third star hides next to the pair"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Gaia shows a hidden bright star about 0.05 to 0.07 arcseconds from the pair. It explains the poor Gaia fit, and one orbit of about 39 years can explain the early dips of 1990-1993. It is too far away to tilt the pair, so the growing swing stays unexplained."
reproduce:
  command: cd findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair && sh fetch.sh; python3 ctlget.py; python3 pool.py; for s in lc fov share ctl inner wide null; do python3 $s.py; done; python3 robust.py std 270; python3 robust.py nohip 90; python3 robust.py loose 150; python3 years.py
  files:
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/ep.py
      label: "Gaia brightness per pass (comparison pairs)"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/orb.py
      label: "Helper for the Gaia tables"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/orbit.py
      label: "Helper for the Gaia tracking data"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/lc.py
      label: "Does the light centre follow the brightness?"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/lc.txt
      label: "Its output"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/fov.py
      label: "The same with the difference between the two Gaia telescopes"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/fov.txt
      label: "Its output"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/blend.py
      label: "Model of two blended Gaia images"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/share.py
      label: "Which light share fits?"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/share.txt
      label: "Its output"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/years.py
      label: "Neighbour position per year, next close pass"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/years.csv
      label: "Points of the plot"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/years.txt
      label: "Its output"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/ctlget.py
      label: "Fetches the comparison pairs"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/ctl.py
      label: "Test on 15 other pairs, shuffled brightness"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/ctl.txt
      label: "Its output"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/ctl_res.csv
      label: "Results for the other pairs"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/pool.py
      label: "Image flag of 7,260 equally bright stars"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/pool.txt
      label: "Its output"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/inner.py
      label: "Test of the 85.9-day orbit"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/inner.txt
      label: "Its output"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/wide.py
      label: "One wide orbit for all data"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/wide.txt
      label: "Its output"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/robust.py
      label: "Resampled data, looser guesses, data left out"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/robust.txt
      label: "Its output"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/null.py
      label: "The same with wrong data"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/null.txt
      label: "Its output"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/orbit_draws.csv
      label: "240 orbits from resampled data"
    - path: findings/followups/v2173-cygni-swing-tripled/code/a-bright-star-hides-next-to-the-pair/forecast.csv
      label: "Separation 1990 to 2040"
  data_inputs: "Gaia DR4 epoch astrometry, epoch photometry and source tables; Hipparcos-Gaia motions (Brandt 2021); dip times, brightness and speeds from the entry"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Light share x separation (mas)"
  series:
    - label: "Gaia, one point per year"
      color: "#ff9f43"
      style: points
      points:
        - [2015.19, 42.7]
        - [2016.04, 42.7]
        - [2016.99, 41.5]
        - [2018.13, 36.9]
        - [2019.12, 34.6]
        - [2019.88, 39.2]
    - label: "Fit to all passes"
      color: "#3aa0ff"
      style: line
      points:
        - [2014.8, 47.3]
        - [2019.9, 31.6]
evidence:
  - label: "Shift of the light centre with brightness"
    value: "38.9 +- 1.2 mas (light share x separation)"
  - label: "Fit of 91 Gaia passes"
    value: "chi2 2498 without the star, 172 with it"
  - label: "Direction in 2017.5"
    value: "282 degrees (west); Gaia image flag: 102 or 282"
  - label: "Light share of the third star"
    value: "At least about 40%"
  - label: "Likely orbit"
    value: "39 years (32 to 52), about 24 au, third star about 3 suns"
  - label: "Entry's 86-day orbit"
    value: "Not seen; not fully excluded by the positions"
---

V2173 Cygni is a pair of touching stars. Its light swing has tripled since 1991. The entry says that a third star could tilt the pair, but that such a star is not shown. It also notes that the Gaia positions scatter by 1.7 mas (thousandths of an arcsecond) and that no orbit explains this. We found the reason.

## Findings

**A bright third star sits right next to the pair.** Gaia sees both as one point of light. When the pair dims, this point must move towards a steady neighbour. It does, by a lot:

| Model for the 91 Gaia passes | chi2 |
|---|---|
| Single star on a curved path | 2498 |
| With a neighbour that moves, simple version | 1115 |
| The same, and the two Gaia telescopes see the blend slightly differently | 172 |

**Gaia's own image flag points the same way.** This flag says how badly the image fits a single star, and in which direction. Our direction is 282 degrees. The flag gives 102 degrees, which is the same line. Its strength is 1.73. Only 1.1% of 7,260 equally bright stars reach that.

**The third star is bright.** Models of the blended image only fit if it gives about 40% of the light or more. It was then 45 to 70 mas from the pair in 2017.5, or 15 to 24 au. The entry found that the pointed dips fit better if a third star gives half of the light or more. Both agree.

**One wide orbit can explain three things at once.** We fitted the Gaia shift, the bent path since Hipparcos, and the dip times since 1990 together:

| Wide orbit | Middle value | 95% range |
|---|---|---|
| Period (years) | 38 | 32 to 52 |
| Size (au) | 24 | 22 to 29 |
| Mass of the third star (suns) | 3.0 | 2.6 to 4.4 |
| Light share of the third star | 0.55 | 0.51 to 0.69 |
| Tilt (90 = edge-on) | 86 | 80 to 93 |

The best fit has chi2 11 for 27 numbers and 13 free values. The dips of 1990 to 1993 came two to three hours early because the pair was closer to us then. A slowly changing period fits the dip times worse (chi2 57 against 6). We call this orbit likely, not proven.

**This star cannot tilt the pair.** With this orbit a turn of the pair would take a few million years. So the growing swing still has no explanation. The angles of the entry do change: with half of the light from the third star, its own models give about 35 to 45 degrees in 1991 and 62 to 74 degrees in 2024.

**The 86-day orbit is not seen.** The entry found a hint of one in the TESS dip times. If the pair's full motion showed, Gaia would exclude it by 3.8 errors. But the light of the third star weakens the motion. At 40% strength some orientations still fit. The speeds in the entry remain the stronger argument against it.

## How we did it

- We used the position and the brightness of each Gaia pass. The model has a curved path for the star, plus a shift that grows as the pair dims.
- The leftover errors were tiny when Gaia scanned across the direction of the neighbour and large along it. They also had opposite signs in Gaia's two telescopes. So we added one term per telescope that grows with the square of the separation.
- For the wide orbit we assumed 9 +- 3 suns in total and a light share of 0.55 +- 0.12. We added 5 minutes to the errors of the dip times.

## Controls

- **Other pairs.** We ran the same test on 15 other bright eclipsing pairs. None comes close: the largest shift is 15.5 +- 2.6 mas, 12 are below 2 mas. Two of them show a shift above 5 errors and may have hidden neighbours too.
- **Shuffled brightness.** We mixed the brightness values between the passes 100 times. The best chi2 was 1208, against 172.
- **Looser guesses.** With wider limits on mass and light share the period is 32 to 51 years.
- **Wrong data.** We turned the change in motion by 90, 180 and 270 degrees. The best chi2 rose from 11 to 57, 23 and 55. With dip times swapped between the epochs it was 193.
- **Fake 86-day orbits.** At 60% strength 95% of the fakes improve the fit by 30 or more. The real data improve by 15, which noise alone can do.

## Limits

- Gaia measures light share times separation. The two are separated only by our model of the Gaia image, which is not the official one.
- The telescope term is our own description of the leftover errors. We found it by looking at them. Without it the shift is still clear (chi2 2498 to 1115).
- The closing motion (47 mas in 2014.8, 32 mas in 2019.9) leans on this term. The yearly points alone show it only weakly.
- The data cover a little less than one turn, with gaps. Without the Hipparcos motions the period could be anything from 33 to 400 years. Data turned by 180 degrees fit only moderately worse.
- We found no earlier report of this star. It is not in the Washington Double Star catalogue. We could not search SIMBAD.

## Next steps

- **Look with an interferometer.** The star has magnitude 6.5 and two nearly equal lights. An array such as CHARA should split them easily. One night would settle the third star.
- **Expect it on the other side.** In our orbits it passes closest on the sky between 2024 and 2030, most likely around 2025 or 2026. In 2027 it should be 4 to 40 mas away, in 2030 7 to 56 mas, probably east of the pair.
- **Take spectra over three months.** They must separate the lines of three stars. This would test the 86-day orbit.
