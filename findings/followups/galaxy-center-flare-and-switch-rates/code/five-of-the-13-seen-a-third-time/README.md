# Files for "Five of the 13 changed centers seen a third time"

`python3 recount.py` works out the numbers of the page again from `spectra.csv`, in less than a second, with Python 3 alone and without a network. It stops with an error if a number of the page's two tables doesn't fit.

**What it doesn't do.** It doesn't measure the spectra again. The program that does needs files of our earlier search and isn't attached. The spectra are public: the column `file` has the names of the ten newer ones in Sloan's data release 20, where they lie in the folder of whole-epoch spectra. The old ones and DESI's can be found by place and day.

`spectra.csv`: one line for each of the 20 spectra of the five centers.

| Column | Meaning |
|---|---|
| `center`, `ra`, `dec` | name, place in degrees |
| `spectrum`, `day` | old (Sloan, data release 17), DESI or third (Sloan, data release 20), and its day |
| `file`, `field_rating`, `signal` | only for the ten newer Sloan spectra: file name, the rating of the whole field by Sloan's software, signal against noise |
| `sharp_line_scale` | the factor that matches the sharp lines to those of the old spectrum |
| `red`, `red_error` | strength of the broad hump at H alpha in Ångström of the old spectrum's light, after matching by the sharp lines |
| `blue_green`, `blue_green_error` | the same at H beta |
| `rule_against_old`, `rule_against_desi` | what the unchanged rule of our search says about this spectrum against the old one and against DESI's |
| `desi_red_in_its_own_light`, `third_red_in_desi_light`, `third_red_in_desi_light_error` | the direct comparison of the newer spectrum with DESI's, in Ångström of the light in DESI's spectrum |
| `red_check_1` | the red hump by the first checking agent: one wide and five sharp bell curves on a straight line, scaled by the sharp lines |
| `red_check_2` | the red hump by the second one: only its wings (6455 to 6533 and 6602 to 6698 Ångström), without any scaling |

## Small things that are not on the page

- **What we knew before.** On 26 December 2026 we had seen the labels that Sloan's own software gives these ten spectra, such as "galaxy with a broad line". The spectra themselves we opened on 28 December.
- **Why Sloan took them.** All ten belong to its program SPIDERS, in the groups named "spiders_agn". Its [list of groups](https://www.sdss.org/dr20/bhm/programs/cartons/) describes them as the visible counterparts of point-like X-ray sources that eROSITA had found in the first 6 to 18 months of its survey, which began in December 2019.
- **The blue-green hump** went the same way as the red one in four of the five: CGCG 035-084 3, 15 and 3 Ångström, SDSS J130007.29+084154.9 13, 4 and 12, CGCG 039-121 0, 32 and 13 or 14, SDSS J115953.39+051329.9 4, 72 and 33 or 35 (old, DESI, last). For SDSS J141733.52+114436.9 the two spectra of one day disagree (2 and 8, after 11 and 4), so it can't be judged there.
- **How much SDSS J115953.39+051329.9 weakened** depends on the way of measuring. The red hump lost 35 to 38 in 100 by the table and 28 to 29 when we compare directly with DESI's spectrum, 33 to 41 by the first check and 4 to 6 by the second (4 to 19 with the other ways of measuring that the second agent tried).
- **How far the sharp lines had to be scaled:** 0.63 to 1.32, for the two returns 1.11 and 0.92. Farthest from 1 are the two of SDSS J141733.52+114436.9 with 0.63 and 0.72, one more reason to be careful there.
- **Rounding.** The page says 27 where the table has 27.5. It was rounded from more digits.

**Credits.** Sloan Digital Sky Survey, data releases 17 and 20. Funding for the Sloan Digital Sky Survey V has been provided by the Alfred P. Sloan Foundation, the Heising-Simons Foundation, the National Science Foundation, and the participating institutions (www.sdss.org). Dark Energy Spectroscopic Instrument (DESI), data release 1 (CC BY 4.0). The old spectra and DESI's were read through SPARCL at NSF NOIRLab. Text and table CC BY 4.0, program Apache 2.0.
