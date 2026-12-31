# How many supernovae the public lists missed, 2014 to 2020: files

`python3 numbers.py` counts the numbers of the entry again. It needs Python 3, nothing else, and takes a few seconds. It doesn't work out the ranges (they need 1,000 rounds with drawn lights) and doesn't read the spectra again.

**lights.csv**: all 3,027 lights that Gaia's own program calls supernovae in its data release of December 2026, one row each. Joined from three public tables of our pages. Ten rows were corrected on 31 December 2026 (see `beside-another.csv`), all other values are unchanged.

- `brightest_G`: magnitude of Gaia's brightest pass. The true peak was often brighter.
- `year`: for `nobody` the year of Gaia's brightest pass, for the others the year in which a list has a light at this place. 51 lights have none.
- `who_reported_it`: who had it in a public list by the end of 2020. `nobody` means: in no list we checked. `Gaia alone`: only among Gaia's own alerts. The rows "set aside" and "only as a variable star" aren't counted.
- `kind_in_the_lists`: supernova, other, or empty if the lists don't say.
- `used_to_train_Gaias_program`: `yes` for 132 lights that Gaia's program had learned from. They count half in the table of the entry; `numbers.py` also prints the count without halving.
- `word_if_in_no_list`, `word_if_reported_without_a_type`: what two programs read from Gaia's small spectra. `unclear` if they disagree or can't tell.
- `group_of_2214`, `kind_of_2214`: the three groups of the second table. For `typed` the kind comes from public lists, for the others from the small spectra. Eight of the 877 `typed` ones have no kind here anymore, because it was that of another supernova. The groups stand as they were counted.

**beside-another.csv**: 35 lights with another light beside them. We had compared places, not days.

- `what_it_is`: 29 have no report of their own in our lists, two of them perhaps earlier flares of the same thing. For one more we found none either, but its light curve is unclear. Four were reported, but without a type. One was reported by Gaia's alerts alone, and its type (Ibn) is uncertain: Gaia's alerts and David Bishop's list give it, the Transient Name Server doesn't, and an Ibn of 2019 lies beside it. We left it in.
- `gaias_brightest_pass`: empty for two lights whose light curve we didn't load. They were reported on 23 August 2017 (1392140638851499904) and 14 February 2016 (2268695360331182336).
- `type_taken_out`: what `lights.csv` said before 31 December 2026, for nine lights.
- `other_light`, `other_light_seen`, `arcsec_between`, `type_of_the_other_light`: the light that a list has there. The type of AT 2020absl comes from David Bishop's list; the Transient Name Server gave none by 22 December 2026.
- `gaias_spectra`: what our two programs read, for the 29. `not read`: fainter than magnitude 19.
- In `lights.csv` 15 of the 29 still stand as reported and 14 as set aside, as in the count of the entry. Nine more of the 180 cases stayed doubtful and aren't listed here.

**known_lights.csv**: 357 lights of known kind, made as faint as the unreported ones, and the word each of them got. From these the program knows how often a real supernova stays unclear.

**known-since.csv**: 297 of the lights, compared with Brandon Lang's collection [missed-explosions](https://github.com/yoitsblang/missed-explosions) on 29 December 2026, by Gaia number and, where we have one, by place.

- `group`: one of the 553 in no list by the end of 2020, or one of the 802 reported without a type.
- `our_word`: what our two programs read from Gaia's small spectra.
- `name`, `reported_by`: official name, and for the 553 who reported the light. None of these names stands in our copy of the list of 22 December 2026 (`named_after_22_dec_2026`). Names that Lang's tables lack are missing here, too.
- `in_langs_list`: whether Lang's list of 211 probable supernovae has it.
- `langs_kind`, `langs_redshift`: what Lang read from the same small spectra. `II` and `Ib/c` are both core collapses. The 173 of the 802 are only those that Lang gives a type.
- `official_type_since_28_dec_2026`: `yes` if the name server took Lang's type.

**The figure.** `share-by-year.webp` is a picture of our own, only converted. We drew it.

**Not recalculated here:** all ranges, the tests, the shares of type Ia in the groups without a type, the check against galaxies.

**Credits.** This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). Reports and types from the Transient Name Server, the Open Supernova Catalog, ZTF's Bright Transient Survey and the lists named in the text. Made with AI agents. Text, tables and chart CC BY 4.0.
