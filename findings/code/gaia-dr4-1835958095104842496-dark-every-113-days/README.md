# Data for Gaia DR4 1835958095104842496

`python3 check.py` repeats the main numbers of the page from the files here. It needs plain Python 3 and nothing else. `python3 check.py --damage` spoils the data on purpose, and lines must then turn to FAIL.

| File | What it holds |
|---|---|
| nights.csv | one row for each night and filter: `mjd` (Modified Julian Date), `light_left_percent` of the normal light before December 2024, its error, `mag` where the data release has one, the number of readings, and the source |
| gaia.csv | single Gaia DR4 readings in G |
| neighbours.csv | light curves of other stars within 30 arcsec and brighter than 19.5: distance, filter, magnitude before December 2024, and the change on the nights of the second and third dark spell |
| alert_places.csv | each ZTF alert: arcsec east and north of the Gaia place |
| star.csv | the star in Gaia DR4 |
| pictures.csv | each ZTF science picture that holds the star, from 20 December 2024 on: date, field, quadrant of the camera (0 to 63), filter. From the list at IRSA, which ran to 29 October 2026 |
| other_fields.csv | the same list for one quadrant of other fields between +20 and +40 degrees: number of pictures after 22 March 2026 and date of the last |
| infrared.csv | AllWISE (2010) and 2MASS. W3 and W4 are not detected |
| chart.csv | the numbers in the chart, from the end of 2023 on. The years before are flat and stand in nights.csv |

## Sources
- `release`: the SNAD copy of the ZTF public data release, to October 2025.
- `alert`: ZTF alerts from the ALeRCE broker, used on nights that the release does not have. An alert gives the light that is missing against a reference image (r = 17.259, g = 18.181), and the light left is the difference.
- List of ZTF pictures: table ztf_current_meta_sci at IRSA, read on 1 January 2027. AllWISE: IRSA.
- Gaia DR4 source table: GAVO copy. Single measurements: ESA bulk store, turned into magnitudes with the zero point 25.6237.

## Weak points
- There is no spectrum. The cause is open.
- The first dark spell rests on two nights and three readings, in both filters.
- In the deepest nights the alerts measure a small rest after a subtraction. Their errors are 4 to 18% of the normal light, so "dark" means "nothing measured". The best value is 4.2 +- 0.6% in r on 7 August 2025, from the data release. On the 50 nights that both sources have, they differ by 1% in the middle, with a scatter of 2%.
- All dark nights come from one ZTF field and detector (field 641). A second field covers the star, but only before December 2024. The steady neighbour 3.9 arcsec away in the same images is the main proof that the fades are real.
- The clock rests on four spells that differ in shape. Their middles scatter by up to four days around an even step.
- No spell was seen from start to end except the third. ZTF has no night between 11 and 26 November 2025.
- Common dust means the usual law for dust between the stars (Cardelli, Clayton and Mathis 1989, R = 3.1).
- A few nights look up to 0.4 mag bright in single readings, one of them on 14 February 2025. They are in the file as they came.
