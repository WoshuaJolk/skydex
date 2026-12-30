# TIC 309149950.01 | Measurement notes

{disclosure}

Saurabh Prakash · Independent Researcher · GitHub @lightninGod100

## Priority and scope

Marc Faschian’s [ExoFOP upload](https://exofop.ipac.caltech.edu/tess/target.php?id=309149950), TIC309149950_vetting.pdf, gives P = 13.350312 ± 0.000025 d and BJD TDB 2459472.81858 ± 0.0017. Propagate our epoch back 21 cycles for comparison. The report uses overlapping TESS observations through S95. This is an independent analysis of a previously reported candidate. The 30 December 2026 snapshot had no TOI or CTOI entry. Local Skydex and archive searches were incomplete, with VSX access blocked. Absence from a list cannot establish priority.

## Fixed-ephemeris tests

The initial search found 1288 ppm at 13.350439 d. Refining only on S4, 8–10, 31 and 34–37 gave P = {hunt:.9f} d and BTJD {origin:.7f}. All 18 hunt events were positive, with combined depth {full} ppm. The hunt box of {width:.3f} h is shorter than fitted first-to-fourth contact. Positive depth denotes dimming. Odd and even give {odd} and {even} ppm.

For each quality-zero time series we divide by a centered rolling median spanning at least 0.6 d or four box widths. Reject the first 0.25 d after gaps over 0.3 d and clip extreme excursions asymmetrically. Inverse variance weights use robust scatter inflated for duration-scale noise. Depth subtracts the local baseline at 0.75–2.5 box widths from center. Formal box errors omit baseline uncertainty. S4–S37 use crowding-corrected TESS-SPOC PDCSAP light curves. Later sectors use background-subtracted MAST TESSCut photometry without crowding correction (TIC contamination ratio 0.124).

| Sector | Depth ± error (ppm) | Events |
|---:|---:|---:|
{sectors}
| 95 without BTJD 3901.308 | {s95} | 1 |

QLP SAP covers 15 events in eight unseen sectors. Pixels cover 16. S68 contributes no in-transit data. These products overlap and are never added together. At radii 1.2 and 2.8 pixels the corresponding depths are 1258 ± 72 and 1250 ± 105 ppm, falling to 1169 ± 73 and {wide_clean} ppm without the anomalous event. Its origin remains unknown. Exclusion is a post hoc sensitivity check.

At exact phase 0.5 the hunt window gives {half_ppm} ± {half_err} ppm on the detrended series and {half_base_ppm} ± {half_base_err} ppm relative to its local baseline. The strongest off-phase box is {max_ppm} ppm at phase {max_phase} ({max_snr}σ before trials). We sum six adjacent phase bins, label their actual center, mask the primary within 1.5 durations and require over 30% of median weight. No compelling secondary appears. Archived controls found zero matches in 20 + 40 full-search block scrambles and zero in 2000 independent sector phase shifts of unseen pixels. Neither is an astrophysical false-positive probability.

## Transit model and prediction

The joint fit uses hunt plus unseen pixels within ±0.21 d, one additive offset per contributing sector, circular motion, TIC v8.2 mass 0.88 M☉ and radius 0.83823 ± 0.04859 R☉. We average 15 subexposures with exact circle overlap and approximate local quadratic limb darkening (0.4, 0.2). Both fits minimize weighted squared residuals from b = 0.15, 0.35, 0.50, 0.65 and 0.80. The lowest cost wins. Multiple starts do not guarantee global optimality.

| Quantity | All | Without S95 anomaly |
|---|---:|---:|
| Period (d) | {p:.8f} | {clean[p]:.8f} |
| Epoch (BTJD) | {t0:.6f} | {clean[t0]:.6f} |
| Rp/R★ | {k:.6f} | {k_clean:.6f} |
| Impact parameter | {b:.3f} | {clean[b]:.3f} |
| Duration (h) | {dur:.3f} | {clean[dur]:.3f} |
| Sector χ² (16 dof) | {chi:.2f} | {clean[chi]:.2f} |
| Nominal tail probability | {prob:.5f} | {clean[prob]:.5f} |

Sector tests use rounded box depths and errors. Different apertures, dilution and residual systematics can mimic variation. Jacobian errors use reduced χ² inflation when above unity. Radius errors add the stellar radius term in quadrature and omit uncertainties in density, limb darkening and dilution. Forecasts use BJD TDB = 2457000 + {t0:.8f} + cycle × {p:.9f}. Propagate the epoch-period covariance in minutes and microdays. Timing variations and systematic errors could exceed formal uncertainties. Allow a ±20 min timing buffer in addition to the full {dur:.2f} h transit and baseline and convert to local observatory time.

## Source and model limitations

Gaia DR4 {source} lies at ({ra:.8f}°, {dec:.8f}°), epoch 2017.5. Of 14 companions projected within 30″, five can supply the initial depth in a two-star G-band estimate. Required eclipse = depth × (1 + 10^(0.4 ΔG)). This neglects color, other flux and aperture throughput.

| Separation ″ | East ″ | North ″ | G | Required eclipse |
|---:|---:|---:|---:|---:|
{cone}

Gaussian fits to 17 sector difference images used Gaia positions, off-phase noise and scatter inflation. East and north errors are 1.4″ and 1.5″ with all events, 0.9″ and 1.0″ without the anomaly. Sector scatter χ² falls from 222.8 to 68.9 for 32 degrees of freedom. Neither solution favors the 9.4″ or 16.6″ star. PSF mismatch and unresolved companions remain plausible. Resolve all five during transit.

The Gaia velocity fit uses a free constant, sine and cosine at the hunt period with inverse variance weights. The uncertainty quoted for K is the RMS of the two coefficient errors. This test is insensitive to planetary masses and does not exclude background binaries.

[TRICERATOPS](https://doi.org/10.3847/1538-3881/abc6af) used a binned S31, 34–37 fold, 1442 ppm input, approximate mass, 3×3 apertures, Gaia backgrounds and no contrast curve. Three 300000-draw runs are averaged. Neighbor scenario keys are anonymous. The probabilities refer to the hunt subset and do not incorporate S95 or Gaia RVs. Compare the earlier ExoFOP report separately because its inputs differ.

Data credit goes to NASA TESS, MIT QLP, MAST, ESA Gaia and DPAC. See [MAST TESS](https://archive.stsci.edu/missions-and-data/tess), [TESSCut](https://mast.stsci.edu/tesscut/) and the [Gaia Archive](https://gea.esac.esa.int/archive/).
