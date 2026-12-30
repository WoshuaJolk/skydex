# Files for the follow-up on J2321-0342

`python3 check.py` counts most numbers of the text again from the tables here and says whether each is the one in the text. Plain Python, no network, a second.

| File | What it holds |
|---|---|
| `spectrum.csv` | DESI's spectrum: wavelength (vacuum, angstrom), brightness and error (10^-17 erg per second, square centimeter and angstrom) |
| `lines.csv` | The three wide lines: rest wavelength (vacuum), place, redshift, width at half height, strength (10^-17 erg per second and square centimeter) |
| `neighbors.csv` | J2321-0342 and twelve neighbors in four VLASS pictures: peak and whole brightness in mJy. `kind` says whether a neighbor is over 5 mJy, fainter (down to 2.5 mJy) or a streak |
| `vlass.csv` | J2321-0342 in the four passes, raw and scaled by the five neighbors over 5 mJy |
| `get_entry.py`, `get_spectrum.py` | Find DESI's entry and load the spectrum from SPARCL (one request each) |
| `lines.py`, `figure.py` | Fit the lines, draw the picture |
| `vlass.py`, `slopes.py` | Measure the VLASS pictures and the slope maps |

## Method

- **Spectrum.** Within 2 arcseconds of the page's place SPARCL has one entry: DESI Data Release 1, target 39627700024903765, class QSO, redshift 1.78362 ± 0.00024, no warning. 7 October 2021 is the middle of its exposures. SPARCL also holds SDSS, BOSS and DESI's early release, and none of them has a spectrum there. We didn't look for spectra elsewhere.
- **Earlier estimates of the redshift.** Gaia's Data Release 3 (June 2022), table of quasar candidates (VizieR I/356/qsocand), source 2634412371044969984: probability of being a quasar 0.994, redshift 1.784 (1.767 to 1.801) from its coarse spectra, with a quality flag set (16). Million Quasars catalog, version 8 (VizieR VII/294): SDSS J232119.77-034241.7, 1.780, taken from Gaia. Its version 7.2 of 2021 (VII/290) has an estimate of its own, 1.700. Looked up on 30 December 2026, after the lines were measured.
- **Mark, set before we opened the spectrum.** At least two wide lines within 3,000 km/s of DESI's redshift, each over 5 times its error and wider than 1,500 km/s. All three pass. Their places could move freely by 120 angstroms to either side.
- **Lines.** Rest wavelengths 1549.06, 1908.73 and 2798.75 angstroms (vacuum). C IV and Mg II are close pairs, taken as one line. Weaker lines beside C III] aren't separated, so its width is rough. The errors come from 30 made-up copies.
- **Gas in front.** The narrow dips are Mg II (7,084 and 7,102 angstroms), C IV (3,922 and 3,929), Fe II and others, all at redshift 1.533. Seen after the marks were set, while checking. We didn't look whether a list has them.
- **Pictures.** VLASS quick-look pictures `VLASSx.1.ql.T10t36.J232200-033000.10.2048.v1.I.iter1.image.pbcor.tt0.subim.fits` (x is 1 to 4) from the Canadian Astronomy Data Centre, saved as `vlass/qlx.1.fits`. The scale of each picture is the middle value of the neighbors against pass 1. The error is their scatter, at least 5 in 100. Mark, set before the look: "changed" means over 3 joint errors. The absolute scale of pass 1 is uncertain by 10 to 15 in 100.
- **Slopes.** VLASS's finer processing, `VLASSx.1.se.T10t36.J232200-033000.06.2048.v1.I.iter3...` (x is 2 or 3), saved as `vlass/sex.1.image.pbcor.tt0.fits` and `vlass/sex.1.alpha.fits`. At the brightest pixel +0.30 and +0.07. In the pixels over half as bright the mean is +0.24 and +0.04, with a scatter of 0.22 and 0.12. That scatter is the uncertainty in the text.
- **Distance.** Planck 2018: 67.66 km/s per megaparsec, matter 0.3097, flat. With 70 and 0.3 the light travels for 9.9 billion years.
- **Size and brightness temperature.** The largest size is a disk whose radius is the way light covers in the quasar's own time, r = c t / (1 + z). With the change of brightness S, the luminosity distance D and the frequency f this gives T = S D^2 / (2 pi k f^2 t^2 (1 + z)), with S = 11.6 mJy, t = 2.70 years, f = 3 GHz (8.35 GHz at the quasar). If the diameter instead of the radius is that long, T is 4 times higher. A smaller change (by 2 errors) gives 1.0 x 10^12.
- **Direction.** Light from a jet with the Doppler factor d looks d^3 times hotter by this formula. So d is at least the cube root of T over the jet's own temperature, and the sine of the angle to us at most 1 / d:

