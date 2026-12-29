# 127 supernovae in Gaia's archive that stand in no list of reports: files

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

## The figure

`light-2015.webp` is our own figure. Left and right are the blue and the red half of the light. Dots: what Gaia measured. Line: one model of a type Ia supernova at three ages.

## Credits

This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. Our table, figure and text: CC BY 4.0. Program: Apache 2.0.
