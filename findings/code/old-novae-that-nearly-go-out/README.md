# Files for the count of old novae that go faint

`python3 recount.py` works out the numbers of the entry again. It needs plain Python 3 and nothing else.

- `nights.csv`: the 28 novae that could be judged, one line for each night. `night_mjd` is the whole day of the Modified Julian Date. `magnitude` is the middle value of the night. Green and red light are joined: every series is moved to the scale of the star's longest one, by the middle difference on common nights.
- `novae.csv`: all 54 novae of our list, the ten that we looked at after the count, and V1315 Aql, whose eruption nobody saw. `series` is the color of the longest series, `usual_magnitude` the usual light on its scale. `state` says whether the star could be judged: at least 100 nights and a usual magnitude from 13.3 to 18.0. The last column says how many of 100 invented faint spells our program found again in this star's nights.
- `nights-added.csv`: the same as `nights.csv` for the five stars judged after the count.
- `dk-lac-alerts.csv`: DK Lac in ZTF's alerts after the star list ends. `magnitude_of_the_star` is the light of the star itself, worked out by ALeRCE from the difference to the comparison picture. The errors are large, because the star is much fainter than in that picture.
- `second-count.csv`: what a second agent found in eight stars without names, with shifted dates and brightness and a program of its own. Dates are shifted back here. "open" means still faint at the end.

The program doesn't work out again: how the single measurements were joined to nights, the test stars, the 69 ordinary stars and the invented spells.

Credit: ZTF (Bellm and others 2019, Masci and others 2019), Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation (AST-1440341, AST-2034437). Copy of the star list by SNAD, alerts through the broker ALeRCE (Förster and others 2021). Places: Gaia (ESA) and the Variable Star Index of the AAVSO. Our tables: CC BY 4.0.
