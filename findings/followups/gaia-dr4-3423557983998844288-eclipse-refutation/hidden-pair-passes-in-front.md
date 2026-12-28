---
parent: gaia-dr4-3423557983998844288-eclipse-refutation
id: hidden-pair-passes-in-front
title: "Gaia DR4 3423557983998844288: the eclipse is real, and its speed shows that the hidden companion is a close pair"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "The TESS dip comes from this star, and it happened once in five sectors. But the body crossed the star at about 92 km/s, and the outer orbit gives only 58 to 67. So it also moves around a partner. One of the two is probably a red dwarf. The partner can still be a white dwarf."
reproduce:
  command: cd findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front && sh fetch.sh && python3 where.py && python3 lc.py && python3 weak.py && python3 repeat.py && python3 shape.py && python3 pairs.py
  files:
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/where.py
      label: "Place of the lost light in the TESS image"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/where.txt
      label: "Output of where.py"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/lc.py
      label: "Light curves of five sectors, search for more dips"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/lc.json
      label: "The light curves"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/weak.py
      label: "Check of two weak dips"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/weak.txt
      label: "Output of weak.py"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/repeat.py
      label: "Test for a repeating eclipse of the hidden pair, stable periods"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/repeat.txt
      label: "Output of repeat.py"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/shape.py
      label: "Speed and size of the body from the shape of the dip"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/shape.txt
      label: "Output of shape.py"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/pairs.py
      label: "Which companions fit the orbit and the light"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/pairs.txt
      label: "Output of pairs.py"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/look.py
      label: "Reads the TESS images"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/nb.csv
      label: "Gaia stars around the target"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/src.csv
      label: "Gaia DR4 source row"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/nss.csv
      label: "Gaia DR4 orbit"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/rvs.csv
      label: "Gaia DR4 orbit from the speeds"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/mass.csv
      label: "Gaia DR4 mass table row"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/eem.txt
      label: "Brightness of normal stars by weight (E. Mamajek)"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/fetch.sh
      label: "Download of the TESS images"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/gaia_queries.txt
      label: "Gaia queries"
    - path: findings/followups/gaia-dr4-3423557983998844288-eclipse-refutation/code/hidden-pair-passes-in-front/plot.json
      label: "Plot data"
  data_inputs: "TESS images of sectors 43, 44, 45, 71 and 72 (TESScut, MAST); Gaia DR4 gaia_source, nss_two_body_orbit, rvs_two_body_orbit, nss_masses; Gaia DR3 neighbours; table of normal stars by E. Mamajek"
