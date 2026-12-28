# Peyton Survey, Data Release 4: strangely shaped galaxies in Euclid's first data release

Version 1.4, December 27, 2026. Jason Peyton, ORCID 0009-0000-3123-2144, ogiebo@gmail.com.

The Peyton Survey looks for anomalies, oddities and curiosities in public space data. This release holds 504 galaxies, alone, in pairs or in small groups, whose light is bent into a strange shape (hooks, S shapes, corners, loops, bows, fans and chains) and one thin blue arc in a galaxy cluster, which others had listed first: Peyton-643 to Peyton-1147. All were found in the pictures of Euclid Data Release 1. **Every find is a candidate. No professional astronomer has reviewed any of it yet.** An AI model, Claude Opus 5.6 by Anthropic, ran the search, looked at the pictures, wrote the programs and drafted the paper. Two fresh copies of the model looked at every picture a second time without knowing which ones came from the list. A galaxy is on the list only if both found its shape strange. For 411 they chose the same word for the shape (`clear`), for 93 different ones (`doubtful`). Jason Peyton started the survey and set its goals.

**Others had 25 of the 505 first**, the arc among them. The columns `listed_before`, `listed_by`, `listed_date` and `listed_link` in `tables/strange_galaxies.csv` say who and when. Please cite them, not us, for those galaxies. More may be known: we could not read every list.

Data Release 3 is the survey's search in radio pictures, which has numbers of its own.

## How to cite

- Paper: Peyton, J. 2026, The Peyton Survey IV: 504 hooks, S shapes, loops and other bent galaxies in Euclid's first data release, alphaXiv, https://www.alphaxiv.org/abs/2612.peyton-survey-4-euclid-bent-galaxies
- Data: Peyton, J. 2026, Peyton Survey, Data Release 4, version 1.4.

## What is in here

| Folder | Holds |
|---|---|
| `paper` | The paper as a PDF |
| `tables` | The lists described below |
| `pictures` | One color picture for each find, named by its number |
| `figures` | The figures of the paper, the six picture plates of its appendix included |
| `code` | The programs, and a notebook with the cells of this round |

## Tables

**`strange_galaxies.csv`**, 505 rows. One row for each find.

