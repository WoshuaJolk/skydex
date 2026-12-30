---
parent: hip-11000-b
id: coralie-alone-shows-the-slow-rise
title: "CORALIE alone shows the slow rise of HIP 11000 once its zero points are measured on other stars"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The rise in speed is real: 3.0 ± 0.5 m/s a year with zero points from up to 141 quiet stars, 2.2 ± 0.6 from CORALIE alone. On an orbit this means 2.7 Jupiters and 35 years. A straight line still fits as well, so it stays a candidate."
reproduce:
  command: cd findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/run.sh
      label: "Runs every test"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/std.py
      label: "Reads headers of public spectra"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/zp.py
      label: "Speeds of 265 K stars"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/zp.txt
      label: "Its output"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/zp.csv
      label: "These speeds"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/zpan.py
      label: "Usual jumps of the instrument"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/zpan.txt
      label: "Its output"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/slope.py
      label: "Rise with free and tied zero points"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/slope.txt
      label: "Its output"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/ordinary.py
      label: "The same fit on ordinary stars"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/ordinary.txt
      label: "Its output"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/ordinary.csv
      label: "Their slopes"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/orb.py
      label: "Orbit against line, likelihood of the entry"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/orb.txt
      label: "Its output"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/mc.py
      label: "First run for mass and period (did not settle)"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/mc_free.txt
      label: "Its output, free"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/mc_tied.txt
      label: "Its output, tied"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/mc2.py
      label: "Second run"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/mc2_free.txt
      label: "Its output, free"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/mc2_tied.txt
      label: "Its output, tied"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/fc.py
      label: "Speeds to expect"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/fc.txt
      label: "Its output"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/pts.py
      label: "Points of the plot"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/pts_cor.csv
      label: "CORALIE speeds"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/pts_oth.csv
      label: "HARPS and HIRES speeds"
    - path: findings/followups/hip-11000-b/code/coralie-alone-shows-the-slow-rise/line.csv
      label: "The rise"
  data_inputs: "Header speeds of public CORALIE spectra (ESO archive); speeds, Gaia DR4 positions and Hipparcos-Gaia motion from the code of the entry"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Speed, usual instrument jumps removed, m/s"
  series:
    - label: "CORALIE"
      color: "#C2410C"
      style: points
      points:
        - [2001.77, 1.3, 15.2]
        - [2002.75, -43.4, 16.1]
        - [2002.76, -15.8, 17.6]
        - [2002.76, -32.2, 17.0]
        - [2002.86, -23.8, 15.7]
        - [2002.87, -43.7, 16.1]
        - [2002.87, -49.1, 15.5]
        - [2002.88, -43.9, 19.5]
        - [2002.91, -21.5, 16.9]
        - [2002.91, -6.0, 17.0]
        - [2002.93, 16.4, 19.3]
        - [2002.94, -13.7, 15.5]
        - [2003.02, -27.5, 15.7]
        - [2003.02, -9.9, 15.8]
        - [2003.67, -44.0, 16.2]
        - [2003.7, -37.4, 16.5]
        - [2003.8, -24.4, 16.9]
        - [2003.99, -37.6, 15.5]
        - [2004.69, 5.4, 16.0]
        - [2004.71, -33.7, 15.6]
        - [2005.68, -17.2, 15.6]
        - [2005.71, -21.4, 15.7]
        - [2006.0, -4.6, 17.3]
        - [2006.0, 1.0, 17.4]
        - [2006.73, -33.2, 17.7]
        - [2006.73, -11.7, 17.9]
        - [2006.92, 6.0, 16.8]
        - [2008.75, 17.6, 18.8]
        - [2009.8, -19.4, 15.6]
        - [2011.04, -1.7, 14.4]
        - [2011.99, 6.5, 14.3]
        - [2012.98, 28.1, 14.3]
        - [2021.0, 1.8, 14.5]
        - [2021.92, 25.1, 14.5]
        - [2024.84, 19.2, 14.4]
    - label: "HARPS and HIRES"
      color: "#2855A7"
      style: points
      points:
        - [2003.95, -18.2, 6.8]
        - [2004.09, -29.0, 6.8]
        - [2008.7, -13.4, 7.0]
        - [2008.7, -7.8, 7.0]
        - [2009.02, -14.2, 7.0]
        - [2009.04, -19.0, 7.0]
        - [2009.97, -0.1, 6.9]
        - [2010.18, -0.5, 6.9]
        - [2011.57, -8.7, 6.9]
        - [2011.62, -4.3, 6.9]
        - [2011.77, 11.5, 6.9]
        - [2012.66, -7.4, 7.0]
        - [2014.62, 15.4, 6.9]
        - [2018.76, 26.4, 6.9]
    - label: "Rise of 3.0 m/s per year"
      color: "#7C7C7C"
      style: line
      points:
        - [2001.0, -32.6]
        - [2025.0, 38.5]
evidence:
  - label: "Rise, CORALIE alone, zero points tied"
    value: "2.2 ± 0.6 m/s per year (free: 3.5 ± 1.8)"
  - label: "Rise, all 49 speeds, zero points tied"
    value: "3.0 ± 0.5 m/s per year (free: 3.8 ± 0.6)"
  - label: "Usual CORALIE jump, before 2007 to after 2014"
    value: "+47 m/s, spread 9 (128 stars)"
  - label: "Ordinary stars with such a rise or fall"
    value: "2 of 124"
  - label: "Mass if one object on an orbit"
    value: "2.7 Jupiters (68%: 2.2 to 3.4)"
  - label: "Period if one object on an orbit"
    value: "35 years (68%: 28 to 51)"
  - label: "Orbit against straight line"
    value: "line better by 3.2 in BIC; not decided"
