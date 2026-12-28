---
parent: sunlike-dust-burst-hendrik
id: star-changed-too-and-dust-is-still-there
title: "J0610: the star itself changed by about 4%, the dust got hotter as it faded, and some dust is still there in 2025-26"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-27
summary: "Tests the first star only. The dust burst is confirmed. New: the star was 3-4% fainter before mid-2015 and again since 2023, the dust colour went from about 600 K to 850 K, and SPHEREx still sees about 10% of the peak dust light in 2025-26."
reproduce:
  command: cd findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there && sh fetch.sh && python3 ctl.py && python3 neo.py && python3 gaia.py && python3 vis2.py && python3 spec.py && python3 left.py && python3 tess.py && python3 inj.py && python3 plot.py
  files:
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/fetch.sh
      label: "Downloads the public data"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/neo.py
      label: "Extra infrared light, dust temperature and decay"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/neo_visits.csv
      label: "Extra infrared light per visit"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/ctl.py
      label: "NEOWISE drift from 33 field stars"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/zero.txt
      label: "Drift used by neo.py"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/gaia.py
      label: "Gaia DR4 light against 20 comparison stars"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/ep.py
      label: "Reads Gaia DR4 visits"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/quad.py
      label: "Helper for ep.py"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/ids.txt
      label: "Gaia DR3 numbers of the comparison stars"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/vis2.py
      label: "ASAS-SN light against 10 comparison stars"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/asas.json
      label: "ASAS-SN half-year values"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/sph.py
      label: "SPHEREx cutouts"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/pack.py
      label: "Reduces the cutouts"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/spec.py
      label: "Light of the star, neighbours and empty places in SPHEREx"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/cat.txt
      label: "2MASS stars in the field"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/cat2.txt
      label: "The same as offsets in arcsec"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/left.py
      label: "Dust light left in 2025-26"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/left.json
      label: "Result of left.py"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/tget.py
      label: "TESS cutouts"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/tess.py
      label: "Search for dips and waves in TESS"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/inj.py
      label: "Test with artificial dips and waves"
    - path: findings/followups/sunlike-dust-burst-hendrik/code/star-changed-too-and-dust-is-still-there/plot.py
      label: "Plot data"
  data_inputs: "NEOWISE single exposures, AllWISE and 2MASS (IRSA), Gaia DR4 epoch photometry, ASAS-SN V3, TESS full-frame cutouts (43 sectors), SPHEREx DR1 and QR3 (IRSA)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Dust light (% of peak); star light (% change, times 10)"
  series:
    - label: "Dust light at 4.6 micron, % of peak"
      color: "#c2513f"
      style: line+points
      points:
        - [2014.24, 8.9]
        - [2014.77, 13.1]
        - [2015.23, 29.2]
        - [2015.76, 62.9]
        - [2016.21, 94.4]
        - [2016.76, 99.4]
        - [2017.2, 100.0]
        - [2017.76, 80.7]
        - [2018.19, 75.3]
        - [2018.76, 63.6]
        - [2019.19, 60.2]
        - [2019.76, 46.1]
        - [2020.19, 33.7]
        - [2020.76, 32.9]
        - [2021.19, 29.1]
        - [2021.76, 25.3]
        - [2022.19, 21.9]
        - [2022.76, 19.2]
        - [2023.19, 17.3]
        - [2023.76, 12.7]
        - [2024.19, 11.0]
    - label: "Star, ASAS-SN V, change times 10"
      color: "#5f8f6e"
      style: points
      points:
        - [2014.25, -25.0]
        - [2014.75, -27.6]
        - [2015.25, -24.2]
        - [2015.75, -1.4]
        - [2016.25, 1.4]
        - [2016.75, 10.0]
        - [2017.25, 26.1]
        - [2017.75, 9.2]
        - [2018.25, 39.4]
        - [2018.75, -1.4]
    - label: "Star, ASAS-SN g, change times 10"
      color: "#3b6ea5"
      style: points
      points:
        - [2017.75, 10.9]
        - [2018.25, 0.0]
        - [2018.75, 10.7]
        - [2019.25, 4.4]
        - [2019.75, 4.0]
        - [2020.25, 9.0]
        - [2020.75, 5.7]
        - [2021.25, 0.2]
        - [2021.75, 2.0]
        - [2022.25, 4.4]
        - [2022.75, -3.4]
        - [2023.25, -12.8]
        - [2023.75, -28.8]
        - [2024.25, -32.7]
        - [2024.75, -24.4]
        - [2025.25, -20.6]
        - [2025.75, -27.8]
        - [2026.25, -17.7]
        - [2026.75, -18.3]
evidence:
  - label: "Dust burst"
    value: "confirmed; 21 NEOWISE visits, peak early 2017 at 4.6 micron"
  - label: "Star in Gaia G"
    value: "4.0% change from 2015 to 2018; 20 comparison stars change by 0.55% or less"
  - label: "Star in ASAS-SN"
    value: "2.4 to 2.8% below its middle level in 2014-15, 3.7% below 2017-22 level in early 2024"
  - label: "Dust colour temperature"
    value: "604 K (Oct 2015), about 710 K (2017), about 760 K (2019), about 850 K (2020-22)"
  - label: "Dust left in 2025-26"
    value: "0.10 to 0.15 mJy at 4 to 5 micron, 9 to 13% of the peak"
  - label: "Repeating dips in TESS"
    value: "none; 6-hour dips of 1% every 5 to 30 days would have been found"
