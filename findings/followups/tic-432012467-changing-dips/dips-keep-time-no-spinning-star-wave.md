---
parent: tic-432012467-changing-dips
id: dips-keep-time-no-spinning-star-wave
title: "TIC 432012467: the changing dips are real, keep time to minutes, and show no sign of a spinning red dwarf"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "New code finds the same changing dips. The deep ones keep time to about 2 minutes while their depth changes. The star shows no brightness wave at 10.4 hours, which weakens the hidden red dwarf idea. No neighbour or second signal explains it."
reproduce:
  command: cd findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave && sh fetch.sh && for a in dip when per more ztf asn; do python3 $a.py; done
  files:
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/fetch.sh
      label: "Download the data"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/dip.py
      label: "Every dip measured with new code"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/dip.txt
      label: "Result: depths and spread"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/when.py
      label: "Clock, shape, order of depths, neighbour"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/when.txt
      label: "Result: clock, shape, order, neighbour"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/per.py
      label: "Other signals in each sector"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/per.txt
      label: "Result: other signals"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/more.py
      label: "Gaia visits in dips, wave limit, velocities"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/more.txt
      label: "Result: Gaia, wave limit, velocities"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/ztf.py
      label: "Dips in ZTF"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/ztf.txt
      label: "Result: ZTF"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/asn.py
      label: "Dips in ASAS-SN"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/asn.txt
      label: "Result: ASAS-SN"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/ep.py
      label: "Reader for Gaia brightness visits"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/rv.py
      label: "Reader for Gaia velocity visits"
    - path: findings/followups/tic-432012467-changing-dips/code/dips-keep-time-no-spinning-star-wave/quad.py
      label: "Gaia sky tile of a star"
  data_inputs: "TESS sectors 7, 34, 61 and 88 (TESScut); Gaia DR4 epoch photometry and velocities; ZTF light curves (IRSA); ASAS-SN Sky Patrol V3 (star 10616931)"
plot:
  mode: scatter
  x_label: "Hours from the middle of the dip"
  y_label: "Brightness, % (sector 34)"
  series:
    - label: "15 deep dips (over 0.35%)"
      color: "#d95f02"
      style: line+points
      points:
        - [-1.5, 99.98, 0.039]
        - [-1.3, 100.01, 0.03]
        - [-1.1, 99.994, 0.039]
        - [-0.9, 99.982, 0.036]
        - [-0.7, 100.002, 0.03]
        - [-0.5, 99.909, 0.032]
        - [-0.3, 99.565, 0.055]
        - [-0.1, 99.402, 0.044]
        - [0.1, 99.365, 0.036]
        - [0.3, 99.466, 0.061]
        - [0.5, 99.839, 0.042]
        - [0.7, 100.12, 0.035]
        - [0.9, 100.014, 0.034]
        - [1.1, 99.938, 0.03]
        - [1.3, 100.044, 0.033]
        - [1.5, 100.018, 0.041]
    - label: "38 other dips"
      color: "#1b6ca8"
      style: line+points
      points:
        - [-1.5, 99.953, 0.021]
        - [-1.3, 100.006, 0.023]
        - [-1.1, 100.024, 0.022]
        - [-0.9, 100.009, 0.026]
        - [-0.7, 99.97, 0.023]
        - [-0.5, 99.955, 0.026]
        - [-0.3, 99.915, 0.029]
        - [-0.1, 99.863, 0.023]
        - [0.1, 99.87, 0.029]
        - [0.3, 99.863, 0.029]
        - [0.5, 99.96, 0.024]
        - [0.7, 99.999, 0.025]
        - [0.9, 100.021, 0.023]
        - [1.1, 100.026, 0.028]
        - [1.3, 99.998, 0.02]
        - [1.5, 100.0, 0.03]
evidence:
  - label: "Spread of dip depths, sector 34"
    value: "0.25% against 0.09% at other times"
  - label: "11 deepest dips against a steady clock"
    value: "chi2 12.1 for 10"
  - label: "Wave at the dip period"
    value: "0.004 to 0.010%, all within the noise"
  - label: "Quiet run of nine dips by chance"
    value: "about 1 in 10,000"
  - label: "Gaia, 4 visits in dips, 2015-2016"
    value: "0.11 ± 0.05% deep"
