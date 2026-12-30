---
parent: hip-64443-b
id: the-planet-holds-but-the-star-may-drift
title: "HIP 64443 b holds, but the jump between old and new speeds is twice the usual one: the star may drift"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "Our own speeds confirm the 840-day planet. The entry blames a jump of 96.5 m/s since 2006 on the instrument. On 33 similar stars it is 46 ± 13. Chance does this in 2 to 3% of cases, or the star drifts by about 3 m/s a year."
reproduce:
  command: cd findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/run.sh
      label: "Runs every test"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/rvs.py
      label: "Our own speeds"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/rvs.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/rvs.json
      label: "Our speeds"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/fit.py
      label: "Joint orbit fit"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/fit.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/orbit.py
      label: "Kepler solver"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/std.py
      label: "Reads headers of public spectra"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/stars.py
      label: "Speeds of stars of all types"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/stars.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/std_all.csv
      label: "Speeds of stars of all types"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/jump.py
      label: "Jump of quiet stars"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/jump.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/jumpall.py
      label: "Jump, also of less quiet stars"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/jumpall.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/k2.py
      label: "Speeds of stars with the K2 line list"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/k2.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/k2.csv
      label: "Speeds of these stars"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/k2an.py
      label: "Their jump, and the test of faint spectra"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/k2an.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/cut.py
      label: "Other limits for quiet stars"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/cut.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/hk.py
      label: "Drifts seen by HARPS"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/harps.csv
      label: "Its table"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/harps.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/ctl.py
      label: "Jump against HARPS drift"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/ctl.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/refrv.py
      label: "Our own speeds of three reference stars"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/ref.txt
      label: "Their spectra"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/refrv.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/drift.py
      label: "Jump by season, and the drift"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/drift.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/null.py
      label: "Fake data without a drift"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/null.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/last.py
      label: "Line depth, random phases, the odd spectrum"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/last.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/odd.py
      label: "Moon and Sun for each spectrum"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/fore.py
      label: "Speeds to expect"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/fore.txt
      label: "Its output"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/pts.py
      label: "Points of the plot"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/pts_old.csv
      label: "Old speeds"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/pts_new.csv
      label: "New speeds"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/line_0.csv
      label: "Line without drift"
    - path: findings/followups/hip-64443-b/code/the-planet-holds-but-the-star-may-drift/line_d.csv
      label: "Line with drift"
  data_inputs: "Public CORALIE spectra and headers (ESO archive), Gaia DR4 positions from the code of the entry, HARPS speeds (Trifonov et al. 2020, VizieR J/A+A/636/A74)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Speed without the planet, usual jump removed, m/s"
  series:
    - label: "Old CORALIE (2004-06)"
      color: "#C2410C"
      style: points
      points:
        - [2004.28, -62.3, 21.6]
        - [2004.28, -37.8, 20.9]
        - [2004.29, -21.9, 20.6]
        - [2006.1, -55.6, 21.8]
        - [2006.1, -23.8, 22.4]
        - [2006.1, -39.2, 24.5]
        - [2006.1, -66.6, 26.0]
        - [2006.12, -33.3, 20.8]
        - [2006.14, 13.2, 23.4]
        - [2006.5, -49.1, 24.1]
        - [2006.5, -59.8, 25.2]
    - label: "New CORALIE (2016-20)"
      color: "#2855A7"
      style: points
      points:
        - [2016.44, -2.2, 8.7]
        - [2017.14, 11.7, 7.3]
        - [2017.19, -1.3, 7.7]
        - [2017.19, -7.6, 8.4]
        - [2017.2, -8.5, 7.9]
        - [2017.27, -1.8, 7.8]
        - [2017.59, 15.2, 12.3]
        - [2018.5, 11.4, 14.2]
        - [2019.01, 3.6, 13.0]
        - [2019.12, -0.6, 8.3]
        - [2019.45, 4.8, 14.9]
        - [2019.48, 9.5, 10.5]
        - [2020.2, 0.6, 9.7]
    - label: "No drift"
      color: "#7C7C7C"
      style: line
      points:
        - [2003.5, 0.0]
        - [2021.0, 0.0]
    - label: "Drift of 2.8 m/s per year"
      color: "#2E7D32"
      style: line
      points:
        - [2003.5, -39.5]
        - [2021.0, 9.9]
evidence:
  - label: "Period and mass with our speeds"
    value: "842 ± 10 days, 3.21 ± 0.22 Jupiters; entry 840 and 3.16"
  - label: "Jump of HIP 64443, old to new instrument"
    value: "96.5 ± 7 m/s"
  - label: "Jump of 33 quiet stars, same line list"
    value: "46 ± 13 m/s, none above 61"
  - label: "Drift if the jump is the usual one"
    value: "2.8 ± 1.1 m/s per year"
  - label: "Fake data without drift that look the same"
    value: "2 to 3% of 400"
  - label: "Period if there is no drift"
    value: "825 ± 6 days"
  - label: "Status"
    value: "the planet is confirmed; the drift is only a hint"
---

## Findings

**The planet holds. But the entry treats a jump of 96.5 m/s between the old and the new speeds as a change of the instrument, and most of that is not usual for this instrument.** On other stars of the same type the jump is 46 ± 13 m/s. Either chance and noise made it larger here, or the star itself drifts by about 3 m/s per year, as an outer companion would cause. The data give only a hint of a drift, not a proof.

**1. The 840-day planet is confirmed by our own speeds.** We measured the speeds again from the 24 public spectra, piece by piece, without using the speeds in the file headers.

