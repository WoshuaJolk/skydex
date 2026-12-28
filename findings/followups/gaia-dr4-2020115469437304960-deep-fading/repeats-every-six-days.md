---
parent: gaia-dr4-2020115469437304960-deep-fading
id: repeats-every-six-days
title: "The star that faded by 3 mag repeats every 6.37 days when it is quiet, as a spotted, spinning young star would"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "When it is not fading, the star changes by about 2% with a period of 6.365 days. ZTF g, ZTF r and Gaia all show it. This fits a young, spotted star in NGC 6823. The fade has the colour of dust, WISE saw it in infrared too, and the star is still 7% below its old level."
reproduce:
  command: cd findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days && sh fetch.sh && python3 spin.py && python3 alias.py && python3 fold.py && python3 level.py && python3 wise.py
  files:
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/fetch.sh
      label: "Gets the ZTF light curves"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/ctl.txt
      label: "Positions of the star and 24 neighbours"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/spin.py
      label: "Period search for the star and the neighbours"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/spin.txt
      label: "Output of spin.py"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/spin_controls.csv
      label: "Best period of all 25 stars"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/quiet_nights.csv
      label: "Nightly ZTF values in quiet times"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/alias.py
      label: "Daily look-alike periods, Gaia test, colour of the fade"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/alias.txt
      label: "Output of alias.py"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/fold.py
      label: "Joint period, folded light, motion of the cluster"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/fold.txt
      label: "Output of fold.py"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/level.py
      label: "Slow change of the normal level"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/level.txt
      label: "Output of level.py"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/wise.py
      label: "Infrared light and place of the WISE source"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/wise.txt
      label: "Output of wise.py"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/neowise.tbl
      label: "NEOWISE single images within 7 arcsec"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/gaia_visits.csv
      label: "Gaia DR4 G, BP, RP visits"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/ztf_dr24_photometry.csv
      label: "ZTF data of the entry"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/clu.csv
      label: "Gaia DR4 stars near the cluster"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/near.csv
      label: "Gaia DR4 stars within 9 arcsec"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/ps.csv
      label: "Pan-STARRS stars within 7 arcsec"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/z_g.txt
      label: "ZTF g filter"
    - path: findings/followups/gaia-dr4-2020115469437304960-deep-fading/code/repeats-every-six-days/z_r.txt
      label: "ZTF r filter"
  data_inputs: "ZTF DR24 light curves and NEOWISE single images (IRSA); Gaia DR4 epoch photometry and source table (ESA); Pan-STARRS1 DR2 stack (MAST); filter curves (SVO)"
plot:
  mode: scatter
  x_label: "Phase (period 6.365 days, shown twice)"
  y_label: "Change in brightness (0.001 mag, up = fainter)"
  series:
    - label: "ZTF r"
      color: "#dc2626"
      style: points
      points:
        - [0.05, 15.4]
        - [0.15, 3.0]
        - [0.25, -17.1]
        - [0.35, -22.1]
        - [0.45, -15.9]
        - [0.55, -5.2]
        - [0.65, -2.9]
        - [0.75, 2.7]
        - [0.85, 22.2]
        - [0.95, 16.6]
        - [1.05, 15.4]
        - [1.15, 3.0]
        - [1.25, -17.1]
        - [1.35, -22.1]
        - [1.45, -15.9]
        - [1.55, -5.2]
        - [1.65, -2.9]
        - [1.75, 2.7]
        - [1.85, 22.2]
        - [1.95, 16.6]
    - label: "ZTF g"
      color: "#16a34a"
      style: points
      points:
        - [0.05, 28.5]
        - [0.15, -19.0]
        - [0.25, -10.6]
        - [0.35, -25.4]
        - [0.45, -28.5]
        - [0.55, -13.0]
        - [0.65, 4.5]
        - [0.75, -4.8]
        - [0.85, 34.3]
        - [0.95, 40.4]
        - [1.05, 28.5]
        - [1.15, -19.0]
        - [1.25, -10.6]
        - [1.35, -25.4]
        - [1.45, -28.5]
        - [1.55, -13.0]
        - [1.65, 4.5]
        - [1.75, -4.8]
        - [1.85, 34.3]
        - [1.95, 40.4]
    - label: "Gaia G"
      color: "#2563eb"
      style: points
      points:
        - [0.05, 10.7]
        - [0.15, 3.5]
        - [0.25, -4.5]
        - [0.35, -2.3]
        - [0.45, -45.1]
        - [0.55, -4.7]
        - [0.65, -10.5]
        - [0.75, 7.5]
        - [0.85, 3.9]
        - [0.95, 0.7]
        - [1.05, 10.7]
        - [1.15, 3.5]
        - [1.25, -4.5]
        - [1.35, -2.3]
        - [1.45, -45.1]
        - [1.55, -4.7]
        - [1.65, -10.5]
        - [1.75, 7.5]
        - [1.85, 3.9]
        - [1.95, 0.7]
