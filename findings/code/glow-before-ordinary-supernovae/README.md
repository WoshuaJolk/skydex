# Tables and program for the search for glows before ordinary supernovae

- `supernovae.csv`: 65 rows, one for each supernova. 64 are counted. SN 2022ydv isn't ("counted" says no), because it is of the unusually fast type Ic-BL. It showed nothing.
  - `mpc`: distance in megaparsecs. `nights`: number of pictures (one color of one night), for ATLAS of nights in both halves. `deepest`: faintest magnitude that any of them reaches. `place`: where the exact place comes from (the public list, or a picture after the find by the Dark Energy Camera or ZTF).
  - `seen-11`, `seen-11.5`, `seen-13`: the share of invented stars of that absolute magnitude that our program found, 0 to 1. The sums are the "cases" of the page.
  - `twice-...`: the share found in two nights or two colors, as a full find needs. `listed-...`: the share without the pictures that are missing from the first list of the Dark Energy Camera.
- `pictures.csv`: every picture of the last months from the Dark Energy Camera and Pan-STARRS, once for each comparison picture.
  - `day`: days before (minus) the find. `listed`: whether the picture stands in the first list. `comparison_day`: when the comparison picture was taken; for Pan-STARRS the middle of a group. `places`: number of equally bright places in the galaxy from which the error comes.
  - `light` and `error`: magnitude = 25 - 2.5 log10(light). `errors`: light divided by error. `limit`: magnitude that gives 5 errors. `why`: why a picture wasn't used.
- `look_around.csv`: the strongest spot within 5 arcseconds of each place, in units of the usual scatter farther out, against each comparison picture. Made after the result was known.
- `shorter.txt`: cases and limits for glows that begin 130, 110, 90 or 75 days before the find, from invented stars. Made after the result was known. "One half" means that light in one half of an ATLAS curve is enough; it would be a candidate, and the limit counts candidates as real.
- `numbers.py`: plain Python 3. Counts the supernovae, the cases, the limits and the light at the places again. Run `python3 numbers.py`.

**The limit** is exact: the largest share of supernovae with such a glow that would still show us no more than what we saw in 1 of 20 tries.

**Not recalculated by the program:** the light in the pictures, the invented stars, all other tests, the 1.4 candidates expected by chance, and the limits for glows of 90 days (`shorter.txt`) and of 30 days. For ATLAS only the shares are given here, not the curves.

**How we chose:** the Dark Energy Camera and Pan-STARRS first, then ATLAS for the nearest supernovae that the other two don't cover. ATLAS curves were loaded in a fixed order until the number of cases reached 34. That was after 18 of 33. This end was fixed two days before the last months were opened, and it depends only on invented stars in quiet years.

**Left out beforehand,** because somebody had already published their last months: SN 2013am, 2013df, 2013ej, 2016cok, 2017eaw, 2018hna, 2018imf, 2018ivc, 2018zd, 2019ehk, 2020tlf, 2023axu, 2023fyq, 2023ixf, 2024aecx, 2024bch, 2024cld, 2024ggi and iPTF13bvn. We looked for such papers by title and abstract, so we may have missed some.

**Credit:** Dark Energy Camera (NOIRLab's Astro Data Archive), Pan-STARRS1 (MAST), ATLAS forced photometry, ZTF (IRSA; used for one test and for the places of 11 supernovae), Gaia (ESA, DPAC), Transient Name Server, D. Bishop's lists of supernovae. Tables: CC BY 4.0. Program: Apache 2.0.
