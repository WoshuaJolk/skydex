# Palomar Quick-V timestamp audit

All times are UT. The recorded `UTobservation` / `DATE-OBS` value is read as mid-exposure.

## Files
- `corrections.csv`: the ten correction rows, with recorded value, date read, corrected value, uncertainty, evidence and status.
- `tested_plates.csv`: candidate times and asteroid counts for the 23 plates tested here.
- `asteroid_measurements.csv`: one row per asteroid and candidate time, including the neighbouring-night checks.
- `all_plates.csv`: status of all 613 Pal-QV rows, including the plates that passed.
- `n558_n269_search.csv`: exploratory search for other dates for N558 and N269.
- `hits_by_plate.csv`: data for the chart.
- `quickv_audit.py`: recomputes the numbers, reruns the screen (`--screen`) or re-measures one plate (`--remeasure N483`).

`confirmed` means the row met the asteroid criterion below. No independent logbook has been checked.

## Metadata screen
Input: STScI `SurveyPlateListLatest.csv`, read 2026-12-28. Plates are labelled ST31 to ST935 in observing order, with a median spacing of 28 minutes.
- A plate whose two neighbours fall within 12 hours of each other while the plate lies outside that interval.
- An `Epoch` more than 3 days from the recorded date.
- On nights with at least three plates, an hour angle more than 1.5 hours from the night median, or plate numbers out of time order.
- The 1952-08-22T05:53 placeholder.

N460 was picked by hand because it continues the 1982-07-25 strip. N573 is in order once N569 moves, and N023 and N178 are in sequence with their neighbours, so those three were not tested. N434 (ST48) and N389 (ST109) have placeholders but no public scan.

## Selection and search
The target list and rules were fixed on 2026-12-29 before the whole-plate asteroid searches.
- Six control plates within 10 degrees of the ecliptic were drawn with seed 20261231, excluding the selected targets and N573.
- SkyBoT (`https://ssp.imcce.fr/webservices/skybot/api/conesearch.php`, `-observer=675 -output=basic -filter=10 -objFilter=100 -mime=text`), 2.8 degree cone around the plate centre at the candidate time. A second candidate on the same day reuses the first cone.
- Numbered asteroids with V < 18.5 and SkyBoT error < 3 arcsec, within a 2.9 degree half-width box, up to the five brightest.

## Measurement
- JPL Horizons, observer 675, astrometric J2000 positions at the candidate time and 10 minutes either side.
- 8 arcmin STScI DSS `quickv` cutout at each prediction. Cutouts served from a neighbouring plate are not scored (`scored` = 0).
- `sep` sources above 5 sigma over at least 4 pixels, after background subtraction on 32 pixel meshes.
- The local image shift is the median offset of Gaia DR3 stars with 14 < G < 18 within 5 arcsec, when at least five match. Gaia positions are propagated from 2016.0.
- A hit is a source within 3 arcsec of the shifted prediction. The corrected candidates on N488, N569 and N453 instead allow 2 arcsec across the track and 10 minutes along it. The source must have no Gaia DR3 star brighter than G = V + 1.5 within 4 arcsec.
- A candidate is supported when it has at least one hit and the other none, or at least two more hits.

## Controls
- Four 90 arcsec diagonal shifts of each prediction, scored the same way.
- For each supported candidate, the two brightest asteroids at the same clock on three nights either side. A confirmed row needs at least two hits and must outscore each of those nights.
- The single neighbouring-night hit (N483, asteroid 377, two nights early) is a G 15.2 Gaia star, which lies fainter than the blend cut for that V 13.0 asteroid.

## Uncertainty
Confirmed rows keep the candidate time with an uncertainty of 2 minutes, about twice the 0.96 minute scatter of the 75 hits. N453's time is the tested 09:31 plus its one measured offset of +2.7 minutes, rounded to 09:34, with 3 minutes of uncertainty.

## Earlier and exploratory work
- N424 and N584 each matched one asteroid at the recorded time in a clock check on 2026-12-28, which also found that the listed hour angles correspond to times 23.5 minutes earlier than recorded.
- The N558 and N269 night search was written after their results. It uses up to three asteroids brighter than V 17.3 per night, 16 arcmin cutouts, and accepts sources within 2 arcsec across and 60 minutes along the track.
