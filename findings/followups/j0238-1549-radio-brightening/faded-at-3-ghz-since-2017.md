---
parent: j0238-1549-radio-brightening
id: faded-at-3-ghz-since-2017
title: "J0238+1549 has already faded: 29 mJy in 2017, 10 mJy since 2020, and what its five sister sources do now"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The entry used one of four VLASS maps. The others show that the source lost 60% of its 3 GHz brightness between 2017 and 2020. Its rising spectrum came from mixing dates. Of five similar entries, one fades, one halved and came back, one still rises, two are steady."
reproduce:
  command: cd findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017 && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/run.sh
      label: "Runs every test"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/q.py
      label: "Finds the VLASS images"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/dl.py
      label: "Downloads them"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/flux.py
      label: "Brightness in every epoch, scaled with other sources"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/flux.txt
      label: "Its output"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/flux.json
      label: "All values, with the comparison sources"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/spec.py
      label: "Slopes with matched dates"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/spec.txt
      label: "Its output"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/p_j0238.csv
      label: "Plot: J0238+1549"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/p_j1512.csv
      label: "Plot: J1512-1843"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/p_j2321.csv
      label: "Plot: J2321-0342"
    - path: findings/followups/j0238-1549-radio-brightening/code/faded-at-3-ghz-since-2017/p_j0440.csv
      label: "Plot: J0440+2314"
  data_inputs: "VLASS quick look images, epochs 1 to 4 (Canadian Astronomy Data Centre); RACS and NVSS values as listed in the six entries"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Brightness at 3 GHz (mJy)"
  series:
    - label: "J0238+1549 (this entry)"
      color: "#C2410C"
      style: points
      points:
        - [2017.76, 29.0]
        - [2020.58, 11.6]
        - [2023.09, 10.2]
        - [2025.79, 10.5]
    - label: "J1512-1843"
      color: "#2855A7"
      style: points
      points:
        - [2018.1, 24.5]
        - [2020.82, 18.1]
        - [2023.44, 16.0]
        - [2026.08, 10.4]
    - label: "J2321-0342"
      color: "#7C7C7C"
      style: points
      points:
        - [2017.73, 30.2]
        - [2020.62, 24.1]
        - [2023.06, 14.4]
        - [2025.76, 26.7]
    - label: "J0440+2314"
      color: "#15803D"
      style: points
      points:
        - [2019.22, 7.3]
        - [2021.9, 10.4]
        - [2024.49, 12.0]
evidence:
  - label: "J0238+1549 at 3 GHz"
    value: "29.0 (2017.8), 11.6 (2020.6), 10.2 (2023.1), 10.5 mJy (2025.8)"
  - label: "Spectral slope, 1.4 to 3 GHz"
    value: "-0.37 ± 0.12 with dates 5 months apart; +0.80 with the 2017 map"
  - label: "J1512-1843"
    value: "fades in every epoch, from 24.5 to 10.4 mJy"
  - label: "J2321-0342"
    value: "30.2, 24.1, 14.4, then 26.7 mJy"
  - label: "J0440+2314"
    value: "still rises: 7.3, 10.4, 12.0 mJy"
  - label: "Comparison sources in the same images"
    value: "94; typical change 8%, none changes as much as J0238+1549"
---

## Findings

**This source was already past its peak when RACS-mid saw it. At 3 GHz it fell from 29 to 12 mJy between October 2017 and August 2020, and has stayed near 10 mJy since. The entry used only the first of four VLASS maps.**

The same author published five more sources of this kind, also with one VLASS map each. We measured all six in every VLASS epoch up to January 2026. The rises since the 1990s stand. But the six are now doing very different things.

