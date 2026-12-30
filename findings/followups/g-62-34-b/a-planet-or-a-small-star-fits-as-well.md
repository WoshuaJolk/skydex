---
parent: g-62-34-b
id: a-planet-or-a-small-star-fits-as-well
title: "The companion of G 62-34 is real, but a planet or a small star fits as well as a brown dwarf"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "In the own likelihood of the entry, 5 to 100 Jupiters fit, not only 13.7 to 54. One of its 20 speeds is wrong by 57 m/s. A position from 2000 supports the pull on the star, but the mass stays open."
reproduce:
  command: cd findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/run.sh
      label: "Runs every test"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/lst.py
      label: "Lists the public spectra"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/lst.txt
      label: "Its output"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/orbit.py
      label: "Helper: solves the orbit equation"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/rvs.py
      label: "Speeds from the HARPS spectra"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/rvs.txt
      label: "Its output"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/rvs.json
      label: "Our speeds"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/cmp.py
      label: "Our speeds against the entry"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/cmp.txt
      label: "Its output"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/ucac.py
      label: "Position in 2000 and its neighbour test"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/ucac.txt
      label: "Its output"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/ucac.json
      label: "The position"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/g62.py
      label: "Likelihood of the entry, fit at each period"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/g62_all_cf_n.txt
      label: "Output, as the entry"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/g62_drop_cf_n.txt
      label: "Output, bad speed out"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/g62_drop_cf_u.txt
      label: "Output, bad speed out, position in"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/g62_own_cf_n.txt
      label: "Output, our speeds"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/g62_own_cf_u.txt
      label: "Output, our speeds, position in"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/mass.py
      label: "Fit at each mass"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/mass_all_cf_n.txt
      label: "Output, as the entry"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/mass_drop_cf_n.txt
      label: "Output, bad speed out"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/mass_drop_cf_u.txt
      label: "Output, bad speed out, position in"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/mass_own_cf_n.txt
      label: "Output, our speeds"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/mass_own_cf_u.txt
      label: "Output, our speeds, position in"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/fin.py
      label: "Check with the program of the entry, and forecasts"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/fin.txt
      label: "Its output"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/pts.py
      label: "Points of the plot"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/p_entry.csv
      label: "Curve, as the entry"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/p_drop.csv
      label: "Curve, bad speed out"
    - path: findings/followups/g-62-34-b/code/a-planet-or-a-small-star-fits-as-well/p_own.csv
      label: "Curve, our speeds"
  data_inputs: "20 public HARPS spectra of G 62-34 (ESO archive); Gaia visits, speeds and program of the entry; UCAC5 and Gaia DR3 (VizieR)"
plot:
  mode: scatter
  x_label: "Mass of the companion (Jupiters)"
  y_label: "Worse than the best fit (2 ln L)"
  series:
    - label: "As the entry, e up to 0.45"
      color: "#2855A7"
      style: line
      points:
        - [3.0, 10.14]
        - [4.0, 4.87]
        - [5.0, 3.89]
        - [6.0, 3.42]
        - [8.0, 0.89]
        - [10.0, 0.0]
        - [13.0, 0.09]
        - [16.0, 0.36]
        - [20.0, 0.63]
        - [25.0, 0.84]
        - [30.0, 0.97]
        - [40.0, 1.16]
        - [55.0, 1.45]
        - [75.0, 2.16]
        - [100.0, 3.39]
        - [130.0, 4.45]
    - label: "Bad speed out, 2000 position in, e up to 0.45"
      color: "#C2410C"
      style: line
      points:
        - [3.0, 11.49]
        - [4.0, 5.47]
        - [5.0, 3.43]
        - [6.0, 2.65]
        - [8.0, 3.52]
        - [10.0, 3.15]
        - [13.0, 3.02]
        - [16.0, 3.05]
        - [20.0, 3.0]
        - [25.0, 2.74]
        - [30.0, 0.8]
        - [40.0, 0.41]
        - [55.0, 0.16]
        - [75.0, 0.0]
        - [100.0, 0.4]
        - [130.0, 1.87]
    - label: "Our speeds, 2000 position in, e up to 0.95"
      color: "#2E7D32"
      style: line
      points:
        - [3.0, 9.53]
        - [4.0, 6.83]
        - [5.0, 3.72]
        - [6.0, 1.98]
        - [8.0, 1.44]
        - [10.0, 0.91]
        - [13.0, 0.64]
        - [16.0, 1.74]
        - [20.0, 2.09]
        - [25.0, 2.22]
        - [30.0, 1.26]
        - [40.0, 0.36]
        - [55.0, 0.0]
        - [75.0, 0.03]
        - [100.0, 1.35]
        - [130.0, 1.25]
    - label: "Limit of the 95% range"
      color: "#7C7C7C"
      style: line
      points:
        - [2, 4]
        - [130, 4]
