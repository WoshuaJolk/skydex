# Notes on the tables and the program

`python3 check.py` judges the hydrogen line in all 23 stars and counts the numbers of the text again (plain Python, no packages, a few seconds). `python3 check.py --chart` also writes `chart.csv`.

## The tables

- **spectra.csv:** the spectra of 2010: names, classes, dates, papers.
- **light.csv:** the light of each star in each SPHEREx picture. `kind`: four (the page's stars), hot and cool (known answers), rejected (the page's rejected star 2MASS J17452590-2915489, here `GC`). Detector 4 sees 2.4 to 3.8 µm, 5 sees 3.8 to 4.4, 6 sees 4.4 to 5.0. `overflow_flag` is 1 if the star's middle is marked. `empty1` to `empty4` are four places without a star, 20 to 40 arcseconds away. An empty cell means: not measured, or the pixels were bad.
- **brightness.csv:** magnitudes of the four stars. The rows from 2010 to 2024 are the page's own table. Each SPHEREx visit has two rows: as measured, and with the difference to WISE taken off (0.061 at 3.4 µm, 0.146 at 4.6).
- **comparison_stars.csv:** seven hot stars in SPHEREx (middle value of the visits) and in AllWISE. WR 124 and WR 130 have no good visit at 3.35 µm.
- **mn39_second_measurement.csv:** MN39 measured by another agent, picture by picture.
- **ice.csv:** MN39 and two red neighbors from 3.86 µm on.
- **chart.csv:** the points of the chart, each divided by the level of its visit. MN39's level rises from left to right. The program takes that slope into account, the chart doesn't.

## The hydrogen line

All public SPHEREx pictures from May 2025 to October 2026. The telescope's own star shape is fitted together with the star's neighbors from 2MASS. All visits of a star get one height for the line, and each visit its own level and slope. The rules were fixed before the comparison stars were judged (one change, see Flags), and the four stars were opened last.

- **Level:** 3.90 to 3.98 and 4.12 to 4.18 µm. Cool giants have dark bands of silicon monoxide in between.
- **"Line":** at least 5 errors, at least 8 percent of the level, and 3 errors above the strongest of the four empty places.
- **"No line":** the 95 percent upper limit lies below 8 percent.
- **"Can't tell":** all else.

**Hot stars, known answer "line":** MN42, MN76, MN9, MN68 and MN79 (the same kind of shell) and the Wolf-Rayet stars WR 66, WR 124 and WR 130 show it. MN61 (4.9 errors) and MN83 (too bright) stayed open. **Cool stars, known answer "no line":** eight Mira stars from OGLE's list and the page's rejected star. Three are "no line", six "can't tell". The highest value is 0.05 ± 0.11.

**Flags.** OVERFLOW marks a pixel that went above about half of what it can hold. The handbook (version 2.0) fits the light from the readings before that, and doesn't have this flag in its list of what to leave out when measuring light. We changed our rule to that after we had looked at one comparison star, WR 66, and before any other. All four pictures of WR 66 on the line are marked, so the old rule would have dropped it. Without marked pictures MN90, MN47, MN39 and the three Wolf-Rayet stars can't be judged at 4.052 µm. MN42 and MN79 keep their height within the errors (1.52 ± 0.30 for 1.22, and 1.54 ± 0.12 for 1.44). The handbook's list also has PERSIST, an afterglow of earlier pictures. We ignored that one, because it covers most of the galactic plane.

**Picture by picture**, each against the level of its own visit: MN90 gives 2.11 ± 0.15 on 7 September 2025, 1.49 ± 0.14 on 31 March 2026 and 0.76 ± 0.09 on 7 September 2026. These errors are too small for one steady height, so the error of the common height (1.24 ± 0.17) is widened by the scatter. We claim no change of the line. MN39's four pictures scatter, too, from 0.16 to 0.67. MN47's two agree (1.67 and 1.81).

**Second line.** Hydrogen at 4.654 µm had no vote. MN90 has 0.60 ± 0.10 there, MN47 0.58 ± 0.11 and MN81 0.06 ± 0.03. In these three stars none of the pictures on this line is marked OVERFLOW. Without the one marked picture beside it MN90 has 0.60 ± 0.11. No cool star was measured there. In MN39 (-0.03 ± 0.18) it lies on the slope of the carbon monoxide ice band and can't be judged.

**Hump at 4.30 µm.** Helium has a line at 4.296 µm. We saw this hump after the measurement, so there was no rule for it. `check.py` divides the light between 4.284 and 4.308 µm by a straight line through 4.10 to 4.21 and 4.34 to 4.42 of the same visit, in pictures without the mark: MN90 1.54 and 1.55, MN47 2.08 (one picture), four hot stars (MN42, MN9, MN68, WR 130) 1.50 to 1.75, six cool ones 0.86 to 1.30 ± 0.16, MN81 1.00 and 0.94. In MN39 the carbon dioxide ice beside it spoils this place.

