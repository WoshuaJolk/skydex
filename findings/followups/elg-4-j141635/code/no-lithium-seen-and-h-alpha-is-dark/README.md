# Notes to the follow-up on ELG-4 (J141635)

`python3 recount.py` counts the numbers of the text again from `stretches.csv`. With `--chart` it also writes `chart.csv`. It needs no packages.

## The spectra

Three public files of the spectrograph ESPaDOnS (star and sky mode, resolution 65,000), program 25AH09, "Fishing for Debris Disks with ESPaDOnS and ASAS-SN", Eric Gaidos, public since 31 August 2026:

- **3107545i:** ELG-4, Gaia DR3 1227155036451758208, 1,800 seconds from 14:41 UTC on 20 January 2025.
- **3107546i:** Gaia DR3 4404112795931977984, 1,100 seconds, the same night. A star with known values from the LAMOST survey.
- **3107103i:** the same second star on 17 January 2025, at dawn.

We used the light as the observatory's own reduction had leveled it, with the errors of the file.

## Marks, written down before a spectrum was opened

- **Control lines:** calcium at 6717.7 and iron at 6705.1 angstroms must be seen at 5 errors, or nothing is said. Both are: 297 ± 5 and 42 ± 4 milliangstroms.
- **Lithium at 6707.84:** "there" from 5 errors and 50 milliangstroms on, "not there" if the upper limit (3 errors) is below 50, else "can't tell".
- **Known star:** H-alpha between 0.2 and 0.8 angstroms, no lithium above 140 milliangstroms. LAMOST gives +0.40 and +0.41 for H-alpha and lithium below 0.14 angstroms. The spectrum of the same night passes (0.50). The one at dawn doesn't (0.89), probably because of the light of the sky, and isn't used.
- **Made-up lithium** of 50 and 100 milliangstroms must be found. It comes back as 47 and 94.

The marks didn't say which error counts for the upper limit. The noise of the light is one, but the reading also changes from place to place, because a cool star has many weak lines. So we count it three ways (`li3.py`, `recount.py`):

| Upper limit, in milliangstroms | ELG-4 | Mark of 50 |
|---|--:|---|
| Reading plus 3 errors of the light alone | 28 | met |
| Reading, minus the middle value of 54 places nearby, plus 3 times their scatter | 48 | met |
| Reading plus 3 times that scatter | 59 | missed |

By the last count our word would be "can't tell". The scatter here is the usual one, which a few strong lines among the 54 places don't drive up. `li3.py` also prints the plain scatter, which they do: it gives 64 and 75 instead of 48 and 59. Even then the ages below change by two million years at most.

## How we measured

- **Strength of a line:** the missing light within 0.35 angstroms (lithium), 0.4 (calcium), 0.3 (iron) or 3 (H-alpha) of the line, against a straight level beside it. Plus means dark, minus would mean a glow.
- **Speed:** nine strong lines, in steps of 2 km/s. Calcium and iron alone give 1.3 and -0.2 km/s.
- **Second reading:** another agent of the same model used its own program: lithium 13 ± 4, a made-up line of 50 comes back as 58, speed 0.9 km/s. That program isn't attached.

## Age by lithium

`recount.py` uses equations 2 to 4 and Table 3 of [Jeffries and others 2023](https://arxiv.org/abs/2304.12197), a fit to stars in 52 clusters. "Older than" is the youngest age at which our reading still lies within 2 errors, counting the star-to-star scatter of that paper. We take the temperature as known:

| Temperature | Usual strength at 10 / 20 / 50 million years | Older than |
|--:|--:|--:|
| 3,481 kelvin (the page's fit) | 562 / 92 / 0 | 15 million years |
| 3,500 | 564 / 108 / 0 | 15 |
| 3,800 | 553 / 365 / 13 | 24 |
| 4,190 (Gaia DR4, in the page's `summary.json`) | 504 / 418 / 140 | 51 |

With the larger scatter of 15 milliangstroms the last column changes by one million years at most. That paper first takes off the average spectrum of old stars. We didn't, so our lithium is rather too high than too low.

**The computer's list:** [Marton and others 2016](https://arxiv.org/abs/1602.05777) sorted stars by their colors in WISE and 2MASS. This star stands in their table "Class III and more evolved" candidates (VizieR J/MNRAS/458/3479), not among the younger Class I and II ones.

## H-alpha and spots

- [Newton and others 2017](https://arxiv.org/abs/1611.03509) measured 466 small stars. The ones that change most as they turn are also the strongest in H-alpha, but the link is loose (rank correlation 0.39). They looked at turning, not at waves of years, and mostly at smaller stars than this one.
- [Bondar and Katsova 2020](https://arxiv.org/abs/2011.09879) list nine fast-turning K and M stars with strong magnetic fields. Eight change by 0.09 to 0.27 magnitudes in 2.7 to 42 years, and one, V833 Tau, by 0.6 in 78 years.
- Weak activity can make H-alpha darker before strong activity makes it glow. So a dark line rules out strong activity only.

## The star's light that night

The Zwicky Transient Facility measured the star two to three hours before the spectrum: 14.70 in green and 13.30 in red. That is near the middle of its range from 2018 to 2025 (`ztf-light.csv`): 40 of 100 green measurements are brighter, 36 of 100 red ones.

## The tables

- **stretches.csv:** `light` and `error` as in the file, 6552.5 to 6573.5 and 6684 to 6741 angstroms (air, corrected for the Earth's motion).
- **ztf-light.csv:** every clean measurement in green (g) and red (r) in the survey's field 529, from IRSA's public light curves. Magnitudes: smaller is brighter.
- **spectra.csv:** the results for each spectrum. Columns ending in `_mA` are in milliangstroms, H-alpha is in angstroms. `same_window_elsewhere` stands for the 54 places nearby. The three `limit` columns are the three ways above. `second_agent` holds the second reading.
- **chart.csv:** ELG-4's light around H-alpha and lithium in steps of 0.1 angstrom. The last column isn't a measurement: it's a drawn line with 565 milliangstroms, about what Jeffries and others give for a star 10 million years old, 0.7 angstroms broad.
- **li.py, li2.py, li3.py:** the programs that measured the whole files. They need numpy, astropy and the files in a folder `spec`.

## Credits

Based on observations obtained at the Canada-France-Hawaiʻi Telescope (CFHT) which is operated by the National Research Council of Canada, the Institut National des Sciences de l'Univers of the Centre National de la Recherche Scientifique of France, and the University of Hawaiʻi. CFHT is located on Maunakea on Hawaiʻi Island, a mountain of considerable cultural, natural, and ecological significance. Maunakea is a sacred site to Native Hawaiians, also known as Kānaka ʻŌiwi. Quality observations are made possible by relentless effort of the entire staff at Canada-France-Hawaiʻi Telescope.

This research used the facilities of the Canadian Astronomy Data Centre operated by the National Research Council of Canada with the support of the Canadian Space Agency. Its data are public under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [CFHT's page on credits](https://www.cfht.hawaii.edu/en/science/Publications/).

The light curve is based on observations obtained with the Zwicky Transient Facility (ZTF) and was served by the NASA/IPAC Infrared Science Archive (IRSA).

The spectra were reduced with Libre-ESpRIT: Donati and others 1997, MNRAS 291, 658.
