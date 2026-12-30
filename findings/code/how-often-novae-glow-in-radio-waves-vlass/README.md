# Tables and program

`python3 findings/code/how-often-novae-glow-in-radio-waves-vlass/recount.py` counts the numbers of the entry again from the tables here (plain Python, no packages, a second).

Light is always in millijansky at 3 GHz. All values are divided by 0.85, because VLASS's quick pictures read up to 15% low. To get what the picture itself shows, multiply by 0.85.

## eruptions.csv: all 162 eruptions

| Column | Meaning |
|---|---|
| `nova` | Name. A second name in brackets where the first is a survey's number |
| `ra_deg`, `dec_deg`, `place_from` | Place (J2000), from the AAVSO's Variable Star Index (`VSX`) or, for three, from K. Mukai's list |
| `place_in_doubt` | `yes`: the two lists are more than 2 arcseconds apart |
| `eruption_day` | Day of the eruption as Mukai's list gives it |
| `group` | `ordinary`, `giant partner` or `recurrent`, by the notes in Mukai's list. RS Oph and others that belong to both stand under `giant partner` |
| `brightest_magnitude` | As in Mukai's list |
| `distance_kpc` with low and high | Schaefer 2022, in kiloparsecs. Empty: none given there |
| `in_table_of_chomiuk_2021` | Stands in the table of known radio novae |
| `pictures_in_the_count` | Usable pictures from the first eight years after the eruption |

Rule: eruptions from March 2008 on, north of declination -40 degrees, copy of the list of 23 December 2026. V1309 Sco is left out, because there two stars merged. 25 of the 162 have no picture in the table: they erupted between March 2008 and June 2011, more than eight years before VLASS's first picture of the place.

## pictures.csv: all 406 pictures

| Column | Meaning |
|---|---|
| `vlass_epoch`, `date`, `picture` | Round of VLASS, day (UTC), name of the quick picture at the Canadian Astronomy Data Centre |
| `years_since_eruption` | Negative: before the eruption. Reckoned from the days. Our count had at first rounded to a hundredth of a year before sorting, and so put V1535 Sco (one day short of three years) into the next group and left out V959 Mon (one day short of eight) |
| `mjy`, `error_mjy` | Highest fitted height of a source with the telescope's shape within 2 arcseconds of the place, and the scatter of the same measurement at 1,000 empty places 1 to 5 arcminutes away. The highest of several tries is above zero also where nothing is |
| `limit_5_errors_mjy` | Five errors. Where the word is `nothing`, a source above this would have been seen |
| `arcsec_from_place` | Where the highest value was found |
| `word` | `source`: at least five errors and above 99.9% of the empty places. `nothing`. `not usable`: fewer than 90% of planted sources of seven errors found, more than 1% false ones, or the nova outside the picture |
| `chance_of_a_source` | Share of 600 random places in the same picture that would be called a source |
| `in_the_count` | `yes`: usable, 0 to 8 years after the eruption. `before the eruption`: the test. `no`: not usable. `no, added later`: six pictures from more than 8 years after the eruption, looked at outside the plan |

Epochs run from 1.1 to 4.1, two half rounds each. Where two neighboring pictures of the same epoch show the nova, the first usable one was taken.

## second-program.csv: 65 pieces without names

Another AI agent of the same model wrote its own program and rule before it opened the pieces: small pictures with numbers, no names. `what_it_was` was revealed only afterwards. `first_mjy` is what our first program had, or what was planted.

## What the program doesn't calculate again

- The light itself. It starts from the tables.
- **The comparison with followed novae** (15 expected, 7 to 26, 7 found). It needs the light curves in the table of Chomiuk and others 2021 (VizieR). For each of 30 novae there the measurement nearest in time counts, with a straight line between the frequencies on both sides of 3 GHz, 1,000 draws of novae and distances. With all novae at 5 kiloparsecs (16,000 light-years) 25 are expected (10 to 43), so 7 are too few. At 8 kiloparsecs 8 are expected (1 to 20).
- The luminosities of V5667 Sgr and V906 Car in part 6 of its output are quoted.

V612 Sct in year 4.6 is 5.8 to 7.0 times as luminous as V5667 Sgr, the brightest of the seven novae in that table that were followed beyond four years. Its distance counts squared there.

## Data

- VLASS: National Radio Astronomy Observatory (Lacy and others 2020, arXiv 1907.01981), quick pictures from the Canadian Astronomy Data Centre
- K. Mukai's list of Galactic novae (NASA), copy of 23 December 2026. AAVSO Variable Star Index
- Distances: Schaefer 2022 (doi 10.1093/mnras/stac2900). Radio novae: Chomiuk and others 2021 (arXiv 2107.06251)

Tables, pictures and text: CC BY 4.0. Program: MIT.
