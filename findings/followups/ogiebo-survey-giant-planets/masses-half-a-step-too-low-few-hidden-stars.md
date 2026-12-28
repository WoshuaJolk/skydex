---
parent: ogiebo-survey-giant-planets
id: masses-half-a-step-too-low-few-hidden-stars
title: "Ogiebo Survey: masses from Gaia spectra are 1.5 km/s too low from a rounding slip, but the candidates hold up"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "A half-step slip in the survey code makes every velocity 1.5 km/s and every spectral mass 7 to 18 Jupiters too low. After the repair the conclusions stand. Our own fit of the Gaia spectra of all 106 candidates finds one clear suspect star, Ogiebo-31."
reproduce:
  command: cd findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars && bash fetch.sh; python3 batch.py; python3 pop.py; python3 halfstep.py; python3 cmp.py; python3 fixed.py; python3 pos.py; python3 table.py
  files:
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/fetch.sh
      label: "Fetches the survey table and the Gaia spectra"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/lists.py
      label: "List of survey stars and planet hosts"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/c1.csv
      label: "Survey table, first batch"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/c4.csv
      label: "Survey table, second batch"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/c5.csv
      label: "Survey table, third batch"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/nea.csv
      label: "Known hot-Jupiter hosts (NASA Exoplanet Archive)"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/all.csv
      label: "All stars used"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/pull.py
      label: "Gaia visit spectra"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/rv.py
      label: "Gaia visit times"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/quad.py
      label: "Helper"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/ep.py
      label: "Helper"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/templ2.py
      label: "Line patterns of two F dwarfs"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/pat.txt
      label: "All seven line patterns"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/joint.py
      label: "Fit of all visit spectra at once"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/batch.py
      label: "Runs the fit on every star"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/res.csv
      label: "Its output"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/pop.py
      label: "Averages of the two groups"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/pop.txt
      label: "Its output"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/halfstep.py
      label: "The half-step slip on a perfect curve"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/halfstep.txt
      label: "Its output"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/cmp.py
      label: "Survey values against ours"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/cmp.txt
      label: "Its output"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/fixed.py
      label: "Repaired masses, share of small stars"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/fixed.txt
      label: "Its output"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/kep2.py
      label: "Helper"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/pos.py
      label: "Known small stars; the two suspects in detail"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/pos.txt
      label: "Its output"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/table.py
      label: "Final table"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/table.csv
      label: "All 106 candidates: our K, the repaired masses and limits"
    - path: findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/table.txt
      label: "Summary"
  data_inputs: "Gaia DR4 visit spectra; candidates.csv and code of the Ogiebo Survey (GitHub); NASA Exoplanet Archive; Zhou et al. 2014 (MNRAS 437, 2831)"
