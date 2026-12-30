# How many supernovae the public lists missed, 2014 to 2020: files

`python3 numbers.py` counts the numbers of the entry again. It needs Python 3, nothing else, and takes a few seconds. It doesn't work out the ranges (they need 1,000 rounds with drawn lights) and doesn't read the spectra again.

**lights.csv**: all 3,027 lights that Gaia's own program calls supernovae in its data release of December 2026, one row each. Joined from three public tables of our pages, values unchanged.

- `brightest_G`, `year`: magnitude and year of Gaia's brightest pass. The true peak was often brighter.
- `who_reported_it`: who had it in a public list by the end of 2020. `nobody` means: in no list we checked. `Gaia alone`: only among Gaia's own alerts. The rows "set aside" and "only as a variable star" aren't counted.
- `kind_in_the_lists`: supernova, other, or empty if the lists don't say.
- `used_to_train_Gaias_program`: `yes` for 132 lights that Gaia's program had learned from. They count half in the table of the entry; `numbers.py` also prints the count without halving.
- `word_if_in_no_list`, `word_if_reported_without_a_type`: what two programs read from Gaia's small spectra. `unclear` if they disagree or can't tell.
- `group_of_2214`, `kind_of_2214`: the three groups of the second table. For `typed` the kind comes from public lists, for the others from the small spectra.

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
