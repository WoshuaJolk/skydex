---
parent: igr-j16194-2810-gaia-mass
id: x-rays-drop-in-predicted-eclipse
title: "X-rays of IGR J16194-2810 drop in the predicted eclipse window, in Swift/BAT and MAXI"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "In the 16.7-day window where the orbit puts the red giant in front, X-rays fall to 0.23 ± 0.13 of normal in Swift/BAT (2004-2017) and to 0.1-0.4 in MAXI (2009-2026). The drop is as deep in hard X-rays. Whether the source goes fully dark is open."
evidence:
  - label: Swift/BAT, 14-50 keV
    value: "0.23 ± 0.13 of the level outside the window (24 passages, 2004 to 2017)"
  - label: MAXI, 4-10 keV
    value: "0.37 ± 0.15 with an image fit fixed beforehand, 0.10 ± 0.14 with box photometry made afterwards (33 passages, 2009 to 2026)"
  - label: Chance
    value: "Windows placed at random are as low in 1 of 10,000 sets or fewer (MAXI) and at most about 3 of 10,000 (BAT, counting both orbits tried)"
  - label: Window
    value: "16.7 days around MJD 59748.7 + 192.588 n (Mathur 2026, version 2; no X-ray data in that fit)"
images:
  figure: findings/followups/igr-j16194-2810-gaia-mass/assets/x-rays-drop-in-predicted-eclipse/figure.webp
  figure_caption: "X-ray flux through the 192.6-day orbit, 1 = level outside the window. Grey: the predicted 16.7 days with the giant in front. Bars are one sigma, counting noise only. Top: Swift/BAT. Bottom: MAXI, measured in two ways (points shifted sideways for clarity)."
reproduce:
  command: "cd findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/ && uv run --with numpy python check.py"
  files:
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/README.md
      label: "What each file is, and how to start from the public files"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/check.py
      label: "Prints the measured numbers of this page"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/eclipse.py
      label: "Window averages and random windows"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/results.json
      label: "Those numbers"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/bat_bins.csv
      label: "Swift/BAT, bins of about one day, four energy bands"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/maxi_box_bins.csv
      label: "MAXI, box photometry, bins of about one day"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/maxi_fit_chunks.csv
      label: "MAXI, image fit, one row per 2 days"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/bat_controls.csv
      label: "The source and eleven neighbours in BAT, from the single snapshots"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/maxi_blanks.csv
      label: "Empty places in MAXI, treated like the source"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/bat_zero.csv
      label: "BAT zero level, checked on a star with known eclipses"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/profile.csv
      label: "Points of the figure"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/make_figure.py
      label: "Draws the figure"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/bat_tables.py
      label: "Makes the BAT tables from the public files"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/bat_zero.py
      label: "Makes the check of the BAT zero level"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/maxi_download.py
      label: "Fetches the MAXI event files"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/maxi_transits.py
      label: "Sorts MAXI events into camera transits"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/maxi_image_fit.py
      label: "The image fit"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/maxi_tables.py
      label: "Makes the MAXI tables"
    - path: findings/followups/igr-j16194-2810-gaia-mass/code/x-rays-drop-in-predicted-eclipse/maxi_blanks.py
      label: "Measures the empty places"
  data_inputs: "Swift/BAT 157-month survey snapshot light curves (NASA Goddard); MAXI/GSC event files (NASA HEASARC public bucket)"
---

## Findings
IGR J16194-2810 is a red giant with a small, dense companion, most likely a neutron star, that shines in X-rays. Nagarajan et al. 2024 (arXiv:2405.17560) predicted that the giant eclipses it. Version 2 of the parent entry (Varun Mathur) predicts that this lasts about 16.7 days in every 192.6-day orbit, Bhattacharya and Bhattacharyya 2026 (arXiv:2612.35582) much the same. So far one Swift pointing without a detection, in June 2022, hinted at this. We tested it on 42 passages, with 13 years of data from BAT on the Swift satellite and 17 years from MAXI on the Space Station, two instruments that watch the whole X-ray sky.

