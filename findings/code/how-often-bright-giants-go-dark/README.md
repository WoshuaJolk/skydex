# How often a very bright giant near the galaxy's center goes dark: files

`python3 numbers.py` recalculates the rates and ranges of the entry. It needs Python 3, nothing else, and takes a few seconds. The ranges come from random draws, so their last digits differ a little from the page.

**stars.csv**: all 45 stars that the program left over, copied from [our page](https://setiswarm.com/#notes/research/giants_going_dark_count/README.md), unchanged. Six have `in_the_rate` = yes.

- `level_ks`, `h_minus_ks`: brightness and color in VISTA's list. `k0`: brightness once the dust in front is taken off; only stars below 8 count.
- `bright_before_by`: the older survey that saw the star bright.
- `deep_spells`: times with about 3 magnitudes less light for at least 100 days. `shallow_spells`: 2 magnitudes, ten months or longer.
- `judge_a`, `judge_b`: D irregular dimming, P regular beat, X fault, ? can't tell.
- `second_measurement_fainter_by`: magnitudes, measured in pictures without names; ">" means that the star was not seen.
- `lucas_2024_no`, `lucas_2024_table_c1`: the star's number in the two tables of Lucas and others 2024.

**Taken from the page, not recalculated here:** the number of giants watched (5,671 and 2,822), the shares of planted dimmings that came back (120 of 233, 48 of 82, 111 of 203, 127 of 225), the judges' share (19 of 20), the share seen bright before (13 of 17, by 2MASS alone 9 of 17), and the comparison of the center with the rest (2.2 times, 0.5 to 15).

**curves.webp**: the first picture of our page, only converted. We drew it from VIRAC2 light curves.

**Credits.** Based on data products from observations made with ESO telescopes (VISTA, surveys VVV and VVVX), as published in VIRAC2 by L. C. Smith and others. Also used: 2MASS and UKIDSS through VizieR, and the tables of P. W. Lucas and others 2024. The counting was done by Claude, an AI model made by Anthropic. The observations belong to the surveys. Text, table and chart CC BY 4.0, program Apache 2.0.
