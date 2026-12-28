---
parent: v2363-cyg-eclipse-timing-shift
id: a-bright-third-star-found
title: "V2363 Cyg: Gaia and APOGEE show a bright third star next to the pair"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry left open whether a third star exists. It does, and it gives much of the light. Gaia shows the pair and the third star at least 13 au apart and closing in. It probably does not explain the sudden clock change of 2013 on its own."
reproduce:
  command: cd findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found && sh fetch.sh; python3 first.py; python3 move.py; python3 ctlget.py; python3 ctl.py; USE=s python3 joint.py; USE=scv python3 joint.py
  files:
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/fetch.sh
      label: "Fetches the Gaia data"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/ep.py
      label: "Gaia brightness per pass"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/orbit.py
      label: "Helper for the Gaia tracking data"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/data.py
      label: "Reads all data"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/rv.csv
      label: "Gaia DR4 speeds per pass"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/apo.txt
      label: "APOGEE speeds"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/oc_fitset.csv
      label: "Eclipse delays from the entry"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/first.py
      label: "First look: light centre and speeds"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/speeds.txt
      label: "Steadiness of the speeds"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/move.py
      label: "Third star: position, motion, strongest pull"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/move.txt
      label: "Its output"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/ctl.csv
      label: "60 similar pairs"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/ctlget.py
      label: "Fetches the first 40"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/ctl.py
      label: "Same test on them"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/ctl_res.csv
      label: "Its results"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/joint.py
      label: "One orbit for Gaia, clock and speeds"
    - path: findings/followups/v2363-cyg-eclipse-timing-shift/code/a-bright-third-star-found/orbit_fits.txt
      label: "Its output, Gaia alone and all data"
  data_inputs: "Gaia DR4 epoch astrometry, photometry and velocities; Gaia DR3 nss_vim_fl; SDSS DR17 APOGEE; eclipse delays from the entry"
plot:
  mode: scatter
  x_label: "Shift of the light centre (mas, if the light doubled)"
  y_label: "Improvement of the fit with a third star (times)"
  series:
    - label: "24 similar pairs"
      color: "#8a94a6"
      style: points
      points:
        - [0.02, 1.0]
        - [0.87, 1.02]
        - [0.46, 1.0]
        - [0.14, 1.0]
        - [0.04, 1.01]
        - [0.8, 1.1]
        - [0.15, 1.04]
        - [0.04, 1.01]
        - [0.19, 1.01]
        - [1.08, 1.07]
        - [0.09, 1.04]
        - [0.8, 1.67]
        - [0.21, 1.31]
        - [0.7, 1.13]
        - [0.02, 1.0]
        - [0.07, 1.03]
        - [0.12, 1.01]
        - [6.83, 1.02]
        - [2.05, 1.02]
        - [0.06, 1.05]
        - [0.13, 1.0]
        - [0.12, 1.09]
        - [0.03, 1.02]
        - [0.32, 1.06]
    - label: "2 pairs with a probable third star"
      color: "#3aa0ff"
      style: points
      points:
        - [5.87, 8.62]
        - [14.98, 7.94]
    - label: "V2363 Cyg"
      color: "#ff9f43"
      style: points
      points:
        - [17.52, 16.23]
evidence:
  - label: "Gaia misfit without / with a third star"
    value: "5098 / 128 (86 passes)"
  - label: "Distance between pair and third star, 2017.5"
    value: "At least 21 mas, or 13 au"
  - label: "Similar pairs showing the same effect"
    value: "2 of 26, both probably with their own third star"
  - label: "Width of the lines in the APOGEE spectrum"
    value: "6.8 km/s; the pair itself must be above 100"
  - label: "Pull needed for the 2013 change"
    value: "At least 1.5 km/s per year; the third star can give about 0.7 at most"
---

V2363 Cyg is a pair of touching stars that circle each other every 8.7 hours. The entry shows that their eclipses came on time until 2013 and then drifted up to 73 minutes late. It could not say why. A third star was "possible but unproven". We looked for that star directly.

## Findings

**There is a bright third star.** Two separate signs show it:

1. **The light centre moves with the brightness.** When the pair dims in an eclipse, Gaia sees the light centre jump towards a fixed side. That happens only if a second, steady light source sits next to the pair. Without it, the Gaia positions do not fit at all:

