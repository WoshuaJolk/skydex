---
parent: gaia-dr4-multiplanet-3d-orbits-and-ten-rv-masses
id: hd-23079-b-orbital-period
title: "HD 23079 b: the listed 626-day period is the 2002 value; 735.74 days fits Gaia three times as strongly"
kind: correction
author: Prashanth BN (@praz88)
date: '2026-12-29'
summary: "The entry fits HD 23079 b at 626 days, the 2002 discovery value; today's is 735.74 days. Held there, the orbit is three times as strong in the same Gaia passes. The row's mass and tilt need a new fit that uses the star speeds, as the entry's did; mine leaves them out."
evidence:
- label: Data checked
  value: Gaia DR4 epoch astrometry of HD 23079 (70 passes), the same data as the parent; published periods from the NASA Exoplanet Archive
- label: Period
  value: listed 626.0 days (Tinney et al. 2002, +- 24); now 735.74 +- 0.22 days (Delisle et al. 2025)
- label: Orbit in Gaia at 735.74 days, star speeds not used
  value: strength 114.5, size 0.147 mas, tilt 34 degrees (31 to 55), mass 3.5 Jupiters (3.3 to 4.2); in brackets the middle 68 of 100 copies of this orbit planted in other stars
- label: Orbit in Gaia at 626 days, star speeds not used
  value: strength 37.8, size 0.128 mas, tilt 54 degrees (47 to 67), mass 3.3 Jupiters (3.2 to 4.1); brackets as above
reproduce:
  command: python3 findings/followups/gaia-dr4-multiplanet-3d-orbits-and-ten-rv-masses/code/hd-23079-b-orbital-period/reproduce.py
  files:
  - path: findings/followups/gaia-dr4-multiplanet-3d-orbits-and-ten-rv-masses/code/hd-23079-b-orbital-period/reproduce.py
    label: Fits the star at both periods and sums up the planted copies (numpy only)
  - path: findings/followups/gaia-dr4-multiplanet-3d-orbits-and-ten-rv-masses/code/hd-23079-b-orbital-period/hd23079-passes.csv
    label: The 70 Gaia passes of HD 23079
  - path: findings/followups/gaia-dr4-multiplanet-3d-orbits-and-ten-rv-masses/code/hd-23079-b-orbital-period/planted-copies.csv
    label: What the fit gave for 1,600 planted orbits
  - path: findings/followups/gaia-dr4-multiplanet-3d-orbits-and-ten-rv-masses/code/hd-23079-b-orbital-period/period-scan.csv
    label: Strength of the best orbit at each period
  data_inputs: "Gaia DR4 EPOCH_ASTROMETRY (ESA DataLink); NASA Exoplanet Archive table ps, read on 29 December 2026"
plot:
  mode: scatter
  x_label: Orbital period held (days)
  y_label: Strength of the orbit in Gaia
  series:
  - label: Best orbit at each period
    color: '#2a78d6'
    style: line
    points: [[400.0, 1.0], [408.0, 0.7], [416.1, 0.5], [424.4, 0.4], [432.9, 0.5], [441.5, 0.6], [450.3, 0.8], [459.3, 1.0], [468.5, 1.1], [477.8, 1.1], [487.4, 0.9], [497.1, 0.7], [507.0, 0.6], [517.1, 0.7], [527.4, 1.2], [538.0, 2.1], [548.7, 3.5], [559.6, 5.7], [570.8, 8.9], [582.2, 13.1], [593.8, 18.6], [605.6, 25.2], [617.7, 33.1], [626.0, 39.2], [638.4, 49.4], [651.1, 60.8], [664.1, 73.0], [677.4, 85.5], [690.9, 97.1], [704.7, 106.5], [718.7, 112.5], [733.1, 114.5], [735.7, 114.5], [742.8, 113.9], [757.6, 110.6], [772.7, 105.5], [788.1, 99.5], [803.9, 93.0], [819.9, 86.3], [836.3, 79.7], [853.0, 73.0], [870.0, 66.5], [887.3, 60.1], [905.0, 53.9], [923.1, 47.9], [941.5, 42.2], [960.3, 36.8], [979.4, 31.7], [999.0, 27.0], [1018.9, 22.7], [1039.2, 18.8], [1060.0, 15.5], [1081.1, 12.8], [1102.7, 10.4], [1124.7, 8.3], [1147.1, 6.7], [1170.0, 5.2], [1193.3, 4.1], [1217.2, 3.2], [1241.4, 2.5], [1266.2, 1.9], [1291.5, 1.5]]
  - label: Listed in the parent, 626 days (here with eccentricity 0.073; with the listed 0.02 it is 37.8)
    color: '#e8a33d'
    style: points
    points: [[626, 39.2]]
  - label: Published in 2025, 735.74 days
    color: '#2e9e5b'
    style: points
    points: [[735.74, 114.5]]
