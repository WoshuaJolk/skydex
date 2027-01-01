# DECam COSMOS KBO1 (CKB1301)

## Refit the orbit with and without the supporting VST measurement

Run from this directory with Python 3.11. Astropy downloads JPL DE440s on first use unless the kernel is already cached.

```sh
python -m pip install -r requirements.txt
python verify_5opp_orbit.py
```

The verifier reads [21 DECam 2013 positions](astrometry.psv), [one CFHT 2015 position](astrometry_568_cfht_2015.psv), [eight Subaru 2019–2020 positions](astrometry_T09_subaru_2019_2020.psv), the [multi-opposition stack and frame metadata](multi_opp_observations.json) and the [April 2026 Rubin visit list](rubin_april2026_visits.csv). It refits the 6D barycentric state using Sun + eight planets (JPL DE440s, UTC converted to TDB, iterative topocentric light time) and checks fit parameters, cross-season residuals and follow-up predictions against [the reference report](results_5opp_orbit.json). Use `--output new-fit.json` to save the recomputed report. The verifier starts from supplied measurements. It does not re-extract the 2014, 2015 or 2019 images, regenerate their scores, reconstruct the original search, or query external catalogues.

The original 29 observations retain their ADES per-axis errors. The new measurements have adopted errors of 0.18″ per 2014 stack, 0.10″ for CFHT and 0.15″ for VST on each axis. The two disjoint 2014 stacks each span two nights. Their observables are weighted mean east and north displacements from the recorded 29-position track at the eight actual frame midpoints. The weighted dates in the viewer represent these stacks. The corresponding display coordinates are illustrative.

The 2019 VST stack enters once at its original weighted reference epoch, 06:46:08.728 UTC. The earlier and remeasured centroids use the same frames. The 2014 omission test, the image panels and the original CFHT omission test use the earlier VST centroid when VST is included. The 33-position orbit and both weighting variants use the remeasured one. The `vst_mode` field identifies which centroid is used, including for comparison when VST is omitted.

### Cross-season prediction tests

| Model | Positions | χ² / dof | Barycentric a (AU) | Prediction test on omitted season(s) |
|---|---:|---:|---:|---|
| 2013 DECam + 2019–20 Subaru (`baseline_29`) | 29 | 54.868 / 52 | 46.80911 | Misses CFHT by 2.707″ and VST by 1.563″ |
| Add 2014 DECam only (`add_2014_31`) | 31 | 63.130 / 56 | 46.79462 | Predicts CFHT to **0.179″** and earlier VST to **0.254″** |
| Add 2015 CFHT only (`add_2015_30`) | 30 | 60.921 / 54 | 46.79559 | Predicts 2014 halves to **0.309″ / 0.068″**, VST to **0.151″** |
| Omit 2014 DECam (`omit_2014_31`) | 31 | 61.822 / 56 | 46.79476 | Predicts 2014 halves to **0.323″ / 0.082″** |
| **Four strong oppositions, omit VST (`four_opp_no_vst_32`)** | **32** | **63.647 / 58** | **46.79585** | Predicts earlier VST centroid to **0.176″** |
| Omit CFHT, earlier VST centroid | 32 | 64.867 / 58 | 46.79488 | Predicts CFHT to **0.010″** |
| Omit CFHT, remeasured VST centroid | 32 | 63.913 / 58 | 46.79479 | Predicts CFHT to **0.067″** |
| **All five oppositions, remeasured VST (`five_opp_full_33`)** | **33** | **64.029 / 60** | **46.79536** | **Reduced χ² = 1.067** |

The most informative test is `add_2014_31`. It predicts both CFHT and the earlier VST centroid from 2013, 2014 and Subaru. The VST remeasurement started near a prediction that used CFHT, so the 0.067″ CFHT residual shares information with the position it tests. The original CFHT fit also used an initial guess informed by the earlier VST centroid. As a separate image check, initializing CFHT from the 2013 + 2014 + Subaru prediction moved its centroid by 0.020″. The table uses the supplied CFHT position throughout. All tests are retrospective.

### Barycentric osculating elements (JD 2456335.451209 TDB, J2000 ecliptic)

| Element | Four strong oppositions (32 pos) | Five oppositions (33 pos) | Formal 1σ (33 pos) |
|---|---:|---:|---:|
| Semimajor axis a | 46.79585 AU | **46.79536 AU** | 0.00536 AU |
| Eccentricity e | 0.246517 | **0.246511** | 0.000073 |
| Perihelion distance q | 35.25987 AU | **35.25980 AU** | 0.00063 AU |
| Inclination i | 29.48095° | **29.48096°** | 0.000050° |

