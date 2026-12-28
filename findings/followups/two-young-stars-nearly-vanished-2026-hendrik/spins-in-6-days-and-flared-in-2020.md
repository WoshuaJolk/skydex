---
parent: two-young-stars-nearly-vanished-2026-hendrik
id: spins-in-6-days-and-flared-in-2020
title: "ZTF18acrvqud before it vanished: it spins once in 5.69 days, and it had a smaller flare, followed by a dip, in October 2020"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The entry shows the 2026 flare and fade of this young star. The full ZTF record before it has a clear 5.686-day period, also present in Gaia. In October 2020 the star flared by up to 0.7 mag in r for about three weeks, then went 0.2 to 0.3 mag below normal."
reproduce:
  command: cd findings/followups/two-young-stars-nearly-vanished-2026-hendrik/code/spins-in-6-days-and-flared-in-2020 && sh fetch.sh && python3 sp.py && python3 final.py && python3 flare.py
  files:
    - path: findings/followups/two-young-stars-nearly-vanished-2026-hendrik/code/spins-in-6-days-and-flared-in-2020/fetch.sh
      label: "Gets the ZTF light curves"
    - path: findings/followups/two-young-stars-nearly-vanished-2026-hendrik/code/spins-in-6-days-and-flared-in-2020/stars.txt
      label: "Positions of the star and its neighbours"
    - path: findings/followups/two-young-stars-nearly-vanished-2026-hendrik/code/spins-in-6-days-and-flared-in-2020/sp.py
      label: "Period search for the star and 25 neighbours"
    - path: findings/followups/two-young-stars-nearly-vanished-2026-hendrik/code/spins-in-6-days-and-flared-in-2020/sp.txt
      label: "Output of sp.py"
    - path: findings/followups/two-young-stars-nearly-vanished-2026-hendrik/code/spins-in-6-days-and-flared-in-2020/final.py
      label: "Joint period, look-alikes, seasons, brightenings"
    - path: findings/followups/two-young-stars-nearly-vanished-2026-hendrik/code/spins-in-6-days-and-flared-in-2020/final.txt
      label: "Output of final.py"
    - path: findings/followups/two-young-stars-nearly-vanished-2026-hendrik/code/spins-in-6-days-and-flared-in-2020/flare.py
      label: "October 2020 night by night, with the neighbours"
    - path: findings/followups/two-young-stars-nearly-vanished-2026-hendrik/code/spins-in-6-days-and-flared-in-2020/flare.txt
      label: "Output of flare.py"
    - path: findings/followups/two-young-stars-nearly-vanished-2026-hendrik/code/spins-in-6-days-and-flared-in-2020/nights.csv
      label: "Quiet light used for the period"
    - path: findings/followups/two-young-stars-nearly-vanished-2026-hendrik/code/spins-in-6-days-and-flared-in-2020/gaia_visits.csv
      label: "Gaia DR4 G, BP, RP visits"
  data_inputs: "ZTF DR24 light curves (IRSA); Gaia DR4 epoch photometry (ESA, bulk files); Gaia DR3 positions of the neighbours"
plot:
  mode: scatter
  x_label: "Phase (period 5.686 days, shown twice)"
  y_label: "Change in brightness (mag, up = fainter)"
  series:
    - label: "ZTF r"
      color: "#dc2626"
      style: points
      points:
        - [0.05, 0.112]
        - [0.15, 0.039]
        - [0.25, 0.009]
        - [0.35, -0.028]
        - [0.45, -0.092]
        - [0.55, -0.073]
        - [0.65, -0.047]
        - [0.75, 0.019]
        - [0.85, 0.051]
        - [0.95, 0.099]
        - [1.05, 0.112]
        - [1.15, 0.039]
        - [1.25, 0.009]
        - [1.35, -0.028]
        - [1.45, -0.092]
        - [1.55, -0.073]
        - [1.65, -0.047]
        - [1.75, 0.019]
        - [1.85, 0.051]
        - [1.95, 0.099]
    - label: "ZTF g"
      color: "#16a34a"
      style: points
      points:
        - [0.05, 0.155]
        - [0.15, 0.028]
        - [0.25, -0.032]
        - [0.35, -0.109]
        - [0.45, -0.138]
        - [0.55, -0.143]
        - [0.65, 0.031]
        - [0.75, 0.027]
        - [0.85, 0.093]
        - [0.95, 0.162]
        - [1.05, 0.155]
        - [1.15, 0.028]
        - [1.25, -0.032]
        - [1.35, -0.109]
        - [1.45, -0.138]
        - [1.55, -0.143]
        - [1.65, 0.031]
        - [1.75, 0.027]
        - [1.85, 0.093]
        - [1.95, 0.162]
    - label: "Gaia G"
      color: "#2563eb"
      style: points
      points:
        - [0.05, 0.028]
        - [0.15, 0.027]
        - [0.25, -0.018]
        - [0.35, -0.132]
        - [0.45, -0.151]
        - [0.55, -0.065]
        - [0.65, -0.067]
        - [0.75, 0.076]
        - [0.85, 0.004]
        - [0.95, 0.01]
        - [1.05, 0.028]
        - [1.15, 0.027]
        - [1.25, -0.018]
        - [1.35, -0.132]
        - [1.45, -0.151]
        - [1.55, -0.065]
        - [1.65, -0.067]
        - [1.75, 0.076]
        - [1.85, 0.004]
        - [1.95, 0.01]