plot:
  mode: scatter
  x_label: "Hours from BTJD 2509.308"
  y_label: "Change of brightness (%)"
  series:
    - label: "TESS sector 44, 10-minute points"
      color: "#9ca3af"
      style: points
      points:
        - [-7.09, 0.52]
        - [-6.92, 0.22]
        - [-6.75, -0.01]
        - [-6.59, -0.06]
        - [-6.42, 0.37]
        - [-6.25, 0.24]
        - [-6.09, 0.41]
        - [-5.92, 0.29]
        - [-5.75, 0.27]
        - [-5.59, 0.17]
        - [-5.42, -0.13]
        - [-5.25, -0.17]
        - [-5.09, -0.06]
        - [-4.92, 0.18]
        - [-4.75, 0.27]
        - [-4.59, -0.02]
        - [-4.42, 0.01]
        - [-4.25, 0.05]
        - [-4.09, 0.2]
        - [-3.92, 0.32]
        - [-3.75, -0.02]
        - [-3.59, 0.17]
        - [-3.42, 0.01]
        - [-3.25, 0.23]
        - [-3.09, 0.23]
        - [-2.92, 0.02]
        - [-2.75, -0.13]
        - [-2.59, -0.37]
        - [-2.42, -0.91]
        - [-2.25, -1.46]
        - [-2.09, -2.08]
        - [-1.92, -2.48]
        - [-1.75, -3.07]
        - [-1.59, -3.57]
        - [-1.42, -4.11]
        - [-1.25, -4.55]
        - [-1.09, -4.6]
        - [-0.92, -5.43]
        - [-0.75, -5.56]
        - [-0.59, -5.93]
        - [-0.42, -6.6]
        - [-0.25, -6.02]
        - [-0.09, -6.4]
        - [0.08, -6.33]
        - [0.25, -6.38]
        - [0.41, -5.91]
        - [0.58, -5.75]
        - [0.75, -5.09]
        - [0.91, -5.23]
        - [1.08, -4.58]
        - [1.25, -4.24]
        - [1.41, -3.55]
        - [1.58, -3.17]
        - [1.75, -2.55]
        - [1.91, -1.79]
        - [2.08, -1.46]
        - [2.25, -1.23]
        - [2.41, -0.04]
        - [2.58, 0.31]
        - [2.75, 0.16]
        - [2.91, 0.27]
        - [3.08, 0.02]
        - [3.25, 0.32]
        - [3.41, 0.36]
        - [3.58, -0.23]
        - [3.75, 0.16]
        - [3.91, 0.65]
        - [4.08, 0.04]
        - [4.25, 0.27]
        - [4.41, 0.37]
        - [4.58, 0.73]
        - [4.75, 0.03]
        - [4.91, 0.7]
        - [5.08, 0.1]
        - [5.25, 0.08]
        - [5.41, 0.64]
        - [5.58, 0.11]
        - [5.75, -0.21]
        - [5.91, 0.06]
        - [6.08, 0.34]
        - [6.25, -0.0]
        - [6.41, 0.04]
        - [6.58, -0.17]
        - [6.75, 0.38]
        - [6.91, 0.61]
        - [7.08, 0.2]
    - label: "Best fit with a free speed (92 km/s)"
      color: "#dc2626"
      style: line
      points:
        - [-7.0, 0.16]
        - [-6.8, 0.16]
        - [-6.6, 0.16]
        - [-6.4, 0.16]
        - [-6.2, 0.16]
        - [-6.0, 0.16]
        - [-5.8, 0.16]
        - [-5.6, 0.16]
        - [-5.4, 0.16]
        - [-5.2, 0.16]
        - [-5.0, 0.17]
        - [-4.8, 0.17]
        - [-4.6, 0.17]
        - [-4.4, 0.17]
        - [-4.2, 0.17]
        - [-4.0, 0.17]
        - [-3.8, 0.17]
        - [-3.6, 0.17]
        - [-3.4, 0.17]
        - [-3.2, 0.17]
        - [-3.0, 0.17]
        - [-2.8, 0.01]
        - [-2.6, -0.39]
        - [-2.4, -0.93]
        - [-2.2, -1.54]
        - [-2.0, -2.2]
        - [-1.8, -2.87]
        - [-1.6, -3.54]
        - [-1.4, -4.17]
        - [-1.2, -4.73]
        - [-1.0, -5.23]
        - [-0.8, -5.64]
        - [-0.6, -5.96]
        - [-0.4, -6.18]
        - [-0.2, -6.29]
        - [0.0, -6.3]
        - [0.2, -6.21]
        - [0.4, -6.0]
        - [0.6, -5.7]
        - [0.8, -5.3]
        - [1.0, -4.82]
        - [1.2, -4.26]
        - [1.4, -3.64]
        - [1.6, -2.98]
        - [1.8, -2.31]
        - [2.0, -1.64]
        - [2.2, -1.01]
        - [2.4, -0.46]
        - [2.6, -0.03]
        - [2.8, 0.19]
        - [3.0, 0.2]
        - [3.2, 0.2]
        - [3.4, 0.2]
        - [3.6, 0.2]
        - [3.8, 0.2]
        - [4.0, 0.2]
        - [4.2, 0.21]
        - [4.4, 0.21]
        - [4.6, 0.21]
        - [4.8, 0.21]
        - [5.0, 0.21]
        - [5.2, 0.21]
        - [5.4, 0.21]
        - [5.6, 0.21]
        - [5.8, 0.21]
        - [6.0, 0.21]
        - [6.2, 0.21]
        - [6.4, 0.22]
        - [6.6, 0.22]
        - [6.8, 0.22]
        - [7.0, 0.22]
    - label: "Best fit with the speed of the outer orbit (62 km/s)"
      color: "#2563eb"
      style: line
      points:
        - [-7.0, 0.34]
        - [-6.8, 0.34]
        - [-6.6, 0.34]
        - [-6.4, 0.34]
        - [-6.2, 0.34]
        - [-6.0, 0.34]
        - [-5.8, 0.34]
        - [-5.6, 0.34]
        - [-5.4, 0.34]
        - [-5.2, 0.34]
        - [-5.0, 0.34]
        - [-4.8, 0.34]
        - [-4.6, 0.34]
        - [-4.4, 0.34]
        - [-4.2, 0.34]
        - [-4.0, 0.3]
        - [-3.8, 0.14]
        - [-3.6, -0.11]
        - [-3.4, -0.41]
        - [-3.2, -0.74]
        - [-3.0, -1.11]
        - [-2.8, -1.49]
        - [-2.6, -1.88]
        - [-2.4, -2.27]
        - [-2.2, -2.65]
        - [-2.0, -3.02]
        - [-1.8, -3.37]
        - [-1.6, -3.69]
        - [-1.4, -3.98]
        - [-1.2, -4.24]
        - [-1.0, -4.47]
        - [-0.8, -4.65]
        - [-0.6, -4.79]
        - [-0.4, -4.88]
        - [-0.2, -4.93]
        - [0.0, -4.93]
        - [0.2, -4.89]
        - [0.4, -4.8]
        - [0.6, -4.66]
        - [0.8, -4.48]
        - [1.0, -4.26]
        - [1.2, -4.0]
        - [1.4, -3.71]
        - [1.6, -3.39]
        - [1.8, -3.04]
        - [2.0, -2.67]
        - [2.2, -2.29]
        - [2.4, -1.9]
        - [2.6, -1.51]
        - [2.8, -1.13]
        - [3.0, -0.76]
        - [3.2, -0.42]
        - [3.4, -0.12]
        - [3.6, 0.14]
        - [3.8, 0.32]
        - [4.0, 0.37]
        - [4.2, 0.37]
        - [4.4, 0.37]
        - [4.6, 0.37]
        - [4.8, 0.37]
        - [5.0, 0.37]
        - [5.2, 0.38]
        - [5.4, 0.38]
        - [5.6, 0.38]
        - [5.8, 0.38]
        - [6.0, 0.38]
        - [6.2, 0.38]
        - [6.4, 0.38]
        - [6.6, 0.38]
        - [6.8, 0.38]
        - [7.0, 0.38]
