# Notes to the follow-up on supernovae without a galaxy

`python3 recount.py` counts the numbers of the text again. It needs no packages and loads nothing. It reads the tables here and the page's own `supernovae.csv` and `second_analysis.csv`.

- `make_tables.py`: makes the three tables from two public files. Its first lines say where to get them. It needs numpy and scipy.
- `clusters.csv`: the 911 clusters below redshift 0.1 in MCXC-II (Sadibekova and others 2024, VizieR J/A+A/688/A187).
- `galaxies_6dF.csv`: 723 of the 124,647 galaxies of the 6dF Galaxy Survey, release 3 (Jones and others 2009), those near one of the supernovae in the sky and in redshift.
- `neighbors.csv`: all 342 supernovae with the nearest cluster within 5 R500 and the number of 6dF galaxies within 1.5 Mpc and 2,500 km/s. That number is empty north of declination -1, where the survey has nothing.
- `draw.py`: draws the picture from `neighbors.csv`.

Distances use a Hubble constant of 70 and a matter share of 0.3. Those to a cluster are at the cluster's redshift, the others at the supernova's. `make_tables.py` and `recount.py` were written apart and calculate distances in two ways. Their counts agree.

## Nine ways to count the first list

| Redshifts within | Limit | Empty places | Others | Chance |
|--:|--:|--:|--:|--:|
| 0.008 | 1 R500 | 1 of 4 | 2 of 338 | 0.035 |
| 0.008 | 2 R500 | 2 of 4 | 6 of 338 | 0.003 |
| 0.008 | 3 R500 | 2 of 4 | 12 of 338 | 0.009 |
| 0.012 | 1 R500 | 1 of 4 | 3 of 338 | 0.046 |
| 0.012 | 2 R500 | 2 of 4 | 9 of 338 | 0.005 |
| 0.012 | 3 R500 | 2 of 4 | 18 of 338 | 0.018 |
| 0.02 | 1 R500 | 1 of 4 | 3 of 338 | 0.046 |
| 0.02 | 2 R500 | 2 of 4 | 10 of 338 | 0.007 |
| 0.02 | 3 R500 | 2 of 4 | 20 of 338 | 0.022 |

The chance is the one of finding at least as many empty places within the limit if they were dealt out by lot among the 342. The text quotes 2 R500 and 0.012. We settled on 2 R500 after the count had begun.

With a window of 0.005, SN 2017iyk drops out (its redshift differs by 0.0057). Then it is 1 of 4 against 1, 4 and 7 of 338, chance 0.023, 0.057 and 0.091. The redshifts of the supernovae are not that good.

**Same redshifts, same half of the sky.** Bright clusters are listed further out than faint ones, and around these supernovae more are listed in the south. So we also took only the other supernovae within 0.01 of an empty place's redshift and on its side of declination -1. Within 2 R500 lie 3 of 74 for SN 2021aaga, 2 of 77 for SN 2017iyk, 3 of 71 for SN 2016itl and 0 of 33 for SN 2023grm. The chance that two or more of the four do is 0.004.

**Test on a turned sky.** Turned around the sky by 10 to 350 degrees, 0.2 in 100 of the same places lie within 2 R500 of a cluster. That would be 0.7 of the 342. At the real places it is 11.

## How we weighed the home

- **Moving with the cluster** means within 1,500 km/s of its redshift, about three times the usual spread of speeds in a cluster of this mass (1.2 and 1.4 times 10^14 suns within R500). We chose this and the 1 Mpc after the first count, too. With 0.5 to 1.5 Mpc and different weights for the redshift error, the share is 0.7 to 0.8 at SN 2021aaga and 0.9 to 1 at SN 2017iyk. That estimate isn't attached.
- **The expected number** is a rough guide, not a test. Four of 23 would make 1.4 of eight. We chose the 1.5 R500 (about R200) with SN 2017iyk already in view, and not all eight need to belong to their clusters. Within R200 Sand and others used 3 without a host and 13 with one, which makes 1.5 of eight. Their survey covered the most massive clusters. These two are lighter. In small groups of galaxies 19 of 59 had no host (McGee and Balogh 2010, as told by Graham and others).
- **Hidden dwarfs.** Graham and others count about three in four supernovae that seem to have no host as truly between the galaxies. Faint dwarf galaxies could hold up to half, if the small source at one of Sand's four is a dwarf. They think a star cluster more likely. Sand's limits from the ground (magnitude -12.5 to -13) are about those of the page.

## Limits

- SN 2023grm has a possible host on the page, NGC 2892. The page's second list gives it that host, so it isn't among the six there.
- SN 2016itl stands where galaxies are few: 1 of 6dF within 1.5 Mpc and 2,500 km/s, against 3.5 (middle value) around 64 others at such redshifts.
