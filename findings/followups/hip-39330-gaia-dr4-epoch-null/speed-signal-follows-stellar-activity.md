---
parent: hip-39330-gaia-dr4-epoch-null
id: speed-signal-follows-stellar-activity
title: "The speed signal of HIP 39330 b follows the activity of the star, and early CORALIE speeds contradict the orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The entry removed the Gaia support for this planet but kept its speed signal. In HARPS, speed follows line width and calcium, also within single runs. 32 unused CORALIE speeds from 1999 to 2007 fall where the orbit must rise. A smaller planet stays possible."
reproduce:
  command: cd findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/run.sh
      label: "Runs every test"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/ca.py
      label: "Calcium index and header speeds"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/ca.csv
      label: "Its output"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/data.py
      label: "Joins all speeds"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/all.csv
      label: "All speeds, widths and calcium"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/obs.csv
      label: "List of archive spectra"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/hk.py
      label: "First look at HARPS"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/hk.txt
      label: "Its output"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/within.py
      label: "Link between and within runs"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/within.txt
      label: "Its output"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/fit.py
      label: "Simple model"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/fit.txt
      label: "Its output"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/latent.py
      label: "Hidden activity model"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/latent.txt
      label: "Its output"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/ctl.py
      label: "Simulated controls"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/ctl.txt
      label: "Its output"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/pred.py
      label: "Prediction for the early speeds"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/pred.txt
      label: "Its output"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/drift.py
      label: "CORALIE level from quiet stars"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/early.csv
      label: "The quiet stars"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/drift.txt
      label: "Its output"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/orbit.py
      label: "Orbit tools"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/red.py
      label: "Gaia positions, one per visit"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/gaia.py
      label: "Orbit with known phase in Gaia"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/gaia.txt
      label: "Its output"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/last.py
      label: "Eccentric orbits and limits"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/last.txt
      label: "Its output"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/pts.py
      label: "Plot points"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/p_orbit.csv
      label: "Orbit curve"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/p_harps.csv
      label: "HARPS runs"
    - path: findings/followups/hip-39330-gaia-dr4-epoch-null/code/speed-signal-follows-stellar-activity/p_early.csv
      label: "Early CORALIE seasons"
  data_inputs: "Peña et al. 2026 speeds (VizieR J/A+A/709/A213); HARPS speeds, line shapes and calcium (DACE); public HARPS and CORALIE spectra (ESO archive); Gaia DR4 epoch astrometry (ESA archive)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Speed (m/s)"
  series:
    - label: "Orbit fitted to the speeds of the paper"
      color: "#111111"
      style: line
      points:
        - [1998.5, -28.7]
        - [1999.0, -28.2]
        - [1999.5, -26.1]
        - [2000.0, -22.4]
        - [2000.5, -17.4]
        - [2001.0, -11.2]
        - [2001.5, -4.5]
        - [2002.0, 2.6]
        - [2002.5, 9.5]
        - [2003.0, 15.8]
        - [2003.5, 21.2]
        - [2004.0, 25.3]
        - [2004.5, 27.9]
        - [2005.0, 28.7]
        - [2005.5, 27.8]
        - [2006.0, 25.3]
        - [2006.5, 21.2]
        - [2007.0, 15.8]
        - [2007.5, 9.5]
        - [2008.0, 2.6]
        - [2008.5, -4.5]
        - [2009.0, -11.3]
        - [2009.5, -17.4]
        - [2010.0, -22.5]
        - [2010.5, -26.1]
        - [2011.0, -28.3]
        - [2011.5, -28.7]
        - [2012.0, -27.3]
        - [2012.5, -24.3]
        - [2013.0, -19.9]
        - [2013.5, -14.2]
        - [2014.0, -7.7]
        - [2014.5, -0.7]
        - [2015.0, 6.4]
        - [2015.5, 13.0]
        - [2016.0, 18.9]
        - [2016.5, 23.6]
        - [2017.0, 26.9]
        - [2017.5, 28.5]
        - [2018.0, 28.5]
        - [2018.5, 26.7]
        - [2019.0, 23.3]
        - [2019.5, 18.4]
        - [2020.0, 12.5]
        - [2020.5, 5.8]
        - [2021.0, -1.2]
        - [2021.5, -8.2]
        - [2022.0, -14.7]
        - [2022.5, -20.3]
        - [2023.0, -24.6]
        - [2023.5, -27.5]
        - [2024.0, -28.7]
        - [2024.5, -28.1]
        - [2025.0, -25.9]
    - label: "HARPS, mean of each run"
      color: "#2855A7"
      style: points
      points:
        - [2008.31, 7.8]
        - [2008.71, -16.9]
        - [2009.98, -30.1]
        - [2011.24, -20.2]
        - [2011.88, -23.5]
        - [2012.18, -34.9]
        - [2012.37, -22.6]
        - [2015.93, 16.0]
        - [2016.96, 28.2]
    - label: "CORALIE 1999-2007, not used by the paper"
      color: "#C2410C"
      style: points
      points:
        - [1999.18, -0.0]
        - [2000.12, 8.2]
        - [2001.1, -12.5]
        - [2002.13, -8.9]
        - [2003.1, -11.0]
        - [2004.13, -20.1]
        - [2005.15, -8.9]
        - [2007.12, -7.2]