| Column | Meaning |
|---|---|
| `number`, `name` | Number of the find, and a name made from its position |
| `constellation`, `ra_deg`, `dec_deg` | Position in Euclid's catalog, degrees, J2000 |
| `euclid_object_id` | Entry in Euclid's merged catalog that we took the position from. The catalog often splits such a galaxy into several entries |
| `shape` | The shape we settled on. The paper's Table 1 explains the words |
| `second_look` | `clear` if both copies of the model chose the same word, otherwise `doubtful` |
| `word_of_copy_a`, `word_of_copy_b` | The word each copy chose |
| `runs_like` | For S shapes: whether the shape runs like the letter S or like a Z, its mirror image |
| `cores` | Number of bright cores that the copies counted; 3 means three or more |
| `possible_lens` | `yes` if both copies saw an arc as a gravitational lens makes it, `one copy` if one did |
| `length_arcsec`, `length_kpc` | Longest distance across the outline, in arcseconds and in kiloparsecs, for a flat universe with a Hubble constant of 67.7 km/s/Mpc and a matter density of 0.31 |
| `outline_level` | Surface brightness at which the outline was drawn, magnitudes per square arcsecond. 25.5 is normal; next to a bright star, an edge or noise it is brighter |
| `redshift`, `redshift_low`, `redshift_high` | Redshift, and the 68% range where it is Euclid's estimate |
| `redshift_from`, `redshift_source` | The kind of redshift (a spectrum listed in NED, taken by DESI, or taken by Euclid itself and read by us with `data_release_5/code/speclib.py`; another value in NED, nearly always from colors, light of the SPHEREx satellite for Peyton-838, a spectrum by Mickaelian (2004) for Peyton-1057, or Euclid's estimate from colors), and the object in NED or the entry in Euclid's catalog that it belongs to. That can be another piece inside the outline than `euclid_object_id` |
| `mag_I_E`, `mag_H` | Brightness of all light inside the outline, AB magnitudes |
| `color_middle_I_H`, `color_faint_half_I_H` | Color of the brightest 15% and of the faintest 55% of the pixels inside the outline, ranked by their light in H: magnitude in visible light minus magnitude in H. Smaller is bluer |
| `share_merger`, `share_major_disturbance`, `share_minor_disturbance`, `share_none` | Euclid's own shape scores for the question about merging, as shares of the four answers in percent |
| `neighbors_within_100kpc` | Galaxies with at least a tenth of the light of the shape's catalog entry and a matching redshift, outside a circle of 0.6 lengths (at least 3 arcseconds) around the shape |
| `name_in_ned` | Name of the nearest object within 4 arcseconds in the NASA/IPAC Extragalactic Database |
| `listed_before`, `listed_by`, `listed_date`, `listed_link` | Who had it on a list before; the link leads to the first of them that has one |
| `note` | Anything else |

**`second_look_shapes.csv`**, 660 rows. The blind second look of Section 3 of the paper: for each picture where it came from (picked at first look, a ring from Paper II, or not picked), and for each copy (a and b) the word, the second choice, whether it was sure, the number of cores, which way an S runs, and whether it saw a possible lens. `number` is set for the galaxies that stayed.

**`pieces_with_redshifts.csv`**, 274 rows. The shapes in which Euclid's catalog has two bright pieces with a redshift estimate each (the second at least 15% as bright as the first and more than 1.5 arcseconds away), and whether the two agree within 0.06(1 + z).

**`neighbor_counts_shapes.csv`**, 366 rows. Number of neighbors outside the circle of 0.6 lengths, and the share of ordinary galaxies nearby that have a neighbor within the same distance.

The galaxies that passed the first cuts, 41,321 of them, are in Data Release 2 (`galaxies_that_passed_the_cuts.csv`), because both rounds started from the same search.

## Pictures

Each picture is made from Euclid's visible-light band and its near-infrared bands Y, J and H, or from visible light alone where the infrared pictures are incomplete (see `note`). North is up and east is left. The bar is 5 arcseconds long. The light of the shape sets the scale of each picture, so brightness cannot be compared from one picture to the next. Thin straight streaks and spots in pure colors are faults of the detector.

## Programs

- `oddlib.py` draws the outlines and measures the lengths.
- `shape_tools.py` holds the functions for the outlines next to stars, the brightness and colors, the color pictures, the rule that settles the shape, and the measurements of the arc, as they stood in the notebook at the end.
- `peyton_fourth_round.ipynb` holds the cells of this round as they were run, with what they printed. Choices made by eye stand there as lists of work names.
- The search itself is in the `code` folder of Data Release 2.

## Where the data come from, and terms

All pictures, and the measurements made from them, come from Euclid Data Release 1, as served by the NASA/IPAC Infrared Science Archive, and the Euclid spectra from the Euclid archive of ESA. Redshifts marked NED come from the NASA/IPAC Extragalactic Database, those marked DESI from Data Release 1 of the Dark Energy Spectroscopic Instrument, as served by the Astro Data Lab of NSF NOIRLab, that of Peyton-838 from Derek Gathright, and that of Peyton-1057 from A. M. Mickaelian (2004, Astrophysics, 47, 361), as listed by Véron-Cetty & Véron (2010). If you use them, please acknowledge the Euclid mission of the European Space Agency and the Euclid Consortium as they ask. Our own part, the lists, measurements, text, figures and programs, is under the license CC BY 4.0 (see `LICENSE.txt`).

## Known limits

- The shapes were chosen and named by the eye of an AI model.
- The list is far from complete, and the eye of the model may see strangeness too easily: of 59 galaxies that we had not picked, both copies called 41 strange as well.
- Some of the pairs may be two galaxies on the same line of sight.
- Most distances are estimates from colors.
- SIMBAD answered on December 26, 2026, through its copy at Harvard. Asked within 5 arcseconds of every find, it names nobody who had one of them first and is not credited here. VizieR could be reached only through its copy at Harvard. Of 77 catalogs that we asked for, 66 could be compared. Eight are missing there and in the copy in South Africa, and three give no positions. The tables of Li et al. (2026), Ma et al. (2026) and Guerrette et al. (2026) could not be opened. We know from their paper that Ma et al. list the arc Peyton-757.

## Changes

- Version 1.4, December 27, 2026, with version 6 of the paper. Peyton-1057 is IRAS 09244+7405, an active galaxy, and its redshift comes from a spectrum: 0.159 and not 0.11. So it is 88 kiloparsecs long and not 65 (`figures/shape_numbers.png` shows it at its new place). Peyton-790, 939 and 1057 have a name in NED, which our program had missed. SIMBAD has answered. The neighbors were counted with the older redshifts.
- Version 1.3, December 26, 2026, with version 5 of the paper, which joins two texts that went out on that day. It says more exactly which databases and catalogs could not be read. The remark that no other find lies within 40 arcseconds of an entry of Ma et al. (2026) is gone, because our records do not show how it was checked. The tables are those of version 1.2.
- Version 1.2, December 26, 2026, with version 3 of the paper: redshifts from Euclid's own spectra for eleven galaxies (Peyton-648, 655, 676, 691, 696, 790, 795, 830, 849, 886 and 985), with the lengths that follow. The largest change is that of Peyton-849, from 139 to 71 kiloparsecs. The neighbors were counted with the older redshifts.
- Version 1.1, December 25, 2026, with version 2 of the paper: credit for four earlier reports that version 1.0 missed (Peyton-665, 770 and 1114 in the forum of Space Warps, Peyton-838 by Derek Gathright); ten new redshifts, nine from spectra of DESI; and exact lengths for 22 galaxies whose length had been worked out with a rounded redshift. The largest change is that of Peyton-1072, from 108 to 139 kiloparsecs. The neighbors were counted with the older redshifts.
