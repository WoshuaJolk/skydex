# S44-01 in four additional DECam nights

Follow-up by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).

The [parent report](https://skydex.org/s44-01-decam-webb-tno) by Wentao Li, Samir Mohammad and Mithil Salunkhe supplies the provisional orbit from 40 ground positions and four Webb positions. These observations fall inside the original 834-day arc. No new positions enter the orbit.

## What was tested

I used public 80 s r-band exposures from the Dark Energy Camera on the Víctor M. Blanco 4 m Telescope at Cerro Tololo, program 2025B-560332. The observing team and the [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/) supplied the calibrated data. These are additional images of the same crowded field. The two pointings D01 and D02 share stars and instrumental systematics.

I saved the sample, positions and primary rule in blind.csv and plan.txt before measuring the target pixels. The timestamp records a local decision. It has no independent time certification. For each of six combinations of date, field and detector I selected eight unused frames by depth, breaking ties by clearance from the detector edge, after an approximate 6″ margin cut. I ranked candidate reference frames by depth minus eight times the Euclidean pointing separation in degrees. I required over 15 pixels of edge clearance at the prediction, using the first usable template and testing the alternative separately. Ten distinct template detector files cover the six groups. All 48 trial images were usable. Two had no usable second template. The archive manifest lists the exact 58 detector downloads and hashes.

- In blind.csv, MJD is the exposure midpoint in UTC, pra and pde are the prediction in degrees for trial rows and the group mean for reference rows. Each key plus HDU identifies one detector image. The pair numbers 0 through 5 refer to June 20 D02, March 9 D01, June 19 D01, April 11 D01, June 20 D01 and June 19 D02 respectively.
- In used.csv, ref and ref2 give the templates. Score and alt are the central and filtered measurements using the first template. Ground offsets in arcseconds east and north refer to the ground-only fit relative to the joint fit, using the parent orbit routines. The June 20 difference is about 0.53″ west and 0.18″ south.
- Each score file contains one column per image and one row per offset in diagnostics.csv, starting with the target. The remaining 1,360 paths translate every forecast by the same angular offset on a 2.55″ grid, excluding offsets within 4″. Empty fields denote missing coverage. Values are stored to six significant digits.
- The parent fixed44.py samples each difference image at the prediction, using bilinear interpolation. It also correlates a 13 × 13 pixel patch with a zero-mean empirical point-source kernel. Each statistic is centered on its spatial median and scaled by 1.482602 times its median absolute deviation. Clip to ±4, average within each UTC date and sum the four nightly means. Retain paths covering all dates and at least 75% of images. These ranks describe nearby structure. The shifts overlap and cannot supply independent false-alarm probabilities.

| UTC date in 2026 | Images | Central mean | Filtered mean |
| --- | ---: | ---: | ---: |
| March 9 | 8 | 0.532 | 1.272 |
| April 11 | 8 | −0.033 | −0.080 |
| June 19 | 16 | 1.820 | 0.998 |
| June 20 | 16 | 3.004 | 2.819 |

Of 697 controls, 15 reached the primary score of 5.323 and five reached the filtered score of 5.008. The required 99th and 95th percentiles were 6.373 and 2.918. Three dates had positive scores. The primary criterion failed. Using alternate templates on 46 exposures gave 14 and two exceedances among 700. For the same 46 images with the original templates there were 19 and five among 697.

## Additional tests

The local notes in supplementary.txt record two later tests. I chose a comparison against stationary and reversed paths after looking at part of D02. I held the source at the mean nightly forecast or reflected its path around that point. For June 20 the mean clipped scores were 3.004 on the proposed path, 0.823 for a static source and 0.155 in reverse. Of 410 controls with at least 75% joint coverage, two reached the observed advantage over a stationary position and none reached the advantage over reversed motion. June 19 was less distinctive and showed extended residuals. These checks cannot exclude more complex blends or subtraction errors.

The joint orbit scored 3.57 against 3.40 for the ground-only prediction on the reserved June 20 D01 exposures. Among 415 paired controls, 118 gave at least as large an improvement. Each pair requires coverage at both positions on at least six of eight frames. I report means rather than the proposed raw sums to normalize coverage. Both predictions contain light. The images cannot settle the Webb association. The notes also mention an exploratory injection check. No completeness claim or decision relies on it.

The animation groups the 16 June 20 exposures in chronological sets of four. Each field follows the forecast with north up and east left, sampled every 0.125″. The plot and animation average available standardized pixels clipped at ±4. Gaps indicate missing coverage. All panels use the same stretch.

## Conditional size and dynamics

With 30 nightly medians from the parent DECam photometry and a phase coefficient of 0.08 mag per degree, the median absolute r magnitude is 6.42. I used a solar r magnitude of −26.93 and spherical reflection. Assumed r-band geometric albedos of 0.25 to 0.04 imply diameters of 128–321 km. A diameter of 500 km would require an albedo near 0.016 in this model. Rotation, selection, blending, calibration, phase function and albedo limit this interpretation. No thermal diameter or shape was measured.

REBOUND 4.5 WHFast starts at MJD 60760 TDB with the four giant planets and the Sun and inner planets combined at their common barycenter. The 0.5-year run includes the fitted state, 12 perturbations along signed Cholesky columns of its formal covariance and eight seeded Gaussian draws. Over ten million years at 100-year sampling, the barycentric semimajor axes range from 40.178 to 40.270 au and perihelia from 36.49 to 37.25 au. The 0.25-year run on the first 13 states gives 40.181–40.264 and 36.52–37.24 au. The files list extrema per trajectory. This small numerical experiment conditions on the original linkage, omits nongravitational effects and cannot establish long-term stability or resonance.

## Reproduction

Run `python3 -B replay.py` in this directory with NumPy and pandas. This replays the ranks, uses the supplied Earth and Sun distances to recompute the size scenarios and checks the archived integration extrema. For optional image reconstruction, use the full Skydex repository including the original finding's code. Start in this directory with Python 3.12, a C++17 compiler, NumPy, pandas, SciPy, requests, fitsio, sep, Astropy, Matplotlib and Pillow.

```bash
code="$PWD"
mkdir rerun && cd rerun
export OPENBLAS_NUM_THREADS=1
python3 -B "$code/rebuild.py"
python3 -B "$code/replay.py" .
python3 -B "$code/figures.py"
```

The reconstruction reads the frozen positions and template assignments, retrieves about 345 MiB of public detector data and writes derived grids into the working directory. An existing cache of the 58 matching files is sufficient. Set WORKERS to a small integer to parallelize it. Compilers and hardware can change the last decimals. Image edges and masked locations can yield empty stacks.

To regenerate the photometric distances and integrations, put [JPL DE440s](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) in the same scratch directory as de440s.bsp and install jplephem and REBOUND 4.5. Continuing in the same shell, run the following commands.

```bash
python3 -B "$code/dynamics.py"
python3 -B "$code/dynamics.py" 0.5 21 10000000
python3 -B "$code/dynamics.py" 0.25 13 10000000
```