evidence:
  - label: "HARPS run means: speed against line width, calcium"
    value: "correlation 0.95 and 0.94 (chance 0.04% and 0.08%)"
  - label: "Slope within runs and between runs"
    value: "0.27 ± 0.12 and 0.39 ± 0.06, in agreement"
  - label: "Paper speeds: gain in ln likelihood"
    value: "activity 15.3, planet 9.3, planet on top of activity 0.7"
  - label: "Change from 1999-2000 to 2002-2005"
    value: "orbit predicts +44 m/s, CORALIE shows -15"
  - label: "Published orbit in Gaia with known phase"
    value: "worse than no orbit by 3.5 to 9.6 on average; planted orbits gain 11.6"
  - label: "Planted planets that look like activity"
    value: "0 of 40"
---

## Findings

**The entry shows that the published orbit of HIP 39330 b is absent from the Gaia positions, but says that the speed signal "stands". We tested the speed signal. It looks like magnetic activity of the star, not a planet.**

We used the speeds of the discovery paper (Peña et al. 2026), the line shapes and calcium index of the same HARPS spectra, and 42 public CORALIE spectra from 1999 to 2024. The paper starts in 2008. 32 of the CORALIE spectra are from 1999 to 2007.

**1. The HARPS speeds follow the activity of the star.** From 2008 to 2012, when the star was more active, its lines were wider and its speed was higher.

| HARPS run | Spectra | Speed (m/s) | Line width (m/s) | Calcium index |
|---|---|---|---|---|
| Apr 2008 | 5 | 23214.5 | 7641 | 0.264 |
| Sep 2008 | 3 | 23189.0 | 7605 | 0.243 |
| Dec 2009 | 3 | 23176.6 | 7551 | 0.210 |
| Mar 2011 | 3 | 23186.5 | 7570 | 0.230 |
| Nov 2011 | 2 | 23183.2 | 7561 | 0.215 |
| Mar 2012 | 3 | 23171.8 | 7552 | 0.205 |
| May 2012 | 2 | 23184.1 | 7568 | 0.213 |

The run means correlate at 0.95 with the line width and 0.94 with calcium. Shuffled runs do this in 0.04% and 0.08% of cases. A planet does not change the line width or the calcium lines.

**2. The same link exists within single runs.** A planet of 12.7 years cannot act within a few days. There the speed changes by 0.27 ± 0.12 m/s per m/s of line width. Between the runs it is 0.39 ± 0.06. The two agree.

**3. On the paper's own 51 speeds, activity explains more than the planet, and leaves nothing for the planet to do.** We fitted one hidden activity curve to speeds, line widths and calcium together, with separate noise for each spectrograph.

| Model | Gain in ln likelihood | Planet signal at 4650 days |
|---|---|---|
| Planet only | 9.3 | 28.8 ± 5.8 m/s |
| Activity only | 15.3 | – |
| Activity and planet | 16.0 | 9.8 ± 6.0 m/s |

