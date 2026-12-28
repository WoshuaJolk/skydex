---
parent: gaia-four-block-periods
id: period-change-seen-by-tess
title: "The 24.35-minute star Gaia DR4 5751661843066024576: its period got 8 ms shorter, and TESS shows the same change"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "The offset between the Gaia and ZTF periods of this star, left open in the parent entry, is a real change in the signal we receive. A changing clock fitted to Gaia and ZTF alone predicts the pulse times in four TESS sectors; a steady clock misses by up to about 440 s."
evidence:
  - label: Period received
    value: "1460.9920 ± 0.0009 s in Gaia (mean date 2017.0), 1460.9838 ± 0.0008 s in ZTF from March 2021 (mean date 2023.5)"
  - label: Average rate
    value: "1.3 to 1.8 ms shorter each year, depending on the method"
  - label: TESS test, chi-square for 4 sectors
    value: "4 with the changing clock, 52 with a steady one"
  - label: Data
    value: "Gaia DR4 G (75 visits, 2014 to 2019), ZTF g, r, i (602 points, 2018 to 2025), TESS sectors 34, 61, 88, 99 (2021 to 2026), Pan-STARRS (43 points, 2010 to 2015)"
images:
  figure: findings/followups/gaia-four-block-periods/assets/period-change-seen-by-tess/figure.webp
  figure_caption: "How late the pulses arrive compared with the best steady clock, about one point a year, or one a TESS sector. The curve was fitted to Gaia and ZTF only. Error bars and band are one sigma."
reproduce:
  command: "cd findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/ && uv run --with numpy,scipy python clock.py"
  files:
    - path: findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/README.md
      label: What each file is
    - path: findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/clock.py
      label: Prints the measured numbers
    - path: findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/results.json
      label: Those numbers
    - path: findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/gaia_ztf.csv
      label: Gaia G visits and ZTF points
    - path: findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/tess_s34.csv
      label: TESS sector 34
    - path: findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/tess_s61.csv
      label: TESS sector 61
    - path: findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/tess_s88.csv
      label: TESS sector 88
    - path: findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/tess_s99.csv
      label: TESS sector 99
    - path: findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/ps1.csv
      label: Pan-STARRS points
    - path: findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/make_inputs.py
      label: How the tables were made from the public files
    - path: findings/followups/gaia-four-block-periods/code/period-change-seen-by-tess/make_figure.py
      label: Draws the figure
  data_inputs: "Gaia DR4 epoch photometry (ESA), ZTF light curves (SNAD mirror), TESS full-frame images (MAST TESSCut), Pan-STARRS1 DR2 detections (MAST)"
---

## Findings
Xinghang Yu's parent entry gave this star's 24.35-minute period in Gaia and in ZTF. The two differ by 8 ms, and the entry left open "whether sampling, blending or a change in the star is responsible". We timed the pulses through both surveys, then looked at TESS.

- **The period we receive became shorter.** It fell by 8.2 ± 1.2 ms between the Gaia data and the later ZTF data.
- **TESS shows the same change.** A changing clock (a period that shortens at a constant rate), fitted to Gaia and ZTF only, gives the pulse times in four TESS sectors to within 70 s (90 s in a separate agent's fit), about what the errors allow. The best steady clock is off by 438 ± 74 s in January 2026. That sector comes after the last ZTF data; the other three lie within them.

## Ruled out
| Could it be | Result |
| --- | --- |
| Sampling: a steady clock seen on uneven dates | A changing clock fits Gaia and ZTF better by 147 in chi-square (a measure of misfit); 1,000 made-up steady clocks on the same dates reach at most 12.5 |
| A constant clock error in one survey | Still better by 109 with a free time offset between Gaia and ZTF |
| A blend of two steady waves of nearly equal period | Fits worse by 58, with two more free numbers |

## Limits
- **The cause is open.** The star may change, or it may circle an unseen companion: a round orbit of about 12 years or longer fits as well. Its speed along our line of sight would have to change by only 1.7 km/s. Shifts in pulse timing are common in short-period pulsating stars (40 of 131 in our entry `sx-phe-timing-orbits`); we have not settled whether this star is one.
- **The change is not perfectly smooth.** The yearly Gaia and ZTF points scatter around the curve more than their errors allow (chi-square 23 for 11 points and 3 fitted numbers); the 2022 ZTF season is about 150 s off. The yearly rate is therefore an average, not a law.
- **Before 2015 we cannot say.** Carried back, the curve does not fit the Pan-STARRS points (only 1 of 1,000 made-up stars fits as badly), and a steady clock fits about as badly. The change may have been uneven, the wave may have been weaker then, or those points may have a problem we did not find.

**Next test:** ATLAS photometry since 2015 and more seasons. An orbit must bend the curve back.

## Already known
The period and its offset between Gaia and ZTF: Xinghang Yu. New here are the tests of the offset, the TESS timing and the rate. We found no earlier report of a period change in this star in Skydex and its pull requests, ADS, arXiv, GitHub, the VizieR copy of VSX, the large VizieR catalogues, the SCI archive (ag8) or our index of Zenodo records (28 December 2026, UTC). SIMBAD and the VSX site were offline, and some VizieR journal tables did not answer.

Measured by Haden Wasserbaech, working with Claude AI agents; separate agent runs repeated the timing with their own code. Data: ESA Gaia, processed by the Gaia DPAC (CC BY-NC 3.0 IGO); ZTF (Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation) through the SNAD viewer (Malanchev et al. 2023); TESS (NASA, MAST; TESSCut, Brasseur et al. 2019); Pan-STARRS1 (Chambers et al. 2016).
