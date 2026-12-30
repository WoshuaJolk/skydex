# Harvard MC and MF plate dates

Use Python 3.11 or 3.12, pandas 2.2+, NumPy, Astropy, requests, Matplotlib, SciPy and Pillow. Run in a copy of this directory. Only the last four commands require external data.

```sh
python verify.py
python fetch.py
python correlate.py
python inspectplates.py
python figures.py
```

[German Astrophysical Virtual Observatory](https://dc.g-vo.org/) serves the DASCH plate table, Harvard scans, jacket photographs and WFPDB. See inputs.csv for the TAP queries, the seven original jackets and the earlier Skydex correction list. The FITS URL ends in the plate ID under https://dc.g-vo.org/dasch/q/getprod/qp/fits-16/ . The output plates.csv lists all 91 scan hashes, times and offsets. The script checks the first image extension DATE-OBS against this frozen list before rebuilding. Live catalogs can change. Review any mismatch. The DASCH scans and jacket crops are credited to the Harvard College Observatory and the DASCH project.

Match by series and plate number, excluding ambiguous identifiers. After deduplication restrict to HAR020A, HAR025A, HAR030, HAR041 and HAR061A. WFPDB epoch is converted from Julian year to MJD. A time near mid-exposure is compared with the DASCH start plus half the exposure. Initial screening uses WFPDB duration. The header test uses DASCH duration. The two must agree within 60 s. A strict sample also requires pointing separation ≤1.5°, exposure ≥60 s and a nonzero offset in hundreds of days within three minutes. This exploratory filter came from inspecting the offset distribution. It misses other error types. It picks up 50 of 55,166 qualifying center and duration matches from 106,844 linked records.

The targeted sequence MF07368–MF07391 has all 24 WFPDB epochs displaced by 4,000 days. MF07374 falls outside the pointing cut and appears separately. We looked for the surrounding 24 numbers on each side. Forty scans were available in the matched data. Do not count untested plates as controls. The strict column identifies the 50 selected cases. header_days gives the signed discrepancy with the DASCH midpoint. header_min gives the residual after removing that integer. Positive means the FITS date is later. scan_time in the table is the observation timestamp inside the FITS. scan_date is the digitization date.

We read the year on each of the seven jackets manually. A handwritten observing night may begin one day before its UTC exposure. The years discriminate the alternatives. They do not establish second-level timestamps. Check the linked jackets independently. The two displayed fields use their archive WCS for a common tangent plane (RA 76.4°, Dec +15°, 29.52″ per pixel). Local background subtraction and a nonlinear stretch emphasize stars and defects.

The [earlier 2,933-plate audit](https://skydex.org/harvard-plate-dates-and-times) concerns other IDs. The supplied reconstruction compares plate IDs against that public correction list. The [FA-series audit](https://skydex.org/harvard-fa-plate-times-1949-1954) addresses a different series. No alteration to a survey product is made.
