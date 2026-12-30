# One star in Roman's summed picture and in its single exposures

`python3 check.py` counts the numbers of the follow-up again from the tables here and says whether each is the one in the text. Plain Python, no network, a second.

`python3 raw.py` reads the star's values and the pixels from Roman's public files (needs numpy and pyarrow, loads about 180 MB).

## Files

| File | What it holds |
|---|---|
| `star.csv` | The star in the three exposures and in their sum, F213 and F184: brightness (AB and as Ks), the three flag columns, light in nanojansky from the fitted star shape and in circles of 0.1 to 1.6 arcseconds radius |
| `pixels.csv` | 13 by 13 pixels of the summed F213 picture around the star, in megajansky per steradian, with their weights. Columns and lines count from 0 |
| `bright-stars.csv` | 2,409 stars of AB 14.5 to 16.5 that agree within 0.1 magnitudes in the first two F213 exposures and carry neither `psf_flags` nor `warning_flags` there. `sum_ab` is the brightest entry of the summed list within 0.2 arcseconds. `saturated_in_an_exposure` is 1 if `image_flags` contains the value 2 in one of the two, alone or as part of a sum |
| `stars.csv` | 3,231 VISTA stars of Ks 13.5 to 15.5 with an entry in the sum and in at least two exposures (always the brightest entry within 0.35 arcseconds, the page's rule). `roman_exposures` is the middle value. The place in the summed picture, whether the entry has a flag, and whether a weight within 0.3 arcseconds is negative |
| `known-answer.csv` | 97 stars of 2MASS with K 11.3 to 11.8 (quality A): the light of all entries within 1.5 arcseconds in each exposure, and whether the brightest of them is flagged as saturated. Empty: the star lies outside the exposure |

## Method

- **Files.** Program 1054, 8 October 2026, the F213 exposures from 01:19 to 01:23 UTC. The lists are `r0105403009001001010_0001_wfi16_f213_cat.parquet` with its two sisters and `r01054_p_v03009001001010_267m31x47y69_f213_cat.parquet` for the sum. For F184 it is 3008 in place of 3009. Everything lies openly at `stpubdata.s3.amazonaws.com/roman/public/1054/`.
- **Scale.** Ks = AB - 2.05 in F213 and AB - 2.25 in F184, from 540 to 1,235 stars with J-Ks between 2.7 and 3.7. With a scale of its own for each list the F213 values are 13.90, 13.92 and 13.89, the sum 11.63.
- **Flags.** The meaning of the values is in `dqflags.py` of the package roman_datamodels: 2 is "saturated", 4096 "warm pixel". The star has 0, 0 and 4096 in the three F213 exposures. In F184 it has 0, 2 and 4096, and there the sum is right.
- **Units.** The exposures count in DN per second. Each detector has its own factor to megajansky per steradian (0.897, 0.747 and 0.749), applied here.
- **The picture.** First exposure and sum, turned so that north is up, each pixel as it is. The gray shades are the same (from 5 to 900, stretched for faint light).
- **Fading stars.** The three stars that fade only in the sum and don't lie on its edge are just past the mark there (1.50 to 1.62) and just short of it in the exposures (1.41 to 1.48). One star fades only in the exposures. Of 3,207 unchanged stars 31 have a negative weight within 0.3 arcseconds.
- **Inside an exposure** means here: at least eight of the nine squares of 4 arcseconds around the place hold entries of that exposure's list.

## Three counts

A second set of programs, written without looking at the first, counted the main numbers again: the table, the pixel, the 2,409 and the 3,231 stars, the limit. The two agree. The saturated flags, the 97 stars in each exposure and the stars on the edge came up only in this second count. A reader then counted the flags and the 97 stars again from Roman's files, with a third set of programs, and got the same. With a scale of its own for each list, the page's rule gives 1 brighter and 15 fainter stars in the sum, none and 10 in the exposures, and seven fade only in the sum. The answer stays the same.

## What can't be counted again from these tables

- **Counted only by the reader, after the results were known:**
  - Of the 78 wrong stars only this one has a negative weight within 0.3 arcseconds. At 74 of the other 77 the middle pixels have weights below 1, mostly 0.1 to 0.2. The same is true of 218 of 457 saturated stars whose sum is right within 0.3 magnitudes, so it doesn't always do harm.
  - In a circle of 0.8 arcseconds this star is 1.2 magnitudes too bright in the sum. None of the other 38 too-bright stars is: there the circles have the right light or too little (middle value 0.5 magnitudes too faint), and only the fitted star shape is too bright.
  - 50 entries of the summed list brighter than AB 17 have a negative weight in the 5 by 5 pixels at their center. Twelve are wrong by more than 0.3 magnitudes, one by more than 1. In the whole summed picture two pixels read more than 20,000. The other one (31,110, weight -0.3) sits in a star at 266.778492, -29.475276, which is 0.4 magnitudes too bright.
  - `psf_gof`: 14,340,487 for this star, then 376,948, 203,821, 131,502 and 79,038. These stars are wrong by -2.1, -0.4, +0.3, -0.4 and +0.6 magnitudes. The other wrong stars of `bright-stars.csv` look normal in this column.
  - Of 21,167 entries of the three F213 exposures whose `image_flags` contain the 2, 17,163 have exactly 2.
  - Other choices for the 2,409: within 0.05 instead of 0.1 magnitudes it is 25 too bright and 29 too faint of 2,142, within 0.3 it is 42 and 44 of 2,482. With the page's circle of 0.35 arcseconds it is 40 and 53 of 2,425, and 5 in 100 too faint between AB 14.5 and 16.
  - The 97 stars with other circles: 191 of 207 looks find something within 0.5 arcseconds, 205 within 0.75, 206 within 1.0, all 207 within 1.5. The same test on stars of Ks 13.7 to 14.2 gives another answer, as it should: of 2,515 looks 4 come out brighter than 12.5, and 147 carry the flag.
  - In the exposures no pixel within 3 pixels of this star has a warning mark (`dq` is 0 everywhere).
- `image_flags` is 0 for all 21,285 entries of the summed F213 list and all 20,735 of the F184 list.
- F184 minus F213 of other stars there with J-Ks 2.7 to 3.7: middle value 0.20, two thirds between 0.15 and 0.26. In the sums the next highest value after this star's 2.42 is 0.95.
- The field at the page's right ascension and declination has no brightened star among 2,571 VISTA stars of Ks 13.5 to 15. With the page's own scale, which lies 0.2 higher, two stars of Ks 14.9 just pass the mark there. They fit the page's star neither in Ks nor in color.
- Of the 4,264 VISTA stars of Ks 13.5 to 15.5 around the star, those without an entry in `stars.csv` lie mostly outside the sum or outside two exposures. Where such a star lies in an exposure, no entry within 1 arcsecond is 1.5 magnitudes brighter.

## Credits

This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope. Roman is supported by NASA's Science Mission Directorate. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555 for Roman. These observations are associated with the Commissioning Program, PID 1054.

Based on data products from VVV Survey observations made with the VISTA telescope at the ESO Paranal Observatory under programme ID 179.B-2002 (release DR4.2, VizieR II/376).

This publication makes use of data products from the Two Micron All Sky Survey, which is a joint project of the University of Massachusetts and the Infrared Processing and Analysis Center/California Institute of Technology, funded by the National Aeronautics and Space Administration and the National Science Foundation (VizieR II/246). This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France.