evidence:
  - label: "Place of the lost light"
    value: "2 arcsec from the target; a neighbour at 47 arcsec is excluded"
  - label: "Speed of the body across the star"
    value: "About 92 km/s; the outer orbit gives 58 to 67 km/s"
  - label: "Size of the body"
    value: "Radius 0.38 to 0.67 Suns (a small normal star, probably a red dwarf)"
  - label: "Other dips in five sectors"
    value: "None from this star (107 days used)"
  - label: "Weight of the companion, dark, with the parallax offset"
    value: "1.0 Suns (0.92 to 1.10); entry: 1.30"
---

The entry shows one dip of about 7% in TESS, just when the hidden companion of this star should pass in front. A list of dark-companion candidates contains this star. The entry says that the dip proves that the companion is not one compact body. I checked where the dip comes from, if it repeats, and what its shape means.

## Findings

**The dip comes from this star.** The entry says that no star closer than 47 arcsec is bright enough to cause it. This is true, but there is one just outside, at 47.5 arcsec. It has a third of the light of the target, and it is only 2.3 TESS pixels away. So I measured where the light vanishes in the TESS image:

| Place of the dip | Fit (chi2 for 31, lower is better) |
|---|---|
| **Free** | **118, at 2 arcsec from the target** |
| Target | 118 |
| Neighbour at 15 arcsec (G = 17.2) | 1214 |
| Neighbour at 25 arcsec (G = 16.3) | 3396 |
| Neighbour at 47 arcsec (G = 14.5) | 4635 |
| Neighbour at 58 arcsec (G = 15.2) | 5289 |

The entry is right: the dip belongs to the target. The true depth is about 6%.

