# How bright would a flaring star need to be?

Follow-up by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI). The [original TESS measurement](https://skydex.org/grb-230309a-tess-optical) is by Wentao Li, Samir Mohammad and Mithil Salunkhe. This analysis tests a foreground flare as a competing explanation. It adds no contemporaneous optical data.

## Reproduction

From the root of a Skydex checkout run the following commands. The first works offline with Python 3.12, NumPy 2 and pandas 2. It refits 42 selected profiles, checks the minima for every brightness assumption, sums the full-library block counts and checks the excess light and infrared coverage. The remaining commands need Astropy, requests and Matplotlib. Use an empty scratch directory for about 120 MB of public data.

```sh
d=findings/followups/grb-230309a-tess-optical/code/grb-230309a-flare-templates
python3 -B "$d/replay.py"
python3 -B "$d/archive.py" grb-data
OPENBLAS_NUM_THREADS=1 python3 -B "$d/replay.py" --raw grb-data
python3 -B "$d/plot.py" grb-data grb-figures
```

The full check uses sector-1.csv through sector-3.csv and rates.csv in the parent report. It rebuilds the data vector and covariance, verifies the Legacy Surveys aperture, checks two bandpass conversions and all IRSA timestamps, and repeats the profile search for all 121,895 library entries. The URLs and digests are in inputs.csv. Dynamic server results may change. The archive script compares derived measurements for those files, and requires exact digests for the three Zenodo inputs.

## Timing and scale

The TESS Sector 62 point-source projection in the parent report is in electrons per second. Subtract the mean of the 12 exposures preceding the burst frame from two pre-burst measurements and seven event measurements (timing.csv). Estimate covariance from valid 19-frame windows with the same cadence more than 400 frames away. Shrink off-diagonal terms by 10% and set the event variances to the measured variances from the parent report. Adopt its zero point of 20.501 mag and 2631.884 Jy at T = 0. The first exposure spanned approximately −21 to +179 s from burst arrival, with 158.4 s retained after onboard rejection. At 20 μJy the seven retained integrations yield an equivalent duration of 573 ± 18 minutes, counting only statistical errors. This is the time a quiescent star would take to emit as much TESS-band energy as the measured excess. It is different from the elapsed time.

Use the original two-minute profiles in [Seli et al.](https://arxiv.org/abs/2412.12989), [Zenodo 14179313](https://zenodo.org/records/14179313). Reverse the published time normalization using each measured width, round to the nearest two-minute sample within 0.012 of one step, and keep samples −6 to +13 around the peak. For peak times from −40 through +240 s relative to the first frame's start in steps of 10 s, average the piecewise constant profiles over the nine 200 s exposures. Require full coverage at each trial, leaving 120,732 profiles with at least one valid alignment. The two pre-burst measurements enter the fit directly. The model assumes no significant pre-event contribution to the 12-frame reference.

For each alignment, minimize the covariance-weighted squared residual with one nonnegative amplitude. With a flux cap, restrict the peak excess to the cap times the catalogued fractional amplitude. Keep the lowest score per profile. The phase grid, thresholds and flux caps are retrospective. Uncertainties in template shapes, quiescent levels, cosmic ray rejection and the original selection are outside this model. The library favors brighter targets. It can contain repeated events and unstable contrasts. A low score is a shape match, with no calibrated probability of chance coincidence.

Rows in blocks.csv summarize consecutive groups of 1,000 zero-based catalog rows, ending with a smaller group. Cap 0 means free amplitude. Columns n10 to n50 count profiles below each threshold. best_lt100 omits contrasts of 100 or more. For profiles.csv, take the union of the ten lowest scores at each cap for both selections. The numbered columns are samples in units of the peak excess. At 20 μJy, the best score of 32.65 uses a reported contrast of 110.7 for TIC 420470810. Omitting all such high contrasts raises the minimum to 254.48. This sensitivity check does not establish the true contrast.

## Field brightness and coverage

Sum the Legacy Surveys DR10 grz image pixels within 6″ of (88.723652°, −62.547899°) at 0.262″ per pixel and convert nanomaggies to μJy by multiplying by 3.631. The raw sum of 18.22 μJy in z includes all sources and residual background. Removing the median in a 12–29″ annulus gives 6.99 μJy. See field.csv for additional radii. The i layer had no coverage. A photon-weighted blackbody calculation with the Spanish Virtual Observatory Filter Profile Service gives TESS to z flux-density ratios of 0.48 and 1.16 at 1,800 and 10,000 K. The trial caps bracket several plausible brightnesses. Blends, aperture losses, colors, variability and proper motion can change the comparison. Rare flares can exceed ordinary template contrasts, as in [Paudel et al.](https://arxiv.org/abs/2004.10579).

NASA/IPAC IRSA returned 3,797 NEOWISE band records with 1,908 distinct MJDs in the field. The closest times bracket 2023 March 9 12:32:18.743 UTC by −8.303 and +185.303 days. This is a coverage check only. The field image uses the Legacy Surveys / D. Lang (Perimeter Institute) data with an added aperture and color scaling. See legacy-credit.txt for full credits and license.