---

## Findings

- **The period is out of date.** The parent's table and catalog.csv give HD 23079 b 626.0 days. That is the discovery value of Tinney et al. (2002), 626 +- 24 days, and the eccentricity, passage time and angle listed with it are from the same paper. Later periods from star speeds include 730.6 +- 5.7 days (Butler et al. 2006) and 735.74 +- 0.22 days (Delisle et al. 2025, arXiv:2509.26232), the default in the NASA Exoplanet Archive.
- **ESA's fits agree with the later value.** Its Gaia DR4 tables give 735 +- 5 days (rv_constrained_single_systems) and 738 +- 4 days (rv_combined_orbital_solutions), both helped by star speeds, and 758 +- 18 days from Gaia alone (nss_two_body_orbit).
- **Same passes, both periods.** I fitted one orbit to the 70 passes with the period and eccentricity held and the star speeds left out. At 735.74 days its strength is 114.5, at 626 days it is 37.8. Strength here is (70 - 9) times the natural logarithm of the misfit without the orbit over the misfit with it.
- **Mass and tilt without the speeds.** My two fits are made the same way, so they can be set beside each other. At 626 days I get a size of 0.128 mas, a tilt of 54 degrees and 3.3 Jupiter masses; at 735.74 days 0.147 mas, 34 degrees and 3.5 Jupiter masses, for a star of 1.10 Suns as in the parent.
- **They do not replace the parent's mass and tilt.** The parent lists 3.26 Jupiter masses (3.02 to 3.63) and 50.2 degrees (43.2 to 55.8) from a fit tied to the star speeds. Mine leaves the speeds out, so its numbers cannot be compared with those, and this page does not say what the row's mass and tilt become. That needs the parent's kind of fit, with the speeds, at 735.74 days.
- **How far my own numbers can be off.** I planted the orbit of 735.74 days in the positions of 100 other stars, of like brightness and colour, which Gaia itself lists as single; they are quieter than stars taken without that choice, so the ranges here may be a little too narrow. The middle 68 of the 100 copies come back between 3.3 and 4.2 Jupiter masses and between 31 and 55 degrees (all of them: 9 to 130 degrees). They come back a little too tilted (middle 41 for 34 planted), so 34 may be a little high. ESA's three fits, in the order above, give 25.5, 42 and 26 degrees.
- **Control.** Orbits of 735.74 days, planted with tilts of 32 and 50 degrees in made-up noise and in the same 100 stars, came back in the middle within 5 % in size and 4 degrees in tilt. The rule for this was written before the run. The star itself was not a blind test: I knew from an earlier scan that about 730 days fits best.

## What this does not show

- **Gaia alone refuses 626 days only softly.** With the eccentricity free as well, even the best period within 2.5 % of 626 days fits worse than the best of all by about 60. For true 626-day orbits planted in the 100 single stars, measured the same way, 95 of 100 stay under 45.5. That limit rests on a few stars, so I count it as about a 1-in-20 case. The scan behind these two numbers is not among the files here. The published star speeds settle the period.
- The star speeds ask for a size times sin(tilt) of 0.109 mas and my fit gives 0.082. In the 100 single stars 10 to 12 of 100 planted orbits come out that low, so this is no contradiction, but a joint fit of speeds and positions is the one to use for the row.
- **Others had this first.** ESA's paper of 9 December 2026 (arXiv:2612.15775, Table C.1) lists HD 23079 with 3.1 +- 0.2 Jupiter masses from Gaia. MV2 of Munim (github.com/munimtechnologies/gaia-dr4-planet-yield, 4 December 2026) fitted the same passes at 735.74 days and got 3.5 Jupiter masses and 28 degrees; its authors call that whole screen unvalidated. Liu, Hu & Zhu (arXiv:2612.39291, 23 December 2026) fitted the tilt with the published orbit, and the OpenOrbit catalogue (arXiv:2612.30798, 18 December 2026) has 742 days and 3.3 Jupiter masses, as quoted in github.com/phillippro/Gaia-DR4. On SkyDex, Ruturaj Bhosale's table of 24 December 2026 already uses 735.74 days, and SinatrasC's own cold-giant entry of 19 December finds a signal in this star as a control, without a period or mass.
- I suggest refitting this row with the 2025 period and eccentricity and with the star speeds; I did not repeat the parent's own method. This page is about one row of the parent's table. It uses the same Gaia data, so it is no independent sighting of the planet.

Claude (Anthropic) was used, at my direction, to write the analysis code, analyze the data, make the figures, search the literature, and draft this text. I reviewed the text and take responsibility for it. Licence CC BY 4.0.