**It happened only once.** TESS saw this star in five sectors. I used 107 days of data. No other dip comes from this star.

**The body is too fast for the outer orbit alone.** The dip lasts about 5 hours. The outer orbit moves the companion at 58 to 67 km/s in front of the star, which has a radius of 1.4 Suns. This is too slow:

| Speed across the star | Fit (chi2 for 96 points) |
|---|---|
| 58 km/s | 706 |
| 62 km/s | 546 |
| 67 km/s | 382 |
| **Free: 92 km/s** | **48** |

The missing 25 to 35 km/s is easy to explain. The dark body also circles a close partner. In a hidden pair with a period of 1 to 23 days, a red dwarf moves at 50 to 140 km/s around the common centre. So the shape of the dip is separate evidence that the companion is a pair.

The entry explains the 5 hours with a path 0.85 from the centre of the star, in units of both radii together. But this is 1.07 radii of the star. The small body would then cover only a part of itself on the edge, and the dip would be only 1.7% deep. If 0.85 is meant in radii of the star alone, the dip would last 8.2 hours. So one body in the outer orbit does not work.

**The body is probably a red dwarf.** In my fit its radius is 0.38 to 0.46 Suns, if the path runs 0.8 to 0.9 star radii from the centre. Paths further out fit just as well. Then the body is larger, for example 0.67 Suns for a path at 1.1. That is still a small normal star. I did not test paths beyond 1.1, so 0.67 is not a firm upper limit.

**The partner can still be a white dwarf.** The entry removes the star from the list of compact companions. This is right for one compact body. But the pair can contain one. With the parallax offset that Gaia DR4 lists (-0.063 mas), the companion has less weight than in the entry:

| Companion | Best weight in total (Suns) | Fit (chi2) |
|---|---|---|
| Dark | 1.00 (0.92 to 1.10) | 0.5 |
| Red dwarf of 0.38 and a white dwarf | 1.02 (0.92 to 1.12) | 0.4 |
| Red dwarf of 0.38 and a normal star | 1.06 (0.94 to 1.18) | 0.6 |
| Two equal normal stars | 1.08 (0.96 to 1.60) | 0.2 |
| One normal star | 0.78 | 54.5 |

The data do not choose between a white dwarf of about 0.64 Suns and a normal star of about 0.68 Suns as the partner. A neutron star is too heavy.

## Controls

- **Eclipse inside the hidden pair?** The dip could also be one star of the pair covering the other, and the date could be chance. But then it must repeat with the period of the pair. For the system to be stable, this period must be below about 24 days. I tried all periods from 0.4 to 40 days with sectors 43 to 45. None is possible.
- **Weak dips.** My search found two more dips of about 0.8%, on BTJD 2485.9 and 3240.8. Neither has the image of a star at the target. One comes with changing background light, the other follows a gap in the data. They are not real.
- **Size of the star.** The speed from the dip scales with the radius of the star. To need only 64 km/s, the star would have a radius of 0.98 Suns and not 1.41. Then it would give only half of its measured light.

## Limits

- There is only one dip, with one measurement every 10 minutes.
- The radius of the star comes from its light, colour and distance. If there is more dust than Gaia says, it is larger, and the needed speed is higher.
- I assumed that only one body crosses the star. The entry sees a flat bottom of 1.6 hours. In my data the bottom is round: the dip is 1 point less deep 0.75 hours from the middle. Darkening at the edge of the star explains this.
- The limit for stable periods is a rule of thumb.

## Corrections

- 2026-12-27: The first version said that the body is a red dwarf. The dip shows only that it is a small normal star, and a red dwarf is the most probable case. I also added that 0.67 Suns is not a firm upper limit, and that the next passage can come up to two weeks earlier.

## Next steps

- Search for the pair directly. A red dwarf close to a white dwarf often shows a small regular change of light, or emission lines that move within days.
- Watch the next passage. The period is 1031 days, so the next one comes about 15 June 2027, with an error of about 8 days (up to two weeks earlier with the period from the Gaia speeds, 1024 days). But then the star is close to the Sun in the sky, so it can hardly be seen. The one after that is about 11 April 2030. The dip will look different, because the pair will be at another point of its orbit. This would prove the pair.
