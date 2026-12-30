# Asteroid timing of POSS-I blue plates

## Files
- `plates.csv`: each tested plate, both candidate start times (UT), and the recommended time.
- `asteroid_measurements.csv`: one row per asteroid and candidate time.
- `clock_offsets.csv`: median clock offset per plate, used for the chart.
- `asteroid_timing.py`: recomputes the reported numbers, rebuilds the selection (`--select`), or re-measures one plate from the archives (`--remeasure XO617`).

## Plate selection
Inputs are the parent audit table, STScI `SurveyPlateListLatest.csv`, VizieR VI/25/nposs and the STScI `poss1_blue.v30.lis` list of publicly served plates.
- Disputed: catalogue and decoded archive clocks differ by more than 10 minutes. XO864 has no public blue scan and XO217 carries the 1952-08-22 placeholder. Both candidates use the corrected UT date, taken from the original log where the audit records one.
- Agreeing: clocks agree within 1 minute, within 8 degrees of the ecliptic, and the audit status is "catalogue comparison". Five plates listed one day early were drawn with seed 20261229. Ten more listed one day early and five listed on the correct day were then drawn with seed 20261230. The alternative candidate is one day earlier for early listings and one day later for correct listings.

## Asteroid search
SkyBoT (`https://ssp.imcce.fr/webservices/skybot/api/conesearch.php`, `-observer=675 -output=basic -filter=10 -objFilter=100 -mime=text`) around the plate centre at the catalogue start. Only numbered asteroids are used.
- `main`: 3 degree cone, V < 17, SkyBoT error < 3 arcsec, six brightest, match within 3 arcsec. Fixed before imaging.
- `faint`: written after the main pass, before these images were fetched. Same cone, 17 <= V < 18.5, five brightest, match within 1.5 arcsec. Applied to disputed plates other than O1595.
- `exploratory`: written after the faint pass for plates still lacking a firm answer. 4.6 degree cone, V < 19.5, SkyBoT error < 10 arcsec, inside a 3.4 degree half-width box (3.8 degrees for O263), six brightest, match within 1.5 arcsec.
- `timing`: main criteria. Reduced to the four brightest after a Gaia outage stopped the run, before any results were read.

## Measurement
- JPL Horizons for observer 675 at mid-exposure, using the VI/25 blue exposure length.
- 8 arcmin STScI DSS `poss1_blue` cutout centred on each prediction. An asteroid is scored only when both cutouts come from the target plate.
- Sources are found with `sep` above 5 sigma over at least 4 pixels after background subtraction.
- A hit is the nearest source within the match radius, provided no Gaia DR3 star brighter than G = V + 1.5 lies within 4 arcsec of it. Gaia positions are moved to the plate epoch.
- A candidate is supported when it has at least one hit and the other has none, or at least two more hits.
- Null test: the same rule at four positions 90 arcsec from each prediction along the diagonals.

## Clock offset
For each hit, the local image shift is removed using the median offset of Gaia stars with G between 14 and 18. The remaining along-track residual is divided by the Horizons motion between 5 minutes before and after mid-exposure. The plate value is the median.

## Hour angle
Mean local sidereal time at Palomar minus the VI/25 B1950 plate right ascension, compared with the VI/25 blue start hour angle. Recommendations marked "metadata only" rely on this and on whether a candidate would overlap another exposure in VI/25 that night.
