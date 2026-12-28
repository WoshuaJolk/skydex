# JPB25 in the discovery team’s own astrometry

The three remeasured image tracks **are the tracks that Eduardo et al. called JPB25**. The outstanding question is whether a single body produced them. In the authors’ single-track positions, curvature favors **about 45 au** if the link is physical. A useful working value is 45.12 au, with formal position-only uncertainty of 0.16 au at 3.8 mas registration error or 0.35 au at 10 mas. The duplicate-track controls favor quoting the sensitivity to the adopted floor prominently. The much larger uncertainty in whether the tracks belong together is outside either estimate.

Marielle R. Eduardo and collaborators discovered and reported JPB25. Wentao Li, Samir Mohammad and Mithil Salunkhe made the original [SkyDex image measurements](https://skydex.org/jpb25-webb-three-visit-distance). This follow-up comparison is by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).

## Reproduction

Run from the folder containing this file with Python, NumPy, pandas and SciPy.

```sh
python3 -B replay_release.py
```

With Matplotlib and Pillow installed, add `--figure rates.webp` to regenerate the eastward rate plot. The animation is the original SkyDex [Webb blink](https://github.com/macrogrants/skydex/blob/main/findings/assets/jpb25-webb-three-visit-distance/motion.webp) of visits B and C. The [original code package](https://github.com/macrogrants/skydex/tree/main/findings/code/jpb25-webb-three-visit-distance) supplies the image and calibration workflow.

This offline script fits the reduced records, checks the output tables, tests the association and screens the Hubble archive footprints. It needs no credentials, network or external files. To compare the input tables against the actual public release, install Astropy and requests and run the optional command below. It reads four files, about 5.6 MB total, from the CADC public archive into a directory of your choice. The script retries the public CADC archive and checks every SHA-256 digest before using the file.

```sh
python3 -B release.py local-cache
```

- Discovery paper by Eduardo et al. (2026), [The Luminosity Function of Ultra-Faint Trans-Neptunian Objects Detected by JWST](https://arxiv.org/abs/2609.09044), Table 1, sections V.2–V.3 and Appendices B–C.
- [CADC DOI 10.11570/26.0008](https://doi.org/10.11570/26.0008), [directory listing](https://cadc-west-01.canfar.net/vault/nodes/AstroDataCitationDOI/CISTI.CANFAR/26.0008/data). The input files are `jwstpb_tracks.fits`, `jwstpb_pairs.fits`, `jwstpb_triplets.fits` and `readme.md`. `release.py` contains the exact URLs, hashes and column transformations used. Retrieved and checked on 27 December 2026.
- [Webb GO 1568, PI David Trilling](https://doi.org/10.17909/ekq3-rz42). Data from the NASA/ESA/CSA James Webb Space Telescope, obtained through MAST at STScI. `visits.csv` and `exposures.json` are the remeasurement inputs, from the F150W2 integrations of the corresponding A, B and C exposures. The two reductions share these pixels. Agreement tests reproducibility, without adding a new night of observation.

## Identity and timing

The `ids` field of `jwstpb_pairs.fits` lists exactly the three tracks below for JPB25. Their epochs, tiles, detectors, times, sky positions and detector pixels all agree with the image remeasurement. `registration.csv` compares each published position, in the discovery frame, to the remeasurement advanced to the published time using the measured velocity. The common offset is approximately (+19.27, +5.84) mas east and north. Removing just that two-coordinate translation leaves radial residuals of 2.28, 2.35 and 3.01 mas. No other released track within 0.002 days is closer than 49″.

| Visit | Published track | MJD TDB | Detection S/N | Difference in midpoint |
| --- | --- | ---: | ---: | ---: |
| A | 052_02011_nrcb1 | 59973.50645027 | 8.57 | +8.88 s |
| B | 115_03006_nrcb2 | 59979.13107837 | 12.22 | +5.58 s |
| C | 084_03011_nrcb1 | 59979.59505818 | 8.69 | +5.68 s |

`published-tracks.csv` provides published gnomonic coordinates, rates per day, the upper triangle of the reported four-dimensional covariance and the converted sky coordinates and rates per hour. S/N uses fluxTrack divided by sigfluxTrack. `published-integrations.csv` gives the individual times, observer states, sky coordinates and pixel locations derived from the public stamp WCS for JPB25 and JPB26. The detector check reconstructs 18 remeasured pixel locations using the local linear maps, fitted positions and rates. The median difference is 0.081 pixel and the largest is 0.741 pixel. This compares predictions at the respective effective times without applying a differential time correction. Webb’s published state positions agree with interpolated JPL Horizons positions within 2 m at those times.

## What the published interval means

The survey distinguishes two survey epochs from three distinct timestamps. The CADC pair-table record gives barycentric distances 54.6701, 66.8402 and 279.4055 au. The paper describes a two-track position-and-rate likelihood with a zero line-of-sight velocity convention, an approximate Δχ² = 4 interval and additional bound-orbit and missing-epoch restrictions when applicable. The lower value is a model-dependent interval endpoint. It does not measure a geometric minimum distance for every possible interpretation of the images.

The CADC readme describes fitting the first two tracks, and the pair-table identifiers appear in chronological order A, B, C. However, the released orbital limits are much closer to the geometry of A and C. `pairfit.csv` compares linearized fits to each two-track subset with the released covariance at the three tabulated radii. For A and C the inclination differs from the release by less than 0.001° and the minimum semimajor axis by less than 0.05 au at all three radii. For A and B the differences at the upper radius are 8.89° and 84.55 au. My A and C calculation gives χ² 14.57 at 66.84 au, compared with 15.51 reported for the pair solution. The geometry suggests which pair matters. It cannot establish exactly which measurements or priors entered the authors’ likelihood. `JPB25-endpoints.csv` separately fits positions exactly while ignoring rates.

Table 1 and the CADC column label specify barycentric distance. At the 45.12 au solution, the approximate distances from Webb span 44.86–44.97 au (`origins.csv`). Webb is about 1 au from the barycenter. Changing the distance origin cannot account for a 9.55 au discrepancy. Both calculations use reference epoch JD 2459974.5 TDB.

## Position and velocity tests

`geometry.py` uses a local six-day Taylor expansion including gravitational acceleration and its first derivative from the Sun and planets, iterated light time, and a moving observer. `webb.csv` is a geometric ICRF state-vector extract from JPL Horizons for target −170 with center 500@0, 12-hour steps, au and au/day. `planets.csv` uses JPL DE440s at JD 2459974.5 TDB. The latter provides Sun and system barycenter states plus gravitational parameters in au³/day². There is no long-arc orbit prediction in this package.

`calibrate.py` fits two transverse position components, two transverse velocities and the radius at fixed radial velocity by generalized least squares. The default is zero barycentric radial speed with independent 3.8 mas position errors added in quadrature per coordinate per visit. `comparison.py` runs the following checks.

- Position-only χ² is 0.22 on one degree of freedom. A fit also using the released rates gives 45.10 au but χ² 35.4 on seven degrees of freedom. The measured east component at A is −0.097 ± 0.036″ per hour versus +0.051″ per hour predicted from positions, a 4.14 formal error difference. The measurement errors, selection, centroiding and association all warrant scrutiny. Adding hypothetical rate errors of 0.025 or 0.05″ per hour gives χ² 21.37 or 10.20. These sensitivity checks do not demonstrate that either extra error is appropriate.
- `JPB25-radial.csv` spans the bound range of barycentric radial speeds, about −0.00265 to +0.00254 au/day, by solving for the two escape-speed boundaries and sampling 41 values between them. The fitted radius spans 45.096–45.145 au. A separate escape-speed search at the published lower radius finds a minimum B miss of 0.315″ among tracks through A and C. The two velocity columns use their respective allowed ranges.
- `JPB25-stress.csv` tests common clock and frame offsets, separate visits, and B and C shifted together. Substituting the measured MAST times changes the distance by under 0.001 au. Individual or joint ±60-second changes leave it within 45.00–45.24 au. Applying ±30 mas east or north to a whole visit or the specified groups gives 44.43–45.83 au. A common change to all three positions has negligible effect. Independent 30 mas registration noise yields a formal 1.02 au uncertainty.
- In `JPB25-threshold.csv`, a compromise fit of all positions at 54.6701 au has χ² 59.1 even with 30 mas independent errors per coordinate. Allowing only the timestamp of B to slide would require about −76 minutes to minimize the miss and would still leave about 18 mas. The observed clock convention difference at B is only 5.6 seconds.

## Controls and limits

I fit all three-track subsets of the 24 released full-epoch objects. `control-split.csv` flags the primary tracks named in each original triplet fit. Among the 24 primary triples, the median absolute distance difference is 0.00050 au and the largest is 0.00966 au. Including five alternate triples gives a maximum absolute difference of 0.0444 au. These comparisons test the calculation on the same data.

`duplicate.csv` is the stricter test. For five objects observed twice in one survey epoch, I kept both closely spaced observations and one of the other two visits. Those ten overlapping combinations have short separations of 0.56–3.86 hours, compared with 11.14 hours for JPB25. At the published full-epoch distances, the largest middle-position miss was 24.3 mas. Some inferred radii differ substantially because curvature is poorly measured over the shortest gaps. The worst discrepancy is 4.46 formal errors at the 3.8 mas floor and 1.77 at 10 mas. This is why an unconditional precision of 0.16 au would be misleading.

`linkage.py` tests 218,431 time-separated triples drawn from the 116 published tracks. It requires at least two survey epochs, adjacent times over 15 minutes apart, a first-order distance of 15–2,000 au, a curvature residual below 0.1″ and a transverse speed below 1.15 times escape. Of 43 surviving combinations, two mix object names. Neither contains a JPB25 track. The release is a selected catalog, so this cannot exclude an accidental association with a source outside the release. An earlier translation test on the much larger image-peak catalogs produced equally ranked links in 28 of 256 shifted fields. The two controls address different questions.

JPB26 is a separate comparison case with two tracks in the first epoch. Its three positions give 41.31 ± 0.61 au at the 3.8 mas floor and ±1.39 au at 10 mas. This lies inside the published interval. JPB26 does not establish an analogous discrepancy.

## Search for a separate Hubble observation

The [ESA Hubble TAP service](https://hst.esac.esa.int/tap-server/tap/sync) was queried for level-2 records with exposure over 20 seconds, RA 208–211° and Dec −12° to −9°. I retained 776 archive rows starting in MJD 59965–59982. Rows can refer to overlapping products. `hst-coverage.csv` includes the archive polygons and the Earth-center position from DE440s for each TDB midpoint. `hst_overlap.py` compares the projected geocentric positions at radial speeds −0.0025, 0 and +0.0025 au/day with these polygons. The closest gaps were 37.34″ for JPB25 and 26.38″ for JPB26, well beyond Hubble’s subarcsecond orbital parallax at these distances. There is no Hubble confirmation from these records. The 24 January Webb epoch remains excluded.