**4. The early speeds go the wrong way.** The orbit, fitted to the paper's speeds, must rise by 44 m/s from 1999–2000 to 2002–2005. The CORALIE speeds fall by 15 m/s. The orbit is worse than a flat line by 20 in ln likelihood. With the smaller amplitude of the paper (19.8 m/s) it is worse by 14. Periods of 4400 and 4860 days are worse by 17 and 20.

**5. Gaia also speaks against the orbit when its phase is known.** The entry had to try every phase. The speeds fix it. We then tried every direction of the orbit on the sky, for the published wobble of 0.23 mas.

| Period (days) | Inclination | Best direction, ln likelihood against no orbit | Average over directions |
|---|---|---|---|
| 4400 | 55 / 127 | −7.0 / −5.9 | −9.6 / −8.5 |
| 4650 | 55 / 127 | −3.9 / −3.0 | −6.4 / −5.5 |
| 4860 | 55 / 127 | −1.9 / −1.0 | −4.4 / −3.5 |

The same orbit planted in simulated data gains 11.6 (5% to 95%: 6.0 to 16.5). So the null result of the entry holds, and with a fixed phase it is stronger.

## Why the paper did not see it

The paper reports no correlation between speeds and activity (below 0.2). It joined HARPS and CORALIE. The lines of CORALIE are over 1000 m/s wider because of the spectrograph, and many of its widths are noisy. In the joined table the correlation is −0.49, or 0.06 after we remove the mean of each data set. In the 22 HARPS spectra alone it is 0.92.

## Controls

| Test on the paper's speeds, 40 simulations each | Gain of planet only | Gain of activity only | Activity gains 15.3 or more |
|---|---|---|---|
| Real star | 9.3 | 15.3 | – |
| Real speeds, activity data shifted in time | 9.3 | −0.4 | 0 of 40 |
| Planted planet of 19.8 m/s, no link to activity | 9.9 | −0.2 | 0 of 40 |
| Activity only, no planet | 2.1 | 12.5 | 13 of 40 |

(Medians.) A real planet would not look like this star. Activity alone gives a planet signal as strong as the real one in only 2 of 40 cases, so the match with one slow wave is partly luck.

- **Drift of the spectrograph.** In 19 quiet stars, the CORALIE speeds changed by 3 ± 3 m/s between the same years. No star changed by more than 30.
- **Calcium index.** Our own values from the HARPS spectra match those of the DACE archive (correlation 0.9997).

## Limits

- **A smaller planet is possible.** With all speeds and activity, a circular orbit of 4650 days has 5.0 ± 2.6 m/s, so below about 13 m/s, or 1 Jupiter mass times sin(i). A wave of 2328 days adds 5.6 in ln likelihood to the HARPS and archive CORALIE speeds, after a search of 18 periods. We do not claim it.
- **A very different orbit is possible.** An eccentric orbit (3700 days, eccentricity 0.35, 13 m/s) agrees with the early speeds (2 better than a flat line). On the paper's speeds it gains 5.7, less than a circular orbit (8.7 on the same coarse grid) and much less than activity (15.3). It is not the published orbit, and it does not explain the calcium and the line widths. The eccentric orbits that fit the paper's speeds best (gain up to 11.9) are all worse than a flat line on the early speeds, by 6 or more.
- **A simpler model did not show the result.** With one common slope and the noisy CORALIE widths taken as exact, activity gains only 1.9 on the paper's speeds, and the planet 9.2. The same simple model on HARPS alone gives 11.3 for activity and 4.8 for the planet. The CORALIE noise hides the link, so the evidence comes mostly from HARPS.
- Calcium in the CORALIE spectra from 1999 to 2007 is too noisy to follow the activity in those years.
- The phase is from our own circular fit to the paper's speeds. Its amplitude (28.7 m/s) is higher than in the paper, which also fits a second signal at 257 days. We did not test that second signal.
- Our first calcium values for CORALIE were wrong for some spectra (wavelengths in vacuum read as in air). We found this from the H-alpha line and corrected it.

## Next steps

- List HIP 39330 b as doubtful, not only its true mass.
- Measure calcium and line width with each new speed. If activity is the cause, the speed will again rise and fall with them.
- The other stars of the paper deserve the same test on HARPS alone.
