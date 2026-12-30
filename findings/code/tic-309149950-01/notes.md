# TIC 309149950.01 | Measurement notes

Strong Planet Candidate — NOT statistically validated. TRICERATOPS FPP = 0.0397, NFPP = 0.0254. Both exceed the validation thresholds (FPP < 0.015, NFPP < 0.001). Independent recovery of TIC 309149950.01, reported by Marc Faschian on ExoFOP on 11 December 2026. In sectors unseen by this hunt, QLP gives 1,330 ± 93 ppm. Custom TESSCut photometry includes an anomalous S95 event at BTJD 3901.308 (4,579 ± 476 ppm). With all events the unseen pixel depth is 1,317 ± 80 ppm (16.4σ), the difference-image centroid (east, north) is (+1.1″, +4.7″) = 3.2σ and joint Rp is 3.34 ± 0.21 R⊕. Excluding that event gives 1,210 ± 81 ppm (14.9σ), (-1.4″, +0.5″) = 1.7σ and Rp = 3.31 ± 0.21 R⊕. High-resolution transit imaging is required to distinguish the target from 5 capable Gaia neighbors within 30″. 42 quiet Gaia DR4 RV epochs give K = 0.50 ± 0.41 km/s, DR4 RUWE = 0.99.

Saurabh Prakash · Independent Researcher · GitHub @lightninGod100

## Priority and scope

