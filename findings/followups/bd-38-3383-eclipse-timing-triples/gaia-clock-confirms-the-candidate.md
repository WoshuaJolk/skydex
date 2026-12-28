---
parent: bd-38-3383-eclipse-timing-triples
id: gaia-clock-confirms-the-candidate
title: "ATO J252.7030-13.8665 is a triple: Gaia's own clock confirms the candidate"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry called ATO J252.7030-13.8665 only a candidate. Gaia's own brightness data show its eclipses 6.6 minutes early and late on the 1,279-day orbit, so it is a triple. Gaia also sees no eclipses in TYC 3926-1844-1, which supports the refutation."
reproduce:
  command: cd findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate && sh fetch.sh; python3 six.py; python3 ato.py; python3 none.py; python3 points.py
  files:
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/nss.py
      label: "Gaia orbit tables"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/orb.py
      label: "Helper for the Gaia tables"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/ep.py
      label: "Gaia brightness per pass"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/quad.py
      label: "Helper for the bulk files"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/rv.py
      label: "Gaia speeds per pass"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/lcget.py
      label: "TESS light curves"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/clock.py
      label: "Helper: orbit path and folded brightness"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/six.py
      label: "Gaia clock for all systems of the entry"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/six.txt
      label: "Its output"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/six_.py
      label: "Settings of six.py as a helper"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/ato.py
      label: "Tests, speeds and mass for ATO J252.7030"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/ato.txt
      label: "Its output"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/none.py
      label: "Search for eclipses in TYC 3926-1844-1"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/none.txt
      label: "Its output"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/points.py
      label: "Points of the plot"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/points_ato.csv
      label: "Gaia delays per season"
    - path: findings/followups/bd-38-3383-eclipse-timing-triples/code/gaia-clock-confirms-the-candidate/curve_ato.csv
      label: "Fitted delay"
  data_inputs: "Gaia DR4 epoch photometry, visit velocities and orbits"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Eclipse delay (minutes)"
  series:
    - label: "Gaia, ATO J252.7030-13.8665"
      color: "#ff9f43"
      style: points
      points:
        - [2015.25, -6.2]
        - [2015.95, -2.87]
        - [2016.14, -0.38]
        - [2016.42, 1.89]
        - [2017.08, 4.1]
        - [2018.06, -3.55]
        - [2019.37, -4.4]
    - label: "Fit on the 1,279-day Gaia orbit"
      color: "#3aa0ff"
      style: line
      points:
        - [2014.25, -0.37]
        - [2014.32, -1.23]
        - [2014.39, -2.06]
        - [2014.46, -2.86]
        - [2014.52, -3.62]
        - [2014.59, -4.32]
        - [2014.66, -4.97]
        - [2014.73, -5.54]
        - [2014.8, -6.05]
        - [2014.87, -6.48]
        - [2014.93, -6.83]
        - [2015.0, -7.11]
        - [2015.07, -7.31]
        - [2015.14, -7.43]
        - [2015.21, -7.47]
        - [2015.28, -7.43]
        - [2015.35, -7.32]
        - [2015.41, -7.13]
        - [2015.48, -6.87]
        - [2015.55, -6.54]
        - [2015.62, -6.15]
        - [2015.69, -5.69]
        - [2015.76, -5.17]
        - [2015.82, -4.6]
        - [2015.89, -3.98]
        - [2015.96, -3.32]
        - [2016.03, -2.62]
        - [2016.1, -1.89]
        - [2016.17, -1.13]
        - [2016.24, -0.36]
        - [2016.3, 0.41]
        - [2016.37, 1.18]
        - [2016.44, 1.93]
        - [2016.51, 2.65]
        - [2016.58, 3.33]
        - [2016.65, 3.95]
        - [2016.71, 4.49]
        - [2016.78, 4.96]
        - [2016.85, 5.32]
        - [2016.92, 5.57]
        - [2016.99, 5.7]
        - [2017.06, 5.7]
        - [2017.13, 5.56]
        - [2017.19, 5.3]
        - [2017.26, 4.9]
        - [2017.33, 4.39]
        - [2017.4, 3.78]
        - [2017.47, 3.08]
        - [2017.54, 2.31]
        - [2017.6, 1.49]
        - [2017.67, 0.64]
        - [2017.74, -0.22]
        - [2017.81, -1.08]
        - [2017.88, -1.92]
        - [2017.95, -2.73]
        - [2018.02, -3.5]
        - [2018.08, -4.21]
        - [2018.15, -4.86]
        - [2018.22, -5.45]
        - [2018.29, -5.97]
        - [2018.36, -6.41]
        - [2018.43, -6.78]
        - [2018.49, -7.07]
        - [2018.56, -7.28]
        - [2018.63, -7.41]
        - [2018.7, -7.46]
        - [2018.77, -7.44]
        - [2018.84, -7.34]
        - [2018.9, -7.16]
        - [2018.97, -6.92]
        - [2019.04, -6.6]
        - [2019.11, -6.22]
        - [2019.18, -5.77]
        - [2019.25, -5.26]
        - [2019.32, -4.7]
        - [2019.38, -4.09]
        - [2019.45, -3.43]
        - [2019.52, -2.74]
        - [2019.59, -2.01]
        - [2019.66, -1.26]
        - [2019.73, -0.5]
        - [2019.79, 0.28]
        - [2019.86, 1.05]
        - [2019.93, 1.8]
        - [2020.0, 2.53]
        - [2020.07, 3.21]
        - [2020.14, 3.84]
        - [2020.21, 4.41]
        - [2020.27, 4.88]
        - [2020.34, 5.27]