---

## Findings

**The slow rise in the speed of HIP 11000 is real, and we can now show it with a second telescope alone.** The entry had to fit five free zero points, because the CORALIE instrument was rebuilt twice. We measured these zero points on other stars. This makes the rise more certain but smaller: 3.0 ± 0.5 m/s per year instead of 3.8. If one object on an orbit is the cause, it has 2.7 Jupiter masses and a period near 35 years. We still cannot see the speed turn round, so it stays a candidate.

**1. The zero points of CORALIE.** We read the header speeds of 6632 public CORALIE spectra of 265 K stars. For each quiet star we took the jump from one period of the instrument to the next.

| Jump of the instrument | Quiet stars | Usual jump (m/s) | Spread from star to star | HIP 11000 |
|---|---|---|---|---|
| before 2007 → 2007–2014 | 111 | +47.5 | 9 | +75.8 ± 5 |
| 2007–2014 → after 2014 | 141 | +1.2 | 9 | +8.4 ± 7 |
| before 2007 → after 2014 | 128 | +47.3 | 9 | +84.2 ± 6 |

So 37 of the 84 m/s belong to the star, over almost 19 years. The other 47 are the instrument.

**2. The rise with these zero points.** We let the zero points of HIP 11000 differ from the usual ones by the spread in the table.

| Speeds | Zero points free, as in the entry | Tied to other stars |
|---|---|---|
| CORALIE only (35) | 3.5 ± 1.8 m/s per year | **2.2 ± 0.6** |
| All 49 | 3.8 ± 0.6 | **3.0 ± 0.5** |
| HIRES only (12) | 3.9 ± 0.7 | no change |

With free zero points CORALIE alone says little. With tied ones it shows the rise by itself. HIRES and CORALIE now agree within 1.8 sigma.

**3. What kind of object.** We put the tied zero points into the likelihood of the entry, with its Gaia and Hipparcos data and its priors.

| | Entry | Ours, free | Ours, tied |
|---|---|---|---|
| Mass (Jupiters) | 3.3 (2.2–4.9) | 3.3 (2.2–5.0) | **2.7 (2.2–3.4)** |
| Period (years) | 40 (27–68) | 40 (27–69) | **35 (28–51)** |
| Below 13 Jupiters | 99.5% | 99.6% | 99.9% |
| Orbit against no change, BIC | 23.9 | 23.9 | **28.9** |
| Orbit against straight line, BIC | −2.8 | −2.8 | **−3.2** |

The last line is the open point. A straight line with an acceleration on the sky still does a little better than an orbit, as the entry says. Our zero points do not change this. The masses count only if one object on an orbit is the cause.

## Controls

- **Ordinary stars.** We fitted the same rise to 124 other quiet K stars with CORALIE. Their slopes spread by 0.55 m/s per year, just what the errors predict (0.56). Only 2 of 124 reach 2.2 in size. One of them, HD 222237, has a known giant planet on a wide orbit.
- **Activity.** The entry warns that the HIRES speeds go up and down with the activity of the star. We added a term for this. It comes out as zero within the errors, and the rise stays: 2.8 ± 0.5 with all speeds, 4.0 ± 0.9 with HIRES alone.
- **The limit for "quiet".** With limits of 10 to 30 m/s of scatter, the three usual jumps change by 2.4 m/s at most. Stars with wide lines like this one give the same values within 3 m/s.
- **The newest instrument.** It does not drift: from 2015 to 2024 the yearly middle of quiet stars stays within 2 m/s.
- **How sure are we of the spread?** With a spread of 6, 13 or 18 m/s instead of 9, the rise is 2.9, 3.1 or 3.3 m/s per year.
- **Perspective.** The motion of the star across the sky fakes only 0.06 m/s per year.

## A first run that failed

Our first run for the mass and period did not settle. Some chains stuck at more than 100 Jupiter masses. We threw it away as a result, and used only its good part as a start for a second run. With free zero points the second run gives the numbers of the entry, which used a different method. So we trust it.

## Limits

- CORALIE has only 5 speeds in the middle period and 3 in the newest one.
- The speeds of this star scatter by 14 m/s more than their errors in CORALIE. Of the 124 ordinary stars, 29 are as noisy. We do not know the reason.
- After the usual jumps are removed, the newest three CORALIE speeds lie 16 ± 8 m/s below the straight line. This could be the start of a turn, or noise. A fit with a bend does not prefer it (−0.9 ± 1.6 m/s per year per 10 years).
- We used the mean Gaia position of each visit, not the single CCD positions.

## Next steps

If one object on an orbit is the cause, the speed should be falling by now. New CORALIE speeds can show this. Below is the change from the mean of 2020–2024.

| Date | Straight line | Orbit (68% range) |
|---|---|---|
| Autumn 2027 | +15 ± 2 | −17 (−30 to −6) |
| 2030 | +22 ± 4 | −26 (−42 to −11) |
| 2035 | +37 ± 6 | −34 (−48 to −17) |

One spectrum is not enough, because the star scatters by about 14 m/s. Ten spectra in autumn 2027 could tell the two apart.

The usual jumps in the first table can be used for any K star with old and new CORALIE speeds.
