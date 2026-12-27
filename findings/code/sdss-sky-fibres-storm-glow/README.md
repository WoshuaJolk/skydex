# Storm glow in SDSS's blank-sky fibres: files and history

Run `python check_numbers.py` (numpy, pandas; no downloads) to recompute the quoted numbers.

| File | What it is |
|---|---|
| `nights.csv` | one row per site and night: number of exposures, lowest hourly Dst during them (nT), first and last mid-exposure (hours UT), brightness in rayleigh of N2+ 3914 and 4278 and of four windows without N2+ (3992, 4115, 4212, 4310); the last three columns use only exposures whose line of sight is unlit below 5,000 km. `night` is the Modified Julian Date of the UT morning |
| `shifted_dst.csv` | share of storm nights above the calm limit with the whole Dst series moved by a number of days |
| `two_spectrographs.csv` | nights of 2000-2020 measured with both spectrographs, each with its own sky fibres |
| `hydroxyl.csv` | median of three hydroxyl lines on calm nights, target higher than 50 degrees |
| `frozen_test_2000_2020.csv` | nights of the earlier test (below): median of the exposures with Dst at or below -100 (`storm`) or above -30 (`calm`) |
| `storm_minus_calm.csv`, `spectrum_2001_03_31.csv` | what the figure shows |
| `files.csv`, `files_second_spectrograph.csv` | the SDSS spectra read; `measure.py` turns a row into a path |
| `measure.py`, `make_tables.py`, `make_figure.py` | the measurement, the tables, the figure |

## The measurement
- One spectrum (normally of a calibration star) per plate or field and night. Its file holds the sky spectrum that SDSS derived from the blank-sky fibres for every exposure. Wavelengths are stored as seen from the Sun; we shift them back by 1 + HELIO_RV/c.
- Kept: exposures of 300 s or more, target higher than 15 degrees, Moon below the horizon, no sunlight on the line of sight below 1,000 km (the Earth's shadow taken as a cylinder), sky level within 0.3 to 4 times the median of the period.
- A band is the mean of its window (3908 to 3917 or 4268 to 4281 A, vacuum) minus what 17 or 13 neighbouring windows predict. The prediction is a linear fit to all exposures of the same site and period, without Dst. So zero means the average night, not zero light.
- Rayleighs assume fibres of 3, 2, 2 and 1.3 arcsec and a calculated N2+ band at 500 K. Three hydroxyl lines, measured the same way, come out at 1, 1.3, 1.6 and 2.2 in the four periods. The likely reason, which we did not test, is that SDSS scales its spectra to stars, whose light partly misses the fibre, so that sky glow comes out too bright. Counts against calm nights of the same period do not depend on the scale.
- Dst comes from NASA's OMNI files. For nine months between September 2022 and January 2025 we compared them with the provisional values on the pages of WDC Kyoto: identical.
- Storms: dates at most 2 days apart count as one storm. The hourly Dst agrees: it never came back above -50 nT between such dates, and it always did between the others (8 and 11 October 2024, for example, are two storms).
- 8 November 2004: hourly Dst from 0 to 8 h UT was -179, -186, -224, -272, -342, -368, -374 and -343 nT. ESO's archive table lists eight FORS2 exposures of 45 minutes, begun between 00:15 and 06:24 UT; that is the set of spectra Patat (2008, section 6.3.1) describes. On his comparison night, 11 November, hourly Dst from 0 to 7 h UT was -97 to -106 nT; ESO's table lists seven such exposures, begun between 00:24 and 05:47 UT.

## History of the tests
1. First analysis (AI agents), spectra of 2021-2025: its first rule failed, because it demanded unusual red light too. In sky unlit below 1,000 km the nitrogen bands were then seen to follow Dst at both sites. That was a look back, not a test.
2. New rules were fixed on those years and applied to 2000-2020. Passed: the median storm night at 4278 A is above the 99% level of calm nights (1.70 against 1.07 rayleigh), and at least half of the storm nights are (18 of 26). Missed: the slope in 2009-2020 (0.0206 rayleigh per nT, at least 0.0216 asked); one of twelve moved dates (0.0116, below 0.0109 asked); the 4709 A band in 2009-2020 (2.9 standard errors, 3 asked). By its rules the test failed. The line was forced through zero at Dst -30. The test was looked at three times on incomplete downloads before the final run.
3. A second set of agents repeated the measurement without seeing the first, with other windows and code, and a plan written before its own comparison with Dst. `measure.py` is a new program for that second method, run again on all 14,359 spectra; it gave the same counts (31 and 23 of 39).
4. Added after the result was known: the unlit-to-5,000-km count, the second spectrograph, the shifts by whole years, and the count of nights seen from both sites.

DESI (Kitt Peak, first data release) was also tried, with a rule fixed beforehand. It failed: the most disturbed night (Dst down to -99 during the exposures) did not stand out. No DESI exposure we read was taken at Dst -100 or lower in unlit sky, so this neither confirms nor contradicts the result.
