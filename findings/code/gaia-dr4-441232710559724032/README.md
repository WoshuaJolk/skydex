# Gaia DR4 441232710559724032: files and method

Run `uv run --with numpy,pandas python measure.py` in this folder. It prints the measured numbers on the page and writes `numbers.json` and `curve.csv`.

| File | What it is |
|---|---|
| `light_sums.csv` | Raw light in a small circle on 195 public images, 2003 to 2026: the star (`star`) and 170 comparison stars (`c001` ...). Empty = blended, saturated or off the image |
| `stars.csv` | Those stars: Gaia DR4 places and motions, median Pan-STARRS magnitudes from January 2010 to January 2011 for the star |
| `photometry.py` | The program that added up the light, for all telescopes alike |
| `curve.csv` | The star's share of its normal light on every date |
| `gaia.csv` | Every usable Gaia DR4 visit. `day` + 55197 = MJD (TCB) |
| `gaia_like_stars.csv` | 255 stars of similar brightness and colour: mean share of their later light over the same months |
| `wise.csv` | unTimely catalogue, half year by half year, scaled with field stars. Empty = not in the catalogue |
| `panstarrs_detections.csv` | How often Pan-STARRS DR2 recorded each star of G 19 to 20 within 11.5 arcmin |
| `other_dates.csv` | Plates (USNO-B1.0) and 2MASS |
| `stamps.json`, `make_figure.py` | The four pictures, and the program that draws the figure |

**Method.** Each image is lined up with the Gaia places, then the light in a circle of 0.8 times the image sharpness is added up at the star's place, whether or not anything is visible there. The error is the scatter of the same sum at 200 empty places nearby. The comparison stars give each image its scale and colour term. Normal light is the Pan-STARRS level of 2010 to January 2011.

**Separate measurements.** The images were measured by programs written separately. The third did not know the numbers of the others.

| Date | This package | Second program | Third program |
|---|---|---|---|
| 12 December 2003, r | 0.95 ± 0.06, 0.94 ± 0.07 | 0.87 ± 0.05 | 0.90 ± 0.07, 0.98 ± 0.08 |
| 21 October 2011, CFHT r | 0.025 ± 0.007 | 0.025 ± 0.007 | 0.028 ± 0.008 |
| 30 November 2011, CFHT r | 0.014 ± 0.005 | 0.013 ± 0.004 | 0.015 ± 0.005 |
| Dark phase, mean | 0.018 ± 0.003 | 0.018 ± 0.003 | 0.019 ± 0.003 |
| 24 November 2014, r | 0.05 ± 0.03 | 0.05 ± 0.02 | 0.06 ± 0.03 |
| 3 December 2014, i | 0.22 ± 0.03 | 0.23 ± 0.03 | 0.23 ± 0.03 |

**Simpler sums for the dark phase.** The unweighted mean of the 36 red and infrared images is 1.4 ± 0.6%. Plain circles of 1 and 1.5 arcsec radius, scaled with the same stars in the same filter, give 1.8 ± 0.4% and 1.5 ± 0.6%. Pan-STARRS alone, weighted with the measured star profile, gives 2.2 ± 0.4%.

**The last 2 percent.** It is above zero by more than its error, but some empty places read as high, so it is not proven to be the star.

**Palomar, 3 January 2014.** Two red PTF images show nothing at the star's place (-0.03 ± 0.05 of normal). A green one gives 0.9 ± 0.4: too shallow to tell. Measured once only, so the page ends the dark phase on 15 December 2013.

**Green light.** The star is so red that its normal green level is an estimate from stars of the same colour. The page uses no green value.

**A mark in Gaia's data.** In 9 of the 12 Gaia visits below 70% of normal, most of the main detectors carry the processing mark 0x80; in none of the 80 visits near normal do they. The draft Gaia DR4 data model explains it as 'rejected in the source accumulation process': an outlier mark that affects only the star's average, not the visit values used here. A star that changes this much is expected to get it. WISE and the Pan-STARRS images of December 2014 show the star faint in the same period.