evidence:
  - label: "Mass range in the setup of the entry"
    value: "5 to 100 Jupiters; entry 13.7 to 54"
  - label: "BIC gain in the program of the entry"
    value: "174.5 at 10 Jupiters; 173.9 for its 19.2-Jupiter orbit"
  - label: "Speed of 25 February 2011"
    value: "−1.8 ± 2.6 m/s; entry +55.4"
  - label: "Extra noise in the speeds"
    value: "about 2 m/s without this point; 10 with it"
  - label: "UCAC5 position, May 2000"
    value: "about 18 mas off the straight path in both directions"
  - label: "Test on 114 neighbours"
    value: "scatter about 10 mas"
  - label: "Mass with the bad speed out and the 2000 position in"
    value: "5 to at least 130 Jupiters"
---

## Findings

**Something heavy does pull on this star. But the data do not show that it is a brown dwarf.** The entry says that the whole 95% range of the mass, 13.7 to 54 Jupiters, lies among brown dwarfs. We find that anything from about 5 to at least 100 Jupiters fits. That includes planets, brown dwarfs and small stars.

**1. The entry's own numbers allow a planet.** We rebuilt its likelihood. Our copy gives the same value for its best orbit (−28.67 in −2 ln L). Then we searched at each fixed mass with many more starting points. We kept its data, its colour term and its limit on the shape (e = 0.45). Its rule for the 95% range is 4 or less.

| Mass (Jupiters) | Period (years) | Worse than the best | BIC gain, from the entry's own program |
|---|---|---|---|
| 5 | 13 | 3.9 | 170.6 |
| 8 | 18 | 0.9 | 173.6 |
| **10** | 21 | **0.0** | **174.5** |
| 19.2 (entry) | 40 | 0.6 | 173.9 |
| 75 | 198 | 2.2 | 172.4 |
| 100 | 269 | 3.4 | 171.1 |

So a 10-Jupiter orbit fits a little better than the published one. The search of the entry missed these orbits. At 16 years, for example, it found a fit that is 5.3 worse than its best. We find one that is only 1.3 worse, with 7.9 Jupiters.

**2. One of the 20 speeds is wrong.** On 25 February 2011 the entry has +55.4 m/s, from the RVBank table. One day earlier it has +6.6. We measured the same public HARPS spectrum and get −1.8 ± 2.6 m/s, in line with its neighbours. The other 19 speeds agree with ours, typically to 3 m/s. This one point raises the extra noise in the fit from about 2 to 10 m/s, so the good speeds lose most of their weight.

**3. There is a long-term anchor after all.** The entry says that no old position is available, because the star is not in Hipparcos. But UCAC5 measured it in May 2000. We compared 114 neighbour stars with Gaia: UCAC5 places them to about 10 mas. Our star was then about 18 mas away from its straight Gaia path, in both directions. A steady pull of the size that Gaia sees would give about 24. So the pull is real, and it has acted since 2000.

**4. The mass stays open even with better data.** We took out the bad speed and added the position of 2000.

| Data | Shape limit | Masses within 4 of the best (Jupiters) |
|---|---|---|
| As the entry | 0.45 | 5 to 100 |
| Bad speed out | 0.45 | 8 to 100 |
| Bad speed out, 2000 position in | 0.45 | 5 to 130 |
| Bad speed out, 2000 position in | 0.95 | 5 to 130 |
| Our speeds, 2000 position in | 0.45 | 5 to 130 |
| Our speeds, 2000 position in | 0.95 | 5 to 130 |

We tried masses from 2 to 130 Jupiters in 17 steps, so 130 is the end of our list and not a limit. Masses of 3 Jupiters or less never fit. In row 4 of the table, 13 Jupiters is just outside (4.3), with fitting masses on both sides.

## Why is the mass so open?

Gaia saw 5.5 years and HARPS 5 years of a much longer orbit. They see the star turn, but not come back. A light companion on a short orbit and a heavy one on a long orbit then look alike. The tilt of the orbit is open too: it can be seen almost from the side or almost from above.

## About the "node test"

The entry quotes +245 as a sign that Gaia and the speeds agree. The direction of the orbit on the sky is free in the fit, so this test only measures how strong the Gaia signal is. All the masses that we tested with its program, from 5 to 100 Jupiters, score 242 to 245. We showed the same problem with reversed speeds in our [report on HD 119638 b](https://skydex.org/hd-119638-b).

## How we did it

**Speeds.** Each piece of a HARPS spectrum was compared with a mean spectrum that does not contain the same exposure.

**Position in 2000.** We went back from the UCAC5 motion to the UCAC position itself. We removed the parallax shift (16 and 15 mas) and the small offset of the neighbours (5 mas). In the fit we used the larger error of the catalogue, 18 to 19 mas.

**Fits.** At each mass, all other numbers were free: period from 5 to 1000 years, shape, direction, tilt and both noise levels.

## Limits

- We treat the companion as dark. A small star would add a little light and change the mass scale.
- Some orbits may still be missed. That could only make the range wider.
- The mass of the star (0.41 Suns) comes from its type, as in the entry.
- The range depends on the rule "4 or less", which is the rule of the entry.

## Next steps

- **One new speed.** Between 2013 and 2027 the light orbits (5 to 8 Jupiters) mostly predict a rise of 30 to 150 m/s. Orbits of 40 Jupiters or more predict a fall of 160 m/s or more. HARPS changed its fibres in 2015, so its new zero point needs a check.
- **One sharp image.** In most of our orbits the companion is now 0.2 to 0.9 arcsec away. A small star would show easily.