plot:
  mode: scatter
  x_label: "Swing K that a 0.08-Sun star would cause (km/s)"
  y_label: "Measured swing K (km/s)"
  series:
    - label: "Known planet hosts"
      color: "#8a94a6"
      style: points
      points:
        - [11.86, 3.03]
        - [10.81, -5.37]
        - [12.43, -0.38]
        - [10.39, -8.01]
        - [16.78, -0.58]
        - [13.01, 0.41]
        - [9.77, 1.59]
        - [9.96, 19.12]
        - [10.93, 0.82]
        - [9.06, 7.46]
        - [10.19, -3.54]
        - [12.68, -0.77]
        - [12.07, -4.3]
        - [9.47, 4.68]
        - [10.28, 13.95]
        - [10.67, 0.78]
        - [8.82, 4.43]
        - [7.31, 2.8]
        - [10.04, -24.96]
        - [11.38, -7.26]
        - [10.77, -4.13]
        - [14.74, 3.31]
        - [19.84, -0.01]
        - [10.79, 4.77]
        - [9.71, 4.41]
        - [13.16, -0.89]
        - [9.72, 4.23]
        - [11.43, 0.41]
        - [18.75, 0.67]
        - [10.6, 6.46]
        - [9.39, 1.37]
        - [10.92, -3.65]
        - [11.61, -5.14]
        - [12.86, -1.93]
        - [14.62, 4.7]
        - [10.07, 0.02]
        - [17.1, 6.24]
        - [10.16, 2.62]
        - [7.64, 2.56]
        - [7.51, -2.48]
        - [15.16, -6.89]
        - [12.91, -5.8]
        - [11.66, 1.12]
        - [11.51, 1.8]
        - [9.13, 2.21]
        - [15.66, -2.09]
        - [14.11, -0.25]
        - [9.39, -2.43]
        - [13.04, -1.23]
        - [11.58, -11.44]
        - [11.97, 0.6]
        - [13.84, 11.5]
        - [13.66, 3.07]
        - [12.43, 7.06]
        - [7.37, 1.23]
        - [11.13, -0.13]
        - [13.48, 8.21]
        - [9.72, -8.16]
        - [11.77, -0.51]
        - [10.56, -1.47]
        - [7.98, -14.04]
        - [10.88, -8.36]
        - [9.44, -0.4]
        - [12.27, -2.12]
        - [17.13, 1.48]
        - [9.63, 5.14]
        - [11.5, -0.9]
        - [10.22, -2.21]
        - [10.48, -0.36]
        - [10.92, 10.37]
        - [9.0, 4.44]
        - [9.55, 1.6]
        - [16.54, -1.67]
        - [8.91, -4.48]
        - [12.13, 3.53]
        - [12.9, 6.05]
        - [9.64, -8.45]
        - [10.85, 1.35]
        - [13.42, -1.74]
        - [9.41, 0.16]
        - [14.05, 2.26]
        - [11.65, -1.14]
        - [12.37, 3.24]
        - [11.65, 0.31]
        - [13.48, 6.72]
        - [13.3, 1.16]
    - label: "Survey candidates"
      color: "#3aa0ff"
      style: points
      points:
        - [16.29, 0.87]
        - [15.58, 2.76]
        - [15.88, 1.63]
        - [14.65, 10.68]
        - [14.7, -3.93]
        - [14.19, -1.71]
        - [14.54, 0.92]
        - [13.46, -4.02]
        - [11.79, -8.89]
        - [14.73, 2.63]
        - [14.13, -2.06]
        - [14.81, -1.64]
        - [13.8, 7.67]
        - [14.09, -2.33]
        - [13.36, -2.62]
        - [14.08, -0.34]
        - [14.75, 14.54]
        - [15.34, 13.16]
        - [12.23, -0.89]
        - [13.65, 2.06]
        - [15.18, -7.9]
        - [11.95, -6.6]
        - [14.48, -3.63]
        - [15.14, 3.5]
        - [15.97, 3.22]
        - [16.69, -2.55]
        - [14.16, 1.55]
        - [12.03, -0.95]
        - [13.59, 4.95]
        - [11.65, -2.74]
        - [14.06, -9.01]
        - [14.59, -3.3]
        - [11.88, 0.48]
        - [11.61, -6.0]
        - [12.83, -0.84]
        - [11.28, -2.38]
        - [12.2, -1.27]
        - [12.8, 1.73]
        - [11.39, 0.19]
        - [11.72, -0.12]
        - [11.26, 2.26]
        - [8.86, -2.98]
        - [10.17, -3.05]
        - [7.87, -0.46]
        - [8.72, 3.68]
        - [8.91, 4.76]
        - [9.96, -0.19]
        - [9.88, 2.25]
        - [6.91, -15.15]
        - [10.23, -1.58]
        - [8.58, -2.15]
        - [10.02, -1.34]
        - [11.68, -0.91]
        - [9.68, 1.72]
        - [8.49, -2.83]
        - [10.67, 1.54]
        - [8.28, -1.94]
        - [10.6, -3.7]
        - [15.54, 2.68]
        - [14.43, -1.66]
        - [8.04, 9.72]
        - [9.53, 19.42]
        - [11.17, 0.5]
        - [9.3, -1.03]
        - [9.87, 2.81]
        - [11.09, -2.58]
        - [10.73, -0.61]
        - [10.63, -0.41]
        - [9.99, -1.4]
        - [10.98, -4.95]
        - [11.67, -2.82]
        - [8.95, -6.59]
        - [9.41, -5.56]
        - [11.94, -1.08]
        - [10.43, -0.58]
        - [11.54, 0.3]
        - [9.91, 2.32]
        - [8.68, 0.35]
        - [9.46, -8.17]
        - [9.29, 0.92]
        - [8.51, -5.09]
        - [7.64, 0.44]
        - [9.15, 0.13]
        - [9.01, -9.65]
        - [9.7, -0.47]
        - [10.74, 1.84]
        - [10.71, 1.84]
        - [12.16, -1.85]
        - [8.87, -2.45]
    - label: "Where 0.08-Sun stars would lie"
      color: "#ff6b6b"
      style: line
      points:
        - [7, 7]
        - [20, 20]
evidence:
  - label: "Slip in the survey code"
    value: "every K 1.5 km/s too low (half of a 3 km/s step)"
  - label: "Survey minus our K, 82 stars"
    value: "-1.55 km/s (median)"
  - label: "Effect on spectral masses"
    value: "+7 to +18 Jupiters; combined 3-sigma limits rise by up to 13"
  - label: "Small star disfavoured 20:1 or more"
    value: "53 of 89 stars with usable spectra (23 of 36 in this batch)"
  - label: "Small star favoured"
    value: "Ogiebo-31 (17:1); weakly Ogiebo-87 (5:1)"
  - label: "Share of small-star companions"
    value: "below 5% (95%) of the 89"