---

The entry says the 10.43-hour dips of this star change in depth, and proposes a crumbling planet. Its main rival idea is a hidden, fast-spinning red dwarf with dust around it. We measured the dips again with new code and tested both ideas.

## Findings

**The changing depth is real.** We used three aperture sizes and two ways to remove slow changes. With our middle aperture and a straight line:

| TESS sector | Mean depth | Spread of the dips | Spread at other times |
|---|---|---|---|
| 7 (2019) | 0.109 ± 0.020% | 0.134% | 0.111% |
| **34 (2021)** | **0.262 ± 0.014%** | **0.254%** | **0.092%** |
| 61 (2023) | 0.089 ± 0.013% | 0.130% | 0.084% |
| 88 (2025) | 0.051 ± 0.011% | 0.096% | 0.095% |

The errors here do not include the real changes from dip to dip. All six versions agree on sector 34.

**There is a hint of the same in sector 61.** In four of six versions its dips spread more than at any of the 20 other times we tried. Sectors 7 and 88 show no clear excess.

**The quiet spell is real too.** Nine dips in a row, numbers 3 to 11 in sector 34, are all below 0.1%. Shuffling the 53 depths gives a run this quiet, of any length from 4 to 15 dips, about once in 10,000 tries. So the dips switch between active and quiet spells, and the depths are not random from one to the next.

**The dips keep time.** The 11 dips deeper than 0.5% each come within 5 min of the clock. A steady clock fits them (chi2 12.1 for 10). The sector means from 2019 to 2025 also fit the entry's period. Whatever blocks the light changes in size but not in place.

**There is no wave from a spinning star.** Dust held by a fast-spinning red dwarf should turn with that star. Its spots would then usually give a smooth wave with the same 10.43-hour period. Outside the dips we find:

| Sector | Wave at 10.43 h | 99% level of noise nearby |
|---|---|---|
| 7 | 0.004% | 0.012% |
| 34 | 0.007% | 0.018% |
| 61 | 0.006% | 0.018% |
| 88 | 0.010% | 0.021% |

An added false wave of 0.03% came back at 0.020 to 0.037%, so we would have seen it. The deepest dips are over 40 times larger than this limit of about 0.02%. The hidden star would need almost no spots, or spots that cancel. This makes that idea less likely but does not rule it out.

## Controls

- **A neighbour 57 arcseconds away** (G 14.7) shows no dips at these times: 0.04 ± 0.04% in sector 34.
- **No second signal.** A box search finds the 10.43-hour dips first in sectors 7, 34 and 61. With them masked nothing else stands out, so a mix of two signals does not explain the changing depth.
- **No repeat in the depths.** The best repeating pattern in sector 34 has a 13% chance of being noise.
- **Same shape.** Deep and shallow dips last about the same time, near 0.8 hours. Neither shows a tail after the dip.

## Other telescopes

| Data | Points in dips | Mean depth |
|---|---|---|
| Gaia, 2015-2016 | 4 | 0.11 ± 0.05% |
| ZTF, all colours | 81 | 0.32 ± 0.16% |
| ASAS-SN | 421 | 0.42 ± 0.21% |

Each is only a 2-sigma hint. Gaia's four visits in dips each had three or more visits close by to compare with. None was deeper than about 0.4%, so there was no 1% dip among them. ZTF gives 0.54 ± 0.26% in green and 0.24 ± 0.24% in red. That is too uncertain to say if the dips are bluer, as fine dust would make them.

Gaia's 46 velocities agree with the entry: 0.5 ± 0.5 km/s at the dip period. That leaves room for a planet of up to about 4 Jupiter masses if it belongs to the bright star.

## Limits

- The strong changes are still seen in one sector only.
- We cannot prove dust. That needs dips in two colours.
- The wave limit says little about a red dwarf without spots.
- The star is 0.3 to 0.4 mag brighter than usual for its colour. That could mean a hidden companion or just a different make-up; stars differ by this much.

## Next steps

- **Watch in blue and red at once, over many dips.** One night can hit a quiet spell; the one in 2021 lasted about four days.
- **Take sharp images** to look for a hidden red dwarf.