---

I tested the first star of the entry, J0610. I did not test the second one, J1039.

## Findings

**1. The dust burst is real.** I used 1115 NEOWISE exposures in 21 visits (the entry shows 13). The extra light over the level of 2010 rises from 2014, peaks between late 2016 and early 2017 and then falls. The fall fits an exponential curve better than a straight line or a 1/time curve. The extra light falls to 1/e in about 1475 days at 3.4 micron and 1203 days at 4.6 micron.

**2. The star itself changed too.** The entry says that the star stayed within 0.05 mag. That is correct, but the change inside this range is real and follows a clear course:

| Time | Star in visible light |
|---|---|
| 2014 to mid-2015 | 2.4 to 2.8% below its middle level (ASAS-SN V) |
| 2015.0 to 2018.0 | rises by 4.0% (Gaia G) |
| late 2017 to 2022 | steady within about 1% (ASAS-SN g) |
| 2023 to 2024 | falls; 3.7% below the 2017 to 2022 level in early 2024 |
| 2025 to 2026 | still about 2 to 3% low |

The Gaia change is larger in blue (5.3%) than in red (3.0%). So the star is redder when it is fainter.

The star and the dust do not follow each other. In 2021 the dust light had dropped to about a quarter of its peak, but the star was still at its bright level. The star was faint in 2014 to 2015, when the burst began, and again from 2023, when most of the dust light was gone.

Two simple ideas could explain this: thin dust in front of the star at those times, or a slow brightness cycle of the star. These data cannot decide.

**3. The dust colour got hotter while the dust faded.**

| Visits | Colour temperature |
|---|---|
| October 2015 | 604 K (587 to 625) |
| 2017 | 700 to 715 K |
| 2019 | 750 to 770 K |
| 2020 to 2021 | 857 K (817 to 897) |
| 2022 to early 2024 | 871 K (815 to 947) |

So one temperature of about 700 K is only an average. The cooler dust seems to have gone first, or the dust that stayed lies closer to the star.

**4. Some dust is still there.** The entry says that SPHEREx shows a bare star again. I measured 567 SPHEREx exposures from May 2025 to November 2026. At 1.2 to 3 micron the light matches the old values within about 7%. Beyond 3.6 micron there is extra light:

| Wavelength (micron) | Bare star (mJy) | Seen (mJy) | Extra (mJy) |
|---|---|---|---|
| 3.35 | 1.18 | 1.23 | 0.05 |
| 3.89 | 0.89 | 0.97 | 0.09 |
| 4.46 | 0.68 | 0.82 | 0.15 |
| 4.91 | 0.56 | 0.73 | 0.17 |

The mean extra light at 4 to 5 micron is 0.15 mJy. A star of similar brightness 64 arcsec away shows 0.05 mJy with the same steps, so part of it may be a measuring error. I therefore give 0.10 to 0.15 mJy, or 9 to 13% of the peak. The last NEOWISE visit (March 2024) had 0.13 mJy. The dust may have stopped fading, but this is not certain.

**5. No repeating dips in TESS.** The entry asks for a search for dust clouds that pass in front of the star. I searched 38 sectors. The best period is 13.61 days, which is the orbit of TESS, so this is stray light and not the star. Weak waves at 6.7, 4.6, 3.5 and 2.7 days are close to 1/2, 1/3, 1/4 and 1/5 of that orbit. I found no other convincing period.

## Controls

- **Gaia:** 20 stars of similar brightness and colour change by 0.55% or less in G. One of them changes by 5% in blue and one by 8% in red, so the blue and red values are less certain than G.
- **ASAS-SN:** 10 comparison stars, same steps. In early 2024 the lowest of them is 0.6% below the common level. The star is 3.3% below its own middle level.
- **NEOWISE:** 33 field stars show a slow drift of the survey, up to 0.02 mag at 3.4 micron and 0.04 mag at 4.6 micron against 2010. I corrected for it.
- **SPHEREx:** 14 empty places scatter by 0.02 mJy at 4 to 5 micron.
- **TESS:** I added artificial dips, 6 hours long, every 5 to 30 days. I recovered 24 of 24 dips of 1%, 17 of 24 of 0.5% and 1 of 24 of 0.25%. Waves of 0.2% with periods of 0.3 to 6 days were recovered in 24 of 24 cases.

## Limits

- After 2020 the dust temperature depends on the exact level of the bare star in 2010. The ranges for 2020 to 2024 include an error of 1 to 1.5% in that level.
- The temperature of the dust left in 2025-26 is not well known (roughly 500 to 700 K).
- ASAS-SN values of late 2025 and 2026 are less certain. The comparison stars scatter by 1 to 2% there.
- I left out five TESS sectors (13, 30, 33, 64, 67) because their light curves are not reliable.
- TESS shows some single 6-hour dips of 2 to 3%. It also shows upward jumps of the same strength, so I do not count them as real.
- Slow or irregular dips would not be found by the TESS search.
- Nothing here proves or rules out a collision of small planets.

## Next steps

- A spectrum, as the entry says. It would also show if the star is active, which would support a slow cycle of its own.
- Colours in visible light over the next years. Thin dust would make the star redder as it fades.
- An image beyond 5 micron, to see if cooler dust is left.
