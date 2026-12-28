# Candidate precovery of 2025 VG39 in December 2014

Analysis by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI). The [Roman catalog by @lbillings-pixel with Claude](https://skydex.org/roman-1400-xmm-lss-tnos) proposed the association of R1400-K004 with this known trans-Neptunian object.

The earliest candidate image is a DECam r-band exposure on **17 December 2014**. Its forced profile score is 5.34, and its aperture score is 4.39. It extends the candidate observation arc through 25 December 2026 to **4,391.18 days, or 12.02 years**. This is an archival association pending independent verification. It does not establish a newly discovered object or change any public orbit.


## Which forecast worked

The unadjusted 2023–26 prediction failed to identify the early source. Its scores were -1.77 and 0.32. Searching a precomputed set of 21 neighboring orbits on 2016–18 images selected the −1.2 grid position. We then froze that choice before evaluating six earlier nights. Every one of those dates returned positive flux. The additional independent-date test passed its prespecified criteria.

| Sample | Images | Positive dates | Score | Max absolute control | Control paths | Drop-one minimum |
|---|---:|---:|---:|---:|---:|---:|
| 2016–18 orbit search | 8 | 8/8 | 8.67 | 5.41 | 2,440 | 7.93 |
| 2014–15 fixed orbit | 6 | 6/6 | 8.26 | 4.13 | 2,776 | 7.48 |
| Fresh dates, fixed orbit | 6 | 5/6 | 5.84 | 4.21 | 2,776 | 4.78 |
| Repeated dates, descriptive | 4 | 4/4 | 6.07 | 4.61 | 1,445 | 4.96 |

The first row compares against the largest absolute score across all 21 trials on every shifted path. Subsequent rows use a single fixed prediction. Drop-one minima omit one UTC date at a time while retaining the selected trajectory. These are comparison scores with overlapping controls, not Gaussian significance estimates. The fresh-date score was 4.15 with the aperture estimator. It fell below the largest absolute aperture control (4.41). The 29 December 2014 z-band image returned a slightly negative profile score (−0.22). A secondary orbit fit to the initial sample gave 6.19 on the same fresh dates. Repeated dates are reported separately.

The observations cover 24 of the 35 queued images, over 20 distinct DES dates. Nineteen dates returned positive profile measurements in the disjoint search and validation sets. Positive flux in a forced measurement by itself is insufficient to claim an individual detection. Two requests returned no science plane. Nine further items remained unavailable or unreached at cutoff. The sample is incomplete. Native-frame measurements used propagations of Gaia DR3 reference stars. At fixed sky positions covered on another date, the off-date subtraction score was 8.73 across 11 dates against a maximum absolute control of 4.55. Restricting that diagnostic to matched filters leaves 2 dates and a score of 4.54. The off-date references are not independent of the main sample.

## Orbit comparison at a common epoch

| Input | Semimajor axis (au) | Perihelion (au) | Inclination (degrees) |
|---|---:|---:|---:|
| JPL E2026-OA4 | 52.09593 | 38.08869 | 31.82288 |
| 2023–26 data | 54.20382 | 35.93083 | 31.96192 |
| With initial DES sample | 54.19692 | 35.93520 | 31.96194 |
| Expanded fit | 54.19763 | 35.93519 | 31.96195 |

All rows use heliocentric elements at MJD 61200 TDB. The original published orbit used 23 observations spanning 38 days. The pilot fit used 83 image patches and the same 41 catalog directions as the later-only fit. The expanded fit used 93 of 94 available image patches on 52 UTC dates, plus the 41 catalog directions. The image-quality screen excluded c4d_171222_030650-15 from this fit. The 22 December 2017 patch had a background-subtracted RMS of 2.45 times its effective noise, above the 1.70 cutoff. All score tables retain the exposure. Keeping it in a separate 94-patch orbit fit with the same noise weights changed semimajor axis by -0.000307 au and perihelion distance by -0.000005 au.

Deleting any one retained imaging date yields maximum changes of approximately 0.001069 au in semimajor axis and 0.000055 au in perihelion distance. The imaging-date jackknife spread of semimajor axis changed from 0.00431 to 0.00130 au. This measures internal stability under those deletions. Calibration, repeated observations and orbit-model assumptions limit its interpretation as absolute accuracy.

## Offline replay

Install the packages in requirements.txt and run `python3 -B replay.py` from this directory. This verifies the locked predictions for 35 images and 21 trajectories, selects the trajectory on the training data, calculates the fixed-path test scores, compares with the supplied control distributions, and fits the orbit to 94 available image patches and 41 catalog directions. The scripts also compare an adaptive integrator with the fixed-step propagation and fit with the noisy exposure restored. Use `python3 -B refit.py --full` for the full set of final sensitivity fits.

The patch, psf and projection CSV files follow final_chips.csv in blocks of 20 exposures. Their suffix gives the first zero-based exposure index. Each patch has exactly the 23 × 23 native pixels used for fitting. Each detector point-spread function has 27 × 27 pixels. Each local projection matrix has two rows and two columns. compact.py pads the unused border outside the fitting window with zeros to preserve the detector origin. The seed and local basis are in seed.json. The target measurements in profiles use the corresponding frame order and contain estimated profile flux F, error E and normalized aperture response A. The shifted-path files in audit give each selected score, the maximum absolute value over the tested trajectory family and the coverage flag. East and north offsets are in arcseconds.

## Reconstruct the 2014–18 evidence

Run from this directory with a writable working folder. The following commands retrieve 24 DECam detector images, remeasure the predictions and all shifted paths, check the stored control distributions and reconstruct the alternating sky comparison. Replace the cache directory with an existing archive if appropriate and omit --fetch for local data. A timeout can be retried. The two versions of the comparison are products/paired.webp and products/matched.webp.

```sh
python3 -B raw.py cache --fetch
python3 -B samefield.py cache
python3 -B blink.py
```

For the early images, stars.csv holds the Gaia DR3 reference subset on each detector before the final flux, quality and residual cuts. The public retrieval codes and hashes are in archive.csv. The later data enter this replay as detector measurements and catalog directions. See final_chips.csv for detector identifiers, the WFI manifest for Roman frames and the original Roman catalog for the positions. Optional Roman panel reconstruction uses public MAST products and liblz4.so.1 on Linux.

```sh
python3 -B wfi_source.py cache blink
python3 -B wfi_gallery.py cache
```

The prior association was proposed by the Roman catalog author. Earlier detections here are conditional candidate precoveries. See METHODS.md for the survey credits, selection, limitations and sensitivity tests. The local decisions in audit/plan.txt have no external timestamp certification.
