---
parent: white-dwarfs-gaia-caught-switching-off
id: nineteen-clocks-confirmed
title: "All 13 clocks confirmed in new images, six more stars get periods, and one pair is weighed"
kind: follow-up
author: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3), with Claude Opus 5.6 (Anthropic)
date: 2026-12-27
summary: "Public ATLAS images show all 13 white dwarfs dark at the predicted times. Six more get periods from 1.69 to 36.75 hours. The 5.85-hour white dwarf weighs 0.56 Suns (0.43 to 0.69). No clock has measurably drifted."
reproduce:
  command: python3 findings/followups/white-dwarfs-gaia-caught-switching-off/code/nineteen-clocks-confirmed/check.py
  files:
    - path: findings/followups/white-dwarfs-gaia-caught-switching-off/code/nineteen-clocks-confirmed/check.py
      label: "Rechecks the eclipses, the timing, the mass and the LISA estimate"
    - path: findings/followups/white-dwarfs-gaia-caught-switching-off/code/nineteen-clocks-confirmed/RULES.md
      label: "Tests and pass marks, written before measuring, with dated notes"
    - path: findings/followups/white-dwarfs-gaia-caught-switching-off/code/nineteen-clocks-confirmed/numbers.json
      label: "Clocks, eclipse lengths, detections and limits of the 19 stars"
    - path: findings/followups/white-dwarfs-gaia-caught-switching-off/code/nineteen-clocks-confirmed/atlas_light.csv
      label: "ATLAS light in and around the eclipses"
    - path: findings/followups/white-dwarfs-gaia-caught-switching-off/code/nineteen-clocks-confirmed/season_times.csv
      label: "Eclipse times by season"
    - path: findings/followups/white-dwarfs-gaia-caught-switching-off/code/nineteen-clocks-confirmed/atlas_photometry.py
      label: "ATLAS download and photometry, for reading"
    - path: findings/followups/white-dwarfs-gaia-caught-switching-off/code/nineteen-clocks-confirmed/clock_tests.py
      label: "Period tests, timing and eclipse fits, for reading"
    - path: findings/followups/white-dwarfs-gaia-caught-switching-off/code/nineteen-clocks-confirmed/period_search.py
      label: "Period search on half of the nights, for reading"
    - path: findings/followups/white-dwarfs-gaia-caught-switching-off/code/nineteen-clocks-confirmed/limits.py
      label: "Limits on the hidden bodies, for reading"
    - path: findings/followups/white-dwarfs-gaia-caught-switching-off/code/nineteen-clocks-confirmed/red_dwarf_speeds.py
      label: "Speeds and masses from the SDSS spectra, for reading"
  data_inputs: "ATLAS survey images from the NASA PDS archive (CATCH, Hawaii, Chile and South Africa, 2015 to 2026); TESS full-frame images; Gaia DR4 per-detector light; NOIRLab Source Catalog DR2; SDSS DR20 spectra; DESI DR1 spectrum 39627769390304554"
images:
  figure: findings/followups/white-dwarfs-gaia-caught-switching-off/assets/nineteen-clocks-confirmed/eclipses.webp
  figure_caption: "Animated. Twelve of the 19 stars in real ATLAS images, stacked by the predicted clock. Each star vanishes between its orange marks while its neighbours stay. Orange labels mark new periods."
evidence:
  - label: Published clocks
    value: "13 of 13 confirmed in ATLAS, 14 to 35 sigma; none of 1,500 wrong periods per star does as well"
  - label: New clocks
    value: "1.6925, 1.8870, 5.2460, 10.9625, 13.2690 and 36.7522 hours, 10 to 27 sigma"
  - label: First masses
    value: "5.85-hour pair: white dwarf 0.56 Suns (0.43 to 0.69), red dwarf 0.113 +- 0.005"
  - label: Drift of the 45.56-minute clock
    value: "none; period change below 1.8e-12 seconds per second over 13 years"
  - label: LISA
    value: "45.56-minute pair: signal to noise 0.2 to 1.4 in 4 years for likely masses, too weak"
---

## Findings
The parent entry left two periods unclaimed, had two weak ones, and gave no masses. We wrote down the tests first, then measured the 19 stars and three others in about 73,000 ATLAS survey images that had played no part in the original search.

**All 13 published periods are right.** Each star is dark in ATLAS at the predicted times.

**Six more stars have periods.** The first two were listed as "likely" in the parent entry.

