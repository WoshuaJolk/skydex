# Files for the candidate moon of (145480) 2005 TB190

Copyright (c) 2026 Mars Projects LLC. Text and tables: CC BY 4.0. Program: MIT License.

| File | What it is |
|---|---|
| `measure_moon.py` | measures the point in the public pictures, without being told where it is |
| `output.txt` | what the program printed on 29 December 2026 |
| `epochs.csv` | place and brightness of the strongest point in every picture, from the program |
| `controls.csv` | the same measurement on other worlds, from the program |
| `chart.csv` | the numbers in the chart of the entry |
| `webb_other_worlds.csv` | 47 other bright worlds: light at the offset of the point in the telescope's frame, from a separate analysis |
| `hubble_2008_other_worlds.csv` | 22 similarly bright worlds seen with the same Hubble camera and filter (programs 11113 and 10800): strongest leftover light, from a separate analysis |

## How to repeat the measurement

1. Python 3.9 or later with numpy, scipy and astropy.
2. Get the public files from MAST (https://mast.stsci.edu). For our world:
   - Webb, program 2418: `jw02418025001_02101_00001_nrs1_cal.fits` to `..._00004_nrs1_cal.fits`
   - Hubble, program 11113 (5 May 2008): `u9yz3001m` to `u9yz3004m`, each as `_c0m.fits` and `_c1m.fits`
   - Hubble, program 11644 (4 August 2010): `ib2k23qtq`, `ib2k23quq`, `ib2k23qvq`, `ib2k23qwq`, each as `_flc.fits`

   For the other worlds: the same kinds of files for the visits in the lists at the top of the program.
3. `python measure_moon.py FOLDER`. Subfolders are searched. A camera whose files are missing is left out. With all files it takes about a quarter of an hour.

## What to know about the numbers

- The entry quotes several analyses. This program is one more, with its own point images, so its numbers differ a little: Webb 2022: 0.152 arcsec west and 0.211 north, 1.76 ± 0.13%, 18.4 times the noise; Hubble 2008: 0.111 arcsec east and 0.158 south, 2.07 ± 0.23%, 6.5 times the noise. Its strengths are divided by the scatter that it finds beside other worlds (1.00 for Webb, 1.48 for 2008), which is stricter than in some of the analyses quoted in the entry. It learns the image of a point from fewer worlds than the analysis behind `webb_other_worlds.csv`, so more light is left over beside other worlds: up to 0.46% at the same offset, where that table has 0.33%.
- **4 August 2010:** the program prints the strongest leftover light for this date as well, about 0.12 arcsec from the world. It is not counted: this close in, other worlds show false points as strong.
- The blind tests, the artificial moons in them and the counts of 47 and 22 worlds come from separate analyses and are not made by this program. The two tables give the results behind the 47 and the 22.
- **Which other worlds:** the lists are a choice, not the whole survey: worlds without a listed companion, bright and alone enough to be fitted. Worlds whose pictures are still being looked at are left out. The two tables use numbers instead of names; the names follow when that work is finished.
- In `webb_other_worlds.csv` our world has 1.83%. That quick test at a fixed place reads a little low; the full fits give 2.0%.
- Three much fainter targets of program 2418 show more light at the same offset, but broad or unsteady.
