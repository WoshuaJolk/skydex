# Hot stars that turn redder as they brighten: files

Work done by Claude AI agents with Haden Wasserbaech, 28 and 29 December 2026.

| File | Content |
| --- | --- |
| `stars.csv` | The 352 stars of the list |
| `visits_1.csv`, `visits_2.csv` | Their Gaia DR4 light curves, one row per visit |
| `sdss_halpha.csv` | H-alpha in every SDSS DR20 spectrum of the list and of the comparison stars |
| `spectra_figure.csv` | The three spectra of the figure |
| `ztf.csv` | Comparison of the brightness changes with ZTF |
| `all_2851.csv` | All hot stars that pass the rule, and why each is or is not on the list |
| `rule.py` | The rule |
| `measure_halpha.py` | The H-alpha measurement and the line width for one SDSS file |
| `check_numbers.py` | Applies the rule again to all 352 light curves and recomputes the counts (seconds) |
| `make_figure.py` | Draws the figure |

## The rule (`rule.py`)
It was set on a first sample of 2,304 stars and then applied with the same limits to the full set, behind a quick first cut for speed; that run found again 129 of the 154 stars that had passed in the first sample.
Transits less than one day apart are one visit; each visit has the median of G, BP and RP. Transits flagged by Gaia, with fewer than three usable CCDs, or in 35 short bad stretches of the mission were left out.
A star passes if it has at least 10 visits with colours, a brightness range (3% to 97% of the visits) of at least 0.04 mag, a slope of BP-RP against G of -0.04 or below at 5 errors (redder when brighter), a colour change of at least 0.01 mag, and an RP change larger than the G change (slope above 1 by 1.64 errors). The last point removes colourless changes diluted by steady light of a neighbour.

The errors come partly from random resampling. `check_numbers.py` uses the original random seeds (all 352 pass); with 12 other seeds 345 to 350 pass, and 337 stars pass every time.

"Hot" means type O, B or A in Gaia DR4 (`spectraltype_espels`; where empty, the temperature fit).

## From 2,851 to 352 (column `outcome` of `all_2851.csv`)
Cuts made after the first look at the results: rough or eclipsing light curves and a field towards the Galactic Centre left out; the Magellanic Clouds set aside; every star in a list of Be, Herbig or H-alpha emission stars (or candidates) removed (column `lists`; the H-alpha flag of IGAPS, Monguió et al. 2020, was looked up only for the 637 stars that our first search of the lists had left, and set there for six); rule applied a second time, to visits made afresh from the raw DR4 transits; only types O and B; slope not below -0.8; stars with another specific class in Gaia DR4, in VSX or in Skiff's spectral types removed; stars whose 2MASS colours are those of a cool star removed.

## Columns
`stars.csv`: `ra`, `dec` (degrees, Gaia); `range_g` (mag); `slope` of BP-RP against G with `slope_err`; `rp_slope` of RP against G with error; `gaia_dr4_ha_ew_nm`: Gaia DR4's own H-alpha width (`ew_espels_halpha`, negative = emission); `sdss_spectra`: number of SDSS spectra with signal to noise of 8 or better; `sdss_ha_ew_A`: their median H-alpha width (negative = emission); `sdss_net_emission`; `rix2026_ha_ew_A`, `rix2026_teff_K`: H-alpha width and temperature in the catalogue of Rix et al. 2026; `gaia_dr4_variable_class` and `vsx_type`: automatic classes, not checked by us; `similar_star_arcsec`: distance of the nearest other star within 5 arcsec that is at most 1 mag fainter in G (Gaia; empty: none).

`visits_1.csv`, `visits_2.csv`: `star` (number in `stars.csv`), `days` (since 2010-01-01, Gaia's time scale), magnitudes, errors of BP and RP.

`sdss_halpha.csv`: `ew_A`: width within 18 angstrom of 6564.6 (vacuum), negative = emission; `net_emission`: below -0.5 angstrom and below -3 errors; `peak`: highest point above the neighbouring light; `nii_6585_ew_A`: width at the nebular line [N II] 6585; `rix2026_ew_A`, `rix2026_teff_K`: H-alpha width and temperature in Rix et al. 2026; `line_kms` (list stars with net emission only): full width of the emission line at half height from a fit that allows for the star's own broad absorption line, not corrected for the instrument; `instrument_kms`: the instrument's own width there, from the SDSS file.

`ztf.csv`: stars north of -20 degrees, G 13.5 to 17, with a Gaia range of 0.08 mag or more after March 2018. ZTF magnitudes within 10 days of each Gaia visit were compared; `rank_correlation_other_star` is the same with the Gaia curve of another star.

## Comparison stars
Stars of Gaia type B (two of the 56 with good spectra are type A) from the same data files as listed stars, within 0.5 mag in G and 0.15 mag in BP-RP of one of them, that do not pass the rule. They were drawn for an earlier, longer version of the list. Known emission stars were not removed from them. They are cooler on average than the listed stars: median 14,200 K against 17,000 K in Rix et al. 2026 (42 and 50 of the stars with good spectra).

## Not attached
The shuffling test (true colours shuffled among the visits of each star: 1 of 107,124 light curves passes; 138 stars of the same files pass with their true colours) needs the full set of 2.67 million light curves.

## Data
Gaia DR4 (ESA Gaia, DPAC; CC BY-NC 3.0 IGO); Gaia DR3; SDSS DR20 (www.sdss.org); ZTF through the SNAD viewer (Malanchev et al. 2023); H-alpha widths and temperatures of Rix et al. 2026 (arXiv:2611.35632, Zenodo 23913922, CC BY 4.0); IGAPS (Monguió et al. 2020, A&A 638, A18); 2MASS; VSX (AAVSO); VizieR (CDS).
