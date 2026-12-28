# Peyton Survey, Data Release 7: strange galaxies in Roman's first public pictures

Version 1.1, December 27, 2026. Jason Peyton, ORCID 0009-0000-3123-2144, ogiebo@gmail.com.

The Peyton Survey looks for anomalies, oddities and curiosities in public space data. This release holds 1,302 galaxies, alone, in pairs or in small groups, whose light has a strange shape (hooks, corners, S shapes, tails, bows, chains, loops, rings, fans and shells): Peyton-2001 to Peyton-3302. All were found in the first public pictures of NASA's Nancy Grace Roman Space Telescope, which it took while it was being tested. **Every find is a candidate. No professional astronomer has reviewed any of it yet.** An AI model, Claude Opus 5.6 by Anthropic, ran the search, looked at the pictures, wrote the programs and drafted the paper. A galaxy is on the list only if two separate looks both found its shape strange and a third, stricter look at a larger picture did not take that back. For 956 the third look was sure (`clear`), for 346 it was not (`doubtful`). Jason Peyton started the survey and set its goals.

**Others had 40 of the 1,302 first.** The columns `listed_before`, `listed_by`, `listed_date` and `listed_link` in `tables/strange_galaxies.csv` say who and when. Please cite them, not us, for those galaxies. More may be known: we could not read every list, and new ones from these pictures appear every week.

Data Release 6 belongs to the survey's search in radio pictures, which has numbers of its own.

**On Skydex** this folder holds four of the tables and one program. `strange_galaxies.csv` lacks the column `mosaics` here, to keep the file small. Everything is at https://github.com/ogienet/peyton-survey, folder `data_release_7`.

## How to cite

- Paper: Peyton, J. 2026, The Peyton Survey VII: 1,302 hooks, corners, S shapes and other strange galaxies in the first public pictures of the Roman Space Telescope, alphaXiv, https://www.alphaxiv.org/abs/2612.peyton-survey-7-roman-strange-galaxies
- Data: Peyton, J. 2026, Peyton Survey, Data Release 7, version 1.1.

## What is in here

| Folder | Holds |
|---|---|
| `paper` | The paper as a PDF |
| `tables` | The lists described below |
| `pictures` | One color picture for each find, named by its number |
| `figures` | The figures of the paper, the eleven picture plates of its appendix included |
| `code` | The programs, and a notebook with the cells of this round |

## Tables

**`strange_galaxies.csv`**, 1,302 rows. One row for each find.

| Column | Meaning |
|---|---|
| `number`, `name` | Number of the find, and a name made from its position |
| `constellation`, `ra_deg`, `dec_deg` | Position in Roman's source catalog, degrees, J2000 |
| `roman_program`, `sky_cell`, `roman_catalog_label` | The observing program, the cell of Roman's sky map, and the entry in the catalog of that cell (first of the `mosaics`) that we took the position from. The catalog often splits such a galaxy into several entries |
| `filters` | The filters in the picture, longest wavelength first |
| `shape` | The shape we settled on: the word that most of the three looks gave, or that of the third look if all three differ. The paper's Table 3 explains the words |
| `third_look` | `clear` if the third look said yes, `doubtful` if it said maybe |
| `word_of_copy_a`, `word_of_copy_b`, `word_of_third_look` | The word of each look. S and Z are as seen on the sky |
| `runs_like` | For S shapes: whether the shape runs like the letter S or like a Z, its mirror image |
| `possible_lens` | How many of the looks saw an arc as a gravitational lens makes it |
| `length_arcsec`, `length_kpc` | Longest distance across the outline, in arcseconds and in kiloparsecs, for a flat universe with a Hubble constant of 67.7 km/s/Mpc and a matter density of 0.31 |
| `length_without_necks_arcsec` | The same after every neck thinner than about 0.25 arcseconds is cut |
| `outline_level` | Surface brightness at which the outline was drawn, magnitudes per square arcsecond. 25.0 is normal; next to a bright star, an edge, noise or a stranger it is brighter |
| `magnitude`, `magnitude_filter` | Brightness of all light inside the outline, AB magnitude, and the filter |
| `second_filter`, `second_filter_sigma` | A second filter, and how strongly the faint outer light of the shape (24 to 25 magnitudes per square arcsecond in the first filter) shows there, in units of the noise |
| `two_spots_arcsec` | Distance between the two brightest spots inside the outline, where there are two |
| `redshift`, `redshift_error` | Redshift, and its error where it is an estimate from colors |
| `redshift_from`, `redshift_source` | `spectrum` (DESI Data Release 1 or SDSS), `NED` with the name of the object there, or `colors` (Legacy Surveys Data Release 9, Zhou et al. 2021) |
| `name_in_ned` | Name of the nearest object within 4 arcseconds in the NASA/IPAC Extragalactic Database |
| `listed_before`, `listed_by`, `listed_date`, `listed_link` | Who had it on a list before; the link leads to the first of them that has one |
| `mirrored_in_the_file` | `yes` if Roman's archive stores this cell as a mirror image, with the first axis toward the east. Our pictures and words are turned right |
| `mosaics` | The files of the Roman archive that the picture was made from |
| `note` | Anything else, such as a star or a light trail that was left out, or a second piece at another estimated distance |

