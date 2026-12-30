---
parent: gaia-3427396997566485504-rv-model
id: the-star-does-not-wobble-as-the-orbit-needs
title: "Gaia DR4 3427396997566485504 does not wobble as its 369-day orbit needs, so the heavy companion has no support"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The 369-day orbit needs a wobble of 0.59 mas on the sky. The raw Gaia passes show none, and the full wobble costs 110 in chi2. The speed changes are real, but several shorter periods fit. The companion of at least 2.7 suns has no support."
reproduce:
  command: cd findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/quad.py
      label: "Helper"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/getsp.py
      label: "Helper: Gaia spectra"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/both.py
      label: "Helper: joint fit"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/spec.py
      label: "Helper: reads the spectra"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/swing.py
      label: "Helper: orbit shape"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/swing2.py
      label: "Helper: one spectrum for all visits"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/star2.py
      label: "Helper: speeds and wobble together"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/sky.py
      label: "Demanded wobble and planted orbits"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/sky.txt
      label: "Its output"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/draws.py
      label: "Orbit varied within its errors"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/draws.txt
      label: "Its output"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/scan.py
      label: "Position against scan angle"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/scan.txt
      label: "Its output"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/search.py
      label: "Search for orbits in the positions"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/search.txt
      label: "Its output"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/sptest.py
      label: "Published orbit against the raw spectra"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/sptest.txt
      label: "Its output"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/gaiaonly.py
      label: "Periods from the Gaia speeds alone"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/gaiaonly.txt
      label: "Its output"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/three.py
      label: "Periods with three LAMOST speeds"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/three.txt
      label: "Its output"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/plant124.py
      label: "Planted orbits of 124 and 367 days"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/plant124.txt
      label: "Its output"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/spec124.py
      label: "Both periods against the raw spectra"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/spec124.txt
      label: "Its output"
    - path: findings/followups/gaia-3427396997566485504-rv-model/code/the-star-does-not-wobble-as-the-orbit-needs/pts_g.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds, epoch spectra, source and orbit tables; LAMOST line speeds from the entry"
plot:
  mode: scatter
  x_label: "Size of the wobble (1 = what the orbit needs)"
  y_label: "Chi2 against no wobble"
  series:
    - label: "Raw Gaia passes"
      color: "#e84393"
      style: line
      points:
        - [0.0, 0.0]
        - [0.1, -7.1]
        - [0.2, -5.7]
        - [0.3, -0.9]
        - [0.4, 5.9]
        - [0.5, 16.1]
        - [0.6, 28.7]
        - [0.7, 44.3]
        - [0.8, 63.0]
        - [0.9, 84.8]
        - [1.0, 109.8]
        - [1.1, 134.9]
        - [1.2, 162.2]
evidence:
  - label: "Wobble that the orbit needs"
    value: "At least 0.59 mas"
  - label: "Cost of that wobble"
    value: "+110 in chi2 at the best tilt"
  - label: "Orbit varied within its errors"
    value: "Costs at least 48 when it still fits the speeds"
  - label: "Planted wobbles"
    value: "Gain 93 to over 659; real data 7"
  - label: "Speeds"
    value: "Real changes; 369 days fits LAMOST badly"
  - label: "True period"
    value: "Not known; 123, 41, 23 and 10.6 days all possible"
---

Gaia lists a 369-day orbit for this giant with a speed swing of 36 km/s. Gaia's mass table turns this into a hidden companion of at least 2.7 suns. The entry showed that two ground spectra do not fit this orbit. We tested the orbit in a new way: with the star's position on the sky.

## Findings

**The star does not move on the sky as the orbit demands.** The orbit needs a wobble of at least 0.59 mas. The raw Gaia passes measure this star to about 0.05 mas, and they show no such wobble.

| Size of the wobble | Chi2 against no wobble |
| --- | ---: |
| 0.3 of the demanded size | −1 |
| 0.5 | +16 |
| 0.7 | +44 |
| The full size, best tilt | +110 |

So the published orbit is wrong, if the companion is dark. The heavy companion of 2.7 suns has no support.

**The speed changes are real, but the period is not known.** The raw spectra prefer changing speeds over a constant speed by 70 in chi2. Three LAMOST speeds and the Gaia speeds together allow several shorter periods.

| Period (days) | Chi2, 36 Gaia and 3 LAMOST speeds | Chi2 of the wobble |
| --- | ---: | ---: |
| 123 | 42 | +4 |
| 10.6 | 48 | −3 |
| 41 | 55 | −4 |
| 23 | 61 | −3 |
| Best near 369 | 88 | +130 |

**The third LAMOST spectrum matters.** It is from January 2014. For a while we thought that the period is 124 days. A fit to the Gaia speeds alone gave this period, and it predicted −63 and −61 km/s for the 2012 and 2013 spectra. The entry saw about −50 and −64. But the same fit predicts −30 km/s for January 2014, and the lines give −54. The raw spectra also prefer 369 over 124 days, by 33 in chi2. So we do not claim 124 days.

## How we did it

- We took period, shape, time and swing from Gaia's orbit. Only tilt and direction on the sky were free.
- We used the parallax of 0.533 mas, with Gaia's correction.
- For LAMOST we took the mean of five lines from the entry's own table: Mg 5183, H alpha and three calcium lines. This gives −50, −55 and −54 km/s, with errors of 5 to 6.

## Controls

- **Planted orbits.** We planted the demanded wobble 300 times. The smallest gain in chi2 was 93 and the typical gain 659. The real data gain 7.
- **Errors of the orbit.** We varied the orbit within its errors 1,200 times. In 334 cases it still fits the Gaia speeds. The wobble then costs at least 48.
- **No scan-angle effect.** The position does not depend on the scan direction (chi2 74 without such terms, 65 with six more numbers). So the position is reliable.
- **Planted swings.** Swings of 0 and 36 km/s in the spectra came back as 0 and 37.

## Limits

- A bright companion would make the wobble smaller. The light would have to cancel about 65% of it. A normal star of 2.7 suns would do more than that, but it would be hot and as bright as the giant. The LAMOST spectra show a cool giant.
- We do not know why Gaia's speeds follow 369 days so well. A neighbour 5.9 arcseconds away, 2 magnitudes fainter, may disturb some spectra. We did not test this.
- The short periods in the table come from few points and have stretched orbits. Most of them will be wrong.

## Next steps

- About ten spectra over four months would give the true period.
- The neighbour's light should be modelled in Gaia's spectra.