---

The Ogiebo Survey lists 106 possible giant planets in three Skydex entries: [48](https://skydex.org/ogiebo-survey-giant-planets), [25](https://skydex.org/ogiebo-survey-iv-giant-planets) and [33](https://skydex.org/ogiebo-survey-v-giant-planets). A very small star has the size of Jupiter too. Only the swing K of the bright star tells them apart. The survey measured K from Gaia's spectra. We did it again with our own code, and read theirs.

## Findings

| | First batch (48) | Second (25) | Third (33) | All 106 |
|---|---|---|---|---|
| Spectra good enough | 36 | 22 | 31 | 89 |
| Small star disfavoured 20:1 or more | 23 | 11 | 19 | 53 |
| No decision | 12 | 11 | 11 | 34 |
| Small star favoured | Ogiebo-31 | none | Ogiebo-87 (weak) | 2 |

**The candidates hold up.** Below 5% of the 89 companions are small stars that circle the star we see (95% limit). The best value is zero.

**Ogiebo-31 (TIC 88776521) is the main suspect.** K is 14.5 ± 5.9 km/s. A star of 0.08 Suns would give 14.8. Ten combinations of line pattern and line width all give 14 to 19, and no single visit causes it. Only 0.3% of wrong clocks give as much. The survey grades it "solid", yet its own table gives it 12% planet odds. We suggest the grade "weak". With 89 stars tested, chance is still possible.

**Ogiebo-87 (TIC 303456441) is a weaker case.** K is 19 ± 10 km/s with broadened lines, but only about 7 to 9 ± 5 with sharp ones.

**The lead object, Ogiebo-2, passes.** K is 0.9 ± 4.0 km/s, where a small star would give 16.

## The slip in the code

The survey tries many values of K in steps of 3 km/s and adds up the chances until it reaches one half. The script (rvbatch.py) reads off K without allowing for the width of a step. Every result then comes out half a step, 1.5 km/s, too low.

- **On a perfect test curve** the recipe is low by exactly 1.50 km/s, whatever the noise.
- **On the real stars** the survey's K is lower than ours by 1.55 km/s (median of 82 well-measured stars). The gap is about the same for precise and for noisy stars.
- **It explains much of an offset that the survey reports.** The authors saw that their spectra give masses too low by about 0.6 of the error on average. We found no cause for it in their public files. Our fit of the same spectra gives -0.16 ± 0.11. For known planet hosts it gives +0.06 ± 0.15. So Gaia is fine.

The repair adds 1.5 km/s to K. That is 7 to 18 Jupiter masses, depending on the star and the period. It moves the average of the survey's values from -0.66 to -0.29 of the error, so it explains a bit more than half. We did not find the rest.

## What the repair changes

| | Before | After |
|---|---|---|
| 3-sigma mass limits that rise by 1 Jupiter or more | | 40 of 106 |
| Largest rise | | 13 Jupiters |
| Limits below 80 Jupiters | 37 | 36 |

Many limits do not change, because the survey counts negative masses as zero. Only one crosses 80, the edge between brown dwarfs and stars: Ogiebo-32 goes from 79 to 80, which hardly matters. The planet odds already contain a correction of 0.59 of the error. A fixed 1.5 km/s would be the better one: 0.59 of the error is too little for precise stars and too much for noisy ones. Our [table](findings/followups/ogiebo-survey-giant-planets/code/masses-half-a-step-too-low-few-hidden-stars/table.csv) has the repaired values of all 106.

## Controls

| Control | Expected K | Result |
|---|---|---|
| 86 known planet hosts of similar brightness | about 0.1 km/s | scatter fits our final errors (0.97 of them); none beyond 3 errors |
| HATS551-019, small star companion | 18.4 | 19.1 ± 0.6 |
| HATS553-001 | 20.9 | 20.9 ± 1.1 |
| HATS551-021 | 16.3 | 15.1 ± 1.2 |
| HATS550-016 | 17.7 | 20.2 ± 3.7 |

The last four are brighter than the survey stars and their errors are raw. For the candidates we widened the errors: at least 1.25 times the raw error, and at least the scatter that 40 wrong clocks give on the same spectra.

## Limits

- The test only sees a companion that circles the bright star we see. **A faint eclipsing pair hidden in the light would pass it.** The survey expects most of its false finds to be of that kind.
- It cannot tell a planet from a light brown dwarf.
- We assumed round orbits and stars of 0.08 to 0.12 Suns, all equally likely.
- For 17 of the 106 the star is too faint for this test. Ogiebo-1 is one of them; our fit locks onto noise there.

## Next steps

- **For the survey:** use steps of 0.5 km/s, or read the running sum at the middle of each step, then remake the masses and odds.
- **For observers:** two spectra of Ogiebo-31, a quarter orbit before and after a transit. An error of 3 km/s settles it.
