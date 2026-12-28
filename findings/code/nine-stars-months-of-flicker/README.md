# Four stars that flickered for months, then calmed down, and five weaker cases: data and checks

`uv run --with numpy,pandas python measure.py` recomputes the numbers of the page from the tables here (one to two minutes) and rewrites `results.csv`. `make_figure.py` draws the figure (it also needs matplotlib and pillow).

"Rise" always means magnitudes brighter than the star's own quiet level. All dates are MJD.

| File | Content |
|---|---|
| `stars.csv` | The nine stars A to I, and star X (see below): positions, Gaia DR4 values, earlier listings, evidence (firm or weaker) |
| `gaia_visits.csv` | Gaia DR4 epoch photometry, one row per field transit; `clean` = 1 if used |
| `ztf_points_1.csv`, `ztf_points_2.csv` | ZTF g and r points without quality flags, stars A to H (SNAD copy, times already corrected to the Sun) |
| `asassn_nights.csv` | ASAS-SN: median per night and camera, relative to the camera's median |
| `tess_star_A.csv` | TESS sector 14 at star A, two separate reductions (first: in units of the star's own light, approximate; second: electrons per second) |
| `results.csv` | The strongest 100 days of each star, with the numbers of the page |
| `gaia_comparison.csv` | 331 Gaia light curves of stars within 10 arcmin and of similar brightness, judged in the same 200 days (plus those of star X) |
| `ztf_comparison.csv` | 224 ZTF light curves: neighbours within 60 arcsec, and comparison stars for B, E and G, judged in the same 100 days |
| `candidates_judged_by_ztf.csv` | The 64 Gaia candidates that ZTF can judge in both colours, with the outcome of the fixed test |
| `test_at_other_dates.csv` | The same test with the window moved to 497 other dates |
| `steady_stars_matched.csv` | 500 stars that Gaia calls not variable, matched to the stars in brightness and distance from the Milky Way plane, with Gaia temperatures |
| `positions.csv`, `position_test.py` | Where the added light sits (from Gaia's single CCD positions) |

## How the stars were found
1. Star A was noticed while reading the results of a search through Gaia DR4 light curves.
2. A fixed rule then looked for more. In windows of up to 200 days it asks for three or more bright visits, with a change of at least 0.05 mag inside one visit, BP and RP both brighter, and at most 10% bright and 10% faint visits outside the window. The rule was loosened until star A passed, so star A is no independent success of the rule.
3. The hits whose window reaches into the ZTF years were judged with ZTF. The test uses neither temperature nor a look by eye, but it was written after the stars had been picked by eye: the mean rise in the window must be above 0.01 mag, above every other window of the same length, and above 4 times their spread, in r and in g. 64 candidates can be judged in both colours, 8 pass. With the window moved to other dates the same test passes 1 time in 497.
4. Seven of the eight are stars A to G. The eighth, Gaia DR4 4203760543103036288 (magnitude 18.9, 4,800 K), rose in ZTF without extra flicker and is not listed.
5. H and I had their spell before ZTF began. They were picked from the earlier hits with their temperature in mind, so they say nothing about the temperature question. ASAS-SN shows both spells.
6. Star X (Gaia DR4 2026495351313282560, spell in 2015) is not counted. ASAS-SN shows a rise of 0.031 mag over 100 days against 0.011 in the next best 100 days here, but a second analysis with another window found it no larger than elsewhere.

## Firm and weaker spells
A spell is firm if three things hold. (1) ZTF, in red and in green light, has at least 20 nights before the strongest 100 days (more than 150 days before), inside them, and after them (more than 300 days after). (2) In each colour the mean rise is at least twice that of any other 100 days with 8 or more nights. (3) Gaia visits 2.4 to 8.4 hours apart differ in the spell at least 3 times as much as in quiet years. A to D pass, E to I do not (`measure.py`, part 9). The rule was set after the stars had been measured. The limit of 20 nights could be any number up to 25 with the same result. H and I had their spell before ZTF began and have one colour only.

Star E: ZTF has no data between 13 February 2020 and October 2022, and only 20 red nights after that. On 13 February 2020 there is one exposure in each colour, 38 minutes apart, both brighter (0.12 mag red, 0.16 mag green). A second spell of E is therefore not excluded. Gaia saw E quiet before its spell, from 2014 on.

## Checks
- **Second analysis.** All nine spells were measured again by a separate program. It was given the Gaia numbers of the stars and none of our results, so it did not search for the stars. It gives 186 to 367 days from first to last sign for A to G; `measure.py` gives 180 to 360 days.
- **Star A, 1.26 days.** The same period comes out of TESS (two reductions), ZTF r and ZTF g one by one. ZTF and Gaia together, without TESS, give 1.263 days with a better score than 100 trials with the nights in random order. From mid-2020 on, no such wave is left above 0.7% (r) and 1.2% (g).
- **Other stars.** No period is claimed for them.
- **Weaker rises.** `measure.py` (part 7) lists them. A was brighter in all four Gaia visits of 14 March and 10 April 2017, and H in three of four visits on 27 February 2015; of 77 Gaia stars of similar brightness near them, none was up by 0.025 mag in two or more of those visits.
- **Later years.** H and I had their spell before ZTF. ZTF saw H from 2018 to 2025: no 100-day mean is above 0.01 mag. I is outside the ZTF data we could read; ASAS-SN green light from 2018 on is noisier than its V light, and we do not compare the two.
- **One odd point.** A single ZTF exposure of B in green light (13 August 2023) is 0.75 mag brighter, and no second one was taken that night. We do not use it as evidence. It lies outside the drawn range of the figure, like a few other single nights.
- **Comparison stars.** "Extra flicker" means a scatter in the window at least 2 times (Gaia) or 1.5 times (ZTF) that outside it.
- **Neighbours.** The offset of the added light from each star is at most 3.0 mas, and below 0.01 arcsec at twice the spread for all nine (`positions.csv`). It exceeds twice the spread in one direction for A, B and D; we do not interpret this.
- **Microlensing.** In the Gaia DR4 table vari_classifier_result the preliminary classifier "Multiclass" gives A, C and E scores of 0.994, 0.962 and 0.969 for microlensing; 104,600 stars score above 0.9 there. The final classifier "Ovr" gives them 0.17, 0.87 and 0.91. None of the nine is in vari_microlensing (1,360 stars). The best curve of a single lens, with its strength free in each colour, leaves 3.4 to 12 times the quiet scatter in the Gaia visits of A to D, and 2.3 to 8 times in ZTF (`measure.py`, part 10). A normal event also has the same strength in every colour, which the green-to-red ratios of A to D do not fit. Lenses that are themselves double were not fitted.
- **Temperature.** Gaia's temperatures come from its low-resolution spectra and brightness (GSP-Phot). The range 6,850 to 8,000 K was set after the first stars were seen. 38 of the 500 matched steady stars (8%) lie in it; other ways of choosing comparison stars give 4 to 10%.
- **A prediction that failed.** ZTF cannot judge 293 of the first 331 hits; 292 have a temperature, and 32 of them (11%) lie in that range, much the same share as among hits in shuffled light curves (13 of 132, 10%). Many of those hits look like blends of neighbouring stars (in 151 of the 293 both BP and RP rise more than 1.5 times as much as G); this was not tested one by one. They are not counted as candidates.
- **Spectra.** LAMOST has a good spectrum of star H from 18 October 2014, before its main spell (obsid 255305084; F0, 7,057 K, log g 4.13), and an unusable one of star B (obsid 274105213, signal-to-noise 2 to 5). The list of optical spectra of SDSS DR20 has none of the nine.

## Credit
Gaia: ESA, DPAC. ZTF: Bellm et al. 2019, Masci et al. 2019, read through the SNAD copy (Malanchev et al. 2021). ASAS-SN Sky Patrol V3 (release 85548276addd484b): Shappee et al. 2014, Kochanek et al. 2017. TESS: Ricker et al. 2015, TESScut (Brasseur et al. 2019), MAST. LAMOST: Guoshoujing Telescope, National Astronomical Observatories, Chinese Academy of Sciences. Made by Haden Wasserbaech, working with Claude AI agents.
