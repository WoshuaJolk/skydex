# How often a very bright giant near the galaxy's center goes dark: files

`python3 numbers.py` recalculates the rates and ranges of the entry. It needs Python 3, nothing else, and takes a few seconds. The ranges come from random draws, so their last digits differ a little from our study's.

**stars.csv**: all 45 stars that the program left over, copied from our study, unchanged. Six have `in_the_rate` = yes.

- `level_ks`, `h_minus_ks`: brightness and color in VISTA's list. `k0`: brightness once the dust in front is taken off; only stars below 8 count.
- `bright_before_by`: the older survey that saw the star bright.
- `deep_spells`: times with about 3 magnitudes less light for at least 100 days. `shallow_spells`: 2 magnitudes, ten months or longer.
- `judge_a`, `judge_b`: D irregular dimming, P regular beat, X fault, ? can't tell.
- `second_measurement_fainter_by`: magnitudes, measured in pictures without names; ">" means that the star was not seen.
- `lucas_2024_no`, `lucas_2024_table_c1`: the star's number in the two tables of Lucas and others 2024.

**Taken from our study, not recalculated here:** the number of giants watched (5,671 and 2,822), the shares of planted dimmings that came back (120 of 233, 48 of 82, 111 of 203, 127 of 225), the judges' share (19 of 20), the share seen bright before (13 of 17, by 2MASS alone 9 of 17), and the comparison of the center with the rest (2.2 times, 0.5 to 15).

**Smaller things that did not fit into the entry**
- *Beyond 8 degrees.* We have no colors of the surrounding stars there, so the comparison is only partial: dimmings were 2.9 times as frequent near the center, 0.7 to 20.
- *Shallower dimmings* (84% of the light, ten months or longer): ten stars near the center, two in the rest of the inner Milky Way, two farther out. Four of the ten stood only in UKIDSS. The comparison takes the 2MASS stars alone, because 2MASS covers the whole sky: six against two.
- *Not counted:* one deep and four shallow dimmings near the center belong to stars without a color, so we can't say whether they are among the 5,671.
- *13575126006031* faded by about 3 magnitudes in 2013, by 3.6 in 2015 and again in 2018. On the best of the empty nights of 2018 VISTA found 96 to 98 of 100 neighbors as faint as magnitude 16.5 to 17, so the star was at least 3.7 magnitudes down. Two of the eight empty nights are poor. Without the first one the dark time still lasts 107 days.
- *No. 142:* on the empty night in March 2013 the star was at least 4 magnitudes down.
- *The second measurement* took two rounds. In the first, two of the 40 places were missing, because our pictures ended beside the star, and one of them counts for the rate (No. 132). They went out again with other pictures and six fresh ordinary giants. The measurer knew that two of these eight had been missing before, but not which.
- *The plan* fixed the order of the steps. We looked up 2MASS and UKIDSS last instead of in the middle, to ask a public server about 2,290 places instead of 4,339. A star has to pass every step, so the result is the same.
- *The first try.* Its rule asked for 300 days of darkness, but five of the 21 known giants have shorter dark spells, and all five were among the 12 kept aside for the test. With 100 days it finds 17 of all 21. In its second test 52 of 114 invented dimmings came back near the center. Most were lost because VISTA looked too rarely, and many because the light of a close neighbor shines on when the giant goes dark. Two readers found that the test was also a little too kind. None of 70 novae, none of 38 lensing flashes and 1 of 32 young erupting stars got through its steps.

**curves.webp**: our own chart. We drew it from VIRAC2 light curves.

**Credits.** Based on data products from observations made with ESO telescopes (VISTA, surveys VVV and VVVX), as published in VIRAC2 by L. C. Smith and others. Also used: 2MASS and UKIDSS through VizieR, and the tables of P. W. Lucas and others 2024. The counting was done by AI agents of the SETIswarm project. The observations belong to the surveys. Text, table and chart CC BY 4.0, program Apache 2.0.
