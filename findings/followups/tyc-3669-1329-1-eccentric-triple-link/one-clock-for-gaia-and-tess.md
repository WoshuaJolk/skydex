---
parent: tyc-3669-1329-1-eccentric-triple-link
id: one-clock-for-gaia-and-tess
title: "TYC 3669-1329-1: one clock for Gaia and TESS confirms the link"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry linked the eclipses to the 169.8-day orbit with weak evidence: 38 of 200 wrong orbits did as well. We put Gaia and TESS on one clock and added the direct pull of the bright star. The orbit now wins clearly. The measured delay is larger than expected; why is open."
reproduce:
  command: cd findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess && sh fetch.sh; for s in tyc oneclock pull sys85 points2; do python3 $s.py; done
  files:
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/nss.py
      label: "Gaia orbit tables"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/orb.py
      label: "Helper for the Gaia tables"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/ep.py
      label: "Gaia brightness per pass"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/rv.py
      label: "Gaia speeds per pass"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/lcget.py
      label: "TESS light curves"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/clock.py
      label: "Helper: orbit path and folded brightness"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/tyc.py
      label: "Gaia clock alone"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/tyc.txt
      label: "Its output"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/tess.py
      label: "TESS dip shape and delays"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/oneclock.py
      label: "Gaia and TESS on one clock, light travel only"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/oneclock.txt
      label: "Its output"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/pull.py
      label: "The same with the direct pull"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/pull.txt
      label: "Its output"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/sys85.py
      label: "Other light curves, larger errors"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/sys85.txt
      label: "Its output"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/points2.py
      label: "Points of the plot, next close passes"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/points2.txt
      label: "Its output"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/points_tyc.csv
      label: "TESS delays"
    - path: findings/followups/tyc-3669-1329-1-eccentric-triple-link/code/one-clock-for-gaia-and-tess/curve_tyc.csv
      label: "Predicted delay"
  data_inputs: "Gaia DR4 epoch photometry and orbit; TESS sectors 58 and 85 (SPOC, TESS-SPOC, QLP, TARS)"
plot:
  mode: scatter
  x_label: "Phase of the 169.8-day orbit (0 = closest pass)"
  y_label: "Eclipse delay (minutes)"
  series:
    - label: "TESS sector 58"
      color: "#2ec27e"
      style: points
      points:
        - [0.263, 4.42]
        - [0.288, 4.06]
        - [0.311, 4.36]
        - [0.341, 4.21]
        - [0.363, 4.53]
        - [0.388, 4.46]
    - label: "TESS sector 85"
      color: "#ff9f43"
      style: points
      points:
        - [0.559, 2.38]
        - [0.581, 1.24]
        - [0.6, 1.04]
        - [0.649, 0.43]
        - [0.666, 0.54]
    - label: "Prediction, not fitted"
      color: "#3aa0ff"
      style: line
      points:
        - [0.0, -0.48]
        - [0.0118, 0.39]
        - [0.0235, 1.19]
        - [0.0353, 1.84]
        - [0.0471, 2.36]
        - [0.0588, 2.78]
        - [0.0706, 3.12]
        - [0.0824, 3.41]
        - [0.0941, 3.64]
        - [0.1059, 3.84]
        - [0.1176, 4.0]
        - [0.1294, 4.14]
        - [0.1412, 4.25]
        - [0.1529, 4.34]
        - [0.1647, 4.41]
        - [0.1765, 4.47]
        - [0.1882, 4.51]
        - [0.2, 4.54]
        - [0.2118, 4.55]
        - [0.2235, 4.56]
        - [0.2353, 4.55]
        - [0.2471, 4.54]
        - [0.2588, 4.52]
        - [0.2706, 4.49]
        - [0.2824, 4.45]
        - [0.2941, 4.4]
        - [0.3059, 4.35]
        - [0.3176, 4.29]
        - [0.3294, 4.22]
        - [0.3412, 4.15]
        - [0.3529, 4.08]
        - [0.3647, 3.99]
        - [0.3765, 3.91]
        - [0.3882, 3.82]
        - [0.4, 3.72]
        - [0.4118, 3.62]
        - [0.4235, 3.52]
        - [0.4353, 3.41]
        - [0.4471, 3.3]
        - [0.4588, 3.18]
        - [0.4706, 3.06]
        - [0.4824, 2.94]
        - [0.4941, 2.81]
        - [0.5059, 2.68]
        - [0.5176, 2.55]
        - [0.5294, 2.42]
        - [0.5412, 2.28]
        - [0.5529, 2.14]
        - [0.5647, 2.0]
        - [0.5765, 1.85]
        - [0.5882, 1.7]
        - [0.6, 1.56]
        - [0.6118, 1.4]
        - [0.6235, 1.25]
        - [0.6353, 1.09]
        - [0.6471, 0.94]
        - [0.6588, 0.78]
        - [0.6706, 0.62]
        - [0.6824, 0.46]
        - [0.6941, 0.3]
        - [0.7059, 0.13]
        - [0.7176, -0.03]
        - [0.7294, -0.2]
        - [0.7412, -0.36]
        - [0.7529, -0.53]
        - [0.7647, -0.69]
        - [0.7765, -0.85]
        - [0.7882, -1.01]
        - [0.8, -1.18]
        - [0.8118, -1.33]
        - [0.8235, -1.49]
        - [0.8353, -1.64]
        - [0.8471, -1.78]
        - [0.8588, -1.92]
        - [0.8706, -2.05]
        - [0.8824, -2.17]
        - [0.8941, -2.28]
        - [0.9059, -2.36]
        - [0.9176, -2.43]
        - [0.9294, -2.45]
        - [0.9412, -2.43]
        - [0.9529, -2.35]
        - [0.9647, -2.16]
        - [0.9765, -1.82]
        - [0.9882, -1.26]
        - [1.0, -0.48]
