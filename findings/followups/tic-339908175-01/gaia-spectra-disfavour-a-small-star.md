---
parent: tic-339908175-01
id: gaia-spectra-disfavour-a-small-star
title: "TIC 339908175.01: Gaia spectra say the companion is probably not a star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "All 53 Gaia spectra of the star, fitted together on the transit clock, show no swing: K = -2 +- 4 km/s. A 0.08-Sun star would give 9. The companion is below 69 Jupiter masses (95%). The entry could only say below 0.38 Suns."
reproduce:
  command: cd findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star && bash fetchall.sh; python3 templ.py; python3 joint.py; python3 ctl.py; python3 limit.py; python3 acf.py; python3 lc.py; python3 loss.py; python3 pair.py
  files:
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/fetchall.sh
      label: "Gaia visit tables and spectra, TESS cutouts"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/ids.txt
      label: "Gaia numbers of all stars used"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/get.sh
      label: "Gaia visit spectra"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/rv.py
      label: "Gaia visit times and velocities"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/ep.py
      label: "Gaia visit brightness"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/quad.py
      label: "Helper"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/kep2.py
      label: "Velocity shape of an orbit"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/nea.csv
      label: "23 hot-Jupiter hosts (NASA Exoplanet Archive)"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/templ.py
      label: "Line patterns from five bright dwarfs"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/pat.txt
      label: "The five patterns"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/joint.py
      label: "Fit of all visit spectra at once"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/ctl.py
      label: "The same fit on 27 stars with known answers"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/ctl.txt
      label: "Its output"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/limit.py
      label: "Mass limits, oval orbits, random clocks"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/limit.txt
      label: "Its output"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/limit_bias.txt
      label: "The same with a 1 km/s bias"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/acf.py
      label: "Noise shared between neighbouring points"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/acf.txt
      label: "Its output"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/bary.py
      label: "Light-travel correction for the star"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/lc.py
      label: "TESS dips in one sector"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/lc.txt
      label: "Its output"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/loss.py
      label: "Light lost in the dip"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/loss.txt
      label: "Its output"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/pair.py
      label: "The two Gaia visits of December 2014"
    - path: findings/followups/tic-339908175-01/code/gaia-spectra-disfavour-a-small-star/pair.txt
      label: "Its output"
  data_inputs: "Gaia DR4 visit spectra and visit photometry; NASA Exoplanet Archive; Zhou et al. 2014 (MNRAS 437, 2831); TESScut"
plot:
  mode: scatter
  x_label: "Mass of the companion (Jupiter masses)"
  y_label: "Likelihood compared with the best"
  series:
    - label: "TIC 339908175"
      color: "#7bd88f"
      style: line
      points:
        - [0.0, 1.0]
        - [4.2, 0.9121]
        - [8.4, 0.8356]
        - [12.6, 0.7566]
        - [16.8, 0.6785]
        - [21.0, 0.6037]
        - [25.1, 0.5326]
        - [29.3, 0.466]
        - [33.5, 0.4042]
        - [37.7, 0.348]
        - [41.9, 0.2971]
        - [46.1, 0.2518]
        - [50.3, 0.2117]
        - [54.5, 0.1766]
        - [58.7, 0.1463]
        - [62.9, 0.1203]
        - [67.0, 0.0982]
        - [71.2, 0.0797]
        - [75.4, 0.0643]
        - [79.6, 0.0517]
        - [83.8, 0.0413]
        - [88.0, 0.0329]
        - [92.2, 0.0261]
        - [96.4, 0.0206]
        - [100.6, 0.0163]
        - [104.8, 0.0128]
        - [108.9, 0.01]
        - [113.1, 0.0078]
        - [117.3, 0.0061]
        - [121.5, 0.0048]
        - [125.7, 0.0037]
        - [129.9, 0.0029]
        - [134.1, 0.0022]
        - [138.3, 0.0017]
        - [142.5, 0.0013]
        - [146.7, 0.001]
        - [150.9, 0.0008]
        - [155.0, 0.0006]
        - [159.2, 0.0005]
        - [163.4, 0.0004]
        - [167.6, 0.0003]
        - [171.8, 0.0002]
        - [176.0, 0.0002]
        - [180.2, 0.0001]
        - [184.4, 0.0001]
        - [188.6, 0.0001]
        - [192.8, 0.0001]
        - [196.9, 0.0]
        - [201.1, 0.0]
        - [205.3, 0.0]
        - [209.5, 0.0]
        - [213.7, 0.0]
        - [217.9, 0.0]
        - [222.1, 0.0]
        - [226.3, 0.0]
        - [230.5, 0.0]
        - [234.7, 0.0]
        - [238.8, 0.0]
        - [243.0, 0.0]
        - [247.2, 0.0]
        - [251.4, 0.0]