- **Both instruments drop in the window.** BAT (14-50 keV) has 0.23 ± 0.13 of the flux outside it. MAXI (4-10 keV) has 0.37 ± 0.15 with the image fit that we fixed beforehand, and 0.10 ± 0.14 with a simpler box photometry made afterwards. Errors on this page are the scatter between orbits.
- **The drop comes on time.** We slid the window around the whole orbit. In both instruments the flux is lowest within 1.5 days of the predicted middle. Away from it, no window falls below 0.53 (BAT) or 0.73 (MAXI).
- **Hard X-rays drop too:** 0.02 ± 0.15 at 24-50 keV, 0.41 ± 0.17 at 14-24 keV.

This is what the giant's body in front of the source would do. The drop is clear, its depth is not: the MAXI value changes with the way the background is measured, and complete darkness is not shown.

## Ruled out
| Could it be | Result |
| --- | --- |
| Chance | Windows placed at random in every orbit are as low in 1 of 10,000 sets or fewer (MAXI) and about 1 of 100,000 (BAT, for this orbit alone; see Limits) |
| The instrument or the season | Nine neighbours in BAT keep 0.69 to 1.37 in the same windows. Two others cannot tell: one is too noisy, the other flares (XTE J1709-267, 0.35 ± 0.43). Empty places in MAXI show no such drop |
| Ordinary gas in front | It dims low energies most. Here 24-50 keV drops at least as much |
| One odd orbit | Without any one passage: 0.19 to 0.29 (BAT), at most 0.43 (MAXI) |

## Limits
- BAT was our second try. The period of Nagarajan et al. (192.73 days), used first, gives 0.5 to 0.6, which decides nothing, with the drop a few days late. We then took the parent entry's orbit. With the energy band (14-195 keV) and cuts fixed beforehand, and counting both tries, the chance value for BAT is at most about 3 of 10,000.
- MAXI is the cleaner test: its orbit and image fit (0.37) were fixed before we looked inside the window. It missed one of three pass marks: the flux left inside is 2.7 sigma above zero (counting noise), not under 2.
- The 17 passages after the BAT data end, in MAXI alone, are weaker evidence: 0.18 ± 0.22 (box) and 0.50 ± 0.24 (image fit).
- The zero level of MAXI is uncertain by about 0.2 of the normal flux: with the image fit, seven empty places read -0.23 to 0.41 inside the window. For BAT we have one check: the eclipsing neutron star IGR J16418-4532 (Coley et al. 2015, arXiv:1506.03051) reads -0.17 ± 0.15 of our source's normal flux while hidden.
- Very dense gas around the giant could block hard X-rays as well.

**Next test**, already proposed by Nagarajan et al. and by Mathur: short X-ray pointings around the middles that Mathur predicts for 2027, 18 March and 26 September.

## Already known
Hinkle et al. 2024 (arXiv:2405.02270) had written that the system does not eclipse. Mathur (doi:10.5281/zenodo.25161156) gave the dates and length used here, from Gaia data and the velocities of Hinkle et al. and Nagarajan et al. Bozzo et al. 2024 (arXiv:2311.07197) reported the 2022 non-detection; Mathur, and Bhattacharya and Bhattacharyya, noted that it falls near the end of a predicted eclipse and does not prove one. This page adds the test over many orbits. We found no earlier one in Skydex and its pull requests, ADS, arXiv, GitHub or our index of Zenodo records (28 December 2026).

Measured by Haden Wasserbaech, working with Claude AI agents; separate agent runs repeated both measurements with their own code. Data: Swift/BAT 157-month survey (Lien et al. 2025), NASA Goddard; MAXI data provided by RIKEN, JAXA and the MAXI team (Matsuoka et al. 2009; Mihara et al. 2011), through NASA's HEASARC.