Marc Faschian’s [ExoFOP upload](https://exofop.ipac.caltech.edu/tess/target.php?id=309149950), TIC309149950_vetting.pdf, gives P = 13.350312 ± 0.000025 d and BJD TDB 2459472.81858 ± 0.0017. Propagate our epoch back 21 cycles for comparison. The report uses overlapping TESS observations through S95. This is an independent analysis of a previously reported candidate. The 30 December 2026 snapshot had no TOI or CTOI entry. Local Skydex and archive searches were incomplete, with VSX access blocked. Absence from a list cannot establish priority.

## Fixed-ephemeris tests

The initial search found 1288 ppm at 13.350439 d. Refining only on S4, 8–10, 31 and 34–37 gave P = 13.350374813 d and BTJD 1418.1384430. All 18 hunt events were positive, with combined depth 1,478 ± 70 ppm. The hunt box of 3.193 h is shorter than fitted first-to-fourth contact. Positive depth denotes dimming. Odd and even give 1,558 ± 99 and 1,397 ± 99 ppm.

For each quality-zero time series we divide by a centered rolling median spanning at least 0.6 d or four box widths. Reject the first 0.25 d after gaps over 0.3 d and clip extreme excursions asymmetrically. Inverse variance weights use robust scatter inflated for duration-scale noise. Depth subtracts the local baseline at 0.75–2.5 box widths from center. Formal box errors omit baseline uncertainty. S4–S37 use crowding-corrected TESS-SPOC PDCSAP light curves. Later sectors use background-subtracted MAST TESSCut photometry without crowding correction (TIC contamination ratio 0.124).

| Sector | Depth ± error (ppm) | Events |
|---:|---:|---:|
| 4 | 1,531 ± 193 | 2 |
| 8 | 1,568 ± 191 | 2 |
| 9 | 1,616 ± 204 | 2 |
| 10 | 1,722 ± 235 | 2 |
| 31 | 787 ± 221 | 2 |
| 34 | 1,554 ± 203 | 2 |
| 35 | 1,462 ± 188 | 2 |
| 36 | 1,498 ± 271 | 2 |
| 37 | 1,528 ± 214 | 2 |
| 61 | 1,375 ± 231 | 2 |
| 62 | 1,197 ± 201 | 2 |
| 63 | 993 ± 235 | 2 |
| 64 | 830 ± 205 | 2 |
| 68 | No transit | 0 |
| 88 | 1,377 ± 251 | 2 |
| 89 | 1,304 ± 221 | 2 |
| 90 | 1,354 ± 231 | 2 |
| 95 | 2,493 ± 261 | 2 |
| 95 without BTJD 3901.308 | 1,700 ± 313 | 1 |

QLP SAP covers 15 events in eight unseen sectors. Pixels cover 16. S68 contributes no in-transit data. These products overlap and are never added together. At radii 1.2 and 2.8 pixels the corresponding depths are 1258 ± 72 and 1250 ± 105 ppm, falling to 1169 ± 73 and 1,219 ± 107 ppm without the anomalous event. Its origin remains unknown. Exclusion is a post hoc sensitivity check.

At exact phase 0.5 the hunt window gives -113 ± 86 ppm on the detrended series and -128 ± 86 ppm relative to its local baseline. The strongest off-phase box is 265 ppm at phase 0.424 (2.5σ before trials). We sum six adjacent phase bins, label their actual center, mask the primary within 1.5 durations and require over 30% of median weight. No compelling secondary appears. Archived controls found zero matches in 20 + 40 full-search block scrambles and zero in 2000 independent sector phase shifts of unseen pixels. Neither is an astrophysical false-positive probability.

## Transit model and prediction

The joint fit uses hunt plus unseen pixels within ±0.21 d, one additive offset per contributing sector, circular motion, TIC v8.2 mass 0.88 M☉ and radius 0.83823 ± 0.04859 R☉. We average 15 subexposures with exact circle overlap and approximate local quadratic limb darkening (0.4, 0.2). Both fits minimize weighted squared residuals from b = 0.15, 0.35, 0.50, 0.65 and 0.80. The lowest cost wins. Multiple starts do not guarantee global optimality.

| Quantity | All | Without S95 anomaly |
|---|---:|---:|
| Period (d) | 13.35036048 | 13.35034715 |
| Epoch (BTJD) | 2753.176386 | 2753.176101 |
| Rp/R★ | 0.036539 | 0.036223 |
| Impact parameter | 0.325 | 0.300 |
| Duration (h) | 3.709 | 3.738 |
| Sector χ² (16 dof) | 42.62 | 25.72 |
| Nominal tail probability | 0.00032 | 0.05815 |

Sector tests use rounded box depths and errors. Different apertures, dilution and residual systematics can mimic variation. Jacobian errors use reduced χ² inflation when above unity. Radius errors add the stellar radius term in quadrature and omit uncertainties in density, limb darkening and dilution. Forecasts use BJD TDB = 2457000 + 2753.17638619 + cycle × 13.350360480. Propagate the epoch-period covariance in minutes and microdays. Timing variations and systematic errors could exceed formal uncertainties. Allow a ±20 min timing buffer in addition to the full 3.71 h transit and baseline and convert to local observatory time.

## Source and model limitations

Gaia DR4 5290173443970242048 lies at (123.76116880°, -60.70008485°), epoch 2017.5. Of 14 companions projected within 30″, five can supply the initial depth in a two-star G-band estimate. Required eclipse = depth × (1 + 10^(0.4 ΔG)). This neglects color, other flux and aperture throughput.

| Separation ″ | East ″ | North ″ | G | Required eclipse |
|---:|---:|---:|---:|---:|
| 9.39 | +4.0 | -8.5 | 16.36 | 6.13% |
| 16.63 | -16.5 | +2.3 | 15.03 | 1.90% |
| 19.06 | -6.8 | -17.8 | 18.59 | 46.91% |
| 19.57 | +0.4 | +19.6 | 18.38 | 38.65% |
| 27.03 | +13.0 | +23.7 | 17.64 | 19.76% |

Gaussian fits to 17 sector difference images used Gaia positions, off-phase noise and scatter inflation. East and north errors are 1.4″ and 1.5″ with all events, 0.9″ and 1.0″ without the anomaly. Sector scatter χ² falls from 222.8 to 68.9 for 32 degrees of freedom. Neither solution favors the 9.4″ or 16.6″ star. PSF mismatch and unresolved companions remain plausible. Resolve all five during transit.

The Gaia velocity fit uses a free constant, sine and cosine at the hunt period with inverse variance weights. The uncertainty quoted for K is the RMS of the two coefficient errors. This test is insensitive to planetary masses and does not exclude background binaries.

[TRICERATOPS](https://doi.org/10.3847/1538-3881/abc6af) used a binned S31, 34–37 fold, 1442 ppm input, approximate mass, 3×3 apertures, Gaia backgrounds and no contrast curve. Three 300000-draw runs are averaged. Neighbor scenario keys are anonymous. The probabilities refer to the hunt subset and do not incorporate S95 or Gaia RVs. Compare the earlier ExoFOP report separately because its inputs differ.

Data credit goes to NASA TESS, MIT QLP, MAST, ESA Gaia and DPAC. See [MAST TESS](https://archive.stsci.edu/missions-and-data/tess), [TESSCut](https://mast.stsci.edu/tesscut/) and the [Gaia Archive](https://gea.esac.esa.int/archive/).
