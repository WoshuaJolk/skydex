---
parent: toi-5639-b
id: long-transits-are-a-warning-sign
title: "TOI-5639 b: transits this long are 25 times more common among false positives than among planets"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The entry explains the long transits with a stretched orbit. We confirm the length: 3.3 hours, against 2.38 at most for a round orbit. In the TESS list, 1% of small planets but 27% of false positives look like this. A planet is possible, but not yet validated."
reproduce:
  command: cd findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/run.sh
      label: "Runs every test"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/tap.py
      label: "Client of the Gaia archive"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/list.py
      label: "Lists the light curves"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/pop.py
      label: "Durations of planets and false positives"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/pop.txt
      label: "Its output"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/kinds.py
      label: "False positives by reason"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/kinds.txt
      label: "Its output"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/dur.py
      label: "Duration in five light curves, planted signals"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/dur.txt
      label: "Its output"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/ecc.py
      label: "Known eccentric planets and tides"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/ecc.txt
      label: "Its output"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/bright.py
      label: "Brightness for its colour"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/bright.txt
      label: "Its output"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/p_good.csv
      label: "Plot: planets"
    - path: findings/followups/toi-5639-b/code/long-transits-are-a-warning-sign/p_bad.csv
      label: "Plot: false positives"
  data_inputs: "ExoFOP TOI list of 29 Dec 2026; QLP, SPOC and TESS-SPOC light curves (MAST); NASA Exoplanet Archive; Gaia DR3 (ESA archive)"
plot:
  mode: scatter
  x_label: "Transit duration divided by the longest one for a round orbit (at least)"
  y_label: "Share of candidates (%)"
  series:
    - label: "False positives (224)"
      color: "#C2410C"
      style: points
      points:
        - [1.1, 36.2]
        - [1.2, 30.4]
        - [1.3, 27.2]
    - label: "Confirmed and known planets (400)"
      color: "#2855A7"
      style: points
      points:
        - [1.1, 6.5]
        - [1.2, 2.5]
        - [1.3, 1.0]
evidence:
  - label: "Transit duration"
    value: "3.3 to 3.6 h in five light curves; at most 2.38 h for a round orbit"
  - label: "Planted 2.38 h transits"
    value: "2.4 h found (median); 1 of 60 came out at 3.2 h or longer"
  - label: "Ratio above 1.3 among small short-period planets"
    value: "1.0% of 400"
  - label: "Ratio above 1.3 among false positives"
    value: "27% of 224; 23% of the 105 without a named neighbour"
  - label: "False-positive chance with this evidence"
    value: "about 4% (rough), entry 0.2%"
  - label: "Similar planets with measured eccentricity"
    value: "TOI-269 b and K2-25 b, both 0.43"
---

## Findings

**The transits of TOI-5639 b are too long for a round orbit. The entry says so openly, and explains it with a very stretched orbit. We confirm the length. But in the TESS list, transits this long are about 25 times more common among false positives than among planets. So the planet is possible, but the word "validated" comes too early.**

**1. The length is real.** We measured it in five versions of the light curve, with free start, end and ramps.

| Light curve | Transits | Duration (h) | 95% range, transits resampled (h) |
|---|---|---|---|
| QLP, raw | 50 | 3.3 | 3.1 to 4.2 |
| QLP, small aperture | 50 | 3.3 | 3.1 to 4.5 |
| QLP, large aperture | 50 | 3.3 | 2.9 to 4.3 |
| SPOC, corrected | 44 | 3.5 | 3.0 to 4.0 |
| SPOC, raw | 44 | 3.6 | 3.0 to 4.1 |

The entry gives 3.33 hours. For its star (0.72 solar masses, 0.755 solar radii), the longest possible transit on a round orbit lasts 2.38 hours. As a check, we planted 60 signals of 2.38 hours in the same data. We got 2.4 hours back (median), and only one came out at 3.2 hours or longer.

**2. Such long transits are rare for planets and common for false positives.** ExoFOP lists the verdict, the duration and the star for thousands of TESS candidates. We took dwarf stars, periods below 10 days, and radii below 6 Earths. For each one we divided the duration by the longest one for a round orbit.

| Duration divided by the longest one | Confirmed or known planets (400) | False positives (224) |
|---|---|---|
| above 1.1 | 6.5% | 36% |
| above 1.2 | 2.5% | 30% |
| above 1.3 | 1.0% | 27% |

TOI-5639.01 has 1.31 with the same list, and 1.39 with our 3.3 hours. The result is similar below 5 days (0.8% against 28%).

Many false positives come from a neighbour star, and the entry excludes its two bright neighbours with ground-based images. So we also took only the 105 false positives without a named neighbour. Of these, 23% are above 1.3.

**3. What this does to the odds.** The entry gives a false-positive chance of 0.2%. A factor of 23 would raise it to about 4%, above the usual limit of 1.5%. This number is rough: TRICERATOPS already uses the shape of the transit, so part of the effect may be counted twice. The entry also ran tests with stretched orbits, and they stayed below 0.4%. But the length of the transit is evidence that a reader should weigh.

## In favour of a planet

- **Such planets exist.** Of 102 planets below 6 Earth radii with periods of 2.5 to 5 days and a measured eccentricity, 7 have 0.35 or more. Two are close relatives of this one: TOI-269 b (3.70 days, 2.8 Earth radii, 0.43) and K2-25 b (3.48 days, 3.4 Earth radii, 0.43).
- **The needed eccentricity is lower than the entry says.** Our ratio of 1.39 needs at least 0.32, and the lower end of our range (3.1 hours) needs 0.26. The entry gives 0.45 (+0.17, −0.10) from a full fit of the shape.
- **Tides may not have finished.** They make such an orbit round in about 100 million years for a planet like Neptune (Q' = 10,000), and in about a billion years for Q' = 100,000. We do not know the age of the star.
- **The number of such cases is normal.** The same author has published about 190 validated planets. Three have a ratio above 1.3: this one, TOI-4172.01 and TOI-7047.01. With 1.0% to 2.5% of planets, two to five are expected. So the long transits do not show that the whole list is flawed. They show which three to check first.

## Other checks

- **Is a second star hidden in the light?** The star is 0.15 to 0.2 magnitudes brighter than the typical nearby star of its colour. 6% of these stars are as bright (17% after a correction for dust). A companion could do this, but the star is also rich in metals, which has the same effect. This is no evidence either way.
- **Depth in two apertures.** The dip is 1090 ± 57 ppm deep in the small QLP aperture and 1331 ± 102 in the large one. A dip from a neighbour would grow like this, but the difference is only about 2 sigma, and the ground-based images in the entry show the dip on the star itself.

## Limits

- The verdicts on ExoFOP come from many people and methods. A long transit may itself have led to some verdicts, which would make the difference between the groups too large.
- The list values of star size and duration have errors. With durations known to 15% or better, the shares are 1.1% of 185 planets and 39% of 82 false positives.
- Our ramps are free, but we did not fit a full transit model with limb darkening.
- We did not repeat the TRICERATOPS runs or the ground-based photometry.

## Next steps

- A few precise speeds would decide it. ExoFOP predicts a swing of about 4.5 m/s for a round orbit. An orbit with an eccentricity of 0.4 also has a clear shape.
- Until then, "strong candidate with a stretched orbit" fits better than "validated".
- Other validation work can use the table above: flag every small planet with a ratio above 1.2.