evidence:
  - label: "Period in quiet times"
    value: "6.365 +- 0.001 d"
  - label: "Half of the full change"
    value: "0.031 mag (g), 0.019 mag (r), 0.016 mag (Gaia G)"
  - label: "Rank among 25 stars, g and r together"
    value: "1st, 2.2 times the next star"
  - label: "Fade in g / fade in r"
    value: "1.28 +- 0.03 (1.20 +- 0.03 without the close neighbour)"
  - label: "Fade in infrared (WISE W1), April 2022"
    value: "0.56 mag for the star alone (0.42 to 0.71)"
  - label: "Level in 2025 against 2018 to 2021"
    value: "0.075 mag fainter in r, 0.086 mag in g"
  - label: "Difference to the motion of NGC 6823"
    value: "0.31 mas/yr, about 3 km/s"
---

The entry found a star that lost up to 95% of its red light in 2021 and 2022. It says that the star may be young and hidden by its own dust, but that youth needs a spectrum. It calls the star "otherwise steady". **I looked at the quiet times. The star is not fully steady: it repeats every 6.365 days. This is what a young star with dark spots does when it spins. It supports the idea of the entry, but it is not proof.**

## Findings

**1. A period of 6.365 days, in three data sets.** I used only nights before the middle of September 2021 and after the middle of November 2022.

| | ZTF g | ZTF r | Gaia G |
|---|---|---|---|
| Points | 568 nights | 676 nights | 167 visits, 2014 to 2019 |
| Best period, each alone | 6.364 d | 6.366 d | 6.46 d |
| Half of the full change (mag) | 0.031 +- 0.003 | 0.019 +- 0.002 | 0.016 +- 0.003 |
| Phase when faintest | 0.91 +- 0.02 | 0.91 +- 0.01 | 0.98 +- 0.03 |

Gaia alone would not be enough to find the period. But if I ask Gaia only about this period, the signal is there. At random periods, a signal of this strength comes up in 2% of the cases.

**2. The change is stronger in blue light.** It is 1.6 times larger in g than in r. Dark, cool spots do this. Two stars that pull each other out of shape would give nearly the same change in both colours. The phase also stays roughly the same from 2018 to 2025. Long-lived spots are known on young stars.

**3. The place and the motion fit the cluster NGC 6823.** I measured the motion of the cluster with 119 Gaia DR4 stars.

| | Star | Cluster |
|---|---|---|
| Parallax (mas, raw values) | 0.400 +- 0.060 | 0.445 |
| Motion east (mas/yr) | -1.67 +- 0.02 | -1.69 |
| Motion north (mas/yr) | -5.04 +- 0.03 | -5.35 |

The motion differs by 0.31 mas/yr, or about 3 km/s. This is on the high side, but 24% of the cluster stars differ by more than that. The star is 10 arcmin (about 6 pc) from the centre.

**4. The fade has the colour of real dust.** I compared g and r in the same night, for r fades from 0.1 to 1.5 mag.

