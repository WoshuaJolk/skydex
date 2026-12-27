# Files for "Slowly fading stars lose more blue light than red"

`python3 numbers.py` counts the stars and works out the shares, the comparison with the control and the limits from `stars.csv`, in under a second, without a network. It doesn't measure the light curves again. The programs of the search are not attached.

`stars.csv`: one line for each of the 431 stars, without names.

| Column | Meaning |
|---|---|
| `side` | fading, or brightening (the control) |
| `temperature_hundreds` | temperature of the star in hundreds of kelvins |
| `word`, `why` | our verdict, and "no light curve" where Gaia has none under the star's number |
| `slow_change_G` | size of the slow change in Gaia's years, in magnitudes |
| `c`, `c_error` | the color number: change of blue minus red (BP-RP) divided by the change of all light (G), for the slow change |
| `d`, `d_error` | the same for the fast flicker |
| `c_fifth_degree`, `d_fifth_degree` | both once more with a more flexible slow curve |
| `chance_planted_alone`, `chance_planted_on_top` | share of 40 planted changes that came out "like plates": plates in place of the star's own slow change, and on top of it |
| `W1_share`, `W1_share_error` | share of the visible change that infrared light at 3.4 micrometers goes along with, from the infrared search |
| `word_S-0073` | the verdict of the infrared search |

The graph shows 343 stars, those with an error of the color number of at most 0.07 and a slow change of at least 0.08 magnitudes. One more lies outside the frame. We noticed the link between color and infrared light only afterwards. The line is calculated and not fitted.

## Small things that are not on the page

- **The 28 open cases of the infrared search.** For 27 a shell fitted as well as spots or dust, and one fitted nothing.
- **Practice.** The rules were tried out on 40 other stars before they were fixed.
- **The rule.** "Like plates": color number between -0.10 and 0.10 with an error of at most 0.07, and the number of the fast flicker known and outside of that range. "Not even": more than 2 errors outside. In the control, three stars were even like their own flicker, and one went the wrong way in Gaia's years.
- **What other causes would give.** Very dark spots 0.07 to 0.14, a star that cools as a whole 0.41 to 0.50, fine dust about 0.5. Dust coarser than about 5 thousandths of a millimeter gives 0, as plates do.
- **The control** has the same natural causes the other way round, and nobody takes down 204 shells at once. The mark for it holds for stars of 4,000 to 6,500 kelvins.
- **Planted plates** were never called "not even" (at most 3 in 100 were allowed).
- **The open star.** Color number 0.040 ± 0.010, in the second measurement 0.042 ± 0.007. Its infrared light went along with 73%, give or take 8. Its flicker has little color as well (0.11 ± 0.03 in the second measurement), and light from a second star could weaken the color, too. The third Gaia release doesn't have it in its list of double stars. The index of variable stars calls it a pulsating star, which is hardly right. The calculation with spots is rough: it uses the surfaces of dwarf stars, this star is larger, and 2,900 kelvin is the edge of the table.
- **The three with too little infrared light.** The third fits no solid thing below 2,200 kelvin. The index of variable stars lists one of the three as a spotted star in a close pair and one as a young star. The infrared search had called all three "like spots".
- **The double star.** Petz and Kochanek list it as a pair whose partners cover each other, the index of variable stars calls it a turning spotted star. A double star can have plates in front of it like any other. If it is counted as open, too, the limit is 5 in 100, and 7 with hotter plates.
- **The plan's own sum** would give stronger limits, 3 and 7 in 100 instead of 4 and 10. It also counts 30 stars whose light hardly changed in Gaia's years, and the test can't say anything about those. That was changed after the review.
- **The second measurement.** Of the seven stars that were neither open nor planted, six came out "not even" and one "even" by a hair (0.09; ours 0.11, "can't tell").
- **The missed by-product.** 203 of 309 stars are 65.7 in 100, and more than two thirds were asked for. With the more flexible curve it is 215 of 301, 71.4 in 100, but the mark was set for the first.
- **Gaia's years.** The stars were chosen by about ten years of pictures from the ground. Gaia's curves run from 2014 to January 2020. 21 of the 169 didn't clearly fade in that time; their color still went along with their light.
- **The plan** was read by a second agent and fixed on 27 December 2026. The control was opened first, then the fading stars, once.

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium).

Text and tables: CC BY 4.0. Program: Apache 2.0.
