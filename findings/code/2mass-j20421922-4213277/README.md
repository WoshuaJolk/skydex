# Files for 2MASS J20421922+4213277

`uv run --with numpy,pandas python check_numbers.py` works out the numbers on the page from the tables here. It needs no downloads and takes a few seconds.

| File | What it is |
|---|---|
| `check_numbers.py` | the numbers on the page |
| `make_figure.py` | the figure and the three radio pictures |
| `measure_vlass.py` | radio brightness on the VLASS images (needs the images, see the top of the file) |
| `gaia_rows.csv` | the star in Gaia DR4 and DR3 |
| `rfc_line.txt` | the radio source in the Radio Fundamental Catalogue, release 2026d |
| `shifted_positions.csv` | control: all 23,866 radio positions of that catalogue moved by 60 arcsec north, south, east and west, and the number of Gaia DR4 sources found near them |
| `vlass_fluxes.csv`, `vlass_pixels.csv` | result of `measure_vlass.py`: star and seven comparison sources; the pixels around the star |
| `xray_sources.csv` | the 11 sources of the Swift catalogue LSXPS within 20 arcmin |
| `fermi_rows.csv` | the gamma-ray source in 4FGL-DR4 and in the 16-year list FL16Y |
| `gaia_spectra.csv` | mean Gaia DR4 spectra, 846 to 870 nm: the star, three cool stars of the same field, and the O-type star Cyg OB2-9 |
| `gaia_visits.csv` | place of the star along the scan direction on each Gaia visit |
| `path_comparison.csv` | the same path fit for 56 comparison stars, most of them red and of similar brightness, in the same part of the sky |

## Radio brightness, measured three times
Three separately written recipes on the same quick-look images gave, for 2017, 2020 and 2023: 11.6, 7.9 and 17.4 mJy (beam-shaped source with free position, this folder); 11.4, 7.8 and 17.1; 11.7, 7.7 and 17.5. The sources above 4 mJy were mostly 5 to 15% fainter in 2017 than later, a small error of the brightness scale of that first epoch. It does not matter for a factor of 2.2. The source is not in the census of 3 GHz variables of Gordon et al. (2026), which compares the first two VLASS epochs.

## The curved path, fitted three times
| Fit | F for a steady acceleration | Largest F among comparison stars |
|---|---|---|
| this folder | 22 | 17, 11, then 3 (56 stars) |
| second | 25 | 1.4 (14 stars) |
| third | 23 | 17 (44 stars) |

The first and third share comparison stars. A bent path means a companion or a blended neighbour whose share of the light changes. The star itself varies by about 0.05 mag, so a fixed neighbour can explain part of the bend. An orbit was tried, but its period and shape are not determined, so none is given.

## The spectrum
The band made by matter between the stars should lie at 862.3 nm and appears at 863.1 nm in this star. The wavelength scale of this one spectrum is therefore off, as if by a speed of about 270 to 300 km/s. The probable cause: Gaia's automatic processing found a speed of -307 km/s for this star and marked it as not valid (DR4 table `all_source_rvs`); correcting a spectrum for that speed would put the band at 863.2 nm. The calcium lines were searched for at every speed up to 600 km/s, so this does not hide them.

Weak calcium alone does not prove a hot star: two long-period variables of the field reach only 0.22 and 0.23, and a third, whose wavelength scale is off by more, 0.14. Gaia's low-resolution red spectrum rules out an M star: apart from a smooth dust curve the star follows five O and B stars of the cluster Westerlund 1 to 0.8 to 2.1%, and three M supergiants there only to 5.6 to 6.6%. By itself that spectrum does not separate O and B stars from A-type supergiants (1.6%) or from every ordinary red giant (2.3%); for red giants the calcium lines do.

## Temperatures in catalogues
Gaia DR2 gives 3,280 K, Gaia DR3 4,600 K, Huson et al. (2025) 3,530 K, Zhang et al. (2023) 3,850 K, and Gaia DR4 labels the star a long-period variable. As a test, 116 O, B and Wolf-Rayet stars of known type in the dusty cluster Westerlund 1 (Clark et al. 2020, Negueruela et al. 2022) were looked up: Huson et al. put 92 of them below 5,000 K, Zhang et al. 93.

## The gamma-ray source
The star lies outside the 95% ellipse in both Fermi lists. 4FGL-DR4 gives a probability of 0.90 that the radio source is the counterpart; that number assumes a blazar. FL16Y (Ballet et al. 2026) names no counterpart (only "Cygnus Cocoon field", as for its neighbours), and we found no reason stated.

## Lists that contain the object
The date and the two radio bands of the precise position fit the VLBA programme BS262, a survey of gamma-ray sources without a known counterpart (PI F. Schinzel, 2018). Bruzewski et al. 2021 list the VLASS source.

4LAC-DR3 (Ajello et al. 2022) and 4FGL-DR4 (Ballet et al. 2023): blazar candidate. Kudenko et al. 2024: isotropic blazar sample. Kouch et al. 2026: CAZ catalogue of blazar-selected galaxies, and, in the second paper, possible counterpart of the neutrino IC201120A. Hämmerich et al. 2026: input list. Fan et al. 2022: classed as a flat-spectrum radio quasar by two of three criteria and as a BL Lac object by the third, overall a possible flat-spectrum radio quasar. Milliquas 7.2 (Flesch 2021): 68% quasar. MORX v2 (Flesch 2024): 76% quasar, 15% galaxy, 7% star, joined with the VLASS and Swift sources. Marton et al. 2016: young star candidate from infrared colours, with the radio source of 1990 named beside it. Beck et al. 2022 (WISE and Pan-STARRS colours): star, 99.8%, marked as an extrapolation. Gaia DR3: star, 100%. The NASA/IPAC Extragalactic Database lists the infrared source with the type galaxy.
