# Two measurements of the same hydrogen line

## Rebuild

From this folder run `python3 check.py` to check the individual test predictions against the scores, redo the regional checks with the fits held fixed and reproduce the chart. This step uses the attached data only.

For a fresh fit, download each URL in inputs.csv once under its indicated file name in a directory called raw. For the separate aperture test put [nsa_v1_0_1.fits](https://data.mirror.sdss.org/sas/dr17/sdss/atlas/v1/nsa_v1_0_1.fits) there as nsa.fits (2.46 GB). The scripts verify the file digests. Use an empty directory for the new outputs. With the scripts in the parent directory and the inputs in its raw subdirectory, run

```sh
export OPENBLAS_NUM_THREADS=1
python3 ../prepare.py ../raw
python3 ../predict.py
python3 ../blocks.py
python3 ../extra.py ../raw
cp ../check.py .
python3 check.py --write
```

The scripts use Python 3.12, numpy 2.3.5, pandas 2.2.3, scipy 1.17.0 and astropy 7.2.0. Compare the generated CSVs with those here allowing for rounding.  The main result does not require the large Atlas file.

## Input credits

* [Zhang et al., FASHI DR2](https://doi.org/10.1007/s11433-026-3072-1), FAST and the National Astronomical Data Center, National Astronomical Observatories, Chinese Academy of Sciences. Table 2 detections and Table 3 links.
* [Haynes et al. 2018](https://doi.org/10.3847/1538-4357/aac956), ALFALFA team at the Arecibo Observatory and Cornell. [Durbala et al. 2020](https://arxiv.org/abs/2011.02588) added optical, ultraviolet and infrared properties from SDSS, GALEX and unWISE. Credit to the observers and archive teams. The GSWLC comparison uses their compiled Salim et al. estimates.
* [NASA-Sloan Atlas](https://www.nsatlas.org/) version 1.0.1 via SDSS. Funding for SDSS-IV has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science and participating institutions. SDSS-IV acknowledges support and resources from the Center for High Performance Computing at the University of Utah. [SDSS credits](https://www.sdss4.org/collaboration/acknowledgements/).
* Related work includes [Yu et al.](https://arxiv.org/abs/2203.13405) on line concentration, [the Skydex UV extent study](https://skydex.org/hi-uv-extended-disk-multiwavelength-couplings) on gas mass, and the Skydex checks of [shared positions](https://skydex.org/fashi-alfalfa-position-dependence) and [signal-to-noise definitions](https://skydex.org/fashi-dr2-flux-errors-and-snr).

## Design

I explored width transforms on Spring data, including five folds by Arecibo General Catalog number modulo five. I chose the log fractional widening, cuts and primary comparison before scoring Fall. This was a local study plan, without public preregistration. All other comparisons are exploratory. Both surveys and optical/UV/IR detections are required. Selection on detectability and sample membership limits generalization.

Keep one-to-one listed links, with neither identifier repeated in Table 3. Of 28,352 joined rows, require ALFALFA code 1, optical photometry flag 1, 1500 < heliocentric velocity < 15000 km/s with optical-velocity disagreement below 50 km/s, axis ratio in [0.15,0.95], both W20 > W50 > 30 km/s, FAST snr ≥ 10 and ALFALFA SNR ≥ 7, Taylor mass and combined SFR. Use the reported SNRs as empirical covariates. A common velocity rescaling cancels in each ratio. A secondary width comparison converts FAST radio width approximately to optical by multiplying by (1 + z)². Two rows in Spring share a photometric ID. None is shared across regions. Some survey positions coincide exactly, so a small angular separation alone cannot verify a match.

Training uses Arecibo radio right ascension from 90° to 270° inclusive. Fall is the remainder. Ordinary least squares uses an intercept and all linear terms, squares and pairwise products of eight training-standardized inputs. They are log stellar mass (Taylor), log hydrogen mass, log distance, r-band minor to major axis ratio, both log SNRs and both log W50s. Mass, distance and gas properties use the ALFALFA compilation. Rates are base-10 logs of solar masses per year. Each extra shape is one linear term. All fits use only Spring outcomes. This compares two width summaries at fixed baseline, which already includes both telescopes.

## Reading the tables

In holdout.csv, observed is logSFRNUVIR. The four predictions are base, A (add Arecibo), F (add FAST) and both. The residuals resA and resF are observed log fractional widening minus predictions from the eight-input quadratic fit to that survey's shape. The plot compares observed minus base by equally populated fifths of these two residuals, sorted separately within Fall. The standard error is the sample standard deviation divided by the square root of the number of rows in each bin. It does not include sky dependence or model fitting. This descriptive plot is separate from the incremental prediction test.

In models.csv, gain_F_pct is 100 times one minus MSE_both/MSE_A. The reverse gain uses MSE_F in the denominator. MAE uses absolute loss. rho values are Spearman correlations of residuals against the three separate baseline predictions. The full sample has a residual rank correlation of 0.273 between the two shapes. The alternate infrared mass is based on W1. The color is corrected g−i. The neighbor flag means a separate detection within 6 arcmin and 300 km/s in either input radio survey. It cannot exclude unresolved gas. The 22 micron estimator contributes to the combined target, so that comparison shares data.

Restricting both fits and tests to FAST snr >20 and Arecibo SNR >12 gives a gain of only 0.17% with considerable uncertainty. The main fits left unchanged and evaluated on this strong subset gain 1.85% versus 1.47% on the rest. There is no clear localization to weak detections. None of these tests ranks telescope performance.

The sky tests draw occupied cells with replacement, always keeping a galaxy's model comparisons paired. Coordinates are rectangular RA and declination bins in degrees with the meridian centered. We used 10,000 test-only draws and 5,000 draws independently resampling training and test cells with new fits. In refit.csv the coarsest scale also shifts declination by 10° and has just 14 test cells. The percentiles describe spatial sensitivity and ignore selection uncertainty. The lower tail near zero makes the sign fragile.

## Photometry check

Inverting Durbala equations 7–9, the UV contribution in rate units is 10^logSFRNUVIR − 2.26 × 10^(logSFR22 − 0.48). For all matched study rows this agrees within 0.001 dex with the nearest NASA-Sloan Atlas Sérsic near-UV flux at 2300 Å using the ALFALFA distance. The extreme AGC 1242 match has the largest fitted near-UV flux in the Atlas, a low formal significance and a nonpositive elliptical aperture flux with zero inverse variance. The primary analysis keeps the catalogue rate. No replacement was imputed.

The aperture check requires an Atlas match within 5 arcsec and 300 km/s with both NUV flux estimates above five times their formal noise. For the same selected rows we refit against each UV estimate and each combination with the original infrared term. The results quantify dependence on the estimator. They cannot establish an astrophysical mechanism. A separate Codex review reconstructed the primary result from the input surveys with an independent regression implementation.
