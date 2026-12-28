# J1203+1734 and three more iron-poor stars: files

`python3 measure.py` repeats the line fits in seconds (numpy only).

| File | Content |
|---|---|
| `lines_j1203.csv`, `lines_other_stars.csv` | The Keck/HIRES spectra around every measured line, in the star's own speed frame. `piece` counts separate stretches (one echelle order of one exposure); flux is divided by its median |
| `profiles_j1203.csv`, `profiles_other_stars.csv` | Model line shapes on a grid of abundances ([X/H]), smoothed to 9 km/s |
| `measure.py` | Fits the amount of each element from all its lines at once |
| `model_profiles.jl` | How the model lines were computed (Korg, MARCS atmospheres, one-dimensional, equilibrium) |

**Keck exposures** (Keck Observatory Archive, HIRES, decker C5, programmes U278 and U277, PI Adam Burgasser)

| Star | Gaia DR3 | Date | Exposures | Model temperature, gravity |
|---|---|---|---|---|
| J1203+1734 | 3925962298841977600 | 19 May 2025 | 6, 3.7 h: HI.20250519.20881, .24654, .27107, .29544, .33134, .35209 | 5,070 K, 1.9 |
| J1716+5700 | 1432834251389329792 | 2 May 2025 | 3, 1.3 h: HI.20250502.49949, .51485, .53022 | 6,570 K, 4.0 |
| J0743+6934 | 1098130473669689472 | 2 Nov 2024 | 2, 1.3 h: HI.20241102.44468, .46804 | 6,470 K, 4.0 |
| J1502+5844 | 1614192166040496512 | 3 May 2025 | 2, 1.3 h: HI.20250503.49653, .52089 | 4,700 K, 4.8 |

Reduced with PypeIt. Speeds use the night-sky lines as zero and are heliocentric.

**J1203+1734.** The values in the entry are the mean of these fits and of a second analysis with separate code at 5,090 K and gravity 2.2. The two differ by 0.05 for iron, 0.07 for carbon and magnesium, 0.3 for sodium and 0.15 for aluminium. The second analysis also sees silicon (10 sigma, here 3), chromium (4 sigma, -4.85, against a limit of -4.4 here) and hints of titanium and scandium.

**Realistic models.** The red points in the picture use approximate published shifts for stars of this kind: iron +0.3, sodium -0.5, magnesium +0.2, aluminium +0.6, calcium +0.15, titanium +0.15, chromium +0.45, carbon -0.5 (three-dimensional CH). They are not computed for this star.

**Supernova models.** 17,640 models of Heger and Woosley (2010, ApJ 724, 341) and 83,055 combinations made from them by letting a weak explosion mix a little of its core out ("mixing and fallback"). Free: the mass of gas that the debris was mixed into, not below the minimum of Magg et al. (2020).

**Acknowledgements.** This research has made use of the Keck Observatory Archive (KOA), which is operated by the W. M. Keck Observatory and the NASA Exoplanet Science Institute (NExScI), under contract with the National Aeronautics and Space Administration. The W. M. Keck Observatory is operated as a scientific partnership among the California Institute of Technology, the University of California and NASA, and was made possible by the generous financial support of the W. M. Keck Foundation. We recognise the very significant cultural role and reverence that the summit of Maunakea has always had within the Native Hawaiian community. ESA mission Gaia, processed by the Gaia DPAC.
