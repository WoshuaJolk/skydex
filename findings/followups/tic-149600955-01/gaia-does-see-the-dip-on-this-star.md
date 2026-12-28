---
parent: tic-149600955-01
id: gaia-does-see-the-dip-on-this-star
title: "TIC 149600955.01: Gaia DR4 does have data, and it sees the dip on this star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-28
summary: "The entry says Gaia DR4 has no epoch photometry for this star. It has 72 visits, and two fall in the dip. Both are fainter, by 10 and 12 ppt, where the normal scatter is 2 ppt. This confirms that the star itself dims. Gaia spectra are too weak to weigh the companion."
reproduce:
  command: cd findings/followups/tic-149600955-01/code/gaia-does-see-the-dip-on-this-star && mkdir -p ep; python3 ep.py 4758540850179081472 5497420498065431424 5275600796032214144; python3 ep3.py
  files:
    - path: findings/followups/tic-149600955-01/code/gaia-does-see-the-dip-on-this-star/ep.py
      label: "Gaia visit brightness"
    - path: findings/followups/tic-149600955-01/code/gaia-does-see-the-dip-on-this-star/ep3.py
      label: "Brightness at the predicted dips"
    - path: findings/followups/tic-149600955-01/code/gaia-does-see-the-dip-on-this-star/ep3.txt
      label: "Its output"
    - path: findings/followups/tic-149600955-01/code/gaia-does-see-the-dip-on-this-star/quad.py
      label: "Helper"
    - path: findings/followups/tic-149600955-01/code/gaia-does-see-the-dip-on-this-star/table.csv
      label: "Spectra test of all 28 candidates"
  data_inputs: "Gaia DR4 visit spectra and visit photometry; NASA Exoplanet Archive; clocks from the Skydex entries"
plot:
  mode: scatter
  x_label: "Hours from mid-dip"
  y_label: "Fainter than normal in Gaia G (ppt)"
  series:
    - label: "Gaia G, all visits near the dip"
      color: "#3aa0ff"
      style: points
      points:
        - [29.47, 11.8]
        - [-1.5, 10.1]
        - [29.13, -1.8]
        - [-28.29, 0.8]
        - [-0.24, 11.8]
        - [15.59, 1.7]
        - [17.37, -1.0]
        - [11.33, -2.3]
        - [18.79, -1.5]
        - [-26.95, 1.2]
        - [-25.18, -0.7]
        - [17.4, 0.1]
        - [26.47, -2.2]
        - [28.25, -0.3]
        - [8.5, 0.3]
        - [8.07, 3.3]
        - [-10.71, 4.1]
        - [12.25, -0.9]
        - [-26.53, 0.9]
    - label: "TESS dip of the entry (box)"
      color: "#ff6b6b"
      style: line
      points:
        - [-8, 0]
        - [-1.7, 0]
        - [-1.7, 8.2]
        - [1.7, 8.2]
        - [1.7, 0]
        - [8, 0]
evidence:
  - label: "Gaia DR4 brightness visits"
    value: "72 (entry: none)"
  - label: "Visits inside the dip"
    value: "2: 10.1 and 11.8 ppt fainter in G"
  - label: "Mean depth in Gaia G"
    value: "10.9 +- 1.4 ppt"
  - label: "Depth in TESS (entry)"
    value: "7.5 to 8.9 ppt"
  - label: "Normal scatter in G"
    value: "2.0 ppt"
  - label: "Swing from 34 Gaia spectra"
    value: "12 +- 24 km/s, no use"
---

The entry lists "independent photometry of the dip" as a check not done, because it found no Gaia DR4 visit data. The data exist.

## Findings

Gaia visited this star 72 times. Two visits fall inside a predicted dip:

| Hours from mid-dip | Fainter in G, ppt | In BP | In RP |
|---|---|---|---|
| -1.50 | 10.1 | 17 | 6 |
| -0.24 | 11.8 | 11 | 15 |

The normal scatter is 2.0 ppt in G, 11 in BP and 7 in RP.

**The dip is on this star.** Gaia sees sharply enough to separate it from its neighbours, the nearest of which is 23 arcseconds away. This is the first check of the dip that does not use TESS.

**The depth agrees.** Gaia gives 10.9 ± 1.4 ppt. The entry has 7.5 to 8.9. The difference is about 1.4 to 2.4 errors.

**The mass stays open.** We also fitted all 34 Gaia spectra together. The star is faint (G 15.3) and K comes out as 12 ± 24 km/s. A star of 0.08 Suns would give 7.6. So a planet, a brown dwarf and a small star all remain possible.

## Controls

- **Wrong clocks.** We tried 20,000 shifted clocks that avoid the real dip. In 5,759 of them two or more visits fall in the "dip". None is as deep as the real one.
- **A sister star** with the same gap in its entry, [TIC 308544372](https://skydex.org/tic-308544372-01), shows its dip in Gaia as well.

## Limits

- Two visits are few. One other visit, outside the dip, is also 11.8 ppt too faint, so single Gaia values can be wrong. Two out of two on the predicted clock are much less likely to be.
- Gaia cannot separate a star closer than about half an arcsecond. A hidden faint eclipsing pair is not excluded.

## Next steps

- **Correct the entry:** "Gaia DR4 has no epoch photometry for this star" is not right.
- **Velocities** from a larger telescope, with an error of 2 km/s, would settle star or not.
- All 28 candidates of this author that we tested are in the [report on TIC 325018789](https://skydex.org/tic-325018789-01).
