# Peyton Survey, Data Release 5: more ring galaxies in Euclid's first data release

Version 1.2, December 27, 2026. Jason Peyton, ORCID 0009-0000-3123-2144, ogiebo@gmail.com.

The Peyton Survey looks for anomalies, oddities and curiosities in public space data. This release holds 853 more galaxies that look like a ring or a closed loop, Peyton-1148 to Peyton-2000, found in a second search through the pictures of Euclid Data Release 1. The first 575, called the first list below, are in Data Release 2 of this survey (Peyton-68 to Peyton-642). **Every ring is a candidate. No professional astronomer has reviewed any of it yet.** An AI model, Claude Opus 5.6 by Anthropic, ran the search, looked at the pictures, wrote the programs and drafted the paper. Two fresh copies of the model looked at every ring a second time, mixed with rings of the first list: both call 667 rings clear, and 186 are doubtful. A test shows that two clear votes point to a ring that is really in the picture, but not whether it is a ring galaxy or an ordinary disk with a ring in it. Jason Peyton started the survey and set its goals.

**Others had 44 of the 853 first.** The columns `listed_before`, `first_report` and `first_report_link` in `tables/ring_galaxies.csv` say who, when and where. Please cite them, not us, for those galaxies. Thirteen of the 853 may be gravitational lenses instead of rings, and nine more are on the lens team's list but were graded there as not a lens; `possible_lens` marks both. More may be known: we could not read every list.

## How to cite

- Paper: Peyton, J. 2026, The Peyton Survey V: 853 more ring-shaped galaxies in Euclid's first data release, alphaXiv, https://www.alphaxiv.org/abs/2612.peyton-survey-5-euclid-ring-galaxies
- Data: Peyton, J. 2026, Peyton Survey, Data Release 5, version 1.2.

## What is in here

| Folder | Holds |
|---|---|
| `paper` | The paper as a PDF |
| `tables` | The lists described below |
| `pictures` | One color picture for each ring, named by its number |
| `figures` | The figures of the paper, the eight picture plates of its appendix included |
| `code` | The programs, and a notebook with the cells of this round's search |

## Tables

**`ring_galaxies.csv`**, 853 rows. One row for each ring. The columns are those of Data Release 2 and three more for the core.

| Column | Meaning |
|---|---|
| `number`, `name` | Number of the find, and a name made from the position of the galaxy |
| `constellation`, `ra_deg`, `dec_deg` | Position of the galaxy in Euclid's catalog, degrees, J2000 |
| `euclid_object_id`, `euclid_tile` | Where to find it again in the release. Euclid's catalog often splits a ring galaxy into several entries. This is the brightest entry close to the core, or the brightest one inside the ring if there is none near the core. It is 0 for Peyton-1776 and Peyton-1867, which have no entry of their own; their position is the center of the ring. In 29 cases one entry covers the ring and the object next to it, and `note` says so |
| `ring_center_ra_deg`, `ring_center_dec_deg` | Center of the fitted ellipse |
| `ring_half_axis_arcsec`, `ring_axis_ratio`, `ring_angle_deg` | Long half-axis, short axis divided by long axis, direction of the long axis from north through east |
| `closed_share` | Share of 60 directions in which the ring is brighter than what lies inside and outside of it. Too low for a faint ring close around a bright core |
| `evenness` | Light of the faint fifth of the ring divided by that of its bright fifth (20th and 80th percentile), without the 60 degrees around a core on the ring. 1 would be the same light everywhere |
| `how_fitted` | `refined`: ellipse moved from the first guess of a small neural network onto the crest of the ring (784 rings); `refined from a start set by the model`: the same from a start that the model set after looking (37); `set by the model`: set by the model after looking, because the program would not follow the ring (18); `first fit`: the network's own guess, because the crest is too weak to follow (14) |
| `core`, `core_offset` | Place of the core, and its distance from the center in units of the ring's radius in that direction. In the middle: less than 0.25; off center: 0.25 to 0.75; on the ring: 0.75 or more. In 15 galaxies the core lies clearly outside the ring, at more than 1.1 |
| `core_ra_deg`, `core_dec_deg`, `core_chosen` | Position of the core, and how it was chosen: `brightest spot`, the brightest compact spot in the near-infrared, at least three times as bright as the bright parts of the ring (724 rings); `by the model`, another spot that the model took after looking, because the brightest one is a star, a second galaxy or a flaw, or because the core is faint (71). Empty for the 58 rings without a clear core |
| `second_look` | `clear` or `doubtful`, what the second look said |
| `possible_lens` | `yes` (13 rings) if it is on the lens team's list (ECLIPSE) with the grade C, the lowest for a possible lens, or on an earlier list of possible lenses, or looked like a lens to the model or to a volunteer of Space Warps; `graded as not a lens` (9) if it is on the lens team's list with the grade X; `no` for the others. `note` says more |
| `partner` | The second ring, in 11 systems |
| `redshift`, `redshift_low`, `redshift_high`, `redshift_kind` | Redshift, its source, and the 68% range of Euclid's estimate from colors. 717 are that estimate, 68 come from spectra (34 in NED, 20 from DESI Data Release 1, 14 that we read from Euclid's own spectra) and 32 are other values in NED. For Peyton-1377 NED does not name the method, but the value is that of a spectrum by Fleenor et al. (2006, AJ, 131, 1280). The range is always Euclid's |
| `ring_half_axis_kpc` | Long half-axis in kiloparsecs, for a flat universe with a Hubble constant of 67.7 km/s/Mpc and a matter density of 0.31 |
| `log_stellar_mass` | Euclid's estimate of the mass in stars, logarithm of solar masses. It goes with Euclid's own redshift, also where we list a better one |
| `mag_I_E`, `mag_Y`, `mag_J`, `mag_H` | Brightness of the catalog entry, AB magnitudes |
| `ring_color_I_H`, `core_color_I_H` | Color of the ring and of the core, magnitude in visible light minus magnitude in H. Smaller is bluer |
| `neighbors_within_100kpc`, `nearest_neighbor_kpc` | Galaxies nearby with at least a tenth of its light and a matching redshift; the nearest one is given up to 200 kiloparsecs. Counted with Euclid's estimates from colors, for the 633 rings where that works |
| `name_in_ned` | Name in the NASA/IPAC Extragalactic Database |
| `listed_before`, `first_report`, `first_report_link` | Who had it first |
| `note` | Lens lists, doubts, active nuclei, incomplete pictures and redshifts that we left out |