| Fit | Period (days) | Mass (Jupiters) | Scatter 2016–20 (m/s) |
|---|---|---|---|
| Entry | 840 ± 10 | 3.16 ± 0.22 | 7.2 |
| Our fit, speeds of the entry | 840 ± 10 | 3.16 ± 0.22 | 7.0 |
| Our fit, our speeds | 842 ± 10 | 3.21 ± 0.22 | 8.2 |
| Our fit, our speeds, only 2016–20 | 830 ± 14 | 3.19 ± 0.22 | |

The match between Gaia and the speeds is a real test. The published Gaia orbit, with no change, fits the 2016–20 speeds. Only 3% of random phases and angles do as well.

**2. The jump is too large.** CORALIE was rebuilt between the two groups of speeds (2004–06 and 2016–20). The entry fits the jump freely and gets +96.5 ± 7 m/s. We looked up what the same instrument does on other stars, with the same software and the same line list ("K2").

| Stars | Jump (m/s) |
|---|---|
| **HIP 64443, planet removed** | **96.5 ± 7** |
| 33 quiet stars, same line list | middle 46, spread 13, range −5 to 61 |
| of these, 11 with faint old spectra like ours | middle 47, range 30 to 61 |
| 9 stars that HARPS shows to be flat | middle 51, range 41 to 72 |

A drift of the star adds to its jump, and we can see this. HARPS found HD 104263 to drift by +3.2 m/s per year; its jump is 95. For HD 221146 the drift is +10.7 and the jump 195. For HD 9796 it is +21 and 247.

**3. What this means for the orbit.** If we tell the fit that the jump is 46 ± 13 m/s, two answers are left:

| | No drift | With a drift |
|---|---|---|
| Total chi2 | 64.4 | 60.7 |
| Drift (m/s per year) | 0 | +2.8 ± 1.1 |
| Period (days) | 825 ± 6 | 836 ± 10 |
| Mass (Jupiters) | 3.15 ± 0.23 | 3.19 ± 0.23 |

The mass does not care. The period can be up to 15 days shorter than in the entry.

**4. How sure is the drift? Not very.** We made 400 fake data sets with the planet, a usual jump and no drift. In 9 of them the free jump came out at 96.5 or more. In 11 a rising drift helped as much as in the real data. So chance does this in 2 to 3% of cases.

## Controls

- **Our own method on other stars.** The jump of three reference stars is 63, 34 and 56 m/s with our speeds (45, 41 and 58 in the headers). For HIP 64443 we get 113 ± 7. So the large jump is not a flaw of the header speeds.
- **Faint spectra.** The old spectra of this star are faint (signal to noise 11 to 18). On other stars, old spectra with 12 to 19 agree with brighter ones to 5 ± 5 m/s. Below 12 they come out 19 ± 7 m/s too low. Only one spectrum here is that faint, and without it the jump is 97.5.
- **The limit for "quiet".** With limits of 10 to 40 m/s instead of 20, the middle jump stays at 46 to 49. A limit of 30 lets in 18 more stars with the K2 line list. Two of these 51 jump by more than 96: HD 222237 (121) and HD 8049 (216). Both have known companions, a giant planet and a white dwarf.
- **Weak lines.** This star has few metals and weaker lines. The jump does not depend on line depth (0.0 ± 0.3 m/s per percent, 97 stars).
- **Perspective.** The motion of the star across the sky fakes a drift of only 0.2 m/s per year.

## What speaks against a drift

- **One season looks normal.** With only February 2006 as old data, the jump is 62 ± 10. With only 2004 it is 89 ± 12, with only July 2006 it is 104 ± 18. The jump and the period can trade against each other.
- **The new speeds alone show no drift:** +0.1 ± 2.1 m/s per year for 2016–20. This allows 2.8, but does not ask for it.
- **Gaia sees no bend of the path across the sky:** 2.2 ± 2.6 and 0.2 ± 2.0 m/s per year. This is a different direction, so it does not exclude a drift along the line of sight.
- **Other star types.** Of 103 quiet stars of all types, 12 jump by more than 96, none of them with the K2 line list. Many of these must be real drifts, but we checked only a few with HARPS.

## A small point

The entry keeps one odd speed of 22 February 2006, 50 m/s too high, and covers it with extra noise. In our speeds the same spectrum is 43 m/s too *low*. It is noise, not a signal. The Moon and the Sun do not explain it. Without it the jump is 96.0.

## How we did it

**Speeds of other stars.** We read the header speeds of 2834 CORALIE spectra of 120 stars with the K2 line list, and of 2954 spectra of 237 stars of all types. "Quiet" means a scatter below 20 m/s in both periods. We left out Alpha Centauri B, which moves by kilometres per second because of its partner. For 41 stars the HARPS archive has speeds over at least 3.8 years.

**Orbit.** We fitted the 71 Gaia visits and the speeds together, with the extra noise of the entry (18 and 6 m/s). With the settings of the entry we get its numbers back.

## Limits

- The spread of 13 m/s from star to star may itself contain small drifts. With 20 instead of about 13, the drift is 2.5 ± 1.4.
- The old speeds come from only seven nights in three seasons.
- We cannot say what would cause a drift. The bright neighbour star at 31″ is far too distant to do it.

## Next steps

Speeds with the present CORALIE decide this. Below is what to expect, counted from −3330 m/s in the header speed.

| Date | No drift | With a drift |
|---|---|---|
| 1 April 2027 | +34 ± 6 | +61 ± 14 |
| 1 June 2027 | +36 ± 7 | +66 ± 16 |
| 1 August 2027 | +34 ± 7 | +68 ± 19 |

Five spectra in spring 2027, like those of 2017, are enough. The instrument must not have been changed in between; quiet stars of the same nights can show this.
