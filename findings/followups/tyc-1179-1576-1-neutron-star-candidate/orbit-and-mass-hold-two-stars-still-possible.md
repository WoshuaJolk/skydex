---
parent: tyc-1179-1576-1-neutron-star-candidate
id: orbit-and-mass-hold-two-stars-still-possible
title: "TYC 1179-1576-1 keeps its heavy companion, but two normal stars fit slightly better than a neutron star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The orbit and the mass hold: 1.46 suns if dark, with a parallax correction measured from 760 similar giants. A LAMOST speed from 2017 agrees. Two normal stars fit slightly better than a dark object, by only 1.5 sigma."
reproduce:
  command: cd findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/run.sh
      label: "Runs every test"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/tap.py
      label: "Helper: Gaia archive"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/rv.py
      label: "Helper: Gaia speeds"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/ep.py
      label: "Helper: file list of Gaia"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/quad.py
      label: "Helper"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/orbit.py
      label: "Helper: reads the Gaia passes"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/jf.py
      label: "Helper: orbit model"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/lit.py
      label: "Helper: companions that shine"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/pop.py
      label: "Fetches the orbits of 50,000 binaries"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/zp.py
      label: "Measures the parallax correction"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/zp.txt
      label: "Its output"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/two.py
      label: "Dark or shining companion, mass, planted orbits"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/two.txt
      label: "Its output"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/period.py
      label: "Fit at fixed periods"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/period.txt
      label: "Its output"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/pred.py
      label: "Speed predicted for the LAMOST dates"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/pred.txt
      label: "Its output"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/plate.py
      label: "LAMOST offset from stars on the same plate"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/plate.txt
      label: "Its output"
    - path: findings/followups/tyc-1179-1576-1-neutron-star-candidate/code/orbit-and-mass-hold-two-stars-still-possible/pts_tyc2.csv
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
        - [1800.0, 968.4]
        - [1900.0, 247.7]
        - [2000.0, 93.2]
        - [2100.0, 16.9]
        - [2150.0, 3.5]
        - [2200.0, 0.0]
        - [2250.0, 2.7]
        - [2300.0, 9.4]
        - [2400.0, 29.4]
        - [2500.0, 53.4]
        - [2700.0, 103.2]
        - [3000.0, 170.7]
        - [3500.0, 258.6]
evidence:
  - label: "Companion, if dark"
    value: "1.46 suns (95%: 1.33 to 1.58); entry 1.45"
  - label: "Period"
    value: "2,200 days; entry 2,209 +- 39"
  - label: "Parallax correction, measured"
    value: "0.049 +- 0.002 mas; Gaia table 0.064"
  - label: "Sky orbit / speed orbit"
    value: "0.94 +- 0.04; 1.00 if dark"
  - label: "Two normal stars against dark"
    value: "Chi2 -2.1"
  - label: "LAMOST 2017"
    value: "-5 +- 4 km/s; the orbit predicts -7"
---

## Findings

**The entry holds.** The orbit is real, and the unseen companion is heavier than the giant. We refitted the raw Gaia data and added two outside checks.

| Quantity | Entry | Our fit |
|---|---:|---:|
| Period | 2,209 +- 39 days | 2,200 days |
| Eccentricity | 0.393 | 0.39 |
| Companion, if dark | 1.45 suns | 1.46 suns (95% range 1.33 to 1.58) |
| Chance that it is above 1.38 suns | 72 to 88% | 88% |

**We measured the parallax correction.** The mass depends on it. Gaia's table lists 0.064 mas for this star. We measured the correction with other giants. If the companion is faint, the orbit on the sky and the orbit from the speeds must have the same size, and only the right correction makes them match. For 760 giants like this one we find **0.049 +- 0.002 mas**. We use 0.050. This raises the companion mass by 0.03 suns against Gaia's table.

**The companion may give some light.** With 0.050 mas, the sky orbit is 0.94 +- 0.04 of the speed orbit. A dark companion gives 1.00. So two normal stars fit a little better than a dark object:

| Companion | Chi2 against dark | Its mass (suns) |
|---|---:|---:|
| Two equal normal stars | -2.1 | 1.59 |
| Normal star + white dwarf of 0.6 suns | -1.3 | 1.54 |
| Dark | 0 | 1.46 |
| One normal star | +48 | - |

This is a 1.5 sigma effect, so it proves nothing. But it fits the entry's own remark that two dwarfs work as well as a dark companion. A neutron star is possible, not preferred.

**A speed from another telescope agrees.** LAMOST observed the star on 21 December 2017. After correction it gives -5 +- 4 km/s. Our orbit, which does not use it, predicts -7.

## How we did it

- We fitted one orbit to 33 raw passes and 25 raw speeds. Our filter keeps fewer passes than the entry's 40.
- For the giant we used 1.19 +- 0.10 suns, Gaia's value from the spectrum. Its model star has 4,722 K and the measured value is 4,736 K, so this one is sound. The entry uses 1.12.
- The light of normal stars comes from the Pecaut & Mamajek table.
- For the parallax correction, we took 50,000 Gaia orbits that have both a sky orbit and a speed orbit, and kept giants with companions below 0.7 suns.
- LAMOST speeds have an offset. We compared 1,308 stars of the same plate with Gaia. LAMOST reads 4.1 to 4.4 km/s too low, with a scatter of about 4.

## Controls

- **Period.** It is longer than the time Gaia watched the star (1,848 days for the passes), so we tested other periods. At 2,100 days the fit is worse by 17, at 2,300 by 9, at 2,500 by 53. The mass only moves from 1.41 to 1.50 suns between 2,100 and 2,300 days. The plot shows this.
- **Other corrections.** With no correction the companion has 1.56 suns, with Gaia's table value 1.43. Slices of giants in colour, distance and period give 0.041 to 0.053 mas.
- **A heavier giant.** Gaia's colours give 1.40 suns for the giant. The companion then has 1.57 suns and is still heavier.
- **Planted orbits.** With a dark companion planted, two normal stars usually cost between -1.1 and +2.7. With two normal stars planted, -4.7 to +0.1. The real value is -2.1. That leans towards two stars, but both ranges are close.

## Limits

- One star in a group of candidates can show a 1.5 sigma effect by chance.
- We did not check the second LAMOST speed of the entry (2022). It is not in the public table that we used.
- The list of binaries was cut at 50,000 rows by the archive, and some of the brightness requests timed out.
- We used average dwarfs for the light. We did not test unequal pairs.

## Next steps

- Look for a second set of lines in a good spectrum. Two stars of about 0.8 suns would give about 3% of the light.
- More precise speeds help most: the size ratio is known to 0.04, and 0.02 would separate dark from two stars.
- The entry could use 0.050 mas for the correction. The mass then changes by only 0.03 suns.