| The jet's own temperature | d at least | Angle at most |
|---|---|---|
| 10^11 kelvin | 2.4 | 25 degrees (28 with a change smaller by 2 errors) |
| 2 x 10^11, passed in outbursts (Homan and others 2006) | 1.9 | 32 degrees |
| 10^12, about the most such light can keep up (Kellermann and Pauliny-Toth 1969) | 1.1 | 65 degrees, or any with a change smaller by 2 errors |

## How sure is the return from 2023 to 2025?

| Neighbors that set the scale | By whole brightness | By peak brightness |
|---|---|---|
| Five over 5 mJy (chosen before the look) | 7.7 errors | 4.5 errors |
| Twelve down to 2.5 mJy (not planned) | 2.3 | 3.7 |
| Ten: the twelve without two streaks (seen after the look) | 3.7 | 7.1 |

The two streaks stand 14 and 29 arcseconds from a source of 1,000 mJy. In the pictures they are no sources, and the fit of one of them is empty in three passes. So the row with twelve can't be counted again from `neighbors.csv`. Avi Agola's table has 15 neighbors for this source, our five among them. Their scatter gives about 3 errors.

## What can't be counted again from here

The slopes, DESI's own redshift and the earlier estimates, the row with twelve neighbors, Avi Agola's values and the errors of the lines (run `lines.py` for these).

## Sources and thanks

- The page and its radio values: Nikolaj Gregorcic Möller. The four VLASS passes of this source and the slope +0.39: Avi Agola, follow-up on J0238+1549, 29 December 2026.
- Estimates of the redshift: Gaia Data Release 3, and Flesch 2023, "The Million Quasars (Milliquas) Catalogue, v8", Open Journal of Astrophysics 6, 49. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France.
- Homan and others 2006, Astrophysical Journal 642, L115. Kellermann and Pauliny-Toth 1969, Astrophysical Journal 155, L71.
- DESI Collaboration, "Data Release 1 of the Dark Energy Spectroscopic Instrument" (license CC BY 4.0). `spectrum.csv` is DESI's spectrum, with the errors worked out from its weights. This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI). DESI construction and operations is managed by the Lawrence Berkeley National Laboratory. This material is based upon work supported by the U.S. Department of Energy, Office of Science, Office of High-Energy Physics, under Contract No. DE-AC02-05CH11231, and by the National Energy Research Scientific Computing Center, a DOE Office of Science User Facility under the same contract. Additional support for DESI was provided by the U.S. National Science Foundation (NSF), Division of Astronomical Sciences under Contract No. AST-0950945 to the NSF's National Optical-Infrared Astronomy Research Laboratory; the Science and Technology Facilities Council of the United Kingdom; the Gordon and Betty Moore Foundation; the Heising-Simons Foundation; the French Alternative Energies and Atomic Energy Commission (CEA); the National Council of Humanities, Science and Technology of Mexico (CONAHCYT); the Ministry of Science and Innovation of Spain (MICINN), and by the DESI Member Institutions: www.desi.lbl.gov/collaborating-institutions. The DESI collaboration is honored to be permitted to conduct scientific research on I'oligam Du'ag (Kitt Peak), a mountain with particular significance to the Tohono O'odham Nation. Any opinions, findings, and conclusions or recommendations expressed in this material are those of the author(s) and do not necessarily reflect the views of the U.S. National Science Foundation, the U.S. Department of Energy, or any of the listed funding agencies.
- SPARCL is a service of NSF NOIRLab. The National Radio Astronomy Observatory, which runs VLASS, is a facility of the National Science Foundation operated under cooperative agreement by Associated Universities, Inc.
