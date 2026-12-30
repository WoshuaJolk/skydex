---
parent: gaia-dr4-3128293958949443328
id: two-dwarfs-can-still-hide
title: "Two dwarfs can still hide in this 301-day orbit, now with a measured parallax correction"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The entry holds. We measured the parallax correction from other binaries (0.050 mas) and refitted the raw data. A dark companion of 1.55 suns and two ordinary dwarfs both still fit. The lighter of the two masses used for the visible star is wrong."
reproduce:
  command: cd findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/run.sh
      label: "Runs every test"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/quad.py
      label: "Helper"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/lit.py
      label: "Helper: companions that shine"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/pop.py
      label: "Fetches the orbits of 50,000 binaries"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/zp.py
      label: "Measures the parallax correction"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/zp.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/two.py
      label: "Dark or shining companion, mass, planted orbits"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/two.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/period.py
      label: "Fit at fixed periods"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/period.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/pred.py
      label: "Speed predicted for the LAMOST dates"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/pred.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/plate.py
      label: "LAMOST offset from stars on the same plate"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/plate.txt
      label: "Its output"
    - path: findings/followups/gaia-dr4-3128293958949443328/code/two-dwarfs-can-still-hide/pts_ben.csv
      label: "Points of the plot"
  data_inputs: "Gaia DR4 epoch astrometry, epoch speeds, source and orbit tables; LAMOST DR7 (VizieR V/156); Pecaut & Mamajek dwarf table"
plot:
  mode: scatter
  x_label: "Period (days)"
  y_label: "Chi2 above the best fit"
  series:
    - label: "Best fit at each period"
      color: "#2855A7"
      style: line
      points:
        - [60.0, 1614.6]
        - [100.0, 1738.7]
        - [150.0, 1421.1]
        - [182.6, 1713.3]
        - [200.0, 1603.0]
        - [240.0, 1568.9]
        - [270.0, 1377.2]
        - [290.0, 319.1]
        - [296.0, 74.1]
        - [299.0, 16.8]
        - [301.4, 0.0]
        - [304.0, 22.4]
        - [307.0, 102.2]
        - [313.0, 372.7]
        - [340.0, 1402.0]
        - [365.2, 1364.4]
        - [450.0, 1499.3]
        - [600.0, 1337.7]
        - [900.0, 1632.3]
        - [1500.0, 1581.9]
evidence:
  - label: "Parallax correction, measured"
    value: "0.050 mas; Gaia table 0.068"
  - label: "Two equal dwarfs against dark"
    value: "Chi2 +3.2: not ruled out"
  - label: "One normal star against dark"
    value: "Chi2 +94: ruled out"
  - label: "Companion, if dark"
    value: "1.55 suns (95%: 1.37 to 1.73)"
  - label: "Visible star"
    value: "1.71 suns; the 1.45 belongs to a model of 8,746 K, measured 5,203 K"
  - label: "LAMOST 2012"
    value: "0 +- 11 km/s; the orbit predicts 7"
---

## Findings

**The entry holds.** Two ordinary dwarfs can still hide in this 301-day orbit, and so can a dark companion. We refitted the raw Gaia data and tested the point that the entry calls most important: the parallax correction.

**We measured the parallax correction.** The entry used Gaia's table value (0.068 mas) and also tried zero. We measured it from other binaries. If the companion is faint, the orbit on the sky and the orbit from the speeds must have the same size, and only the right correction makes them match.

| Stars used | Number | Correction (mas) |
|---|---:|---:|
| Like this star: G 13 to 14.3, colour 1.4 to 1.9 | 72 | 0.054 +- 0.007 |
| Behind a lot of dust, G 12 to 14.5 | 1,017 | 0.049 +- 0.001 |
| G 13 to 13.4 | 153 | 0.046 +- 0.005 |

We use 0.050 mas. That lies between the two values of the entry, but closer to the table.

**With this value, the data do not choose.** The visible star has 1.71 suns here.

| Companion | Chi2 against dark | Its mass (suns) |
|---|---:|---:|
| Dark | 0 | 1.54 |
| Three equal normal stars | -0.2 | 1.57 |
| Normal star + white dwarf of 0.8 suns | +0.1 | 1.59 |
| Two equal normal stars | +3.2 | 1.57 |
| One normal star | +94 | - |

- Two equal dwarfs fit slightly worse than a dark object, but +3.2 is not enough to drop them.
- One normal star is ruled out, as the entry says.
- If the companion is dark, it has 1.55 suns (95% range 1.37 to 1.73).

**One of the two masses for the visible star should go.** The entry uses 1.71 and 1.45 suns. Gaia's 1.45 belongs to a model star of 8,746 K. The entry's own temperature is 5,203 K. The 1.71 belongs to a model of 5,100 K, which fits.

**The orbit is unique.** Every other period we tried between 60 and 1,500 days is worse by more than 300 in chi2, apart from those within 12 days of 301. The plot shows this.

**An old spectrum agrees, but weakly.** The entry used no speeds from other telescopes. LAMOST observed the star on 13 January 2012, 6.6 orbits before the middle of the Gaia data. The corrected speed is 0 +- 11 km/s. The orbit predicts 7.

## How we did it

- We fitted one orbit to 100 raw passes and 48 raw speeds. We used all valid speeds. The entry used the 36 that Gaia selected.
- The light of normal stars comes from the Pecaut & Mamajek table.
- For the parallax correction, we took 50,000 Gaia orbits that have both a sky orbit and a speed orbit, and kept evolved stars with companions below 0.8 suns.
- LAMOST speeds have an offset. We compared 2,096 stars of the same plate with Gaia. For 164 spectra with similar light, LAMOST reads 9.3 km/s too low, with a scatter of 11.5.

## Controls

- **Planted orbits.** With a dark companion planted, two dwarfs cost +4.5 (usual range 1.7 to 8.6). With two dwarfs planted, they cost -0.4 (-4.3 to +2.2). The real value of +3.2 is normal for a dark companion and a bit high for two dwarfs.
- **Other corrections.** Two dwarfs cost +7.2 with no correction and +1.9 with Gaia's table value.
- **Size ratio.** The sky orbit is 0.96 +- 0.08 of the speed orbit. A dark companion gives 1.00, two dwarfs about 0.90.

## Limits

- The 48 speeds scatter more than their errors: we had to add 2.6 km/s. The entry's selected speeds need less.
- The list of binaries was cut at 50,000 rows by the archive, and some of the brightness requests timed out. The groups above are smaller for that reason.
- Only 14 stars of similar brightness have a period of 150 to 600 days, so we could not test the correction for periods like this one.
- The old LAMOST spectrum is faint. A star at a constant speed would also pass.
- We did not repeat the entry's fit to the six colours.

## Next steps

- To tell two dwarfs from a dark object by size alone, the ratio must be known to about 0.03. It is 0.08 now, and the speeds are the weak part. A few speeds with an error of 0.5 km/s would help most.
- An infrared spectrum, as the entry proposes, is still the direct test.
