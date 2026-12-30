# 127 supernovae in Gaia's archive that stood in no list of reports by 22 December 2026: files

`python3 numbers.py` counts the numbers quoted in the entry again, in under a second, without a network. If the folder of the entry `gaia-dr4-unlisted-transients` lies beside this one, it also compares the two lists by Gaia number and by place.

## catalog.csv

One row per supernova: first the 123 by brightness, then the four hidden ones.

| Column | Meaning |
|---|---|
| `gaia_dr4_source_id`, `ra_deg`, `dec_deg` | Gaia DR4 number and place (degrees) |
| `group` | `in no list we checked` (123), or `hidden behind another light in the same galaxy` (4) |
| `first_seen` | first day on which Gaia saw it (the 123) |
| `day_of_brightest` | day of Gaia's brightest measurement (the four; our study gives no first day for them) |
| `brightest_G` | brightest Gaia magnitude. The true peak was often brighter |
| `type` | `Ia` or `core collapse` |
| `closer_kind` | `Ia`, `II`, or empty if the spectra don't say |
| `redshift`, `redshift_error` | from Gaia's small spectra, by the second of our two programs, not from a galaxy. No error is published for the four |
| `supernova_in_gaia_table_of_2022` | whether Gaia's release of June 2022 already had it in its class "supernova" |
| `hidden_by` | the four: the other light, its distance on the sky, when it was seen |
| `in_fazal_catalog`, `in_fazal_clean_list` | whether the Gaia number stands in `catalog.csv` or `clean_list_compact.csv` of `gaia-dr4-unlisted-transients` (Ashar Ahmed Fazal, 11 December 2026) |
| `doubt` | six rows: what makes the kind or the redshift less sure |
| `named_since`, `reported_by` | official name given after 22 December 2026, and who reported the light, by Brandon Lang's tables of 29 December 2026. Empty: none that we know of. "SN" means that the name server has a kind, too |
| `in_langs_list` | whether Lang's list of 211 probable supernovae has it (GitHub, 25 December 2026) |
| `langs_kind`, `langs_redshift` | kind and redshift that Lang read from the same small spectra (28 December 2026). `Ib/c` and `II` are both core collapses |

## Where the other numbers come from

Not recalculated here, but taken from our studies, whose data and programs are not attached:

- The share (20 in 100, 53 and 3, the range 17 to 23).
- 20 to 21 with the hidden ones, the 180 doubtful cases and the 29.
- The tests (104 of 104, 66 of 67, and the later one: 146 of 147), the 317 unclear lights.
- 819 lights, and the lists we asked.
- How many kinds could be wrong (95% limits): 5 in 100 type Ia and 7 in 100 core collapses from the 146 of 147; 16 to 20 in 100 core collapses from the galaxies beside 156 reported supernovae.

103 is our sum of two published numbers: 99 of the 123 and all four hidden ones.

## Compared with Mauri de Souza Meneguzzo's catalogue

"Gaia DR4: a catalogue of 3,597 transient candidates away from the Galactic plane", 26 December 2026, [doi 10.5281/zenodo.25661024](https://doi.org/10.5281/zenodo.25661024). Five of our 127 are in it by Gaia number, all among its 1,867 supernova candidates: 2906728626352686720, 4735966398992678016, 4638639210250911872, 1384075068227193728 and 4819254645318969984.

## Compared with Brandon Lang's collection

[missed-explosions](https://github.com/yoitsblang/missed-explosions) on GitHub, folders `supernovae` and `register`, read on 29 December 2026. We compared by Gaia number and by place (2 arcseconds). 14 of the 30 new names were reported by Lang. For 15 others Lang's table of kinds names the first reporter: Deepnil Ray (12) and Simonluca Landi (3). None of the 30 stands in our copy of the name server's list of 22 December 2026. The light at 334.25429, -34.11614 is now called SN 2015ht, type II. That kind was read from the same spectra as ours, so our doubt stays.

## The figure

`light-2015.webp` is our own figure. Left and right are the blue and the red half of the light. Dots: what Gaia measured. Line: one model of a type Ia supernova at three ages.

## Credits

This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. Our table, figure and text: CC BY 4.0. Program: Apache 2.0.