| | Fade in g / fade in r |
|---|---|
| All 36 nights | **1.28 +- 0.03** |
| Same, light of the close neighbour removed | 1.20 +- 0.03 |
| Autumn 2021 only (8 nights) | 1.60 +- 0.12 |
| Expected: normal interstellar dust (R = 3.1) | 1.39 |
| Expected: larger grains (R = 5.5) | 1.26 |
| Expected: equal dimming in all colours | 1.00 |

So this is dust, with grains a little larger than normal. An eclipse by a solid or fully dark body would give 1.0. In autumn 2021 the fade was redder than later, so the dust may have changed during the event (about 3 sigma).

**5. The true depth is unknown, and more than 3.2 mag is likely.** The neighbour 2 arcsec away has r = 21.1 in Pan-STARRS. That is 4.5% of the normal light of our star. At the deepest point only 5.3% was left. So nearly all of that light can come from the neighbour, if ZTF measured both stars together.

**6. The star also faded in infrared.** WISE cannot separate our star from a red neighbour 6.3 arcsec away. The two look like one source, 2.2 arcsec from our star towards the neighbour. In April 2022 two things happened together, as they should when only our star fades:

| | Quiet half years (18) | April 2022 (8 images) |
|---|---|---|
| W1 light of both together | steady to 0.05 mag | **0.32 +- 0.07 mag fainter** |
| W2 light of both together | steady to 0.07 mag | 0.19 +- 0.09 mag fainter |
| Place, towards the neighbour | 2.2 +- 0.2 arcsec | **3.7 +- 0.2 arcsec** |

From the place, our star gives about 64% of the quiet W1 light. Then the star alone faded by 0.56 mag (0.42 to 0.71). ZTF r had 2.5 to 3.0 mag in the same weeks. Normal dust would give only about 0.2 mag in W1. So some of the dust has large grains, or the r fade was really much deeper than ZTF shows (point 5).

**7. The star did not come back fully.** The entry says that it returned to normal. Against its neighbours, it was 0.03 mag fainter in r just after the event. The gap grew to 0.075 mag in r and 0.086 mag in g by 2025. The typical neighbour stays within 0.01 mag, but 1 of the 24 changed by more in each colour.

## Controls

- **24 neighbours of similar brightness, same nights, same steps.** I multiplied the signal in g and r at each period. Our star has the strongest result, 2.2 times the next one. The nearest period in a neighbour is 6.47 days, in a star with a signal 15 times weaker. With seven years of data, 6.47 and 6.37 days are clearly different. One neighbour has an equally strong signal in r alone (14.7 days), but only half as strong in g.
- **Look-alike periods.** Data taken once per night can confuse 6.37 days with 1.19, 0.86, 0.54 or 0.46 days. In r alone, 0.46 days is almost as good. But all three data sets together prefer 6.37 days clearly. Gaia does not observe at a fixed time of night, and it shows nothing at the short periods.
- **Half and double period.** Both are much weaker (summed strength 0.06 and 0.07, against 0.45).
- **Parts of the data.** In each of the eight parts of the r data the signal has a strength of 2 sigma or more.

## Limits

- Spots are the simplest reading, but old stars in close pairs can have spots too. Only a spectrum can prove youth (lithium, hydrogen emission).
- Gaia is faintest 0.07 of a turn later than ZTF. That is about 2 sigma, and most of the Gaia data are older.
- WISE has no image in the deepest weeks of ZTF, and its value for the star alone depends on the share of 64%.
- The neighbour correction uses one catalogue value (r = 21.1), and the neighbour is very red.
- TESS observed the place in July 2022, during the event. The field is too crowded for a clean curve of this faint star, so I did not use it.
- I did not test if the dips themselves follow the 6.37 days. The nights are too few for this.

## Next steps

- Take a spectrum and look for lithium and hydrogen emission. The entry asks for it too.
- Watch the slow fading that is still going on. It could lead to a new event.