**`ring_partners.csv`**, 11 rows. The systems of Table 2 of the paper, in which both galaxies look like rings.

**`redshifts_from_spectra.csv`**, 68 rows. For each ring with a redshift from a spectrum: the value in the main table and its source, Euclid's estimate from colors, the value from Euclid's own spectrum with the lines that we found (signal to noise in brackets), and the match in DESI.

**`first_look.csv`**, 4,120 rows. The first look of Section 2: the 4,000 best pictures that nobody had looked at, 70 rings of the first list and 50 pictures passed over in the first search, with the words of the two copies of the model that saw them. `place_in_ranking` is the place among all 155,910 pictures, `place_among_new_pictures` that among the 4,000. `number` is set for the 853 rings of this release.

**`second_look.csv`**, 1,133 rows. The second look, in color: 1,043 candidates (80 of them had been voted down by the model that runs the survey, and 42 of these came back) and 90 rings of the first list, with the two verdicts. `number` is set for the rings of both lists.

**`test_of_the_second_look.csv`**, 180 rows. A test made later: 60 rings of this list and 120 pictures that the first look had passed over, with the verdicts of two more copies of the model. `group` says what the first look had seen.

**`shrinking_test.csv`**, 1,000 rows. 500 rings larger than 2.2 arcseconds, whose pictures we shrank to a half-axis of 1.25 and of 1.6 arcseconds, with the place of the core before and after.

**`possible_rings.csv`**, 155 rows. Candidates that both copies of the second look called doubtful and that at least one copy of the first look had not called a ring. The model had added two of them, which were not in the first look. They have no number.

**`disks_with_a_ring.csv`**, 1,466 rows. Galaxies that both copies of the first look called a disk with a ring in it. (These are 1,471 pictures; five of them show galaxies that are on the list of rings through another picture: Peyton-1244, 1275, 1480, 1594 and 1839.) This is a common kind of galaxy that we leave out of the list. The line is soft: in our test 31 of 50 of them came back as clear rings.

**`camera_ghosts.csv`**, 33 rows. Rings that are reflections of bright stars inside the telescope, with the star that made each. Two rows show the same ghost.

