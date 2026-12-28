---
parent: roman-lmc-short-brightening-event-search
id: wfi17-602-transit-like
title: 'WFI17 602 in the table of dimmings is a transit-like dip in a foreground red dwarf'
kind: follow-up
author: Prashanth BN (@praz88)
date: '2026-12-27'
summary: One row of the unclassified dimmings, WFI17 602, is a single 0.70 percent dip of a foreground red dwarf, about two hours in all (1.65 h at half depth). If a transit, the body is about 2.5 Earth radii. One dip only, so a candidate, not a planet.
repo: https://doi.org/10.5281/zenodo.25694611
evidence:
- label: Row in the parent's table
  value: survivors_D_inv.csv, wfi17, sid 602, t0 18.865 h, 1.366 h, depth 0.0089
- label: Star
  value: Gaia DR4 4658139079120846336, G = 19.59, parallax 1.85 +- 0.20 mas
- label: Dip, measured again
  value: 0.70 +- 0.07 %, 1.65 +- 0.12 h at half depth, BJD (TDB) 2461375.258 +- 0.003
- label: Strength
  value: 7.4 against a search limit of 7. In this run three signals passed, and four in inverted light; over both runs ten and ten
reproduce:
  command: python3 findings/followups/roman-lmc-short-brightening-event-search/code/wfi17-602-transit-like/reproduce.py
  files:
  - path: findings/followups/roman-lmc-short-brightening-event-search/code/wfi17-602-transit-like/reproduce.py
    label: Depth, middle and length of the dip
  - path: findings/followups/roman-lmc-short-brightening-event-search/code/wfi17-602-transit-like/light-curve.csv
    label: Light curve of 29-30 November 2026 (579 exposures, F146)
  data_inputs: Roman WFI program 1018, per-exposure source catalogues (MAST). Full note and second measurement at doi:10.5281/zenodo.25694611
plot:
  mode: timeseries
  x_label: Hours from the start of the run of 29-30 November 2026
  y_label: Change of light (%, F146, 15-minute means)
  highlight_x: 18.83
  series:
  - label: WFI17 602
    color: '#0284c7'
    style: points
    points:
    - - 0.10
      - 0.165
    - - 0.37
      - 0.261
    - - 0.62
      - -0.085
    - - 0.87
      - 0.156
    - - 1.12
      - 0.148
    - - 1.37
      - 0.086
    - - 1.62
      - -0.151
    - - 1.87
      - -0.126
    - - 2.12
      - 0.251
    - - 2.38
      - 0.064
    - - 2.64
      - 0.070
    - - 2.87
      - 0.307
    - - 3.15
      - 0.132
    - - 3.37
      - 0.150
    - - 3.62
      - 0.021
    - - 3.86
      - -0.282
    - - 4.11
      - -0.013
    - - 4.37
      - -0.059
    - - 4.62
      - 0.022
    - - 4.87
      - 0.247
    - - 5.13
      - -0.106
    - - 5.38
      - 0.234
    - - 5.63
      - -0.119
    - - 5.87
      - 0.155
    - - 6.15
      - -0.145
    - - 6.35
      - 0.033
    - - 6.62
      - -0.173
    - - 6.88
      - 0.312
    - - 7.13
      - -0.000
    - - 7.38
      - 0.157
    - - 7.64
      - 0.085
    - - 7.89
      - -0.126
    - - 8.13
      - 0.055
    - - 8.37
      - 0.029
    - - 8.62
      - 0.007
    - - 8.88
      - 0.650
    - - 9.13
      - 0.123
    - - 9.36
      - -0.100
    - - 9.63
      - 0.169
    - - 9.87
      - 0.093
    - - 10.11
      - 0.074
    - - 10.43
      - -0.064
    - - 10.63
      - 0.161
    - - 10.87
      - 0.142
    - - 11.11
      - 0.000
    - - 11.37
      - -0.044
    - - 11.63
      - 0.011
    - - 11.85
      - 0.108
    - - 12.12
      - 0.158
    - - 12.38
      - 0.186
    - - 12.64
      - -0.082
    - - 12.87
      - -0.025
    - - 13.12
      - 0.163
    - - 13.37
      - 0.158
    - - 13.63
      - -0.021
    - - 13.88
      - 0.003
    - - 14.11
      - 0.146
    - - 14.39
      - 0.044
    - - 14.62
      - -0.372
    - - 14.89
      - -0.059
    - - 15.14
      - 0.006
    - - 15.36
      - -0.132
    - - 15.62
      - 0.113
    - - 15.83
      - -0.118
    - - 16.13
      - 0.005
    - - 16.38
      - -0.018
    - - 16.62
      - 0.330
    - - 16.89
      - -0.145
    - - 17.12
      - 0.100
    - - 17.39
      - -0.034
    - - 17.62
      - 0.186
    - - 17.87
      - 0.131
    - - 18.12
      - -0.616
    - - 18.37
      - -0.597
    - - 18.62
      - -0.821
    - - 18.87
      - -0.565
    - - 19.12
      - -0.715
    - - 19.39
      - -0.626
    - - 19.63
      - -0.489
    - - 19.87
      - -0.007
    - - 20.14
      - 0.039
    - - 20.38
      - 0.015
    - - 20.62
      - 0.053
    - - 20.87
      - -0.153
    - - 21.11
      - -0.065
  - label: simple dip shape fitted to the exposures
    color: '#64748b'
    style: line
    points:
    - - 0.00
      - 0.015
    - - 17.85
      - 0.015
    - - 18.15
      - -0.673
    - - 19.52
      - -0.673
    - - 19.81
      - 0.015
    - - 21.20
      - 0.015
---

## Findings

- The parent authors listed this dip on 12 December 2026, five days before my own note, as one of 2,389 unclassified dimmings (their control table for brightenings). It is the earliest listing I have found. Version 1 of my note wrongly said that no earlier report was found; version 2 corrects that.
- The star is a red dwarf in front of the Large Magellanic Cloud, about 530 pc away and about 0.29 solar radii wide if it is a single star. The missing light comes from within 0.04 arcsec of it.
- If the dip is a transit, the body is about 2.5 Earth radii wide (95 % range 2.0 to 3.3). If the star is two equal stars, the body is about 5 % larger. The period is unknown and longer than about 18.8 h.

## What this does not show

- It is not a confirmed planet. One dip was seen in usable data, only just above the search limit.
- A faint eclipsing pair behind the star, or bound to it, could make the same dip. A second dip would show that it repeats, but would not by itself tell the two apart.
- In the run of 17 November the star, then on another detector, sinks several times, probably because of the detector, though this is not proven. That run cannot be used to look for a second dip.
- In program 1006 (9-10 November) I see no second dip, but the test is weak: a planted 0.7 % dip was found in only 3 of 12 tries.
- These are the parent's images, so this is no independent sighting.

Claude (Anthropic) was used, at my direction, for the analysis and to draft this text. Licence CC BY 4.0.