evidence:
  - label: "ATO J252.7030: delay from Gaia alone"
    value: "6.6 +- 0.7 minutes (entry, ASAS-SN: 6.7 +- 1.2)"
  - label: "Gain in chi2 over a steady clock"
    value: "112"
  - label: "Third star"
    value: "About 0.9 suns, 3.2 au from the pair"
  - label: "BD+38 3383: delay from Gaia alone"
    value: "3.4 +- 1.1 minutes (entry: 3.07 +- 0.08)"
  - label: "TYC 3926-1844-1"
    value: "No eclipse; dips of 0.3% would have been found"
  - label: "TYC 4288-1592-1 and HD 66647"
    value: "Gaia cannot decide"
---

The entry tests five Gaia orbits with eclipse times from TESS and ASAS-SN. An eclipse comes early or late when the pair moves around a third star. The entry finds one clear triple, two probable ones, one candidate and one refuted case. We tested all five with data that the entry did not use for timing: the brightness that Gaia itself measured.

## Findings

**The candidate is real.** The eclipses of ATO J252.7030-13.8665 (every 0.598 days) follow Gaia's 1,279-day orbit in Gaia's own data. The delay has a half-size of 6.6 +- 0.7 minutes. The entry found 400 +- 73 seconds, or 6.7 +- 1.2 minutes, from ASAS-SN. A steady clock fits worse by 112 in chi2.

| Season | Delay (minutes) |
|---|---|
| 2015.3 | -6.2 +- 0.9 |
| 2016.0 | -2.9 +- 0.7 |
| 2016.1 | -0.4 +- 0.6 |
| 2016.4 | +1.9 +- 0.6 |
| 2017.1 | +4.1 +- 0.7 |
| 2018.1 | -3.6 +- 0.5 |
| 2019.4 | -4.4 +- 0.7 |

**The pair also moves as it should.** After removing the fast motion inside the pair, the Gaia speeds show 1.1 +- 0.5 times the expected slow motion, in the right direction. This is only a weak sign on its own, but it is independent.

**The third star.** With 1.9 suns for the pair (Gaia value), the third star has about 0.9 suns (0.8 to 1.0) and sits 3.2 au away. It probably gives a few percent of the light. A fully dark star would give a delay of 5.2 minutes, 2 errors less than we see.

**The other systems:**

| System | Entry | Gaia clock |
|---|---|---|
| BD+38 3383 | 184 +- 5 s, confirmed | 3.4 +- 1.1 minutes (204 +- 66 s): agrees, weak |
| TYC 4288-1592-1 | 195 +- 25 s, probable | Cannot decide (error 8 minutes or more) |
| HD 66647 | 172 +- 25 s, probable | Cannot decide (error 11 minutes or more) |
| TYC 3926-1844-1 | Refuted | No eclipse: supports the entry |

**TYC 3926-1844-1 shows no eclipses in Gaia.** Its 80 passes scatter by only 0.08%. We looked for a dip at any phase near the 1.055-day period. The strongest signal is the same as in shuffled data.

## How we did it

- We fitted the Gaia brightness with a free folded shape, a free inner period and a free size of the delay. The shape of the outer orbit came from the Gaia catalogue.
- We used 8 waves for the folded shape. With 6 and 10 waves the delay is 6.1 and 6.8 minutes.
- For the mass we combined the delay with the tilt and size of Gaia's orbit.

## Controls

- **Three colours.** Blue light gives 6.8 +- 1.6 minutes, red light 7.0 +- 0.9.
- **Wrong dates.** We started the orbit at 24 dates. The true date fits best. For the half of the orbit around the opposite side there is no gain at all.
- **Planted delays.** Delays of 0, 4 and 8 minutes came back as 0.1, 4.1 and 8.1, each with a scatter of 0.6.
- **Planted dips.** In TYC 3926-1844-1, dips of 0.3% lasting 8% of the period were found in all 40 trials.

## Limits

- Gaia's orbit of ATO J252.7030 comes from positions only, so it does not say which half of the orbit is nearer to us. The sign of the delay is measured here, not predicted. The speeds agree with it.
- The Gaia clock has 65 passes in five years. It covers 1.3 turns of the outer orbit.
- The mass of the pair is a catalogue value. With 1.5 or 2.4 suns the third star has 0.76 or 1.00 suns.
- The Gaia fits of BD+38 3383, TYC 4288-1592-1 and HD 66647 are poor, because few passes fall into the short eclipses.

## Next steps

- **Time ATO J252.7030 from the ground.** The delay changes by 13 minutes within an orbit. One good eclipse every few months would be enough.
- **Time HD 66647 and TYC 4288-1592-1 again.** Only sharp eclipse times, such as those of TESS, can settle them.
