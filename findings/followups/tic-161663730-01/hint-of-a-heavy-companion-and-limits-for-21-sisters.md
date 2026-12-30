---
parent: tic-161663730-01
id: hint-of-a-heavy-companion-and-limits-for-21-sisters
title: "TIC 161663730.01: a weak hint of a heavy companion, and Gaia mass limits for the 21 sister candidates"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-30
summary: "We added up the Gaia spectra of 22 Jupiter-size candidates along their orbits. Seven companions are below the mass of a star at 95%. This one shows a hint of 12 to 16 km/s, which would mean a brown dwarf or tiny star, but noise can do the same."
reproduce:
  command: cd findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/limits.csv
      label: "Swing and mass limits of all 22 candidates"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/run.sh
      label: "Runs every test"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/targets.json
      label: "All stars: candidates, planets, binaries"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/dl.py
      label: "Downloads the spectra"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/swing.py
      label: "Swing and wrong orbits"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/swing.txt
      label: "Its output"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/limits.py
      label: "Mass limits and check of the errors"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/limits.txt
      label: "Its output"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/deep.py
      label: "Closer look at two stars"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/deep.txt
      label: "Its output"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/p_sb1.csv
      label: "Plot: binaries"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/p_pl.csv
      label: "Plot: planets"
    - path: findings/followups/tic-161663730-01/code/hint-of-a-heavy-companion-and-limits-for-21-sisters/p_one.csv
      label: "Plot: equal swings"
  data_inputs: "Gaia DR4 epoch spectra and spectroscopic orbits (ESA archive); periods and times from the 22 entries; NASA Exoplanet Archive"
plot:
  mode: scatter
  x_label: "Listed swing (km/s)"
  y_label: "Swing found in the stacked spectra (km/s)"
  series:
    - label: "Known binaries (9)"
      color: "#C2410C"
      style: points
      points:
        - [15.2, 11.0]
        - [21.8, 26.0]
        - [18.7, 16.0]
        - [33.9, 30.0]
        - [11.6, 7.0]
        - [9.0, 5.0]
        - [12.1, 9.0]
        - [19.7, 15.0]
        - [17.0, 16.0]
    - label: "Confirmed planets (14)"
      color: "#2855A7"
      style: points
      points:
        - [0.0, 2.0]
        - [0.0, 3.0]
        - [0.0, 2.0]
        - [0.0, -7.0]
        - [0.0, 0.0]
        - [0.0, 0.0]
        - [0.0, 3.0]
        - [0.0, 2.0]
        - [0.0, -4.0]
        - [0.0, 4.0]
        - [0.0, 0.0]
        - [0.0, -4.0]
        - [0.0, -2.0]
        - [0.0, 4.0]
    - label: "Equal values"
      color: "#7C7C7C"
      style: line
      points:
        - [0.0, 0.0]
        - [35.0, 35.0]
evidence:
  - label: "Swing of TIC 161663730"
    value: "+12 km/s (16 ± 6 after correction); 1.2% of wrong orbits reach it"
  - label: "Mass if real"
    value: "about 75 to 100 Jupiter masses"
  - label: "Candidates below 80 Jupiter masses at 95%"
    value: "7 of 22; 2 also at 3 sigma"
  - label: "Control: confirmed planets"
    value: "14, all within 7 km/s of zero"
  - label: "Control: known binaries"
    value: "9 of 9 found with the right sign"
  - label: "Times for two deciding spectra"
    value: "0.94 and 2.83 days after a dip"
---

## Findings

**A companion as large as Jupiter can be a planet, a brown dwarf or a small red dwarf. Only the swing of the star tells them apart. The author of this entry has published 22 such candidates, and most pages say that the Gaia speeds cannot decide. We added up all Gaia spectra of each star along the known orbit. This gives useful limits for a third of them. TIC 161663730.01, this entry, shows a weak sign of a heavy companion.**

**1. This star: a hint of a swing, not a detection.** The best swing is +12 km/s, or 16 ± 6 km/s after the correction explained below. That would be a companion of about 75 to 100 Jupiter masses, at the border between brown dwarfs and stars. The size (0.83 Jupiter radii) fits such an object too.