evidence:
  - label: "Swing of the star, K"
    value: "-2.3 +- 4.1 km/s"
  - label: "Expected for a 0.08-Sun star"
    value: "9.2 km/s"
  - label: "Companion mass, 95% limit"
    value: "69 Jupiters (0.066 Suns)"
  - label: "Companion mass, 99.7% limit"
    value: "117 Jupiters (0.112 Suns); entry: 0.38 Suns"
  - label: "Chance that it is a star (0.08 Suns or more)"
    value: "about 2.3%"
  - label: "Controls"
    value: "4 of 4 small stars found; 23 planet hosts near zero"
---

The entry found a dip the size of Jupiter every 6.17 days. Its leading non-planet explanation is a very small star or a brown dwarf. It said that only velocities can decide. We found a useful answer in Gaia DR4.

## Findings

| | This work | Entry |
|---|---|---|
| Swing of the star, K | -2.3 ± 4.1 km/s | |
| K for a star of 0.08 Suns | 9.2 km/s | |
| K for a star of 0.1 Suns | 11.4 km/s | |
| Mass limit | 69 Jupiters (95%), 117 Jupiters (99.7%) | 0.38 Suns (about 400 Jupiters) |
| Chance of a star (0.08 Suns or more) | about 2.3% | |

**Probably not a star.** The star does not swing on the transit clock. A planet and a brown dwarf below about 70 Jupiters both remain possible.

**Gaia saw the dips.** Three Gaia visits fall well inside a dip. All three are fainter by 13 to 18 parts per thousand (ppt), in G, BP and RP alike. This confirms the entry, and it shows that the clock is right in the years when Gaia took the spectra.

**TESS sector 104** shows four dips, 2 ± 4 minutes from the entry's clock. The depth is 17.5 ± 1.8 ppt, against 17.7 in the entry.

## How we did it

Gaia took a short spectrum at every visit. For a star this faint, one spectrum is almost pure noise, and the single-visit velocities scatter by hundreds of km/s. They are useless one by one.

So we fitted all spectra of a star together. The transit clock says when the star should move towards us and when away. Only the size of that swing, K, the average speed and the line strength are free. The line pattern comes from five bright quiet dwarfs that Gaia also observed. The star's lines then stand out clearly (chi2 gain of 655 for this star).

The limits allow oval orbits up to an eccentricity of 0.4. For the star we took 0.93 solar masses, from Gaia's temperature of 5370 K. Every companion mass from 0 to 0.4 Suns counted as equally likely beforehand.

The same test on two similar entries is in the report on TIC 55093314.01: that companion is most likely not a star either, and TIC 405406938.01 stays undecided.

## Controls

| Test on real stars | Known K | Result |
|---|---|---|
| HATS551-019 (0.17 Suns companion) | 18.4 km/s | 18.9 ± 0.7 |
| HATS553-001 (0.20 Suns) | 20.9 | 21.3 ± 1.1 |
| HATS551-021 (0.13 Suns) | 16.3 | 13.9 ± 1.4 |
| HATS550-016 (0.11 Suns) | 17.7 | 20.5 ± 3.7 |
| 23 hot-Jupiter hosts, G 13.9 to 14.8 | about 0.1 | -24 to +6, all but one within 9 |

- **Our raw errors are too small.** The 23 planet hosts scatter 1.5 times more than the raw errors say. Neighbouring points in the spectra share noise, which explains most of it (a factor 1.3 to 1.4). We multiplied the errors of the three candidates by 1.5 in every limit. The errors in the table above are raw.
- **The worst control** is NGTS-26, at -24 ± 9 (raw). It has the weakest signal of all.
- **Brightness.** The four small-star systems are brighter than our candidates (G 12.0 to 13.5 against 14.5), so they test the method, not the noise. The planet hosts test the noise.
- **Bias.** The planet hosts average -0.6 ± 0.7 km/s. If we correct for a bias of -1 km/s, the chance of a star rises from 2.3% to 3.0%.
- **Random clocks.** With 300 wrong clocks on the same spectra, K scatters by 3.3 km/s around zero.
- **Line pattern.** All five patterns give the same K within 1.6 km/s.

## Limits

- This test works for a companion that circles the bright star we see. A faint eclipsing pair hidden in the same point of light would also give no swing. The equal depth in all three Gaia colours speaks against a pair of another colour.
- It cannot tell a planet from a light brown dwarf. A 13-Jupiter object gives only about 1.5 km/s.
- Each half of the visits alone gives K near zero too (-4 ± 8 and -1 ± 5), but the limit needs all of them.
- A star of exactly 0.08 Suns is disfavoured, not excluded. The rescaled chi2 is worse by 5 to 6.

## Next steps

- **Two precise velocities** a quarter orbit before and after a transit. An error of 0.3 km/s is enough to separate a planet from a brown dwarf.
