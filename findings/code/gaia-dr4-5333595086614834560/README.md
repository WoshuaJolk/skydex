# Gaia DR4 5333595086614834560: files and method

Run `uv run --with numpy,pandas python measure.py` in this folder. It prints the numbers of the page and writes `numbers.json` and `all_dates_one_scale.csv`.

| File | What it is |
|---|---|
| `harvard_signals.csv` | The star (first row) and isolated field stars on 175 Harvard plates, 1897 to 1952: signal in units of 0.1, where 1 is the scatter of empty places on that plate. `blue`: B magnitude from Gaia (for the star itself: from its mean Gaia values) |
| `harvard_plates.csv` | Date of each plate, scatter of the star places, width of the star images, light centre of the star against its Gaia place (`dx` counts to the west) |
| `harvard_photometry.py` | Makes these two tables from the plate cut-outs of DASCH |
| `gsc_field.csv` | Guide Star Catalog 2.3 against Gaia for field stars within 10 arcmin (light of all Gaia stars within 4 arcsec added up) |
| `gaia.csv` | Every good Gaia DR4 visit of the star and of its neighbour (G, BP, RP) |
| `other_dates.csv` | All other dates. `low`, `high`: range of up to four separate measurements, or, where the neighbour may be included, with and without it |
| `image_photometry.py` | Measures the scanned Schmidt plates and the DECam images |
| `make_figure.py` | Draws the figure (run `measure.py` first) |

**One scale.** The figure gives magnitudes above the level of 2014-15 (Gaia G 17.80, BP-RP 1.14). In other bands that level is computed with the colour relations of the Gaia documentation: blue 18.98, V 18.07, red 17.55, I 17.04. For J (16.31) we used field stars of the same colour. Where the neighbour (3.4 arcsec north, I 16.64) is in the same image, its Gaia light was taken off.

**Harvard plates.** A plate is "good" if at least 85% of the isolated field stars of blue 15.75 to 16.25 are seen on it at 3 times the scatter. We measured 175 plates; two more could not be matched to the star places. Three other programs, one by an AI agent that was not told our numbers, agree: 63, 64 and 152 plates of 1928-1952 under their own rules, the star on none. Their limits for the average brightness in 1931-51 are blue 17.6 to 17.8.

**1904.** On plate a06715 the four programs find a trace of 2 to 4.5 times the scatter at the place of the star, which would be blue 17.4 to 17.8, about the limit of the plate. It may be real. Either way the star was at least a magnitude fainter than in 1902.

**1978 to 1998.** The Schmidt plates hold the star and its neighbour in one image. Four programs give, for the sum: blue 18.1 to 18.7 (1978), red 16.0 to 16.4 and infrared 15.5 to 15.9 (1982). On the red plate of April 1996 the star is nearly saturated: values from 14.3 to about 15.5, so only "bright" is certain. The date of the V value in the Guide Star Catalog (April 1987) is that of the plate: all field stars found only on it carry the epoch 1987.262.

**2006.** Raw 10-second images of the ESO/MPG 2.2 m telescope (programme 076.D-0396), measured by two programs: I 16.48 and 16.41 on 8 March, V 17.63 and 17.56 on 25 April.

**DECam.** i images, given on the I scale of the field stars. A second and a third program differ by at most 0.05 mag from the values here. In the source catalogue of NOIRLab the star also has g and r values; two of March 2016 are 0.5 mag brighter than others of the same days, on exposures where field stars scatter by 0.1 to 0.3 mag, and were not used.

**Colours of 2017 and 2018.** From Gaia's G, BP and RP and from its spectra visit by visit. In six wide bands from 360 to 966 nm the first peak is 1.6 to 1.8 mag above the level of 2014-15; the second is 1.2 to 1.3 mag in blue light and 1.4 to 1.5 in red.

**Not used.** The NOMAD catalogue gives blue 15.1 and V 14.8 for the star, from plates without a date; about one in ten of its field-star values of this kind is off by over 1.5 mag. SPM4 gives B 15.9 and V 15.4, but its paper says that such values can come from 2MASS. USNO-B1.0 lists blue 16.8, but its blue values are far too bright in this field: the 125 stars within 6 arcmin that have blue 18.0 to 18.7 by Gaia read 16.0 there (median).

**Group.** 20 bright blue stars of IC 2944 move by (-6.10, 0.71) mas a year with a scatter of 0.18; the star moves by (-5.90, 0.80) and its parallax is 0.328 +- 0.045 mas against 0.375. Of 19,396 field stars of G 17 to 18.5 within half a degree, 1.3% match as well. Dias et al. (2014) give the star a 98% chance of membership from its UCAC4 motion; Dias et al. (2006) gave 32% from UCAC2. Vioque et al. (2020) rate it 8% young star of intermediate mass, 22% classical Be star, 70% other.
