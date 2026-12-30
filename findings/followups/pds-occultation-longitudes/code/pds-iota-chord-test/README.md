# Do other observers put the asteroid in the same place?

The parent comparison found 2,400 disagreements between NASA Planetary Data System releases. This follow-up links PDS v4 directly to the International Occultation Timing Association (IOTA) archive, then uses the timings from other sites to test the longitude signs. No observer names or precise site coordinates appear in the reduced tables.

## Reproduction

Run the following from this directory, in a scratch copy. The first two commands work offline. Only NumPy and pandas are needed for the first.

```sh
python3 -B check.py
python3 -B figures.py
mkdir scratch
cd scratch
python3 -B ../fetch.py
python3 -B ../rebuild.py
for item in chords*.csv vectors.csv pallas.csv tolerances.csv
do
  cmp "$item" "../$item"
done
```

The full run used Python 3.12, NumPy 2.3.5, pandas 2.2.3, Astropy 7.2.4, astropy-iers-data 0.2026.12.21.0.35.56, pyerfa 2.0.1.5 and requests. Figures use Matplotlib and Pillow. Different Earth orientation tables can cause small rounding differences. ERFA warns about a 1958 UTC date, outside the years with longitude conflicts. The script makes no network requests for Earth orientation.

The file inputs.json records URLs and SHA-256 digests. These are public sources retrieved on 29 December 2026. The IOTA working database, MPC and ESA files change over time. The downloader preserves existing files and warns about different bytes. Verify the versions before interpreting a difference. The older IOTA snapshot provides a second check that can be run even if a live source changes. For example, after downloading, run the following from the scratch directory.

```sh
PYTHONPATH=.. python3 -B -c "from rebuild import *; print(summary(link(pds(), iota('older.zip')), 'older', .05, .15)[0])"
```

## Matching without the longitude sign

