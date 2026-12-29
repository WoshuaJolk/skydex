# The 2017 flare in the core of WISEA J025812.59-650453.8: data and code

`uv run --with numpy python measure.py` rebuilds the quoted numbers in a few seconds and writes `numbers.json` and `series.csv`. `uv run --with numpy,matplotlib,pillow python make_figure.py` draws the figure.

| File | Content |
|---|---|
| `gaia_passes.csv` | Gaia DR4 epoch photometry of source 4720093161938364416, 79 passes, Vega magnitudes, fluxes in electrons per second. Times are barycentric MJD on Gaia's own scale (TCB). Empty BP or RP: rejected by the archive |
| `gaia_spectra.csv` | Gaia DR4 epoch BP and RP spectra, raw samples. `place` is the position along the spectrum (pseudo-wavelength), `flux` in electrons per second and sample |
| `gaia_wavelengths.csv` | Wavelength for each place (GaiaXPy, DR4 scale) and Gaia's RP response there |
| `gaia_positions.csv` | One row per pass from the epoch astrometry: position along the scan, its error, scan angle |
| `controls_brightness.csv` | 65 galaxies within 6 degrees with G 19.4 to 20.4 and similar colour, and this one (last column 8.07): median flux of October 2017 to January 2018 over the median before July 2017 |
| `controls_lines.csv` | The line fit of `measure.py` on 85 nuclei with broad lines and SDSS redshifts and on 49 ordinary galaxies, before July 2017 and after September 2017, in electrons per second. In the 30 galaxies without a redshift it is made at the place of our line. `line_place_found`: strongest line found without giving the redshift |
| `wise.csv` | NEOWISE single exposures, 2014 to 2024 |
| `wise_field.csv` | Largest minus smallest season median, before July 2017 and from late 2021, for this galaxy and 195 other sources within 26 arcmin with W1 13.2 to 14.3 |
| `decam.csv` | Light within 1.5, 3 and 5 arcsec of the galaxy (`TARGET`), field stars and field galaxies in public DECam r images. Only ratios within one image mean something |
| `series.csv` | What the figure shows |

## The same quantities from separate analyses

| | `measure.py` | First agent | Second agent | Third agent, not told the result |
|---|---|---|---|---|
| Brightest visit over the quiet level | 8.9 (8.5 to 9.8 for other quiet levels) | 9.2 | 8.9 (8.5 to 9.9) | 8.9 |
| Line before July 2017 (10^-14 erg/s/cm2) | 0.44 +- 0.09 | 0.54 +- 0.10 | 0.49 +- 0.10 | 0.38 +- 0.14 |
| Line, December 2017 to January 2018 | 7.9 +- 0.6 | 8.3 +- 0.6 | 8.5 +- 0.6 | 7.8 |
| Line, July to December 2019 | 4.2 +- 0.4 | 4.5 +- 0.3 | 4.5 +- 0.3 | 4.5 to 5.2 |
| Redshift of the line | 0.0610 | 0.0619 | | 0.0611 |
| DECam r within 3 arcsec, late December 2018 (mag brighter) | 0.33 | 0.32 | 0.30 to 0.32 | 0.33 |
| The same, 7 December 2022 | 0.05 | 0.05 | 0.055 | 0.05 |

## Limits of the tests
- **Line before the flare.** The errors above are formal. The same fit finds false lines with a scatter of 0.2 in ordinary galaxies, hence "0.4 +- 0.2" on the page. The value depends on the background drawn under the line: a direct sum over straight backgrounds gives 0.6 to 0.8 (not in `measure.py`), and the peak is then 11 to 14 times stronger, not 15 to 20. The line also contains [N II], which Gaia cannot separate.
- **Passes left out.** Passes whose BP or RP flux the Gaia archive rejected are not used. Samples off by more than 4.5 sigma are clipped; this removes a cosmic ray hit in the red spectrum of 7 December 2014.
- **Line strength.** The conversion to erg/s/cm2 uses Gaia's published response and is good to about 10%. Measured against the added light alone, the line's equivalent width in the galaxy's frame grew from about 200 to 270 angstroms in October 2017 to 600 to 1,400 in 2019, depending on the analysis.
- **Redshift test.** All 82 nuclei with a line above 8 sigma come out right to 0.004 without giving the code the redshift. A line that grows in a flare can be shifted against its galaxy.
- **A second route to the redshift.** The first agent fitted the 0.76 to 3.8 micron spectrum of SPHEREx (2025 and 2026) with 12 model stellar populations and warm dust: best redshift 0.068, chi-square 87 for 68 points, against 91 at 0.060, 220 at 0.124 and 286 at 0.148. Other wavelength ranges gave 0.048 to 0.080, and 0.124 and 0.148 fitted worse in each. We repeated the fit but `measure.py` does not.
- **Second hydrogen line.** 3 to 5 sigma, at 511 to 515 nm; 516 expected.
- **Place.** The fit gives an offset of 3.0 +- 0.8 thousandths of an arcsecond (formal error). Extended galaxies can shift by such amounts, so we do not claim it.
- **DECam, December 2022.** Two more images of 8 December 2022 have the core too close to the edge of the detector and are not used.
- **Infrared.** W1-W2 was 0.41 to 0.59 before July 2017 and 0.69 to 0.93 from 2018.4 on. A star 8.4 arcsec east of the galaxy may add some constant light in WISE.
- **X-rays.** The nearest source in eRASS1 (December 2019 to June 2020) is 3.5 arcmin away. Sources down to 2 to 3 x 10^-14 erg/s/cm2 (0.2 to 2.3 keV) are listed around it. This is the depth of the catalogue, not a limit measured at the galaxy. Radio: no RACS source within 5 arcsec.
- **Distance.** H0 = 70 km/s/Mpc, matter 0.3: 273 Mpc for redshift 0.061. No correction for dust.
- **Known relatives.** Flares of nuclei that were already active are a known class (AT 2017bgt, Trakhtenbrot et al. 2019, Nature Astronomy 3, 242). Lasting H-alpha and warm dust are also known from supernovae in dense gas (SN 2010jl, Fransson et al. 2014, ApJ 797, 118).
