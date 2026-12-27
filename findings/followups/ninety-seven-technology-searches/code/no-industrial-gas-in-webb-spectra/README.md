# Files for "Do Webb's sharp spectra show gases of industry?"

`python3 numbers.py` works out the counts and limits from the four lists, without a network. It doesn't measure the spectra again.

`sf6.csv`, `cf4.csv`, `uf6.csv`: every tested spectrum. `pointing` and `target` as in the archive; `kind` as filed there; `speed` that was taken for granted (km/s, 0 or that of a Magellanic Cloud); `depth` of the band (plus: light missing, minus: extra light), its `error`, `score` (depth divided by error); best temperature `T` and speed `dv`; `noise`. For scores beyond 5: `verdict`, and the misfit (chi-square) of the best fit of the gas, of natural molecules, of one line, of three free lines, and of the gas with one line beside it. A difference of 25 counts.

`limits.csv`: for each target the smallest band that would have been noticed, as `depth` and as molecules per square centimeter (150 K for SF6 and CF4, 100 K for UF6). For UF6 targets with an alarm are left out.

## Small things that are not on the page

- **Data.** Finished spectra (level 3, `x1d`) of the MIRI instrument's medium-resolution mode, 6,032 files of 287 programs, state of 27 December 2026. 47 more programs, drawn by lot, were for practice.
- **Not tested:** other galaxies, supernovae, calibration stars, unknown sources, empty sky.
- **The fit.** Each spectrum is divided by a smooth curve. Eight patterns of the instrument, learned from the practice programs only, are fitted together with the band. Speeds: 0, 50 and 100 km/s either way. Temperatures: 100 and 296 K.
- **The error** is the typical answer of the same fit at about 20 colors where the band doesn't belong.
- **Strength for the limits:** 10 errors, for UF6 20, because weaker UF6 is often taken for diacetylene.
- **Cold UF6.** Our estimate from the triple point (337 K, 1.5 bar) and the heat of sublimation (49 kJ/mol): at 100 K about 100 molecules per cubic centimeter stay gas. The middle limit would then need a path of about 300 million km.
- **Natural molecules in the comparison.** SF6: ethylene, ammonia, water, OH, CO2, phosphine, N2O, H2O2, methane. CF4: methane, N2O, SO2, water, acetylene, H2O2, ammonia, phosphine, HCN. UF6: diacetylene, propyne, triacetylene, CO2, water, acetylene, HCN, ammonia, SO2, N2O, H2O2, OH. Each alone, with two speeds, or two together, at 100 to 1,000 K.
- **Planted gas** in 200 spectra per gas at the strength of the limits: all called; taken for natural 6% (SF6), 4 and 5% (CF4, dark and bright), 6 and 7% (UF6).
- **At colors where the band doesn't belong:** left over 0 of 6,664 (SF6), 0 of 7,686 (CF4), 4 of 7,232 (UF6).
- **Known lookalikes** in three disks (ISO-ChaI 147, J160532, Sz 28) and Titan: diacetylene recognized in all four. Ethylene in ISO-ChaI 147 only narrowly (5.2 errors, 5 were asked for). For SF6 and CF4 Titan's light was unusable. Our test program first printed "missed" for SF6, because it looked for one disk under a wrong name. The mark was met, and the plan's reader checked that before SF6 was opened.
- **The two undecided stars.** EGO G019.01-0.03 has a speed of 59.9 km/s by radio (Cyganowski et al. 2011), 45 km/s against the Sun. Diacetylene fits best at 50 km/s, UF6 at -100. At 50 km/s UF6 has a misfit of 432 to 433, natural gas 280. For the other, "101899", a second spectrum, mostly of the same light, came out natural. This was worked out after the result.
- **Line lists:** SF6, CF4 and UF6 from CaSDa (Dijon); natural molecules from HITRAN 2012 and 2016 and from iSLAT. They aren't attached.

Tables: CC BY 4.0. Program: Apache 2.0. The spectra belong to Webb's archive (NASA, ESA, CSA, STScI).
