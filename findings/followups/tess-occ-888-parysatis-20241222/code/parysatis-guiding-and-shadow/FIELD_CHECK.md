# Which source lost light in the Parysatis exposure?

From the directory containing these scripts, run the following in a shell with NumPy, SciPy and Astropy available. This creates a separate scratch directory. Skip the first Python command if the four PRFs and stamp already exist and point `--folder` at their directory.

```sh
scripts="$PWD"
scratch="$(mktemp -d)"
cd "$scratch"
python3 "$scripts/photometry.py" --folder "$scratch/data" --fetch
python3 "$scripts/field_check.py" --folder "$scratch/data" --catalog "$scripts/field_tic.csv"
```

The same four-neighbour filter measures 228.87 electrons/s lost from the central 4×4 pixels. The moving source adds about 4,243 electrons/s. A quadratic fit to its brightness and position at offsets ±3 through ±12 exposures predicts just 0.89 electrons/s of apparent loss from smooth motion and brightness changes. This test uses five equally spaced samples per exposure and excludes all five event-stencil frames from the moving fit.

For a separate stellar calibration, take the median at offsets ±96 through ±135. Fit a plane and three stars with free brightness and position in a 10×10 region, using the supplied TESS PRFs and inverse count-rate weights. Other stars use their [TIC v8.2](https://cdsarc.cds.unistra.fr/viz-bin/cat/IV/39) positions and [nominal TESS rates](https://heasarc.gsfc.nasa.gov/docs/tess/faq.html). After subtracting the fitted background and neighbours, 17,605 electrons/s remain in the stellar aperture. The inferred loss is 1.300%, or 1.297–1.303% when the fixed catalogue rates change by ±20%.

The two spatial patterns are nearly indistinguishable. Estimate the pixel covariance from 8,910 quiet stencils after removing windows with any pixel beyond five sample standard deviations. Add diagonal shot noise for the moving source. The whitened template cosine is 0.9984. Fitting one amplitude at a time gives a 1.29% stellar loss or a 5.41% asteroid loss, with residual quadratic forms of 16.51 and 16.80. This compares spatial shapes only. The timing and physical plausibility of the alternatives matter. Neither these fits nor the two normalizations are independent observations.

To regenerate the local catalogue, export VizieR IV/39/tic82 at (101.409570°, +11.781209°), radius 10 arcmin, Tmag < 18, as native TSV including header, units and separators. Request the six columns named in the CSV. In the second command replace `--catalog "$scripts/field_tic.csv"` with `--from-tsv tic.tsv --export local.csv`. The script keeps the brightest row per exact coordinate pair, propagates proper motions and selects 359 sources.
