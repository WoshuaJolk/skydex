---
parent: tic-55093314-01
id: gaia-spectra-rule-out-a-small-star
title: "TIC 55093314.01: Gaia spectra say the companion is most likely not a star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "All 43 Gaia spectra of the star, fitted together on the transit clock, show no swing: K = -3 +- 4 km/s. A 0.08-Sun star would give 10. The companion is below 60 Jupiter masses (95%), so a planet or a brown dwarf. The entry could only say below 0.145 Suns."
reproduce:
  command: cd findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star && bash fetchall.sh; python3 templ.py; python3 joint.py; python3 ctl.py; python3 limit.py; python3 acf.py; python3 lc.py; python3 loss.py; python3 pair.py
  files:
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/fetchall.sh
      label: "Gaia visit tables and spectra, TESS cutouts"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/ids.txt
      label: "Gaia numbers of all stars used"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/get.sh
      label: "Gaia visit spectra"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/rv.py
      label: "Gaia visit times and velocities"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/ep.py
      label: "Gaia visit brightness"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/quad.py
      label: "Helper"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/kep2.py
      label: "Velocity shape of an orbit"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/nea.csv
      label: "23 hot-Jupiter hosts (NASA Exoplanet Archive)"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/templ.py
      label: "Line patterns from five bright dwarfs"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/pat.txt
      label: "The five patterns"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/joint.py
      label: "Fit of all visit spectra at once"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/ctl.py
      label: "The same fit on 27 stars with known answers"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/ctl.txt
      label: "Its output"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/limit.py
      label: "Mass limits, oval orbits, random clocks"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/limit.txt
      label: "Its output"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/limit_bias.txt
      label: "The same with a 1 km/s bias"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/acf.py
      label: "Noise shared between neighbouring points"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/acf.txt
      label: "Its output"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/bary.py
      label: "Light-travel correction for the star"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/lc.py
      label: "TESS dips in one sector"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/lc.txt
      label: "Its output"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/loss.py
      label: "Light lost in the dip"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/loss.txt
      label: "Its output"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/pair.py
      label: "The two Gaia visits of December 2014"
    - path: findings/followups/tic-55093314-01/code/gaia-spectra-rule-out-a-small-star/pair.txt
      label: "Its output"
  data_inputs: "Gaia DR4 visit spectra and visit photometry; NASA Exoplanet Archive; Zhou et al. 2014 (MNRAS 437, 2831); TESScut"
plot:
  mode: scatter
  x_label: "Mass of the companion (Jupiter masses)"
  y_label: "Likelihood compared with the best"
  series:
    - label: "TIC 55093314"
      color: "#3aa0ff"
      style: line
      points:
        - [0.0, 1.0]
        - [4.2, 0.8937]
        - [8.4, 0.7991]
        - [12.6, 0.7028]
        - [16.8, 0.611]
        - [21.0, 0.5248]
        - [25.1, 0.4457]
        - [29.3, 0.3744]
        - [33.5, 0.3112]
        - [37.7, 0.2559]
        - [41.9, 0.2085]
        - [46.1, 0.1683]
        - [50.3, 0.1348]
        - [54.5, 0.1072]
        - [58.7, 0.0848]
        - [62.9, 0.0667]
        - [67.0, 0.0522]
        - [71.2, 0.0408]
        - [75.4, 0.0318]
        - [79.6, 0.0247]
        - [83.8, 0.0192]
        - [88.0, 0.015]
        - [92.2, 0.0117]
        - [96.4, 0.0092]
        - [100.6, 0.0072]
        - [104.8, 0.0057]
        - [108.9, 0.0045]
        - [113.1, 0.0035]
        - [117.3, 0.0028]
        - [121.5, 0.0022]
        - [125.7, 0.0018]
        - [129.9, 0.0014]
        - [134.1, 0.0011]
        - [138.3, 0.0009]
        - [142.5, 0.0007]
        - [146.7, 0.0006]
        - [150.9, 0.0005]
        - [155.0, 0.0004]
        - [159.2, 0.0003]
        - [163.4, 0.0003]
        - [167.6, 0.0002]
        - [171.8, 0.0002]
        - [176.0, 0.0001]
        - [180.2, 0.0001]
        - [184.4, 0.0001]
        - [188.6, 0.0001]
        - [192.8, 0.0001]
        - [196.9, 0.0001]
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
    - label: "TIC 405406938"
      color: "#ff9f43"
      style: line
      points:
        - [0.0, 0.5308]
        - [4.2, 0.57]
        - [8.4, 0.6122]
        - [12.6, 0.6534]
        - [16.8, 0.6947]
        - [21.0, 0.7346]
        - [25.1, 0.7735]
        - [29.3, 0.8105]
        - [33.5, 0.8452]
        - [37.7, 0.8772]
        - [41.9, 0.9061]
        - [46.1, 0.9317]
        - [50.3, 0.9533]
        - [54.5, 0.9712]
        - [58.7, 0.9848]
        - [62.9, 0.9939]
        - [67.0, 0.999]
        - [71.2, 0.9998]
        - [75.4, 0.9961]
        - [79.6, 0.9887]
        - [83.8, 0.9773]
        - [88.0, 0.9624]
        - [92.2, 0.9441]
        - [96.4, 0.9231]
        - [100.6, 0.8997]
        - [104.8, 0.8738]
        - [108.9, 0.8459]
        - [113.1, 0.817]
        - [117.3, 0.7869]
        - [121.5, 0.7558]
        - [125.7, 0.7243]
        - [129.9, 0.6926]
        - [134.1, 0.6611]
        - [138.3, 0.6295]
        - [142.5, 0.5987]
        - [146.7, 0.5682]
        - [150.9, 0.5387]
        - [155.0, 0.5098]
        - [159.2, 0.4819]
        - [163.4, 0.455]
        - [167.6, 0.429]
        - [171.8, 0.4042]
        - [176.0, 0.3802]
        - [180.2, 0.3574]
        - [184.4, 0.3356]
        - [188.6, 0.3148]
        - [192.8, 0.2949]
        - [196.9, 0.2761]
        - [201.1, 0.2582]
        - [205.3, 0.2412]
        - [209.5, 0.2251]
        - [213.7, 0.2098]
        - [217.9, 0.1953]
        - [222.1, 0.1816]
        - [226.3, 0.1687]
        - [230.5, 0.1566]
        - [234.7, 0.1451]
        - [238.8, 0.1343]
        - [243.0, 0.1241]
        - [247.2, 0.1145]
        - [251.4, 0.1056]
