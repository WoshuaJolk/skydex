---
parent: tic-308544372-01
id: gaia-does-see-the-dip-on-this-star
title: "TIC 308544372.01: Gaia DR4 does have data, sees the dip on this star, and disfavours a small star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry says Gaia DR4 has no epoch photometry for this star. It has 103 visits, and two fall in the dip: both are fainter, by 6 and 10 ppt (entry: 8). This confirms the star itself dims, not its bright neighbour. 51 Gaia spectra show no star-like swing."
reproduce:
  command: cd findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star && bash fetch.sh; python3 batch.py; python3 look.py; python3 deep.py; python3 table.py; python3 hosts.py; python3 ep3.py
  files:
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/fetch.sh
      label: "Fetches all Gaia data"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/dhlist.py
      label: "Reads the entries"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/src.py
      label: "Gaia source rows"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/mk.py
      label: "Star list for the fit"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/all.csv
      label: "Stars, clocks and masses used"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/pull.py
      label: "Gaia visit spectra"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/rv.py
      label: "Gaia visit times"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/ep.py
      label: "Gaia visit brightness"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/quad.py
      label: "Helper"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/kep2.py
      label: "Helper"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/pat.txt
      label: "Line patterns from bright dwarfs"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/joint.py
      label: "Fit of all visit spectra at once"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/batch.py
      label: "Runs the fit on every star"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/res.csv
      label: "Its output"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/look.py
      label: "Errors and odds"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/deep.py
      label: "Closer look at five stars"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/deep.txt
      label: "Its output"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/table.py
      label: "Final table"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/table.csv
      label: "All 28 candidates"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/table.txt
      label: "Summary"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/pop.csv
      label: "The same fit on known planet hosts (set H)"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/hosts.py
      label: "Their scatter"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/hosts.txt
      label: "Its output"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/ep3.py
      label: "Brightness at the predicted dips"
    - path: findings/followups/tic-308544372-01/code/gaia-does-see-the-dip-on-this-star/ep3.txt
      label: "Its output"
  data_inputs: "Gaia DR4 visit spectra and visit photometry; NASA Exoplanet Archive; clocks from the Skydex entries"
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
    - label: "Other candidates of this author"
      color: "#3aa0ff"
      style: points
      points:
        - [10.89, 0.21]
        - [14.96, 0.38]
        - [12.31, 0.21]
        - [12.04, -1.28]
        - [11.83, -5.01]
        - [16.32, -0.28]
        - [14.94, -1.79]
        - [7.42, 0.56]
        - [13.35, 2.51]
        - [15.46, -3.94]
        - [13.16, 4.16]
        - [7.46, -0.83]
        - [12.59, 4.74]
        - [12.61, -0.94]
        - [17.77, 1.31]
        - [8.12, 1.21]
        - [16.23, 5.75]
        - [13.27, -2.02]
        - [9.91, 7.96]
        - [10.6, -14.14]
        - [15.87, -14.13]
        - [10.8, 9.59]
    - label: "TIC 308544372"
      color: "#ff9f43"
      style: points
      points:
        - [11.91, -10.1]
    - label: "Where 0.08-Sun stars would lie"
      color: "#ff6b6b"
      style: line
      points:
        - [7, 7]
        - [20, 20]
evidence:
  - label: "Gaia DR4 brightness visits"
    value: "103 (entry: none)"
  - label: "Visits inside the dip"
    value: "2: 6.1 and 9.9 ppt fainter; mean 8.0 +- 1.2"
  - label: "Depth in TESS (entry)"
    value: "8.4 +- 0.3 ppt"
  - label: "Swing of the star, K"
    value: "-10.1 +- 3.8 km/s; a 0.08-Sun star gives +11.9"
  - label: "Companion mass, 95% limit"
    value: "51 Jupiters"
  - label: "Neighbour 18 arcsec away"
    value: "cannot be the source: Gaia separates the two"
---

The entry could not check two things, because it found no Gaia DR4 visit data for this star. The data exist, so we did both checks.

## Findings

**The dip is on this star.** TESS pixels are large, and a brighter star lies 18 arcseconds away. The entry separated the two with a model of the pixels. Gaia sees them apart directly. Gaia visited this star 103 times. Two visits fall inside a predicted dip:

| Hours from mid-dip | Fainter in G, ppt | In BP | In RP |
|---|---|---|---|
| +0.59 | 9.9 | 17 | 14 |
| +1.11 | 6.1 | no data | 5 |

The normal scatter in G is 1.7 ppt, in BP 10 and in RP 7. The second visit falls where the dip is ending, so a smaller value is expected. The mean, 8.0 ± 1.2 ppt, matches the 8.4 of the entry.

**A small star is unlikely.** The 51 Gaia spectra give K = -10.1 ± 3.8 km/s. A star of 0.08 Suns would give +11.9. The minus sign means movement against the transit clock, which no companion can cause. We take it as noise and count it as zero. The mass is then below 51 Jupiters (95%) and 80 Jupiters (99.7%). A planet and a lighter brown dwarf remain.

## How we did it

Gaia took a short spectrum at every visit. One spectrum of such a faint star is mostly noise, so its single velocities are of little use. We fitted all spectra of the star together on the transit clock, with line patterns from bright dwarfs. Only the swing K, the average speed and the line strength are free.

## Controls

- **Wrong clocks, brightness.** We tried 20,000 shifted clocks that avoid the real dip. In 16,557 of them two or more visits fall in the "dip". None is as deep as the real one.
- **Wrong clocks, spectra.** On 200 wrong clocks K scatters by 2.9 km/s.
- **Known planet hosts.** The same fit on 86 hosts of known giant planets gives K near zero for all. Their scatter is 0.97 of our final errors, and none is off by more than 3 errors.
- **Known small stars.** In our [report on the Ogiebo Survey](https://skydex.org/ogiebo-survey-giant-planets) the same code found all four published companions of 0.11 to 0.20 Suns, with K of 16 to 21 km/s.

## Limits

- **K is low by 2.7 errors.** That is unusual. We tested 23 stars, so one such value is not very surprising, but it means that we may underestimate the noise for this star. The value does not depend on the line pattern or on any single visit.
- One visit 1.9 hours before mid-dip, outside the dip, is 6 ppt too bright. So Gaia's G is not perfect either.
- A faint pair of eclipsing stars very close to this star would pass both tests.

## Next steps

- **Correct the entry:** "no Gaia DR4 epoch data" is not right.
- **Precise velocities.** At 13 Jupiters K is 1.9 km/s.
- All 28 candidates of this author that we tested are in the [report on TIC 325018789](https://skydex.org/tic-325018789-01).