The osculating period is about **320 years** (319.91 Julian years with the model’s total gravitational parameter). The state uses barycentric ICRF axes, AU and AU/day. The linearized covariance is scaled by reduced χ². Plate errors, blending and selection can enlarge the actual uncertainty. The interactive viewer uses the matching heliocentric elements (`q ≈ 35.27 AU`).

### Follow-up predictions and archival leads

**2027 Rubin (`X05`) ephemeris.** At Vera C. Rubin Observatory (`X05`) on **15 March 2027 at 06:00:00 UTC**, the five-opposition fit predicts **RA 176.737968°, Dec +5.685584°** (25.8″ from the two-opposition prediction, mostly west), with a formal 1σ error ellipse of **0.94″ × 0.08″** at PA 84.2° east of north (down from 10.67″ × 0.087″ in the two-opposition fit). The 32-position fit without VST gives 1.00″ × 0.08″. With the same 33 positions and remeasured VST centroid, the major semiaxis changes from 0.943″ to 0.805″ for tighter weights and 1.311″ for more conservative weights. These are sensitivity tests. The range is not a confidence interval.

| Weight model | DECam stack | CFHT | VST | Additional assumptions |
|---|---:|---:|---:|---|
| Tighter | 0.12″ | 0.08″ | 0.12″ | Original 29 errors unchanged |
| Reference | 0.18″ | 0.10″ | 0.15″ | Original 29 errors unchanged |
| Cautious | 0.25″ | 0.15″ | 0.20″ | 0.07″ floor on the original positions and 0.5 correlation between the 2014 stacks on each axis |

Recompute topocentric coordinates for the actual site and time.

**Five candidate Rubin visits in April 2026.** Screening 8,406,977 records in the Asteroid Institute public Rubin `X05` export identified five visits where CKB1301's predicted position lies inside the convex hull of other reported asteroids ([rubin_april2026_visits.csv](rubin_april2026_visits.csv)). The four-opposition orbit (`four_opp_no_vst_32`) shifts these positions by about 0.06″. The time groups and nearby-object coordinates are inputs. The verifier recomputes CKB1301’s position and checks the search table’s approximate tangent-plane separations from the nearest reports. The CSV retains the original search precision. Its extra digits do not express astrometric accuracy.

| Date & UTC (2026) | Band | Predicted RA, Dec (deg) | Nearest reported object |
|---|---|---|---:|
| Apr 10 03:50:04.518 | r | 174.267706, +5.779284 | 26.0′ (`2026 GU67`) |
| Apr 11 04:39:21.222 | r | 174.248773, +5.789572 | 22.5′ (`2015 GZ80`) |
| Apr 11 05:15:09.751 | i | 174.248313, +5.789817 | 22.3′ (`2015 GZ80`) |
| **Apr 14 03:19:39.274** | **i** | **174.196192, +5.818167** | **32.1″ (`2015 GZ80`)** |
| **Apr 14 03:58:59.970** | **r** | **174.195703, +5.818427** | **20.5″ (`2015 GZ80`)** |

