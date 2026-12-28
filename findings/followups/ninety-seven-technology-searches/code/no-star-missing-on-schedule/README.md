# Files for "No star goes missing on schedule"

`python3 numbers.py` works out the limits from the counts, in under a second, without a network. It doesn't repeat the search. The programs of the search and Gaia's tables are not attached.

- `shells.csv`: kind of shell, share of the tested orbits it stands for, share of invented shells that the whole search finds. If none is colder than 200 K the limit is 1 in 14,200, for 400 K 1 in 7,500 and for 600 K 1 in 3,000 (only 10 of 100 found). The last two lines are two runs with 4,000 invented pairs each. The text says "about 1 in 3,100" for them. In the same two runs 41 of 100 shells of all kinds were found, not 42, which would make the limit 1 in 12,500.
- `sides.csv`: one line for each side of an orbit whose light curve was read, 936 sides of 796 stars, without names. Columns: measurements; planned observing periods; empty periods with two or more planned looks; share of the planned looks that were measured; picked by the rule on the right dates, a quarter of a round later, three quarters later (1 = yes). The first line is the one star that was picked. The one hit on wrong dates is the same star.

The graph shows two stars. Rounds 5 to 9: a real star from which we took away three periods, as a shell would. Rounds 1 to 3: the star that the rule picked. A point is a period of a few days. Periods with one planned look and no measurement are left out. We don't name the star, because nothing about it is unusual.

## Small things that are not on the page

- **Size of the shells.** In most pairs between a tenth and one and a half times the distance from the Earth to the Sun. They would hide the star for two days to three months. Half of the shells tested are warmer than 350 kelvins, a quarter warmer than about 480.
- **The rule.** A period is a group of planned looks more than 4 days from the next. "Missing on schedule" means: at least two planned periods in two rounds were missed, all in one stretch of the orbit without any measurement in it, its middle within the error of the predicted date, not longer than the largest shell allows, and at most 10% of the other periods missed.
- **How the limit counts.** 169,655 sides of orbits were tested. One counts fully where we know that it is the front, and half where we don't: 91,160 in all.
- **The step from 796 to 1.** Of the 796 stars 109 had two or more empty periods. Light curves arrived for all 796.
- **Further tests.** All 1,127 real measurements that we checked have a planned look. Five control stars were in the on-board log at 405 of 406 looks at which Gaia measured them (90% asked for), the star that was picked at 76 of 76, always as its own entry and not as its neighbor's.
- **The log can clear a star, but it can't convict one.** Two of the five control stars were missing from it for a whole period, although nothing can hide them. Both stand in crowded parts of the sky.
- **The neighbor.** When both stars passed the camera side by side, 10 of 11 looks gave no measurement, against 14 of the 89 others. We looked for it only afterwards, on a hint from a reviewer.
- **After the plan was fixed** no rule and no mark changed. Two programs were changed in how they wait for the computer and how they ask the server. The author once saw the first line of the result file before the end. It was a star that the rule hadn't picked. The limit for orbits in which a shell of 300 K fits, the one for worse dates and the check of the neighbor were added after the review.
- **What the review changed.** The first version of our study said that the limit held for shells at room temperature, and it gave a crowded sky as the reason for the star's gaps. Both were wrong.
- **Beside the parent entry.** Its limit for shells around unseen partners (1 in 5,300) comes from their warmth and holds for partners of 0.4 Suns or more, shells warmer than 200 K and stars outside the Milky Way's band. This one needs no warmth, but only counts pairs seen from the side. The two overlap in stars and can't be multiplied.
- **Earlier work.** The idea of looking at pairs with only one visible star goes back to Freeman Dyson in 1960, as we know from a summary. "Eclipses by dark companions" in seti-tools used light curves of the space telescope TESS for a small set of Gaia's orbits; the dark body there could be up to ten times as wide as the Sun, far smaller than our shells. The two searches for vanished stars there are "Stars Gaia DR2 saw that DR3 cannot find" (241,075 near stars, none left) and "Deep temporary fades" (123,529 stars in pictures from the ground). Our plan also names a search for dips in Gaia's light curves, which its author withdrew on 5 December 2026.

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), Data Release 4, processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

Text and tables: CC BY 4.0. Program: Apache 2.0.