| Source | Brightness at 3 GHz in mJy (year) | What it does |
|---|---|---|
| **J0238+1549 (this entry)** | 29.0 (2017.8), 11.6 (2020.6), 10.2 (2023.1), 10.5 (2025.8) | Fell to 40% within three years, steady since |
| J1512−1843 | 24.5 (2018.1), 18.1 (2020.8), 16.0 (2023.4), 10.4 (2026.1) | Fades in every epoch, to 42% |
| J2321−0342 | 30.2 (2017.7), 24.1 (2020.6), 14.4 (2023.1), 26.7 (2025.8) | Halved, then came back |
| J0440+2314 | 7.3 (2019.2), 10.4 (2021.9), 12.0 (2024.5) | Still rises |
| J0142−3723 | 17.2 (2018.1), 16.8 (2020.8), 14.7 (2023.4), 14.8 (2026.1) | Nearly steady |
| J0550−1726 | 19.8 (2018.1), 19.0 (2020.8), 17.8 (2023.4), 23.9 (2026.1) | Nearly steady, a little up in 2026 |

Errors are 5 to 8%.

**What this means for J0238+1549.**

- The rise at 1.4 GHz stands: 2.9 mJy in the 1990s and 15.5 mJy in January 2021. The source was probably brighter still in 2017, but no map at 1.4 GHz shows it.
- The entry compares 3 GHz in 2017 with 0.9 to 1.4 GHz in 2020 and 2021, and says that the shape is typical of young jets. It warns that the dates differ. The shape goes away when the dates match. With the VLASS map of August 2020, five months from RACS-mid, the brightness falls towards higher frequencies (slope −0.37 ± 0.12). With the 2017 map it seemed to rise (+0.80 ± 0.11).
- The entry also notes that RACS-high is a little lower than RACS-mid. This fits a source that is weaker at higher frequencies, or one that still faded.
- So the data now point to a flare that has faded, not to a young jet that stays bright.

**Slopes of the other sources, with the nearest VLASS date:**

| Source | With epoch 1 | With the nearest epoch |
|---|---|---|
| J1512−1843 | +0.68 | +0.13 |
| J2321−0342 | +0.67 | +0.39 |
| J0440+2314 | −0.87 | −0.42 |
| J0142−3723 | +0.22 | +0.18 |
| J0550−1726 | +0.08 | +0.02 |

Only J2321−0342 still has a clearly rising shape. For J1512−1843 the nearest map is one year away.

## Controls

**Other sources in the same images.** Each image holds other compact sources. We measured 94 of them in the same way, and used them to put all epochs of a field on one scale.

| | Typical change between epochs (scatter divided by mean) |
|---|---|
| 94 comparison sources, median | 8% |
| 36 comparison sources above 10 mJy | 6%, highest 27% |
| J0238+1549 | 60% |
| J1512−1843 | 34% |
| J2321−0342 | 28% |
| J0440+2314 | 24% |
| J0550−1726 | 13% |
| J0142−3723 | 8% |

No comparison source changes as much as J0238+1549. One of 94 changes as much as J1512−1843 or J2321−0342. For J0440+2314 it is 5%, so its rise is likely but less certain. The last two are not special.

**Check with the entries.** Our values for epoch 1 agree with the catalog values of the entries within 6% (for example 29.0 against 28.8 mJy here).

## Limits

- The VLASS images are quick look products. Their scale can be off by 10 to 15%. We removed this with the comparison sources, but the field of J0142−3723 has only six.
- The 2020 image of J1512−1843 has a stretched beam (5.7 by 2.0 arcseconds) and needed a correction of 23%. Without this epoch the source still fades by a factor of 2.4.
- Three or four epochs do not show what happens in between. J2321−0342 shows that a low value can be temporary, so J0238+1549 could rise again.
- Compact jets of quasars often change like this. We did not compare with a sample of such quasars, only with ordinary sources in the field.
- We have no new map at 1.4 GHz. The fade is measured at 3 GHz only.

## Next steps

- Use all VLASS epochs before reading a spectrum from surveys of different years.
- J0440+2314 is the best one to follow now, because it is still getting brighter.
- One observation at several frequencies on one day would give the true shape. For J0238+1549 we expect a flat or falling one.