evidence:
  - label: "Swing of the star, K"
    value: "-3.4 +- 4.2 km/s"
  - label: "Expected for a 0.08-Sun star"
    value: "10.1 km/s"
  - label: "Companion mass, 95% limit"
    value: "60 Jupiters (0.057 Suns)"
  - label: "Companion mass, 99.7% limit"
    value: "109 Jupiters (0.104 Suns); entry: 0.145 Suns"
  - label: "Chance that it is a star (0.08 Suns or more)"
    value: "about 1.3%"
  - label: "Controls"
    value: "4 of 4 small stars found; 23 planet hosts near zero"
---

The entry found a dip the size of Jupiter every 6.76 days. It could not tell a planet from a brown dwarf or a very small star, because all three have about the same size. It said that only velocities can decide. Gaia DR4 has them, hidden in the noise.

## Findings

| | TIC 55093314 | TIC 339908175 | TIC 405406938 |
|---|---|---|---|
| Gaia spectra | 43 | 53 | 29 |
| Swing K | -3.4 ± 4.2 km/s | -2.3 ± 4.1 | 9.5 ± 7.9 |
| K for a star of 0.08 Suns | 10.1 | 9.2 | 10.6 |
| Mass limit, 95% | 60 Jupiters | 69 | 227 |
| Mass limit, 99.7% | 109 Jupiters | 117 | 340 |
| Chance of a star (0.08 Suns or more) | 1.3% | 2.3% | 55% |

**TIC 55093314: most likely not a star.** The star does not swing. A companion at the lower edge of real stars (0.08 Suns, 84 Jupiters) would swing it by 10 km/s. This removes most of the entry's leading non-planet explanation. A planet is still not proven: a brown dwarf below 60 Jupiters fits.

**TIC 339908175,** a similar entry by the same author, gives nearly the same answer. It has its own report.

**TIC 405406938: undecided.** It has fewer spectra and the error is twice as large. The result fits a planet, a brown dwarf and a small star equally well.

**The dips are on time.** In TESS sector 100 we see four dips, 2.5 ± 1.5 minutes from the entry's clock. The light lost is 25.0 ± 1.3 parts per thousand (ppt) of the star's own light. The entry has 26.3.

**Note on the name.** Gaia DR4 gives this star a new number, 3757675687659638656. The DR3 number in the entry finds nothing in DR4.

## How we did it

Gaia took a short spectrum at every visit. For a star this faint, one spectrum is almost pure noise, and the single-visit velocities scatter by hundreds of km/s. They are useless one by one.

So we fitted all spectra of a star together. The transit clock says when the star should move towards us and when away. Only the size of that swing, K, the average speed and the line strength are free. The line pattern comes from five bright quiet dwarfs that Gaia also observed. The star's lines then stand out clearly (chi2 gain of 491 for this star).

The limits allow oval orbits up to an eccentricity of 0.4. For the star we took 0.76 solar masses, from Gaia's temperature of 4850 K. Every companion mass from 0 to 0.4 Suns counted as equally likely beforehand.

## The odd Gaia visit of 2014

The entry reports a pair of Gaia visits inside a dip on 14 December 2014 that shows only half the depth. We looked at the two visits one by one. The full dip is 26 ppt:

| Hours from mid-dip | G | BP | RP |
|---|---|---|---|
| -0.87 | 10 | 36 | 19 |
| +0.90 | 4 | 3 | 7 |

In the first visit, BP and RP show a full dip. In the second visit nothing shows a dip. Both visits should be inside it. So the puzzle sits mostly in the second visit, plus a low G value in the first.

An early dip in 2014 could explain the second visit, but not the low G in the first. The star is spotted and its G brightness scatters by 6 ppt from visit to visit, and one other pair of visits 1.8 hours apart differs by 25 ppt. We cannot explain the pair, and we would not build on it.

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
- **Bias.** The planet hosts average -0.6 ± 0.7 km/s. If we correct for a bias of -1 km/s, the chance of a star rises from 1.3% to 1.6%.
- **Random clocks.** With 300 wrong clocks on the same spectra, K scatters by 4.1 km/s around zero.
- **Line pattern.** All five patterns give the same K within 1.6 km/s.

## Limits

- This test works for a companion that circles the bright star we see. A faint eclipsing pair hidden in the same point of light would also give no swing. The entry's own checks speak against that. We did not repeat them.
- It cannot tell a planet from a light brown dwarf. A 13-Jupiter object gives only 1.7 km/s.
- Each half of the visits alone gives K near zero too (-4 ± 8 and -2 ± 6), but the limit needs all of them.
- The dip check used one TESS sector.

## Next steps

- **Two precise velocities** a quarter orbit before and after a transit. An error of 0.3 km/s is enough to separate a planet from a brown dwarf.
- **TIC 405406938** needs the same. Even 2 km/s would settle star or not.
- The method works for other faint transit candidates with about 40 or more Gaia visits, down to about G 14.6.