evidence:
  - label: "Gain in chi2, fixed prediction against a steady clock"
    value: "78 (entry: 9.3)"
  - label: "Reversed delay"
    value: "Worse than a steady clock by 53"
  - label: "Best starting date among 36"
    value: "Within two weeks of the true one"
  - label: "Size of the delay, expected / fitted"
    value: "3.4 / 6.4 +- 0.7 minutes"
  - label: "Result for the entry"
    value: "Link confirmed, size open"
---

TYC 3669-1329-1 is a bright star with a companion of 1.64 suns on a stretched 169.8-day orbit. The star also shows small eclipses every 0.573 days. The entry says that the companion is the eclipsing pair, and not a neutron star or a heavy white dwarf. Its timing test was weak, because it compared times only within each TESS sector. We tested the link with one clock for all data.

## Findings

**The link holds.** We used the Gaia passes of 2014 to 2020 and TESS sectors 58 (2022) and 85 (2024) with one common period. The expected delay has two parts: the light travel time (half-size 3.4 minutes) and the direct pull of the bright star on the pair (about 1 minute). Both follow from the Gaia orbit and masses. Nothing in them was fitted:

| Clock | chi2 (Gaia and TESS) |
|---|---|
| Steady | 244 |
| Light travel only | 179 |
| Light travel and pull | 165 |
| Reversed light travel | 296 |

**The date fits as well.** We started the same prediction at 36 dates around the orbit. The best ones lie within two weeks of the true date. Half an orbit away chi2 is above 430. In the entry's test 38 of 200 wrong dates did as well as the true one.

**So the companion is a pair of stars.** It eclipses, and it moves as the 1.64-sun companion should. A single neutron star or white dwarf is not needed.

**The size is not right yet.** If we let the size of the light travel part free, it comes out at 6.4 +- 0.7 minutes instead of 3.4. The entry saw the same (1.8 +- 0.5 times the prediction). We do not believe this number as it stands: it would need about 10 suns in the system, far too much for its light. Possible reasons are:

- star spots that change the shape of the small dips,
- errors in the TESS light curves, which differ by up to 2 minutes at the end of sector 85,
- a pull that is stronger than for flat orbits, if the two orbits are tilted against each other.

## How we did it

- The dip shape comes from TESS sector 58. For Gaia we let its depth and smooth waves around it vary.
- We measured one delay for every four to five days of TESS data and added 0.25 minutes to each error.
- For the pull we used the formula for a circular pair in the same plane as the outer orbit.

## Controls

- **Three TESS light curves.** SPOC and TARS give the same gain (78) and size (6.4). QLP gives a larger gain (121) and size (9.0), so we do not use it.
- **Larger errors.** With 1 minute of extra error per point the prediction still wins by 45, with 1.5 minutes by 27.
- **Gaia alone.** Gaia favours the right sign, but only weakly (4.8 +- 2.3 minutes).

## Limits

- Only two TESS sectors exist. In sector 18 the star lies just outside the detector.
- No data cover the closest pass, where the delay changes fastest.
- The Gaia brightness scatters more than its errors (chi2 2.4 per point). We scaled the errors for this.

## Next steps

- **Watch a closest pass.** The delay should change by 7 minutes from 12 days before to 38 days after it. The next passes are on May 14, 2027, October 30, 2027 and April 17, 2028.
- The dips are only 2% deep at 10.5 mag, so this needs a steady camera and several eclipses per point. It would settle the size, and with it the masses.
