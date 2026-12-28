---
parent: ogiebo-survey-v-giant-planets
id: gaia-spectra-checked-again-and-a-half-step-slip
title: "Ogiebo Survey V: Gaia spectra checked again; masses 1.5 km/s too low, one weak suspect"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "Our own fit of the Gaia spectra disfavours a small star for 19 of the 33 candidates and weakly favours one for Ogiebo-87. A half-step slip in the survey code made its spectral masses 8 to 17 Jupiters too low. No conclusion of the entry changes."
reproduce:
  command: cd findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip && bash fetch.sh; python3 batch.py; python3 pop.py; python3 halfstep.py; python3 cmp.py; python3 fixed.py; python3 pos.py; python3 table.py
  files:
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/fetch.sh
      label: "Fetches the survey table and the Gaia spectra"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/lists.py
      label: "List of survey stars and planet hosts"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/c1.csv
      label: "Survey table, first batch"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/c4.csv
      label: "Survey table, second batch"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/c5.csv
      label: "Survey table, third batch"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/nea.csv
      label: "Known hot-Jupiter hosts (NASA Exoplanet Archive)"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/all.csv
      label: "All stars used"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/pull.py
      label: "Gaia visit spectra"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/rv.py
      label: "Gaia visit times"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/quad.py
      label: "Helper"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/ep.py
      label: "Helper"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/templ2.py
      label: "Line patterns of two F dwarfs"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/pat.txt
      label: "All seven line patterns"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/joint.py
      label: "Fit of all visit spectra at once"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/batch.py
      label: "Runs the fit on every star"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/res.csv
      label: "Its output"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/pop.py
      label: "Averages of the two groups"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/pop.txt
      label: "Its output"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/halfstep.py
      label: "The half-step slip on a perfect curve"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/halfstep.txt
      label: "Its output"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/cmp.py
      label: "Survey values against ours"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/cmp.txt
      label: "Its output"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/fixed.py
      label: "Repaired masses, share of small stars"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/fixed.txt
      label: "Its output"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/kep2.py
      label: "Helper"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/pos.py
      label: "Known small stars; the two suspects in detail"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/pos.txt
      label: "Its output"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/table.py
      label: "Final table"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/table.csv
      label: "All 106 candidates: our K, the repaired masses and limits"
    - path: findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/table.txt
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
    - label: "Survey V candidates"
      color: "#3aa0ff"
      style: points
      points:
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
  - label: "Spectra good enough"
    value: "31 of 33"
  - label: "Small star disfavoured 20:1 or more"
    value: "19"
  - label: "Small star weakly favoured"
    value: "Ogiebo-87 (5:1)"
  - label: "Slip in the survey code"
    value: "every K 1.5 km/s too low"
  - label: "Largest rise of a 3-sigma mass limit"
    value: "13 Jupiters"
  - label: "Limits below 80 Jupiters"
    value: "10 before and after the repair"
---

The entry lists 33 possible giant planets. A very small star has the size of Jupiter too, and only the swing K of the bright star tells them apart. The survey measured K from Gaia's spectra. We did it again with our own code. The full report, on all 106 candidates of three batches, is with the [first batch](https://skydex.org/ogiebo-survey-giant-planets).

## Findings

- **19 of 33:** a small star is disfavoured 20:1 or more. For 11 the test does not decide, and 2 are too faint.
- **Ogiebo-87 (TIC 303456441) needs care.** K is 19 ± 10 km/s with broadened lines. A star of 0.08 Suns would give 9.5. With sharp lines K is only about 7 to 9 ± 5. This is a hint, not a finding. The entry gives it 92% planet odds (62% on cautious rates).
- **The lead object, Ogiebo-90, passes.** K is 2.8 ± 3.6 km/s, where a small star would give 9.9. Its mass limit rises from 47 to 50 Jupiters after the repair below.
- **The entry's count holds.** It says that 10 of the 33 cannot be a star that circles the star we see. After the repair it is still 10.

## The slip in the code

The survey tries many values of K in steps of 3 km/s and adds up the chances until it reaches one half. The script (rvbatch.py) reads off K without allowing for the width of a step. Every result then comes out half a step, 1.5 km/s, too low.

- **On a perfect test curve** the recipe is low by exactly 1.50 km/s, whatever the noise.
- **On the real stars** the survey's K is lower than ours by 1.55 km/s (median of 82 well-measured stars). The gap is about the same for precise and for noisy stars.
- **It explains much of an offset that the survey reports.** The authors saw that their spectra give masses too low by about 0.6 of the error on average. We found no cause for it in their public files. Our fit of the same spectra gives -0.16 ± 0.11. For known planet hosts it gives +0.06 ± 0.15. So Gaia is fine.

The repair adds 1.5 km/s to K. That is 7 to 18 Jupiter masses, depending on the star and the period. It moves the average of the survey's values from -0.66 to -0.29 of the error, so it explains a bit more than half. We did not find the rest.

For this batch, 8 mass limits rise by 1 Jupiter or more, the largest by 13. Our [table](findings/followups/ogiebo-survey-v-giant-planets/code/gaia-spectra-checked-again-and-a-half-step-slip/table.csv) has the repaired values.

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

## Next steps

- **For the survey:** read the running sum at the middle of each step and remake the masses and odds.
- **For observers:** two spectra of Ogiebo-87, a quarter orbit before and after a transit, with an error of 2 km/s.
