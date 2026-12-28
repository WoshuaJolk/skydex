# Peyton Survey, Data Release 8: strange galaxies in Reticulum, seen by Roman and Euclid

Version 1.1, December 27, 2026. Jason Peyton, ORCID 0009-0000-3123-2144, ogiebo@gmail.com.

The Peyton Survey looks for anomalies, oddities and curiosities in public space data. This release holds 923 galaxies, alone, in pairs or in small groups, whose light has a strange shape (hooks, S shapes, corners, tails, chains, loops, bows, fans and rings): Peyton-3303 to Peyton-4225. All lie in one field of 6.07 square degrees in the constellation Reticulum. NASA's Nancy Grace Roman Space Telescope photographed it in near-infrared light on November 11, 2026, while it was being tested, and ESA's space telescope Euclid has pictures of it in visible light. **Every find is a candidate. No professional astronomer has reviewed any of it yet.** AI models by Anthropic did the search: Claude Opus 5.6 designed and ran it, wrote the programs and drafted the paper, and copies of Claude Sonnet 5.6 and Claude Opus 5.6 judged the pictures. A galaxy is on the list only if two separate looks both found its shape strange, a third look said yes, a fourth gave it a grade of 3 or 4 against fixed examples, and Euclid shows its faint outer light as well. Three arcs that missed this bar were added because they look like gravitational lenses, and four finds served as the examples in the fourth look. Jason Peyton started the survey and set its goals.

**None of the 923 is on a list of strange galaxies, mergers or lenses that we could compare.** We went through the NASA/IPAC Extragalactic Database, catalogs from VizieR, several lists of gravitational lenses, the forum of Space Warps and the index Skydex. Euclid's own shape catalog, though, predicts for 110 of the brighter finds that most volunteers would vote for a merger or a disturbance. We could not read every list, and new ones appear every week. If you know of an earlier report, please write to us, and we will add the credit. Six of the weaker shapes were on lists of others, and `weaker_shapes.csv` says whose.

**Five finds are arcs beside galaxies.** They look like gravitational lenses, but they would need 4 to 14 times the mass that the stars of the galaxy and a normal halo of dark matter have. Please do not cite them as lenses.

**On Skydex** this folder holds four of the tables and one program. `strange_galaxies.csv` lacks ten columns here, to keep the file small: `mosaic`, `place_in_the_ranking`, `filters`, `roman_program`, `magnitude_filter`, `second_filter`, `listed_before`, `listed_by`, `listed_date`, `listed_link`. Everything is at https://github.com/ogienet/peyton-survey, folder `data_release_8`.

## How to cite

- Paper: Peyton, J. 2026, The Peyton Survey VIII: 923 hooks, S shapes, tails and other strange galaxies seen by both Roman and Euclid in Reticulum, alphaXiv, https://www.alphaxiv.org/abs/2612.peyton-survey-8-strange-galaxies-reticulum
- Data: Peyton, J. 2026, Peyton Survey, Data Release 8, version 1.1.

## What is in here

| Folder | Holds |
|---|---|
| `paper` | The paper as a PDF |
| `tables` | The lists described below |
| `pictures` | One color picture for each find, named by its number |
| `figures` | The figures of the paper, the six picture plates of its appendix included |
| `code` | The programs, and a notebook with the cells of this round |

## Tables

**`strange_galaxies.csv`**, 923 rows. One row for each find.