- [Herald et al., PDS v4](https://doi.org/10.26033/ap0g-wf63) supplies AsteroidTimes, Asteroid and AsteroidAstrometry, with the March 2024 suffix. Use the one-based line number of AsteroidTimes including its header. SEQ_NUM identifies an event, OBS_NUM a record within that event. The longitude hemisphere field says E on all 39,155 rows, including predictions. All 21,094 degree fields below 100° in magnitude lack an explicit sign. The other 18,061 include 11,040 plus signs and 7,021 minus signs. The raw input check is in rebuild.py. Keep explicit negative degrees and apply the sign to the whole angle. For latitude use the explicit N/S field. Ten matched D/R rows have a southern flag and unsigned degrees below 10. All ten agree with IOTA after respecting that flag. They are omitted from the comparison between sites.
- [IOTA Occult](https://occultations.org/sw/occult/) supplies the Asteroid~Observations.xml files dated 24 December 2026 and 3 March 2025 inside the two ZIP files. The adjacent format guide documents the pipe-delimited XML fields. The two archives represent many of the same observations. Agreement between files checks transcription, and separate observing sites supply the additional timing test.
- Join on the object identifier as stored, date and exact contact codes, then require both times within 0.05 s and both absolute coordinate components within 0.15 arcsec. Discard every pair sharing either row with another possible match. Report D/R, the disappearance and reappearance of the star, separately from all other code pairs. There are 18,489 uppercase D/R rows in PDS v4 before requiring valid fields and unique matches. A few matched pairs have a blank identifier, a comet designation or longitude above 180° stored as a positive angle. The comparisons between sites use only numbered objects and longitudes of magnitude at most 180°. The archive counts compare the actual signs before any normalization.
- The parent finding's two audit CSVs provide the v3 comparison flag only. Among 18,052 D/R records, 2,364 of the earlier 2,400 conflicts match again, 36 fall outside this match, and 2,066 more conflicts occur outside the original matched set. The 4,430 include a 29P comet record. They span 2,657 events from January 1975 to November 2023. The western records closest to the apparent boundary are at 99.9205° and 100.056944° W. The test does not pinpoint a software cause or an exact threshold within this interval.
- The 2025 and 2026 snapshots reproduce the sign pattern for 4,440 of 18,121 and 4,430 of 18,052 matches respectively. All 18,052 later matches have counterparts with the same conflict status in the older snapshot. Rerunning the entire match at exact equality gives 3,813 of 15,648 conflicts in the later version. The 1 s and 1 arcsec run gives 4,394 of 17,957. Looser tolerances sometimes remove matches through the uniqueness requirement. The smaller exact subset in check.py is restricted to pairs unique under the default tolerances too.

## Projection

Every accepted disappearance and reappearance defines a chord across the projected asteroid. Use the middle of the interval modulo one day. Include durations strictly between 0 and 600 s, neither weight explicitly zero, positive MAJOR_AXIS, finite site altitude and finite projections for both signs. Blank weights retain the archive defaults. This leaves 16,942 records, including 4,149 longitude conflicts. For historical sites the WGS84 approximation and treating altitude as ellipsoidal height can introduce errors. The calculation tests kilometre-scale consistency and cannot establish metre-level distances.

Compute the WGS84 station position in kilometres. Apply inverse polar motion to obtain x, y, z in the terrestrial intermediate frame. With apparent star declination d and Greenwich apparent sidereal time minus apparent right ascension h, set

```
a = x cos(h) - y sin(h)
X = x sin(h) + y cos(h)
Y = z cos(d) - a sin(d)
L = z sin(d) + a cos(d)
```

Use the archive's apparent fundamental plane perpendicular to the star. Evaluate the east and north motion polynomials at the contact midpoint plus L/c and at EVENT_HOUR, measured in hours from TIME_ZERO. Multiply their differences by the Earth equatorial radius 6378.137 km. Subtract these displacements and FPLANE_X_MAIN, FPLANE_Y_MAIN from X, Y. Repeat with the longitude sign reversed, holding all other metadata fixed. Use the same procedure at both contacts for the Pallas illustration.

The median centre distance changes from 5,266.77 to 8.73 km for affected sites. The 12,793 sign-concordant controls move from 8.89 to 3,018.85 km under the same reversal. These distances are offsets within the shadow, which include real separation from the asteroid centre. The fitted centre can itself depend on the contributing chords.

## Test using only other sites for comparison

For each event, group eligible sign-concordant records by exact site longitude and latitude. Take the componentwise median within each group, then across those groups. Compare each conflicting midpoint with this reference. The fitted centre and any common position offset cancel in the subtraction. Comparisons still share the event ephemeris, stellar direction and selection for usable solutions. The control experiment removes a site's entire coordinate group before taking the median of the remaining concordant sites. Distinct coordinate pairs need not signify independent instruments.

Use two full reported major axes plus 2 km as a generous consistency limit. This descriptive threshold allows for a chord away from the centre, historical datums, timing errors, shape differences and projection conventions. It is neither a confidence interval nor a physical limb. The preferred sign by distance does not depend on it.

| Subset | Rows | Within limit, printed | Within limit, reversed | Events with smaller median after reversal |
| --- | ---: | ---: | ---: | ---: |
| Longitude conflicts | 1,009 | 265 | 1,007 | 411 of 432 |
| At least two comparison sites | 679 | 178 | 678 | 219 of 231 |
| Excluding the 1983 Pallas event | 906 | 265 | 904 | 410 of 431 |
| Conflicts outside the parent match | 390 | 145 | 389 | 220 of 235 |
| Exact matches within default set | 913 | 243 | 911 | 364 of 381 |
| Control reversal | 8,090 | 8,063 | 420 | 2 of 2,370 |

Rows 126 and 24009 still exceed the loose geometric limit after reversal. In 47 of 1,009 records the other sites do not prefer the reversal by distance. Small longitudes or differences in chord placement can make the two signs hard to distinguish. Only a subset has comparison sites. Event counts reduce the influence of heavily observed events. The subsets overlap and no independent-trial significance is claimed.

## Apophis and downstream astrometry

In all seven PDS events for (99942) Apophis, compare AsteroidAstrometry ICRF_KM position components against EQU_X_MAIN, EQU_Y_MAIN, EQU_Z_MAIN and the [MPC](https://data.minorplanetcenter.net/api/get-obs) OBS80 and [ESA NEOCC](https://neo.ssa.esa.int/) RWO records for station code 275. Require one position per date in each source. The vector is the shadow-axis intersection with the fundamental plane. It has the same three components to the PDS precision of 0.001 km in all four products. Its length differs from the length of the PDS plane coordinates by less than 0.001 km in each case. Shared reductions can explain equality. The five conflicting Apophis records have no qualifying sign-concordant stations in their events, so only the published-centre test applies. This analysis offers no orbit or impact-risk revision and cannot validate every exported quantity.

## Reduced tables

- chords1.csv through chords5.csv contain the PDS row, event, observer index, anonymous coordinate-group index, floored signed IOTA longitude in degrees, whether PDS degrees are negative, longitude and numeric latitude conflict flags, sample flags, prior sign status, full major axis and the four plane coordinates in km. The standard flag selects numbered objects with conventional longitude magnitudes. The exact flag requires equality in all matched quantities within floating-point precision. The both flag indicates inclusion in both XML matches. A zero sign3 means absent from the parent's unique match, and −1 denotes a conflict there. Blank projections are ineligible.
- tolerances.csv contains sign-count checks across XML versions and tolerances. pallas.csv gives the actual disappearance and reappearance positions under each sign convention, in km relative to the published centre. The 350 km ring in the animation is an illustrative counting aperture. The 1983 Pallas occultation is the eligible mixed event with the largest number of conflicting measurements.
- vectors.csv gives the archive vectors compared above, with one entry per date. check.py reconstructs the comparisons from the reduced products. rebuild.py derives them from the public files. No position or timing correction is submitted to any catalogue.