| Check | Swing (km/s) |
|---|---|
| All 68 visits | +12 |
| First half, second half of the data | +11, +13 |
| Spectral lines assumed 0.5 to 2 times as wide | +8 to +13 |
| Leaving out any one visit | +10 to +15 |
| Every second visit, and the others | +23, +2 |
| 2000 wrong orbits that reach a swing as large | 1.2% |

We do not call this a detection, for three reasons. The two sets of alternate visits do not agree well. With 22 stars, a chance result of 1% turns up in one of five such lists. And TIC 115551601 shows a swing of −21 km/s, which is impossible for a dark companion. So noise can do this. The entry gives a limit of 15.8 km/s (3 sigma), and our value is inside it.

**2. Limits for the sister candidates.**

| Candidate | Visits | Swing (km/s) | Mass below, 95% (Jupiter masses) | Mass below, 3 sigma |
|---|---|---|---|---|
| TIC 339398136.01 | 42 | -3 ± 2 | 38 | 70 |
| TIC 459868484.01 | 47 | -7 ± 5 | 39 | 74 |
| TIC 285094190.01 | 74 | +0 ± 4 | 51 | 86 |
| TIC 115551601.01 | 29 | -28 ± 13 | 107 | 222 |
| TIC 72765965.01 | 47 | -5 ± 6 | 59 | 108 |
| TIC 244210624.01 | 31 | -13 ± 10 | 69 | 134 |
| TIC 154488592.01 | 64 | -5 ± 8 | 73 | 132 |
| TIC 397138827.01 | 44 | -3 ± 4 | 74 | 134 |
| TIC 285004850.01 | 25 | -14 ± 14 | 130 | 251 |
| TIC 184653008.01 | 37 | +3 ± 8 | 110 | 185 |
| TIC 161663730.01 | 68 | +16 ± 6 | 182 | 250 |

A star has at least about 80 Jupiter masses. Seven of the 22 companions are below that at 95%, and two of them also at 3 sigma: TIC 339398136.01 and TIC 459868484.01. They are planets or brown dwarfs, if the dip is on the star itself. The page of TIC 459868484 already gives a limit of 60 Jupiter masses. For TIC 154488592 the page calls the listed Gaia speeds corrupted, but the stack of spectra works.

The other candidates are too faint for this test (limits of 170 Jupiter masses or more). All 22 are in `limits.csv`.

## Method

Gaia's single spectra of these stars are too noisy to give a speed each. So we do not measure single speeds. For each trial swing we shift all spectra to the expected speed at that time, compare them with the three calcium lines, and add up the result. The error comes from 200 wrong orbits per star, with periods within 20% and random times.

## Controls

| Group, G magnitude 14 to 15.3 | Stars | Result |
|---|---|---|
| Confirmed planets with small or no swing | 14 | All between −7 and +7 km/s |
| Known binaries of Gaia DR4 (listed swing 9 to 34 km/s) | 9 | All found with the right sign, 5 to 30 km/s |

- **Correction.** The binaries come back at 0.76 times the listed swing (median; 0.55 to 1.19). The listed values may be too high, because weak binaries enter the list more easily when noise adds to the swing. Or our method gives too little. We cannot tell, so we divided all swings and errors of the candidates by 0.76. Without this the limits would be about a quarter lower.
- **Errors.** For the planets, the swings are smaller than the errors suggest (0.6 times). For the 22 candidates they are as large as expected (1.0 times), with one value above +2 errors and one below −2. This is what noise alone gives.

## Limits

- The test finds a dark companion of the bright star. It does not find a faint eclipsing pair that only adds its light.
- We assumed round orbits, and a stellar mass equal to the listed radius in solar units (1.15 solar masses for TIC 339398136).
- The binaries of the control were found in the same Gaia spectra, so they test the scale and the sign, not an independent source.
- The template has only the three calcium lines.
- Small errors of the periods do not matter here: over the years between Gaia and TESS they shift the orbits by less than 2%.

## Next steps

- Two spectra of TIC 161663730 at the quarter points settle the hint: 0.94 and 2.83 days after a dip. The difference would be 24 to 32 km/s for the heavy companion, and below 1 km/s for a planet.
- TIC 285094190.01, TIC 72765965.01, TIC 244210624.01 and TIC 397138827.01 are the best of the rest for precise speeds, because a star is unlikely there.