| Column | Meaning |
|---|---|
| `number`, `name` | Number of the find, and a name made from its position |
| `constellation`, `ra_deg`, `dec_deg` | Position in Roman's source catalog, degrees, J2000 |
| `roman_program`, `sky_cell`, `roman_catalog_label` | The observing program, the cell of Roman's sky map, and the entry in the catalog of that cell that we took the position from. The catalog often splits such a galaxy into several entries |
| `filters` | The filters in the picture: F146 from Roman and VIS from Euclid |
| `shape` | The word that most of the four looks gave. If two words tie, that of the third look. The paper's Table 2 explains the words |
| `grade` | The grade of the fourth look, 1 (ordinary) to 4 (plainly strange). Two of the five arcs have a 2 |
| `third_look` | The answer of the third look, `yes` or `maybe` |
| `word_of_copy_a`, `word_of_copy_b`, `word_of_third_look`, `word_of_graded_look` | The word of each look. The first two looks (copies a and b) tell S from Z, as seen on the sky, but they often contradict each other on this, so use `runs_like`. The later looks had one word for both, `S or Z`. `reference picture` means that the find was one of the examples of the fourth look |
| `runs_like` | For S shapes: whether the shape runs like the letter S or like a Z, its mirror image. Judged by eye on pictures of which half were mirrored at random, and checked against the measured bend. `undecided` if it is unclear |
| `possible_lens` | `weak case` for the five arcs, `no` for all others |
| `length_arcsec`, `length_kpc` | Longest distance across the outline, in arcseconds and in kiloparsecs, for a flat universe with a Hubble constant of 67.7 km/s/Mpc and a matter density of 0.31 |
| `length_is_lower_limit` | `yes` if part of the shape is lost in the light of a neighbor or beyond the edge of the data |
| `outline_level` | Surface brightness at which the outline was drawn in F146, magnitudes per square arcsecond. 25.0 is normal, brighter levels keep a neighbor out |
| `magnitude`, `magnitude_filter`, `magnitude_vis`, `color_vis_minus_f146` | Brightness of all light inside the outline in F146 and in VIS (AB magnitudes), and the difference |
| `outer_minus_inner_color` | VIS − F146 of the faint half of the shape minus that of its brightest fifth; negative means bluer outside |
| `second_filter`, `second_filter_sigma` | Euclid's picture, and how strongly the faint outer light of the shape (24 to 25 magnitudes per square arcsecond in F146) shows there, in units of the noise |
| `euclid_votes_for_a_merger_or_disturbance` | Share of the votes for a merger or a disturbance that Euclid's shape catalog predicts for volunteers, for the brighter galaxies |
| `redshift`, `redshift_error` | Redshift, and its error where it is an estimate from colors: half the width of the range that holds the true value with a chance of 70% by Euclid's catalog |
| `redshift_from`, `redshift_source`, `euclid_object_id` | `colors` (Euclid Data Release 1, with the number of the entry there) or `NED` |
| `log_stellar_mass` | Mass of the stars in that entry, as the logarithm of solar masses, from Euclid's catalog. It covers one piece of the shape, not all of it |
| `other_piece_redshift`, `other_piece_redshift_error`, `other_piece_arcsec` | Estimate for a second bright piece of the shape, and how far the two pieces lie apart |
| `pieces_at_one_distance` | Whether the two estimates agree within twice their joint error or 0.1(1 + z) |
| `name_in_ned` | Name of the nearest object within 4 arcseconds in the NASA/IPAC Extragalactic Database |
| `listed_before`, `listed_by`, `listed_date`, `listed_link` | Who had it on a list before. Empty so far |
| `mirrored_in_the_file` | `yes` if Roman's archive stores this cell as a mirror image. Our pictures and words are turned right |
| `mosaic` | The file of the Roman archive that the picture was made from |
| `place_in_the_ranking` | Place in the ranking of 188,216 galaxies |
| `note` | Anything else, such as a star that was left out or a second piece at another estimated distance |

**`weaker_shapes.csv`**, 1,550 rows. Shapes that both first looks called strange but that failed a later test. They have no number. `why_no_number` says why. `listed_by` names others who had noted them.

**`pairs_in_line.csv`**, 88 rows. Shapes that passed the four looks but whose two brightest pieces lie at different estimated distances, so that the strange form comes from the overlap. Both estimates are given with their errors.

**`looks.csv`**, 3,996 rows. All galaxies that were looked at: the 3,876 that the search put forward and 120 test pictures (`what`). For each of the first two looks (a and b) the word for the shape and whether the look was sure of it; the answer and the word of the third look; the grade and the word of the fourth; and the `outcome`. The answers of a first attempt, which missed most of the test pictures and was given up, are not in the table.

**`pieces_with_redshifts.csv`**, 1,279 rows. All shapes with two bright pieces at least 0.6 arcseconds apart that both have a good estimate, numbered or not (`group`). `chance_that_strangers_agree` says how often two galaxies of these brightnesses from different places of the field would agree.

**`arcs.csv`**, 5 rows. The five arcs: the galaxy beside each, the distance, brightness and color of the arc, and the mass that a round lens would need, with the redshifts that went into it. `arc_redshift_range` is Euclid's 70% range. `times_the_stars` compares the mass with the stars of the galaxy, `times_the_stars_and_that_halo` with the stars and the dark matter that a galaxy with so many stars normally has inside that distance.