On 14 April 2026, `2015 GZ80` moved 14.18″ between the two reports. CKB1301 should move only 1.99″ northwest. The [DP2 observation window](https://rubinobservatory.org/for-scientists/resources/early-science) ends in January 2026. We used public MPC reports and did not inspect the [access-controlled visit images](https://rubinobservatory.org/for-scientists/data-policy). Detector coverage, chip gaps and sensitivity remain unverified.

**February 2020 Subaru HSC.** The [PDR3 observations](https://academic.oup.com/pasj/article/74/2/247/6528503) end in January 2020. Of 16 rows in [the wider search](hsc_feb2020_candidates.csv) from [CADC SSOIS](https://www.cadc-ccda.hia-iha.nrc.gc.ca/en/ssois/documentation.html), 12 have `in_50arcsec_query=True` and 11 of those also appear in a fixed-field search. The 12 include five 150 s g images on 22 February. The last column compares the orbit to the approximate search track. It does not measure distance to a detector edge. Check exact times, detector coverage and pixels before using any of these visits. They belong to the same opposition as the last Subaru observations in the fit.

## Intermediate-season image checks

The [four-panel figure](../../assets/decam-cosmos-kbo1/five_opp_season_checks.webp) shows local matched-filter responses at predicted positions. Scores use nearby image scatter, generally 1.4826 times the median absolute deviation. Correlated pixels, real sources, selection and shared calibration prevent interpreting the scores as Gaussian probabilities. No global false-alarm probability is assigned.

**DECam HiTS, 1–5 March 2014.** The 20 g frames from `2014A-0608` total 3,242 s. The predicted motion is 371″ between the first and last frame midpoints. Earlier estimates used header zero points around 29.29 and the old predicted position. Field stars give a median proxy zero point of 30.63. The candidate lies about 1.6″ east of that prediction.

The reduction used local Gaia DR3 shifts with one to five stars per frame and same-night reference images. The search covered ±3.15″ per axis at the original predicted motion. After seeing a strong outlier from exposure 289866, we set samples with absolute per-frame scores above six to zero across the maps. The retained controls show the effect of this choice at the same fixed positions.

| Stack | With outlier suppression | Without suppression | Orbit input |
|---|---:|---:|---|
| 1–2 March, eight frames | +5.10 | +4.54 | Yes |
| 4–5 March, eight frames | +5.13 | +4.93 | Yes |
| 1–5 March, 20 frames | +7.39 | +5.67 | No |

These scores use the orbit excluding 2014. All five nights are positive at the combined peak. At the position measured by the other half, the two halves score +5.27 and +5.02. The g estimates are approximate because the calibration samples are sparse. Only the two disjoint stacks enter the fit.

**CFHT MegaPrime, 23 February 2015.** Exposure `1786706p`, `ccd27`, `g.MP9401`, run `15AP08`, lasted 345.033 s. The shutter midpoint `MJDATE + EXPTIME/2` is 08:35:14.086 UTC, 28.05 s earlier than the average of MJDATE and MJDEND. A quadratic plate using 26 Gaia DR3 stars gives leave-one-out RMS scatter of 0.018″ and 0.009″ on the detector axes. The trailed profile gives RA 153.6820868°, Dec +2.6783205°, Gaussian core FWHM 0.83″ and approximate g = 24.94 from 17 PS1 stars.

The prediction omitting CFHT and using the earlier VST centroid gives a score of +6.55 with bright or defective background patches masked and +5.25 using all patches. The old 29-position prediction scores +0.41. Static Subaru HSC-g controls range from −0.04 to +0.22. The single CFHT exposure cannot establish motion by itself.

**VST OmegaCAM, 15 February 2019.** Four KiDS `r_SDSS` exposures from `177.A-3016(T)` on `ESO_CCD_#87` lasted 360 s each. Their [06:32](https://archive.eso.org/hdr?DpId=OMEGA.2019-02-15T06:32:32.595), [06:39](https://archive.eso.org/hdr?DpId=OMEGA.2019-02-15T06:39:16.846), [06:52](https://archive.eso.org/hdr?DpId=OMEGA.2019-02-15T06:52:45.668) and [06:59 UTC](https://archive.eso.org/hdr?DpId=OMEGA.2019-02-15T06:59:30.529) headers give a total of 1,440 s. At the prediction omitting VST, the native-pixel trailed filter scores +3.70. The four frames score +2.15, +0.75, +2.48 and +2.79. The predicted order ranks first among 24 frame permutations. Stationary and reversed tracks score +2.34 and +1.27. The resampled stack scores +4.71 at the prediction and +4.83 at a nearby peak. Both reductions use the same exposures. We treat this as supporting evidence.

## Excluded observations

- On 7 April 2019, Subaru HSC-g scores +3.29 or +2.44 after PSF matching. A nearby bright star’s halo affects the result.
- On 14 February 2020, a 437 s DECam image scores +2.87 at an estimated 5σ depth of i ≈ 23.8. The 552 s exposure falls in a detector gap.
- On 10 April 2021, six CFHT image footprints miss the predicted track by 283″–413″.
- On 25 February 2023, ten 60 s VST r frames score +2.55 on native pixels and +2.84 in the stack. The original 5σ depth estimate of 24.31 included a positive background fluctuation at the injection site. Correcting for the background gives r ≈ 23.70–23.81. A source at r ≈ 24.8 would yield an expected score of about 1.8–2.0.

## Legacy two-opposition and image checks

The original search used trial motions in DECam data. On 12 February 2013, 5 of 64 alternative motions, 2 of 25 shuffled sequences and 0 of 25 blank fields passed the initial cuts. None reached the candidate’s score. The first z image uses three exposures, of which two supplied positions. Five low-confidence UltraVISTA stacks helped narrow the search and carry no weight in these fits.

Eight of 14 Subaru dates examined supplied astrometry. The 28 December 2019 source was unconfirmed. Coverage or rejection records are incomplete for 28–29 November, 31 December, 19 January and 28 January. Four early visits near a galaxy on 2 January were excluded. There were competing catalogue matches on 22, 26 and 30 January and the original search log is incomplete. On 30 January the difference image and catalogue centroids differ by 0.162″.

Using the 2013 DECam positions and only the three isolated pointlike HSC sources on 1, 3 and 22 January 2020 predicts the remaining five Subaru positions within 0.102″. This retrospective test uses the same source selection as [the two-opposition report](results_7yr_recovery.json). Run the following to repeat the orbit and image checks.

```sh
python verify_7yr_recovery.py
python -m pip install matplotlib Pillow
python verify_hsc_images.py --fits-dir /path/to/cutouts --out-dir replay/hsc
```

**Subaru.** [The visit table](hsc_observations.csv) lists detector, SRC and CORR filenames, native magnitudes, Gaia offsets, image scores and hashes. Read source IDs as exact integers. For each detector, apply the median offset of pointlike reference stars. Gaia stars within 0.48° of (164.16°, +3.55°), with G 15–20.5 and RUWE < 1.4, were propagated to J2020.04 and matched within 0.5″ to HSC sources with no children, PSF S/N > 30 and magnitudes 16.5–21. Use the midpoint of MJD-STR and MJD-END. Combine detector centroid errors at 0.168″/pixel, the respective robust tie scatter and 0.015″ in quadrature, with a floor of 0.035″ per axis.

1. For the eight science exposures and two off-date references, crop 141 × 141 pixels from the listed zero-based origins in CORR extensions 1–3. Preserve the primary header, mask definitions, image, mask and variance. Subtract the crop origin from CRPIX1/2 and retain SIP coefficients.
2. For the other six references use the [PDR3 cutout service](https://hsc-release.mtk.nao.ac.jp/das_cutout/pdr3/cgi-bin/cutout) with the listed query coordinates and coadd filter, `rerun=pdr3_wide`, `type=coadd`, `sw=12asec`, `sh=12asec` and image, mask and variance enabled. Use the science and template filenames from the CSV. Add `--check-hashes` only for byte-identical copies.
3. Compare with the [eight-night figure](../../assets/decam-cosmos-kbo1/subaru_8night_heldout_diff_qa.webp). Each column omits that night. Six coadds share science-frame noise. The raw filter uses diagonal variance weights. The local score subtracts the median of 300 nearby offsets and divides by 1.4826 times their median absolute deviation. The controls overlap.

**DECam.** For the original 2013 extraction, obtain the 38 MEFs listed in [the exposure log](exposure_manifest.csv) from the [NOIRLab archive](https://astroarchive.noirlab.edu/) at `/api/retrieve/<md5>/`. Keep the filenames under `cosmos_20130209_z`, `cosmos_20130210_i`, `cosmos_20130211_r`, `cosmos_20130212_i` and `cosmos_20130222_i`. The separate g cutout is corroborative only. Keep `--run-controls` to reproduce the weights. The extraction script needs `requests` and queries Gaia live if its cache is absent.

```sh
python -m pip install requests
python extract_candidate.py --data-dir /path/to/decam_mef --gaia-cache replay/gaia.csv --run-controls --out-dir replay/decam
python verify_orbit.py --psv replay/decam/astrometry.psv --out-dir replay/decam
```

See [hsc_observations.csv](hsc_observations.csv), [exposure_manifest.csv](exposure_manifest.csv) and [catalogue_checks.md](catalogue_checks.md) for source IDs, MD5s and identification limits. The ADES files are verification copies. Any formal submission requires separate coordination with the [MPC Singletons and Archival Observations Committee (SARC)](https://docs.minorplanetcenter.net/mpc-ops-docs/data-and-services/sarc/) regarding observer credits, archival program codes and multi-night stack conventions.

## Credits

CTIO Blanco/DECam observations were obtained through NSF NOIRLab, operated by AURA for NSF (`2013A-0351`, PI A. Dey, `2012B-0003`, PI J. Frieman, `2014A-0608` HiTS, PI F. Förster). CFHT/MegaPrime observations (`15AP08`, PI P.-A. Duc, QSO Team) were obtained through the Canadian Astronomy Data Centre (CADC), operated by NRC Canada with CSA support. ESO VST/OmegaCAM observations (`177.A-3016(T)`, KiDS) and UltraVISTA (`179.A-2005`, PI J. Dunlop) were obtained from the ESO Science Archive Facility. We acknowledge Subaru/HSC (`o19426`, PI S. Miyazaki), the HSC-SSP partners in Japan, Taiwan and at Princeton, NAOJ's archive, ADC and CfCA, and Rubin Observatory software, and recognize the cultural significance of Maunakea to Native Hawaiians ([HSC credits](https://hsc-release.mtk.nao.ac.jp/doc/index.php/acknowledging-hsc__pdr3/)). Additional services include ESA Gaia and DPAC, Pan-STARRS1, the Asteroid Institute public Rubin MPC exports, MPC, IMCCE SkyBoT and JPL.
