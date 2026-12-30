# A longitude check for occultation timings

Use Python 3.11 or 3.12, pandas 2.2+, NumPy, requests, Matplotlib and Pillow. Run in this directory in a scratch copy. The bundled CSVs suffice for the offline checks.

```sh
python verify.py
python figures.py
python archive.py
python pdsrun.py
python split.py
python geography.py
python replay.py
python event.py
python verify.py
```

The downloads are [Herald et al. v4](https://doi.org/10.26033/ap0g-wf63), [v3](https://doi.org/10.26033/t5sa-v018) and [v2](https://doi.org/10.26033/1jy4-f864) from the NASA PDS Small Bodies Node. inputs.json has the exact URLs and hashes. The v4 XML defines OBS_LONGITUDE_EW as E or W. All 39,155 rows have E. Some degree values are negative. We retain those negative signs and apply the degree sign to minutes and seconds too. We make no change to the printed latitude. SITE_LONG in the older labels explicitly defines negative as west.

The main table joins the two halves of audit in order, 18,403 of 18,489 uppercase D and R timing records with finite apparent altitudes. Row counts include repeated observers. Row is the one-based line in AsteroidTimes_2024Mar.psv including the header. Event and obs are SEQ_NUM and OBS_NUM. For base we use the apparent star direction (RA hours, Dec degrees), UTC at disappearance, a mean sidereal approximation and spherical altitude with signed longitude. West reverses longitude only. The wide 5° margin makes this a gross geometry check. It cannot validate an individual chord. No correction for refraction, height, UT1, atmospheric extinction or a local skyline.

In each earlier release match asteroid number, date, disappearance code, time difference ≤1 s and both absolute angular coordinates within 1″. Require uniqueness on both sides before restricting to D/R. In sign2 and sign3, −1 means opposite longitude signs, +1 means no reversal and 0 means no unique match. The matching uses neither the horizon result nor the longitude signs. The .05 s sensitivity pass retains 2,391 conflicts in 8,937 matched rows. The historical releases share observations. They provide evidence about archival representation, not independent timings.

flags.csv includes all 2,400 version conflicts and 1,155 other records below −5°. Only the first group has direct sign evidence from v3. Two conflicts have different evidence from v2. We supply no automatic replacement file. A user should verify station logs before any astrometry or orbit fit.

checks.csv compares 17 D/R observations of Apophis, including two trials for each of five initially below −5°. Columns include site altitude angle in degrees, duration in seconds, local speed in km/s and the linearized sky-plane offsets in km at mid-event. Sign −1 reverses the v4 longitude. observer.json contains the three selected rows of each public JPL Horizons observer ephemeris. replay.py unpacks them. Skip replay.py and start without histobs to requery Horizons. event.py uses observer altitude in km, positions at the recorded midpoint and ±0.5 s, and the event-table J2000 star position. The duration logic assumes these short events last under one minute. These kilometre-scale checks test the sign only. Ephemerides may incorporate the occultations themselves.

## Additional test using state boundaries

The [archive documentation](https://sbnarchive.psi.edu/pds4/non_mission/smallbodiesoccultations_V4_0/document/bundle_description.txt) discusses the possibility of old longitude errors, particularly near Greenwich. The version comparison measures a different, sharply bounded pattern. To test it separately, take all 6,404 evaluated rows whose OBS_COUNTRY matches a postal abbreviation of the contiguous United States or DC. Two-letter codes can be ambiguous. Use Natural Earth 1:50m admin-1 polygons for the exact US state corresponding to each code. Retain the published latitude, test the numeric longitude and its negative, and require membership only with the western choice for a positive numeric longitude. In geography.csv, after2005 means on or after 1 January 2005.

The state specifically matches after a reversal for 1,527 of the 1,564 sign conflicts with such codes. It never matches only after reversal for the 1,830 with matching signs. An additional 1,126 rows without unique v3 matches meet the same geographic criterion. This is a separate warning list, including possible postal-code ambiguities, coastal errors or archive metadata mistakes. It does not enlarge the count of demonstrated inter-release sign differences. All five suspect Apophis records align with their labeled states after reversal (three LA, one FL and one GA). None is in the earlier version match set.
