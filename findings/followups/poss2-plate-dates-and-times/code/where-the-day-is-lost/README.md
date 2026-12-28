# How to check the Palomar dates and trails

Use `corrections.csv` for the nine proposed revisions. Match on `plate_id` and confirm the label. The reference time is the start published by [Thomas Coffy](https://skydex.org/poss2-plate-dates-and-times), which agrees with VI/114 to the minute. Each proposed time **replaces** that reference. Never add the shift to the raw DSS date. The three date changes retain the catalogue clock. For the six clock changes, differences of a few minutes should be treated cautiously. The measurements do not provide calibrated confidence intervals.

## Offline check

Run in this directory with Python 3.10 or later. The standard library is sufficient.

```sh
python3 verify.py
```

The script converts the original catalogue epochs, ranks every calendar rule, compares trial scores and recomputes the grouping of measured endpoints. The selected trails come from the initial search. Remeasuring them tests the proposals on those scans. It does not estimate a false-positive rate across the survey.

## Rebuild the plate list

Save the following three inputs in a directory named `inputs`. The checks used data retrieved on 28 December 2026 UTC. Updated catalogues can change the result.

- [STScI SurveyPlateList.txt](https://gsss.stsci.edu/SkySurveys/SurveyPlateList.txt) as `Surv.txt`, retaining UTF-16 encoding.
- [VizieR VI/114, all columns](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=VI/114&-out.all&-out.max=unlimited) as `vi114.tsv`. [Catalogue note 1](https://vizier.cfa.harvard.edu/vizier/ftp/cats/VI/114/ReadMe) identifies the epoch as a start time despite the column description. This is a compilation, so an error here need not be in a handwritten log.
- [Coffy’s POSS-II table](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/poss2-plate-dates-and-times/poss2_corrected_times.csv) as `parent.csv`.

```sh
python3 catalog.py inputs > rebuilt.csv
```

The script joins the two tables by DSS ID, then matches VI/114 by plate label after removing numeric padding. The list contains 2,716 POSS-II rows. Restricting to the Oschin telescope removes 14 UK Schmidt plates. The 39 placeholders are kept separate even when a low-precision epoch is available. The `dss_raw` field preserves the listed digits. On these plates the two digits after the colon denote hundredths of an hour. For example, 07:88 represents 07:52:48 UT.

For each timed plate, convert ObsY to the nearest minute from noon on 1 January 2000 using 365.25 days per Julian year. For the best rule, recompute the Julian epoch at midnight of that UT date. Round the epoch to four decimal places, take the floor of 365 times its fractional part and count from day zero on 1 January. The sample spans 1,210 distinct catalogue dates. Several plates can share a night.

The 864 combinations use three epoch conventions (Julian, Besselian and calendar), two times (midnight and recorded start), six precision choices (two through six decimals or unrounded), four year lengths (365, 365.25, 365.2422 or calendar length), two conversions to days (floor or nearest) and three offsets (−1, 0, +1 day). All rules were evaluated on all 2,663 plates. The simple comparison predicts the same date in the year after a leap year and one day early otherwise.

## Repeat the scan measurements

Use an isolated Python 3.12 environment. The optional dependencies list the tested versions. The cache starts empty. Requests run one at a time.

```sh
python3 -m pip install -r requirements.txt
python3 replay.py --cache scans --fetch --plate SF06338
python3 replay.py --cache scans --fetch
python3 plot.py
```

Omit `--fetch` for a populated cache. The full run uses 80 cutouts and 80 ephemerides, including the six alternate nights. The script checks the scan label, ID and exposure, then compares the remeasured profiles and scores with the attached data to an absolute numerical tolerance of 0.0001. A change in a JPL orbit solution or archive product may require a new comparison. `plot.py` reads `profiles.csv` offline and writes `night-tests.webp` in the working directory.

- `tracks.csv` identifies each asteroid, time, exposure and [DSS cutout](https://archive.stsci.edu/dss/). Two cutouts near plate edges use an offset center to keep the intended plate. The 24 primary tracks comprise two per night change and three per clock change. Only the night changes need two cutouts per asteroid. The secondary check uses 50 tracks on 17 placeholder plates.
- [Horizons](https://ssd-api.jpl.nasa.gov/doc/horizons.html) supplies topocentric astrometric positions at Palomar (675) every five minutes from 45 minutes before the test start to 45 minutes after the exposure. Interpolate pixel coordinates with a cubic spline after applying the FITS world coordinate system.
- Subtract the cutout median, divide by 1.4826 times its median absolute deviation and clip to [−5, +12]. At each minute’s center, average three pixels across the path and subtract the average at perpendicular offsets of ±5, ±6 and ±7 pixels. Average over the exposure. These scores measure contrast. A score of five does not mean a five-sigma detection.
- `scores.csv` gives the contrast for each whole-minute shift from −30 to +30, plus 34 parallel paths at the test time displaced 11 to 75 pixels to either side in four-pixel steps. The time check uses the catalogue start and proposed start on the same curve. For each date test the two dates are measured separately. `profiles.csv` gives 250 samples from −0.36 to 1.36 exposure lengths for each curve in the figure.

## Which alternatives were retained?

The initial search considered plate order, hour angles and projected asteroid trails. On SF06338, SJ06170 and SN07834, earlier tests found multiple asteroids at an alternative date. For clock shifts we required agreement at both ends of the trails. The later Horizons check used a separate measurement method on the same underlying photographs. The alternative for SF06163 has no deciding asteroid. Four other proposals lack the required group of strong trails. All five remain excluded.

The initial midpoint test inferred a start by subtracting half the recorded exposure from a fitted midpoint. After exposure-length problems surfaced, a second test fitted both ends. It searched for bright segments along the path and retained trails above the pooled 95th percentile of shifted paths and above 1.5 times the highest of their six shifted copies. The endpoint rule was developed after inspecting initial results.

`endpoints.json` provides the screened offsets in minutes from each reference, before the blur adjustment, for 42 clock tests, 17 placeholder estimates and 11 discrepancies. For each trail, count trails within three minutes of it at both ends. The largest group must contain at least three and more than half the screened trails. Take its median start and end. On nine clock or discrepancy plates agreeing within five minutes in start and duration, the median excess length was one minute. Move each end inward by half a minute. The offline check repeats this grouping from the saved offsets. It starts after the original signal screen. The image replay repeats the later contrast test.

- Of 42 clock checks, six gave shifts over five minutes and six agreed with the catalogue within five minutes. The other 30 were inconclusive. We excluded 15 apparent agreements that depended on a looser four-minute grouping without the signal cut.
- `placeholders.csv` separates 22 rows without a start from 17 estimated starts. Seven pass the endpoint rule within three minutes, including SF01181, which matches the existing header. All 50 selected paths beat their shifted controls, but only 15 plates had two peaks within three minutes. SN07952 relies on two trails. Two short paths on SF07095 peak nine minutes early and twelve minutes late.
- `discrepancies.csv` compares the [original 11 offsets](https://github.com/macrogrants/skydex/blob/main/findings/code/poss2-plate-dates-and-times/asteroid_checks.csv) with the new midpoint estimates. Both ends support the catalogue within five minutes on three plates. The other eight remain inconclusive. No corrected midpoints are proposed for disputed exposures.

## Data credits

Thomas Coffy (@k4rm) supplied the parent comparison through Skydex. Its times, status fields and trail offsets are used under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We joined and reformatted those fields and propose revisions here. Mike Read compiled VI/114, distributed by CDS through VizieR. The Digitized Sky Survey was produced at the Space Telescope Science Institute under US government grant NAG W-2166. The original POSS-II photographs were obtained with the Samuel Oschin Telescope at Palomar Observatory, California Institute of Technology. Ephemerides are from NASA/JPL Horizons.