**`neighbor_counts.csv`**, 1,776 rows. The counts behind Figure 4: 633 rings and 1,143 galaxies from the same ranking that the readers of the first look had passed over (`no ring seen`). `first_look` has their words, and `disturbed` is `yes` if at least one of them had called such a galaxy odd or an open loop. `weight` makes up for the fact that some groups were counted only in part. The columns that begin with `share` give the share of ordinary galaxies nearby that have a neighbor within the same distance. Two columns count only neighbors outside the picture that the program and the readers saw. The last one says what the neighbor within 30 kiloparsecs looks like in the picture.

**`pictures_ranked.csv.gz`**, 155,910 rows. Every picture in the order of its likeness to the rings of the first list, with its score, the search in which we looked at it, and the number of the find, of this release or an earlier one. The best 4,736 have been looked at, apart from 25 that show the same galaxy as another picture. Whoever wants to find more rings can go on from there.

## Pictures

Each picture is made from Euclid's visible-light band and its near-infrared bands Y, J and H, or from visible light alone where there is no infrared picture (see `note`). North is up and east is left. The side is about 5.4 times the long half-axis of the ring, at least 5 arcseconds, and the bar is 2 arcseconds long. The light of the ring sets the scale of each picture, and part of the light inside the ring is taken off so that the hole shows. So brightness cannot be compared from one picture to the next.

## Programs

The programs that cut out the pictures, turn them into numbers, read Euclid's catalogs, count neighbors and measure rings are those of Data Release 2 (`data_release_2/code`). New in this round are:

- `ellipse_network.py`: the small neural network that makes the first guess for the ellipse of a ring.
- `v5lib.py` and `fit5n.py`: the list of candidates, and the program that moves each ellipse onto the crest of its ring and measures it.
- `speclib.py`: the search for lines in the spectra of Euclid's red grism. The spectra come from the Euclid archive of ESA.
- `published_catalogs.py`: copies published catalogs from the mirror of VizieR at Harvard.
- `peyton_fifth_round.ipynb`: the cells of this round as they were run, with what they printed, among them both rankings, the looks, the choice of the cores, the tests and the figures. Choices that the model made after looking stand there as lists of numbers.

Set `PEYTON_WORK` to a folder for downloads and results, and put your own contact address where a program says CONTACT_EMAIL.

## Where the data come from, and terms

Pictures and measurements were made from Euclid Data Release 1, as served by the NASA/IPAC Infrared Science Archive; spectra and exposure times are from the Euclid archive of the European Space Agency. Redshifts marked DESI are from Data Release 1 of the Dark Energy Spectroscopic Instrument, as served by the Astro Data Lab of NSF NOIRLab. The light curve of AX Fornacis is from ASAS-SN Sky Patrol, the positions and magnitudes of stars from Gaia. If you use them, please acknowledge the Euclid mission of the European Space Agency and the Euclid Consortium, and the other projects, as they ask. Our own part, the lists, fits, text, figures and programs, is under the license CC BY 4.0. The pictures made from Euclid data are free for noncommercial use only (see `LICENSE.txt`).

## Known limits

- The rings were chosen by the eye of an AI model. A second look by copies of the same model left 186 of the 853 in doubt.
- The line between a ring galaxy and an ordinary disk with a ring in it is soft, and the first look alone drew it.
- The model misses rings that it looks at: of 40 collisional rings of the JHMW atlas whose pictures it saw, it caught 20.
- The core is right only as far as the model could see: 71 cores were changed after looking.
- The list is far from complete. The last 500 pictures that we looked at held almost as many new rings as the second 500, though fewer clear ones.
- Most distances are estimates from colors. Sizes in kiloparsecs, masses and neighbors depend on them.
- SIMBAD answered on December 26, 2026, through its copy at Harvard. Asked within 5 arcseconds of every find, it names nobody who had one of them first and is not credited here. VizieR could be reached only through its copy at Harvard. Of 61 catalogs that we asked for, 56 could be compared. Four are missing there, and one gives no positions. The rings were not compared with the two newest lists of lens candidates (Li et al. 2026, Ma et al. 2026).

## Changes

- Version 1.2, December 27, 2026, with version 3 of the paper. The redshift of Peyton-1377 is marked as one from a spectrum. Peyton-1409, 1460 and 1776 have a name in NED, which our program had missed. SIMBAD has answered. No ring was added, taken out or measured again.
- Version 1.1, December 26, 2026, with version 2 of the paper. The finds were compared with the 236 odd objects of Simon (2026, doi:10.5281/zenodo.24531470), too, 48 of them rings, and none is within an arcminute of one. The paper and this page say more exactly which catalogs could not be read. The tables are unchanged.
- Version 1.0, December 26, 2026: first version.
