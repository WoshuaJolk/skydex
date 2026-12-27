# TIC 311502928, outer period: what each file is, and details left out of the page

| file | content |
|---|---|
| `measure.py` | analysis A: dips, controls, period and dates, from the tables below (numpy only, a few minutes) |
| `second_measure.py` | analysis D: the same with separately written code and separately reduced ASAS-SN data (numpy only, about a minute) |
| `gaia_transits.csv` | all 101 Gaia DR4 visits: time (BJD, TDB; converted from Gaia's TCB), transit number, G, BP, RP |
| `gaia_neighbours.csv` | 31 neighbour stars in the scan of 16 January 2016: usual brightness and offset in that scan (Gaia DR4 epoch photometry) |
| `asassn_visits.csv` | 5,348 ASAS-SN visits, 2016 to 27 December 2026 (analysis A): magnitudes fainter than usual, after removal of the 0.3676-day wave and slow changes |
| `second_visits.csv` | the same for analysis D |
| `asassn_images.csv` | the single images around the dates discussed, with every correction applied (analysis A) |
| `tess_dip.csv` | the TESS dip of April 2023, 20-minute means of our own light curve from public pixels |
| `comps.csv` | the 55 ASAS-SN comparison stars |
| `depth_model.py` | how deep the dip of December 2026 should be (numpy, scipy) |
| `fetch.sh`, `photometry.py`, `second_photometry.py`, `tess_dip.py`, `orbit.py` | download of the raw data, and the tables made from it |
| `make_figure.py` | the figure |

To rebuild the tables: `./fetch.sh raw`, unzip `raw/s64.zip`, then `photometry.py raw` and `second_photometry.py raw` (pandas), and `tess_dip.py` with the unzipped file (astropy). The two measuring scripts do not need this.

The orbit in `orbit.py` (used only for the light-travel delay of the pair) is from Doos 2026, https://doi.org/10.5281/zenodo.25114994 (CC BY 4.0).

## Flags

The bits are explained at https://asassn-v3.ifa.hawaii.edu/docs/flags.html. Images with a bad, saturated or negative pixel (1, 2, 16) are dropped. A visit is "flagged" when one of its images was not marked good (4) or is among the shallowest tenth (4096). ASAS-SN's own default view also hides the worst tenth in position fit (512) and in zero-point fit (1024). The middle image of camera bG on 21 February 2025 has the flag 512; it is the shallowest of the six (0.036 mag). With the default view the two cameras give 0.057 and 0.058 mag, and that night is still the only one of 1,103 half-days with every camera over 0.03 mag faint.

## Four analyses of the same public data

All were made by Claude AI agents. A is the first, D the last (27 December 2026); both are attached. B was made to break A, with its own code. C was made without seeing A or B; it could not get the ASAS-SN data, because the daily allowance for anonymous requests was used up. The code of B and C is not attached.

| | A | B (data to 26 Dec) | C (blind) | D |
|---|---|---|---|---|
| Gaia, 2016-01-16, G / BP / RP (mag) | 0.043 / 0.044 / 0.042 | 0.044 / 0.050 / 0.042 | 0.040 / 0.040 / 0.038 | 0.035 to 0.043 / 0.037 to 0.044 / 0.036 to 0.042 |
| ASAS-SN, 2025-02-21, two cameras (mag) | 0.057, 0.058 | 0.054, 0.057 | not done | 0.055, 0.058 |
| ASAS-SN, published date in Feb 2025, three cameras | -0.011, -0.005, -0.017 | -0.018, -0.007, -0.018 | not done | -0.019, -0.004, -0.014 |
| ASAS-SN, 2026-12-18 (mag) | 0.019 +- 0.020 | 0.013 +- 0.021 | not done | 0.023 +- 0.022 |
| ASAS-SN, 2026-12-23, 06 h UT, flagged | -0.010 +- 0.020 | -0.016 | not done | -0.014 +- 0.022 |
| Outer period (days) and 99.7% range | 664.79, 664.67 to 664.97 | 664.79, 664.65 to 665.02 | 664.80 +- 0.07 (Gaia and TESS only) | 664.79, 664.66 to 665.00 |
| ASAS-SN with the TESS dip, without Gaia (99.7%) | 664.61 to 665.04 | 664.61 to 665.06 | not done | 664.59 to 665.07 |
| Highest chi-square gain, ASAS-SN alone: star / 3,000 random orbit phases | 50.3 / 31.1 | 34.0 / 21.0 | not done | 37.5 / 22.4 |

The Gaia values of D span eight ways to model the pair's wave (2 to 6 harmonics, with or without a slow trend). In all of them that visit is the faintest of the 101 in every band. If the light-travel delay is ignored, the dip shrinks to about 0.03 mag, because the visit falls on a steep part of the wave; it is still the faintest visit.

ASAS-SN's own image subtraction also shows the dip of 21 February 2025: 0.060 +- 0.012 mag in one of the two cameras.

The eleven visits of 25 to 27 December 2026 are all flagged and lie between -0.023 and 0.013 mag. Two of them (26 December, 01:28 UT) are 1.5 hours before the preprint's alternative date of 26 December 02:55 UT, which has an error of 2.6 days; two more (07:52 and 07:58 UT) are 5 hours after it.

## How deep the dips should be

The preprint measures 3.68% in the TESS aperture and expects 5.2% (0.058 mag) without the light of neighbours. `depth_model.py` treats the pair as two spheres and lets its orientation on the sky vary: the depth on 18 December 2026 should be 0.83 to 1.13 times that of 21 February 2025, or 0.045 to 0.065 mag. B had found 0.86 to 1.13 with its own code.

## Checks that went against the result, or could not be made

- **18 December 2026.** The visit consists of three images: 0.044, 0.019 and 0.006 mag fainter in A. Comparison stars scatter by about 0.02 on them, against 0.008 to 0.015 in February 2025. With that error a dip of 0.055 mag is 1.5 (D) to 2 (B) sigma away and no dip about 1 sigma. A test on the star itself is less favourable: the camera (bo) has 235 other clean visits with three or more images, with a scatter of 0.011 mag. In A none of them lies low enough to turn a dip of 0.055 mag into the observed value, 2 do for 0.050 and 3 for 0.045; in D it is 1, 3 and 9.
- **The published range is not fully excluded.** For a dip of 0.05 mag, the visits of February 2025 rule out (chi-square over 9, both analyses) 666.24 to 666.98, 667.17 to 667.64 and 668.38 to 669.12 days; near 667.1 days the chi-square is 5. Periods from 667.7 to 668.1 days are not tested by any date. A period of 668.20 days, Gaia's own, is disfavoured only by other dates: chi-square 13 to 16, mostly from the flagged visits of 25 December 2026.
- Gaia's own orbit has a period of 668.20 +- 1.70 days, 2.0 sigma from ours.
- C had set two conditions beforehand: at least two line-ups besides TESS, and fewer than 1% of random orbit phases doing as well. With Gaia alone neither was met: only one line-up, and about 13% of random phases do as well, because one faint point is easy to hit.
- We could not test whether ASAS-SN sees the known TESS dip: its images inside that dip carry quality flags.
- The ASAS-SN rows of December 2026 are from the live pipeline and may still change. On 27 December, 10:13 UT, there was still only the one visit for 18 December.
- ATLAS has no image inside the dip of February 2025, and the star is too bright for it: its values scatter by about 8%.

## The other checks

- Gaia and ASAS-SN together: the ASAS-SN period puts the January 2016 line-up between 15 January 08 h and 17 January 01 h UT. Of the 101 Gaia visits, one falls on any line-up of such a period, and it is the one faint visit. A faint visit at an unrelated time would do so in 0.3% of cases; one of the 101 visits picked at random, in 1%.
- Gaia: the 31 neighbour stars have a median offset of 0.0002 mag in G; the largest, 0.011, belongs to a star that varies by itself. In BP or RP two of them deviate by more than 0.02 mag; both are brighter, not fainter. The flux error of the faint visit is normal.
- Times are at the Sun's barycentre. The eclipse is seen on Earth up to a few minutes earlier or later.

## Prediction made beforehand

The date of 18 December 2026 was written into our log on 23 December, 20:29 PST, from the dips of 2016, 2023 and 2025. The rows after 5 December were opened a minute later. We knew before that rows near 23 December existed, but not their values.
