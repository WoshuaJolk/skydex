# Notes to the follow-up on J131629-454303

`python3 recount.py` fits the positions and counts the numbers of the text again. It needs no packages and loads nothing. It reads the tables here and the page's own `gaia.csv` and `neowise.csv`. `draw.py` draws the picture.

## Where the light stood

- `strips.csv`: Gaia DR4 epoch astrometry of source 6087846594235482624, 582 values from 66 passes. `extra_share` is the extra light at that time as a share of the star's normal light, from the star's G. Before October 2017 it is zero.
- **The star's own motion** (4.9 thousandths of an arcsecond a year) and its parallax (1.15) are fitted together with the place of the extra light. The model says that this light moves along with the star. If it stands still in the sky instead, the misfit is 9 higher with as many free numbers (642 against 633, a little less than 3 errors, so a hint only), and at the start of 2018 it lies 0.7 east and 0.8 north of the star. So the answer for the time of the flash is the same.
- **Whose place is it?** The center of all the extra light until January 2020. The 17 brightest passes, December 2017 to September 2018, carry most of the weight. Without every second one of them, the answer moves by at most 2.2 thousandths of an arcsecond. The 12 passes until March 2018 alone give the star's place, too, closer than 4.1 with 95 percent. The 12 passes after September 2018 alone only say closer than 38.
- `steady_stars.csv`: the same fit for 19 steady stars within 0.7 degrees, given the same extra light on paper. 18 lie within 3 errors of zero, one is 4 errors off. In north they scatter 1.38 times as much as calculated. The errors in the text contain that.
- **Certainty.** Closer than 3.4 with 95 percent, 5.1 with 99.9 percent. These are for errors that spread like a bell curve. The two farthest steady stars, 4.8 and 5.5, show that larger ones happen, so the text takes 5.5 as the cautious limit. With 19 stars, about one more in 20 could still be worse. If the flash had two parts, one at the star and one 20 away, the second could have given at most about a quarter of it.
- `far_places.csv`: a second light farther away, with a simple model of Gaia's star image (a bell curve 106 thousandths of an arcsecond wide). `least_misfit` is for the best of 180 directions, against the star's own place. 9 means 3 errors. The open patch lies north-northeast of the star, at 0.30 to 0.35 arcseconds. About 1,200 square thousandths of an arcsecond of it have a misfit below 9 and would have left at least 70 percent of the light in Gaia's window in every bright pass. The program isn't attached.
- `nameless_test.csv`: the test without names. Star F is this one. The hidden light at 45 came back at 36, because beyond about 20 the straight model reads too short a distance.

## Chance

10,000 supernovae a year brighter than magnitude 19 on the whole sky is our guess, not a count. The extra light had about magnitude 19.0 in December 2017. The 41.6 million stars are from the page's credits. An unrelated faint star of the Milky Way is no likelier: with 100,000 of them per square degree (a guess, too), one star in about 1.4 million has one within 5.5 thousandths of an arcsecond.

## Color

- Gaia, December 2017 and January 2018, in percent of the star's normal light: 8.6 ± 0.2 in G, 6.7 ± 1.5 in blue, 9.2 ± 0.6 in red.
- `skymapper.csv`: the star in SkyMapper DR4 against its pictures before the flash, in magnitudes (minus is brighter). The zero of each picture comes from steady stars nearby. The temperature uses the pictures of 2018.4. The single pictures of 2020 and 2021 show no dimming. In the four of one night in 2021 the star is even a little brighter, together by 0.045 ± 0.016 magnitudes. One night is too little to claim that.
- SkyMapper has no violet pictures from the months of the flash.
- The star itself is taken as a glowing body of 4,600 K, as the page gives it. The temperatures are rounded to 50. Each filter counts as one wavelength. With broad filters a rough calculation gives 4,200 K (3,700 to 4,800).

## SPHEREx

- `spherex_2025_2026.csv`: the star in 177 pictures from July 2025 to August 2026, against its WISE brightness of 2010, divided by the middle of the comparison stars. An empty cell means bad pixels or too near the edge. Single pictures scatter a lot, the averages count.
- `spherex_stars.csv`: averages of the star and of 24 comparison stars, by wavelength. In W1 they have magnitude 12.7 to 14.9, the star 14.0. They weren't chosen by color. Their scatter is the error. The ten closest to the star in brightness and color give -4.6 ± 4.2 percent at 4.4 to 5 microns, so the same answer. The limit of 10 percent comes from the scatter of the 24, too.

| Microns | Extra light, 2025 to 2026 | January 2020, page |
|---|--:|--:|
| 3.1 to 3.8 | 0.6 ± 5.3 percent | 94 percent (W1, 3.4 microns) |
| 4.4 to 5.0 | -2.5 ± 4.9 percent | 220 percent (W2, 4.6 microns) |
| 3.1 to 5.0 | -0.1 ± 5.1 percent | |

## Known objects

SIMBAD (South African copy, 30 December 2026) lists nothing within 30 arcseconds; its nearest entry is an ordinary star 155 arcseconds away. The Transient Name Server was not asked by place: we searched its public list as of 22 December 2026. Nearest: 2021jby, 584 arcseconds.

Data: ESA Gaia DR4, SkyMapper DR4, NASA SPHEREx (IRSA), AllWISE.