**`ranking.csv.gz`**, 165,343 rows. The ranked galaxies of the field in the order of their likeness to earlier finds: place, score, position, sky cell and entry in Roman's catalog, the pixel in the mosaic of that cell, half the width of the cutout that takes in the whole galaxy (pixels of 0.055 arcseconds), and the magnitude in F146. Of the 188,216 ranked entries, those closer than 3.5 arcseconds to a better one are left out. Only the best 3,880 have been looked at, so there is more to find.

**`sky_cells.csv`**, 3,219 rows. The Roman mosaics of the field in the public archive (bucket `stpubdata`), whether each is stored as a mirror image, and how many arcseconds along its x and y axes one arcsecond toward east and north makes. 128 cells at the edge hold too few sources to tell.

## Pictures

Each color picture shows Roman's near-infrared light in orange and Euclid's visible light in blue. North is up and east is left. The bar is 2 arcseconds long. The light of the shape sets the scale of each picture, so brightness cannot be compared from one picture to the next. Straight blue lines are light trails in Euclid's pictures, and straight orange or gray ones spikes of bright stars.

## Programs

- `cut_gray.py` and `cut_wide.py` cut the galaxies out of the Roman mosaics. They need `roman.py` from the `code` folder of Data Release 1. `cut_euclid.py` cuts the same pieces out of Euclid's mosaics, on the grid of Roman's pictures.
- `next_places.py` goes on in the ranking: `python3 next_places.py 3881 4880 round9` cuts out the next 1,000 galaxies in both telescopes, mixes in 60 finds and 60 ordinary galaxies as a test, and lays them out on sheets for the first two looks. It uses the programs above and `euclid_tiles.json`, the list of Euclid's mosaics in this field. (`a_tiles.py` in Data Release 2 makes that list for the whole sky.)
- `looks` holds what the judges of the pictures were told, word for word: one page for the first two looks, one for the third and one for the graded look.
- `later_looks.py` takes over from there: it reads the answers of the judges, says how they did on the tests, makes the sheets for the third and the graded look, and lists the galaxies that passed.
- `measure.py` draws the outlines and measures length, brightness and sharpness, `pictures.py` makes the color pictures.
- `gaia_stars.py` fetches the stars of the Gaia catalog, `ned.py` asks NED, `stellar_masses.py` and `merger_votes.py` read Euclid's catalogs. The last two need `hats.py` and `pslib.py` from the `code` folder of Data Release 2.
- `peyton_eighth_round.ipynb` holds the cells of this round as they were run, with what they printed, without pictures. Choices made by eye stand there as lists of numbers. The ranking, the tests, the tables and the figures were made in these cells. The finds were numbered again near the end, when three pairs of entries turned out to be one shape each, so numbers in earlier cells can be up to three higher.
- `paper_numbers.py` is the part that worked out the numbers of the paper from the tables in memory.

## Where the data come from, and terms

Pictures and measurements were made from public mosaics of the Nancy Grace Roman Space Telescope (NASA, STScI, Caltech/IPAC), taken from the archive at the Space Telescope Science Institute, and from Euclid Data Release 1, as served by the NASA/IPAC Infrared Science Archive. If you use them, please acknowledge these projects as they ask. Our own part, the lists, measurements, text, figures and programs, is under the license CC BY 4.0. The color pictures contain Euclid data and are free for noncommercial use only (see `LICENSE.txt`).

## Known limits

- The shapes were chosen and named by the eye of AI models. The third look grew more generous as it went on, and the four copies that did the fourth look were not equally strict. The paper gives the numbers.
- The list is far from complete. Of 45 finds of round VII that went through all four looks as a test, 24 would have got a number again, and at the end of the ranking more than half of the galaxies were still strange to both first looks.
- Shapes that consist of two pieces can be two strangers in one line of sight. About a third of the shapes with two estimates were not true neighbors. We took out those whose estimates disagree, but about 67 of the 442 that agree do so by accident. Corners do no better in this test than any two galaxies so close together.
- Nearly all distances are estimates from colors. Lengths in kiloparsecs, masses and neighbors depend on them.
- Two new lists of possible lenses from Euclid's pictures (Li et al. 2026, Ma et al. 2026) could not be compared.

## Changes

- Version 1.1, December 27, 2026, with version 2 of the paper. The first version of the paper named a collection of 52,592 entries among the lists of lenses. It holds stars whose light was bent by another star, and no galaxies. The real lists of lenses had been compared for the first version as well. In `strange_galaxies.csv` the note on Peyton-3727 says that a piece of it stands in a list of possible active nuclei. No find and no measurement changed.
- Version 1.0, December 27, 2026: first version.
