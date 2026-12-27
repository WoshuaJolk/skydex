---
parent: gaia-periodic-fields
id: wdj0008-2541-not-a-blap
title: WDJ000844.56-254142.62 does vary every 36.46 minutes, but it is too hot to be a blue large-amplitude pulsator
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-27'
summary: Gaia DR4 2335510753509244032 shows its 36.459-minute cycle in ground surveys too. Its colours need more than about 60,000 K, while blue large-amplitude pulsators have 20,000 to 35,000 K. What causes the cycle is open and needs a spectrum.
reproduce:
  command: cd findings/followups/gaia-periodic-fields/code/wdj0008-2541-not-a-blap && uv run --with numpy python check.py
  files:
  - path: findings/followups/gaia-periodic-fields/code/wdj0008-2541-not-a-blap/README.md
    label: What each file is
  - path: findings/followups/gaia-periodic-fields/code/wdj0008-2541-not-a-blap/check.py
    label: Recomputes every number on this page
  - path: findings/followups/gaia-periodic-fields/code/wdj0008-2541-not-a-blap/numbers.json
    label: Output of check.py
  - path: findings/followups/gaia-periodic-fields/code/wdj0008-2541-not-a-blap/brightness.csv
    label: 238 measurements from Gaia, ZTF, Pan-STARRS, SkyMapper and DECam
  - path: findings/followups/gaia-periodic-fields/code/wdj0008-2541-not-a-blap/colours.csv
    label: Ten catalogue brightnesses and the model stars
  - path: findings/followups/gaia-periodic-fields/code/wdj0008-2541-not-a-blap/make_figure.py
    label: Draws the figure
  - path: findings/followups/gaia-periodic-fields/code/wdj0008-2541-not-a-blap/prepare.py
    label: How the two tables were made (needs the raw data)
  data_inputs: Gaia DR4 epoch photometry (ESA); ZTF light curves (IRSA); Pan-STARRS1 DR2 detections and GALEX (MAST); SkyMapper DR4; NOIRLab Source Catalog DR2; TMAP models and filter curves (SVO); Montreal white dwarf colours
coords:
  ra_deg: 2.185664
  dec_deg: -25.695222
images:
  figure: findings/followups/gaia-periodic-fields/assets/wdj0008-2541-not-a-blap/figure.webp
  figure_caption: 'Left: four surveys folded on Gaia''s period and time of maximum; the curve is fitted to Gaia alone. Left out of the drawing: one Gaia visit with an error of 0.28 mag and six outlying ZTF points. Right: the star''s ten brightnesses and three hydrogen model stars, all set to the same visible light.'
evidence:
- label: Cycle
  value: 2187.5475 ± 0.0007 s = 36.4591 minutes (Gaia, 78 visits); 0.058 ± 0.003 mag to either side of average
- label: Ground surveys without Gaia
  value: 36.4592 minutes is the best of 6.1 million trial periods from 7 minutes to 12 hours
- label: Temperature
  value: above about 60,000 K, with or without a correction for dust; with it (E(B-V) = 0.017), 35,000 K gives chi-square 156 or more for 9 degrees of freedom, the best models 5 to 10
- label: Size
  value: below about 0.15 Suns in radius if bound to the Galaxy; a blue large-amplitude pulsator with this period needs at least 0.43
- label: Brightest
  value: BJD (TDB) 2458000.5157 + 0.02531884 n
---

## Findings
Xinghang Yu's entry lists Gaia DR4 2335510753509244032 (WDJ000844.56-254142.62) as a possible blue large-amplitude pulsator (a hot star that swells and shrinks every 7 to 75 minutes) and asks whether it is hot enough. Public data show that it is too hot.

- **The cycle is real.** ZTF, Pan-STARRS, SkyMapper and DECam, searched together without Gaia, give the same period. ZTF alone (86 points) favours other periods, as the entry notes, but at Gaia's period it shows the wave when Gaia predicts it (chance below 1 in 1,000).
- **One smooth wave.** Gaia shows no second wave at half or twice the period (each below 0.008 mag, 95 percent).
- **Too hot.** Blue large-amplitude pulsators have 20,000 to 35,000 K (Zhang et al. 2025, arXiv:2509.21784). Ten brightnesses from the far ultraviolet to the z band need more than about 60,000 K, under hydrogen, helium or blackbody models, with or without a small dust correction. The best fits lie above 100,000 K. Gaia DR4's automatic estimate of 10,331 K cannot be right: even a 20,000 K star fails these brightnesses (chi-square above 1,000 for 9 degrees of freedom, after the dust correction).
- **Too small, unless it is leaving the Galaxy.** A pulsator of that class with this period would have a radius of at least 0.43 Suns (for 0.25 solar masses or more). To look this faint it would be at least 18 kiloparsecs away, and its motion on the sky would mean over 700 km/s, above the escape speed there (at most 545 in the Galaxy models we tried). A star bound to the Galaxy must be closer than about 12 to 15 kiloparsecs, so smaller than about 0.15 Suns: a very hot white dwarf, or a small hot star about to become one.

| Ruled out | Why |
|---|---|
| Blue large-amplitude pulsator | Temperature; the size points the same way |
| A Gaia artefact | Ground surveys alone find the same period |
| A neighbour's light | The nearest other Gaia star is 45 arcseconds away |

## Still open
- **The cause.** A spot on a spinning star: the 175,000 K star RX J0122.9-7521 has a 41-minute cycle (Sowicka et al. 2023, arXiv:2309.16537), read as its spin (Mackensen et al. 2025, arXiv:2507.10314). Slow, non-radial pulsation: GW Vir stars, at 80,000 to 180,000 K, have periods of 5 to 100 minutes (Pietrukowicz et al. 2025, arXiv:2502.17577). Or a close pair: Gaia J1310-5319, a white dwarf taking gas from a hot subdwarf, has a 36.4-minute orbit (Burdge & Householder 2026, arXiv:2612.20959), but its light has two unequal dips per orbit, not one smooth wave. A hot star that heats one side of a small companion would show one smooth wave, so a close pair is not ruled out. A spectrum would help most; we found none in SDSS DR20 or among ESO's reduced spectra.
- **The clock.** In Pan-STARRS (2010 to 2014) the wave comes 0.15 ± 0.04 of a cycle early, so our test at Gaia's predicted moment fails there (chance 0.08). The period may drift, but we do not claim it.
- **The ultraviolet** is one short GALEX look. There the star is slightly bluer than every hot SDSS white dwarf we compared it with (list of Kleinman et al. 2013), so how far above 60,000 K it lies is uncertain. Without GALEX, 35,000 K still fails (chi-square 66 or more for 7 degrees of freedom, after the same dust correction).

## Already known
Listed as a white dwarf candidate (Gentile Fusillo et al. 2019, 2021) and a hot subdwarf candidate (Culpan et al. 2022). On 27 December 2026 we found no other report of the cycle in Skydex, GitHub, ADS, arXiv, VSX, VizieR or our Zenodo index of 26 December. SIMBAD was offline.

Measured by Haden Wasserbaech, working with Claude AI agents. Data: Gaia DR4 (ESA/Gaia/DPAC); ZTF (Bellm et al. 2019) via IRSA; Pan-STARRS1 (Chambers et al. 2016) and GALEX (Bianchi et al. 2017) via MAST; SkyMapper DR4 (Onken et al. 2024); NOIRLab Source Catalog DR2 (Nidever et al. 2021). Models: TMAP (Werner et al. 2003; Rauch & Deetjen 2003) and filter curves via the SVO; Montreal colours (Holberg & Bergeron 2006; Bédard et al. 2020).