| Model for the 86 Gaia passes | Misfit (chi2) |
|---|---|
| One light source, free curved path | 5098 |
| Pair plus a steady third star | 314 |
| Pair plus a third star that moves | 128 |

2. **The spectrum belongs to another star.** Touching stars with this period spin at more than 100 km/s, which smears out their lines. APOGEE sees sharp lines of 6.8 km/s. Two visits give the same speed within 0.1 km/s. The 33 Gaia speeds show no 8.7-hour swing either (0.3 +- 0.5 km/s). So the sharp lines come from the third star.

The entry called the Gaia signs circumstantial, because the pair's own variability could cause them. That is not possible here: the light centre moves by more than 2 mas, about 100 times the size of the pair itself.

**Where it is.** In 2017.5 the pair was north-east of the third star. The distance is 17.3 mas divided by the third star's share of the light. That share cannot be above about 80%, because the pair never goes dark. So they are at least 21 mas or 13 au apart. With a share of 60 to 70% it is 15 to 18 au.

**It moves.** Between 2016 and 2019 the distance shrank by about a quarter and the direction turned by 8 degrees. The two are circling each other and were getting closer.

**It probably did not cause the change of 2013 alone.** The clock went from steady to 8 minutes per year within a few years around 2013. If a third star did this, it had to change the pair's speed by about 5 km/s, with a pull of at least 1.5 km/s per year. At the distance seen in late 2014 the third star can give about 0.7 at most, even with a mass of 2.5 suns and the best geometry. A more likely mass of 1.4 to 1.6 suns gives 0.2 to 0.4.

A joint fit says the same. One orbit can follow both the clock and the Gaia path only if the Gaia noise goes up from 0.07 to 0.11 mas. That is a clear loss (56 in -2 ln L).

**The turnaround after 2021 may be different.** By then the third star was probably closer, so its pull was stronger. We cannot test this yet, because the Gaia DR4 data end in January 2020.

## How we did it

- We took the 86 Gaia DR4 passes with a position and a brightness, and fitted a straight path, a slow curve and a third star at a free position and with free motion.
- We added 0.06 mas of noise to every pass. The best fit then has a misfit of 128 for 73 free values, so a little is still missing.
- For the clock we used the delays from the entry. We looked for the gentlest change that still fits.
- For the pull we assumed the direction that gives the largest effect along our line of sight.

## Controls

- **Other pairs.** We ran the same test on 26 other eclipsing pairs with similar period and brightness. For 22 of them a third star improves the fit by less than 15%. For two it helps a little. Two show the same large effect: Gaia DR3 516451233025382656 (8 times better) and 168800877686124928 (9 times). They probably have a hidden third star too. V2363 Cyg improves 16 times.
- **Shuffled brightness.** We dealt the brightness values out to the wrong passes 500 times. The best misfit was 3965 instead of 128.
- **Gaia's own result.** Gaia DR3 published a similar solution for 2016.0, made with other software: -16.3 and -10.9 mas. Our fit gives -16.4 and -11.8 for that date.

## Limits

- We know the distance only together with the light share of the third star. A clean light share needs a separate look at the light curve or spectrum.
- The outer orbit is not known. Periods from about 15 to over 100 years fit the Gaia data.
- We did not see the third star before late 2014. The statement about 2013 assumes that it was not much closer shortly before. It was moving inwards in 2016 to 2019, which supports this.
- The clock may also react to spots or gas flow inside the pair. We did not test that.

## Next steps

- **Image it.** An interferometer such as CHARA could split two stars 10 to 25 mas apart.
- **Watch the clock.** If the third star is behind the recent turnaround, the delay should keep changing smoothly through the closest approach.
- **Measure the sharp lines again.** The third star should move opposite to the pair. A few precise speeds per year would weigh both.
- **Gaia DR5** should show the years after January 2020, when the two probably came closer.

## Correction

December 28, 2026. The Gaia speeds in the joint orbit fit had wrong dates (1802.5 days too late). We fixed this and ran the fit again. The speeds now fit better, and all statements above stay the same: the loss is still 56, and the Gaia noise still goes up from 0.07 to 0.11 mas. The other results do not use these dates.