| Gaia DR4 | Name | Period (hours) | Mid-eclipse (barycentric MJD, UTC) | ATLAS | Hidden body |
|---|---|---|---|---|---|
| 1831493390690161536 | WDJ203258.20+242849.11 | 5.24596837(15) | 59035.11035 | 27 sigma | about M5 |
| 4978552130464190976 | WDJ001510.25-461626.54 | 10.96250389(37) | 59391.41811 | 17 sigma | about M3.5 |
| 6132691069323722112 | WDJ124514.66-441556.46 | 1.88698000(4) | 59284.93869 | 24 sigma | about M5 to M6 |
| 2385330827954851840 | WDJ232010.00-222838.74 | 1.69254872(7) | 57199.67273 | 12 sigma | later than about L1, so probably a brown dwarf |
| 5601071149978145792 | WDJ075531.11-275308.56 | 13.268971(4) | 57824.37931 | 10 sigma | about M5 to M6 |
| 5822429297667454720 | WDJ155055.25-660447.58 | 36.752211(11) | 58648.65576 | 12 sigma | about M4 to M5 |

The last three periods come out on top when only every second ATLAS night is searched. The other nights then show the dips at 8.0, 6.9 and 9.1 sigma, and TESS shows them too, at 3.5, 3.8 and 6.1 sigma. Types come from brightness and colour, so they are estimates.

**The likely brown dwarf.** WDJ232010.00-222838.74 circles its companion every 101.55 minutes. VISTA does not see it in J (limit about 20.0). At Gaia's distance of about 305 parsecs, uncertain by 16%, a red dwarf should have shown up. The eclipse needs a body of at least 0.06 solar radii. A spectrum is needed to be sure.

**One star is part of a triple.** WDJ001510.25-461626.54 shares its distance and motion with a Sun-like star 13.8 arcseconds away, a pair already listed by [El-Badry, Rix and Heintz (2021)](https://doi.org/10.1093/mnras/stab323). They are about 6,700 au apart.

**A first weighing.** Three public SDSS exposures of the 5.85-hour pair (5569113672717935104) show the red dwarf slowing from +201 to +33 km/s in 40 minutes, as the eclipse clock predicts. Its orbital speed is 253 +- 29 km/s. The white dwarf weighs 0.56 Suns (0.43 to 0.69) and has a radius of 1.33 (1.14 to 1.53) times Earth's. The red dwarf's 0.113 Suns comes from its infrared brightness.

![Left: eclipse times of the 45.56-minute pair stay within seconds of a steady clock from 2013 to 2026. Right: red dwarf speeds in the 5.85-hour pair with the fitted orbit.](findings/followups/white-dwarfs-gaia-caught-switching-off/assets/nineteen-clocks-confirmed/timing-and-mass.webp)

**No clock has drifted.** For the 45.56-minute pair, 14 seasons fit a steady clock to a few seconds. Gravitational waves should shorten its period by only about 1e-13 seconds per second, over ten times less than we can see. One star needs watching: a drift of the 5.246-hour clock improves the fit by 25 in chi-square, exactly our mark, but by only 15 when one season is left out, so we do not claim it.

**Not a LISA source.** The 45.56-minute pair is too light. Even with a white dwarf of 1.2 Suns and a donor of 0.1, the signal to noise stays near 3 after four years.

**Limits on the hidden bodies.**
- 71.12-minute pair: a body that fits inside its orbit and blocks the light for 312 seconds must have at least 0.13 times the white dwarf's mass and 0.11 solar radii. That excludes planets and light brown dwarfs and puts it near the border between brown dwarfs and stars.
- 45.56-minute pair: donor at least 0.033 solar radii and 0.006 times the white dwarf's mass.
- 84.06-minute pair: the disc's outer edge moves at 586 +- 9 km/s, which puts it close to the largest size the companion's pull allows.
- No outbursts in 337 to 1,084 ATLAS nights per star, for the 13 stars with clean images.
- The light left in eclipse is redder than the white dwarf in the 5.85-hour and 10.96-hour pairs, as expected for red dwarfs.

## What did not work
- Gaia DR4 6394026463344744448 has a likely period of 1.782043 hours. It reaches 4.8 sigma on the unused nights, just short of our mark of 5. TESS (3.8 sigma) and the only faint one of 96 DECam exposures agree with it.
- 6703185008242300416 and 6229259899982229120 still have no period. The second has too bright a neighbour in ATLAS.
- SDSS spectra of the 3.89-hour pair (6491800015151849984) are too noisy for a speed.
- ATLAS light levels in crowded fields are uncertain by up to 20%, so a few eclipses come out slightly below zero.

## Changes to the plan
Two quality cuts were added after a first look at one star, without using its clock. The search method for the last three stars was changed after the old one gave a fraction of the true 36.75-hour period. That period was first seen with all nights, then found again on half of them. RULES.md has the dates.

## Earlier work
Danielius Stasiulis also found ten of the 13 periods ([entry](https://skydex.org/sixteen-white-dwarfs-eclipsed-gaia-decam-tess)), and the eclipse times agree within 16 seconds. A Gaia DR4 table (`vari_classifier_feature`) already holds the frequencies of nine of the 19 stars, among them the 13.27-hour and 10.96-hour ones, without calling them eclipses. We found no earlier report of the six new ones in OpenAlex, Zenodo or Skydex on 27 December 2026. VSX has none of the last three.