evidence:
  - label: "Period, ZTF g, ZTF r and Gaia together"
    value: "5.686 +- 0.001 d"
  - label: "Half of the full change"
    value: "0.15 mag (g), 0.09 mag (r), 0.10 mag (Gaia G)"
  - label: "Rank among 26 stars, g and r together"
    value: "1st, 2.4 times the next star"
  - label: "Flare of October 2020"
    value: "up to 0.70 mag in r, 1.03 mag in g, about 20 d"
  - label: "Dip after it, 14 to 21 November 2020"
    value: "0.21 to 0.33 mag in r"
  - label: "Same nights in October 2020, 25 neighbours"
    value: "no change over 0.03 mag"
---

The entry shows two young stars that nearly vanished. The first one, ZTF18acrvqud, flared in 2026 and then faded by more than four magnitudes. The entry says that it was "mostly steady for eight years" before. It used 48 alert points in r for that time. **I used the full ZTF light curve (299 nights in r, 199 in g, to October 2025). The star was not quiet. It has a clear period of 5.69 days, and it had a smaller flare in 2020 that also ended in a dip.** I did not test the second star.

## Findings

**1. The star repeats every 5.686 +- 0.001 days.**

| | ZTF g | ZTF r | Gaia G |
|---|---|---|---|
| Points | 198 nights | 296 nights | 73 visits, 2014 to 2019 |
| Best period, each alone | 5.684 d | 5.686 d | 5.51 d |
| Half of the full change (mag) | 0.146 +- 0.020 | 0.092 +- 0.010 | 0.099 +- 0.021 |

Gaia alone prefers 5.51 days. But at 5.685 days its signal is still stronger than at 99.6% of all trial periods. The change is 1.6 times larger in g than in r. Spots on a spinning star do this, dark or hot ones. So 5.69 days is most likely the time in which the star turns once.

**2. The spots stay at nearly the same place.** In each of the seven seasons from 2018/19 to 2024/25 the faint side comes at the same time, within 0.12 of a turn. The change was smallest in 2018/19 (0.04 mag) and largest in 2024/25 (0.15 mag). So the signal in r became stronger in the two years before the big flare.

**3. A flare in October 2020.**

| Dates | r against normal | g against normal |
|---|---|---|
| 2 to 19 October 2020 (8 nights in r) | 0.39 to **0.70 mag brighter** | 0.74 to **1.03 mag brighter** |
| 22 October to 5 November | 0.00 to 0.14 mag brighter | 0.04 to 0.31 mag brighter |
| 14 to 21 November | 0.21 to **0.33 mag fainter** | up to 0.41 mag fainter |
| December and January | normal, with two short flares (27 December, 7 January) | same |

This looks like a small version of 2026: first bright, then fainter than normal about a month later. Matter that falls on a young star makes it brighter and bluer. The start of the flare is not covered.

## Controls

- **25 neighbours, same nights, same steps.** Our star has the strongest signal in g and r together, 2.4 times the next one. No neighbour has the same period.
- **Daily look-alikes.** One point per night can confuse 5.69 days with 1.21, 0.85, 0.55 or 0.46 days. All three data sets prefer 5.69 days. The summed strength is 0.73, and the best look-alike has 0.28. Half and double the period are weaker too (0.17 and 0.10).
- **The flare is real.** In the first 19 days of October 2020 the 25 neighbours stay within 0.03 mag of normal (middle value of each). The flare is in g and in r.

## Limits

- Hot spots from falling matter and dark spots both fit. I cannot tell them apart without a spectrum.
- The dip of November 2020 is short and shallow. Slow changes of this size also happen at other times, so the link to the flare is only a guess.
- TESS saw this place in five sectors. A star of magnitude 11.3 lies 44 arcsec away. In January 2025 a small jump of the telescope made a false flare at our star, so I did not use TESS.
- I did not look for the period during the 2026 event, because the light changes too much.

## Next steps

- When the star is back, check if the period is still 5.69 days. That would show that the star itself did not change.
- Look at old flares of other young stars that vanished: did a dip follow them too?