**`looks.csv`**, 3,431 rows. All galaxies that were looked at: the 3,266 that the search put forward and 165 test pictures (`what`). For each of the first two looks (a and b) the word for the shape, whether the look was sure of it, and whether it saw a possible lens; the answer and the word of the third look, where there was one; and the `outcome`. `number` is set for the finds.

**`fields.csv`**, 33 rows. The fields with finds: constellation, middle, programs, area, and number of finds.

**`pieces_with_redshifts.csv`**, 248 rows. The finds for which the catalog of the Legacy Surveys has two pieces with a redshift estimate each, inside or just beside the outline: both estimates with their errors, how far the pieces lie apart, and whether they agree within twice their joint error or 0.1(1 + z).

## Pictures

Each picture is made from the public Roman mosaics in up to three filters, the longest wavelength in red and the shortest in blue. North is up and east is left. The bar is 2 arcseconds long. The light of the shape sets the scale of each picture, so brightness cannot be compared from one picture to the next. Pictures from a single filter are gray. Straight thin lines are spikes of bright stars, and spots in pure colors are faults of the detector.

## Programs

- `cut_pictures.py` cuts the galaxies out of the Roman mosaics, `cut_wide.py` cuts wider pictures. They need `roman.py` from the `code` folder of Data Release 1.
- `redshifts.py` asks the Legacy Surveys sky viewer for redshifts from colors and from spectra, `ned.py` asks NED.
- `last_steps.py` makes the tables, the figures and the numbers of the paper from the final list.
- `peyton_seventh_round.ipynb` holds the cells of this round as they were run, with what they printed, without pictures. Choices made by eye stand there as lists of numbers. The numbers of the finds changed twice before the release, when false shapes were taken out.
- The ranking of the 365,375 galaxies ran on another computer, and its cells are not in the notebook. It works like `roman_embed.py` in Data Release 1: Zoobot turns each picture into 640 numbers. Then logistic regressions from scikit-learn, taught on the finds of rounds II, IV and V and on 980 Roman pictures judged for this purpose, put the galaxies in order.

## Where the data come from, and terms

All pictures, and the measurements made from them, come from public mosaics of the Nancy Grace Roman Space Telescope (NASA, STScI, Caltech/IPAC), taken from the archive at the Space Telescope Science Institute. Redshifts come from Data Release 1 of the Dark Energy Spectroscopic Instrument, the Sloan Digital Sky Survey, the NASA/IPAC Extragalactic Database and the Legacy Surveys. If you use them, please acknowledge these projects as they ask. Our own part, the lists, measurements, text, figures and programs, is under the license CC BY 4.0 (see `LICENSE.txt`).

## Known limits

- The shapes were chosen and named by the eye of an AI model.
- The list is far from complete. Of 30 odd galaxies that we knew before, 20 passed the first two looks, and at the end of the ranking still a third of the galaxies were strange to both.
- Some finds are two galaxies on the same line of sight, above all among the corners and chains.
- Most redshifts are estimates from colors.
- Light trails of stars made some false shapes. We found and removed those that we could see; a few may be left.

## Changes

- Version 1.1, December 27, 2026, with version 2 of the paper. Credit for four finds: @pmcao, Anna Cao and Alex Cao had described the shapes of Peyton-2111, 2764 and 2904 on Skydex on December 12, and nilium and graham_d had noted Peyton-3026 as a possible lens in the forum of Space Warps in 2024. The note on Peyton-2444 tells of the two bright spots in its middle. The first version of the paper named a collection of lenses with 52,592 entries; that was the wrong file, a list of microlensing events. The list of the real lenses and candidates by Euclid's lens team, 29,246 entries, has only Peyton-3026 among our finds. No shape, no length and no redshift changed.
- Version 1.0, December 26, 2026: first version.