**An older measurement** by another program of our group gives the same words for MN81 and MN90. Its light values, put through this rule, give 0.42 and 1.20 (here 0.39 and 1.24). Its own heights are lower, 0.27 and 0.68: it compares each picture with neighboring stars and leaves marked pictures out.

**MN81's neighbor.** 2MASS lists a second star 1.6 arcseconds away with nearly the same light at 2.2 µm. That number is only an upper limit, so the star is left out of the fit.

## The brightness

For each visit a straight line through the light at 3.10 to 3.70 µm is read at 3.35, and one through 4.35 to 4.85 (without the hydrogen line) at 4.60. WISE's own bands are wider. Averaged over them, MN39 comes out about 0.2 magnitudes brighter at 3.4 µm and up to 0.1 fainter at 4.6, because of its steep color and the ice. The hot comparison stars then lie 0.06 and 0.10 below AllWISE (one color: 0.06 and 0.15). So the rise since February 2024 is 1.30 to 1.36 magnitudes at 3.4 µm and 1.19 to 1.29 at 4.6, without and with that difference taken off: 3.0 to 3.5 times as much light. No picture covers 3.55 to 3.84 µm or 5.0 to 5.3 µm; the light there is bridged or carried on (and the light below 3.0 µm, used here, isn't in `light.csv`). MN90's dip at 4.6 shrinks to 0.2 to 0.3.

**The second measurement of MN39** sums the light in a round opening of 12 arcseconds and compares it with 4 to 14 steady neighbors in the same picture. Those are mostly fainter than MN39. Judged by each other, half of them come out within 0.10 magnitudes of WISE, the worst 0.47 off.

NEOWISE's lists tend to make very bright stars too bright (above about magnitude 8 at 3.4 µm and 7 at 4.6). So MN39's highest points of 2014 to 2016 may be a little too high, and part of MN90's dip may come from that. MN39 in 2024 is too faint for this effect at 4.6 µm and at 3.4.

## The ice in front of MN39

It was noticed after the measurement, so there is no rule for it. The share is each picture's light between 4.250 and 4.272 µm, divided by the middle value of the same star's light beside the ice (4.10 to 4.21 and 4.31 to 4.42 µm) within 30 days.

- **Carbon dioxide, 4.26 µm:** 87 percent of MN39's light is gone. In the red star 94 arcseconds away it is 85 percent.
- **Carbon monoxide, 4.67 µm:** about half of MN39's light is gone. In another agent's check the same red star has this dip, too.
- **Water, 3.0 µm:** MN39's light falls steeply there, as water ice would make it.
- **A third red star,** 158 arcseconds away and faint, has lost about half at 4.26 µm, less surely (its six pictures give 35 to 73 percent), and shows no dip at 4.67.
- **Known cold clouds:** two ATLASGAL clumps lie 32 and 77 arcseconds from MN39 (AGAL331.402+00.176, AGAL331.384+00.151, both at -45 km/s, put at 2.8 to 2.9 kpc by Urquhart and others 2018). If the ice belongs to them, MN39 is farther away than that.
- **The other three stars** show nothing like it.

We looked for earlier papers on this ice in two web searches only.

## Other things we came across

- **VarWISE** names MN81 J183343.47-082335.5 and MN39 J161026.53-512125.5 and gives both the class "cv", which there holds novae, eruptive stars and outbursts of young stars. MN90 and MN47 aren't in it.
- **MN90, spectra at radio wavelengths:** ESO's archive has some from 13 July to 26 September 2021, during its brightening (APEX, program 0107.F-9308). We know of no paper on them.
- **Resolution of the 2011 paper's spectra:** about 1,200 (SOAR, May 2010) or 2,700 (Palomar, June 2010). It doesn't say which for each star. The page asks for 2,000.
- **MN90's power:** Arneson and others (2018) took that of a quiet star of this kind and got the distance from it and the size of the shell. They still think it "highly likely" that MN90 is an evolved, massive star, and they ask for a near-infrared spectrum.
- **Names:** Table 1 of [Wachter and others 2010](https://arxiv.org/abs/1004.0399) ties the WMD numbers to the 2MASS names. SIMBAD writes [GKF2010] MN81, not [GKM2010].

## What check.py doesn't count again

The light in the pictures itself, the averages over WISE's bands, the older measurement, the test of the second measurement on its neighbors, and what stands in papers and archives.

## Sources

SPHEREx (NASA, JPL-Caltech, IPAC), pictures from IRSA and Amazon. WISE and NEOWISE (NASA), magnitudes from the page by @SinatrasC with Paradigma Discovery Well. 2MASS, AllWISE and OGLE lists from VizieR. ESO Science Archive. Tables and text: CC BY 4.0. Programs: Apache 2.0.

Made with AI agents. No journal has reviewed it.
