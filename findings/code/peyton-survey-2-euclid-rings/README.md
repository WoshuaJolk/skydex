# Peyton Survey, Data Release 2: ring galaxies in Euclid's first data release

Version 1.5, December 27, 2026. Jason Peyton, ORCID 0009-0000-3123-2144, ogiebo@gmail.com.

The Peyton Survey looks for anomalies, oddities and curiosities in public space data. This release holds 575 galaxies that look like a ring or a closed loop, Peyton-68 to Peyton-642, found in the pictures of Euclid Data Release 1. **Every ring is a candidate. No professional astronomer has reviewed any of it yet.** An AI model, Claude Opus 5.6 by Anthropic, ran the search, looked at the pictures, wrote the programs and drafted the paper. Two fresh copies of the model looked at every ring a second time without knowing which pictures came from the list: they call 415 rings clear and 160 doubtful. Jason Peyton started the survey and set its goals.

**Others had 23 of the 575 first.** The columns `listed_before`, `first_report` and `first_report_link` in `tables/ring_galaxies.csv` say who, when and where. Another 12 stand on lists of possible gravitational lenses; the column `note` names the list. Please cite them, not us, for those galaxies. More may be known: we could not read every list.

## How to cite

- Paper: Peyton, J. 2026, The Peyton Survey II: 575 ring-shaped galaxies in Euclid's first data release, alphaXiv, https://www.alphaxiv.org/abs/2612.peyton-survey-2-euclid-ring-galaxies
- Data: Peyton, J. 2026, Peyton Survey, Data Release 2, version 1.5.

## What is in here

| Folder | Holds |
|---|---|
| `paper` | The paper as a PDF |
| `tables` | The lists described below |
| `pictures` | One color picture for each ring, named by its number |
| `figures` | The figures of the paper, the six picture plates of its appendix included |
| `code` | The programs, and a notebook with the cells of this round's search |

## Tables

**`ring_galaxies.csv`**, 575 rows. One row for each ring.

| Column | Meaning |
|---|---|
| `number`, `name` | Number of the find, and a name made from the position of the galaxy |
| `constellation`, `ra_deg`, `dec_deg` | Position of the galaxy in Euclid's catalog, degrees, J2000 |
| `euclid_object_id`, `euclid_tile` | Where to find it again in the release. Euclid's catalog often splits a ring galaxy into several entries. This is the entry that holds the core, or the brightest one on the ring where there is no clear core |
| `ring_center_ra_deg`, `ring_center_dec_deg` | Center of the fitted ellipse |
| `ring_half_axis_arcsec`, `ring_axis_ratio`, `ring_angle_deg` | Long half-axis, short axis divided by long axis, direction of the long axis from north through east |
| `closed_share` | Share of 60 directions in which the ring is brighter than what lies inside and outside of it. Too low for a faint ring close around a bright core |
| `evenness` | Light of the faint fifth of the ring divided by that of its bright fifth (20th and 80th percentile), without the 60 degrees around a core on the ring. 1 would be the same light everywhere |
| `how_fitted` | `refined`: ellipse moved onto the crest of the ring; the others had a start or a shape set by hand, or keep the first fit |
| `core`, `core_offset` | Place of the brightest compact near-infrared spot, and its distance from the center in units of the ring's radius in that direction. In the middle: less than 0.25; off center: 0.25 to 0.75; on the ring: 0.75 or more |
| `second_look` | `clear` or `doubtful`, what the second look said |
| `possible_lens` | `yes` if it is on the lens team's list (ECLIPSE) or an earlier list of possible lenses, or looked like a lens to two copies of the model. `note` says which |
| `partner` | The second ring, or the disk seen from the side, in 13 systems |
| `redshift`, `redshift_low`, `redshift_high`, `redshift_kind` | Redshift, and the 68% range of Euclid's estimate from colors. 14 redshifts come from spectra listed in NED (for Peyton-133 NED does not name the method, but the value is that of the 2dF Galaxy Redshift Survey), 18 from spectra of DESI Data Release 1, that of Peyton-231 from its Euclid spectrum, read by BroadbandBug (GitHub, December 2026), and 11 from Euclid spectra that we read ourselves (`data_release_5/code/speclib.py`); for all these the range is still Euclid's |
| `ring_half_axis_kpc` | Long half-axis in kiloparsecs, for a flat universe with a Hubble constant of 67.7 km/s/Mpc and a matter density of 0.31 |
| `log_stellar_mass` | Euclid's estimate of the mass in stars, logarithm of solar masses. It goes with Euclid's own redshift, also where we list a better one |
| `mag_I_E`, `mag_Y`, `mag_J`, `mag_H` | Brightness of the catalog entry, AB magnitudes |
| `ring_color_I_H`, `core_color_I_H` | Color of the ring and of the core, magnitude in visible light minus magnitude in H. Smaller is bluer |
| `neighbors_within_100kpc`, `nearest_neighbor_kpc` | Galaxies nearby with at least a tenth of its light and a matching redshift; the nearest one is given up to 200 kiloparsecs |
| `name_in_ned` | Name in the NASA/IPAC Extragalactic Database |
| `listed_before`, `first_report`, `first_report_link` | Who had it first |
| `note` | Lens lists, doubts of others, camera spikes, incomplete pictures and older names |

**`ring_partners.csv`**, 13 rows. The systems of Table 3 of the paper: eleven in which both galaxies look like rings, two with a disk seen from the side.

**`second_look.csv`**, 725 rows. The second look of Section 3: which copy of the model (a or b) judged each picture, where the picture came from, and the verdict. `number` is set for the 575 rings that stayed. Positions are those of the catalog entry that had passed the cuts.

**`galaxies_that_passed_the_cuts.csv`**, 41,321 rows. Every galaxy that passed at least one of the nine cuts on Euclid's shape scores (`code/c_choose.py`). `passed` names the cuts, `picture_made` and `looked_at` say what happened to it, and `number` is set for the 575 rings. For 40 of them the entry in `ring_galaxies.csv` is another piece of the same galaxy.

**`neighbor_counts.csv`**, 1,280 rows. The counts behind Figure 3: 440 rings and 840 galaxies without a ring that match them in size and scores. The last three columns give the share of ordinary galaxies nearby that have a neighbor within the same distance.

## Pictures

Each picture is made from Euclid's visible-light band and its near-infrared bands Y, J and H, or from visible light alone where the infrared pictures are incomplete (see `note`). North is up and east is left. The side is about 5.4 times the long half-axis of the ring, at least 5 arcseconds, and the bar is 2 arcseconds long. The light of the ring sets the scale of each picture, and part of the light inside the ring is taken off so that the hole shows. So brightness cannot be compared from one picture to the next.

## Programs

Set `PEYTON_WORK` to a folder for downloads and results, and put your own contact address where a program says CONTACT_EMAIL. The letters give the order:

1. `a_tiles.py` lists the picture tiles, `b_scores.py` copies the shape scores, `c_choose.py` makes the nine cuts.
2. `d_cut.py` cuts out the pictures, `e_embed.py` turns each into 640 numbers with the Zoobot network (its weights are public), `f_rank.py` holds the ranking.
3. `ringfit.py` and `ringfit2.py` make the first fits of the ellipses, and `h_fit_all.py` runs them. `g_measure.py` holds the functions that moved the ellipses onto the crests of the rings, measured the rings, found the right catalog entries and drew the pictures.
4. `i_catalogs.py` reads Euclid's catalogs, `j_surroundings.py` the surroundings of each galaxy, `nedq.py` asks NED.

`peyton_second_round.ipynb` holds the cells of this round as they were run, with what they printed. Choices made by eye stand there as lists of numbers.

## Where the data come from, and terms

All pictures and measurements were made from Euclid Data Release 1, as served by the NASA/IPAC Infrared Science Archive; the Euclid spectra come from the Euclid archive of ESA. Redshifts marked DESI are from Data Release 1 of the Dark Energy Spectroscopic Instrument, as served by the Astro Data Lab of NSF NOIRLab. If you use them, please acknowledge the Euclid mission of the European Space Agency and the Euclid Consortium as they ask. Our own part, the lists, fits, text, figures and programs, is under the license CC BY 4.0 (see `LICENSE.txt`).

## Known limits

- The rings were chosen by the eye of an AI model. A second look by two copies of the same model called 160 of the 575 doubtful.
- The list is far from complete. The first cuts kept 39 of the 180 collisional rings that the JHMW atlas (Jacquart et al. 2026) has in this area.
- Most distances are estimates from colors. Sizes in kiloparsecs, masses and neighbors depend on them.
- SIMBAD answered on December 26, 2026, through its copy at Harvard. Asked within 5 arcseconds of every find, it names nobody who had one of them first and is not credited here. VizieR could be reached only through its copy at Harvard. Of 77 catalogs that we asked for, 66 could be compared. Eight are missing there and in the copy in South Africa, and three give no positions. The rings were not compared with the two newest lists of lens candidates (Li et al. 2026, Ma et al. 2026).

## Changes

- Version 1.5, December 27, 2026, with version 7 of the paper. The redshift of Peyton-133 is marked as one from a spectrum, because it comes from the 2dF Galaxy Redshift Survey. SIMBAD has answered. No ring was added, taken out or measured again.
- Version 1.4, December 26, 2026, with version 6 of the paper, which joins two texts that went out on that day. The paper no longer calls our list of rings the first one, because Simon (2026) has a list, too, of 48 rings; none of them is on ours. It also says more exactly which databases and catalogs could not be read. The tables are those of version 1.3.
- Version 1.3, December 26, 2026, with version 4 of the paper: redshifts from Euclid's own spectra for eleven rings (Peyton-74, 143, 226, 230, 233, 312, 380, 392, 434, 437 and 489), with the sizes that follow. Peyton-380 grows from 4 to 7 kiloparsecs, Peyton-434 from 15 to 19, and Peyton-392 has a size for the first time. The neighbors were counted with the older redshifts. No ring was added, taken out or measured again.
- Version 1.2, December 25, 2026, with version 3 of the paper: credit for seven rings that volunteers of the project Space Warps had noted (Peyton-191, 237, 252, 330, 411, 499 and 528) and for an earlier note on Peyton-317; remarks of others on Peyton-87 and Peyton-120; 19 new redshifts from spectra. Three sizes change a lot by this: Peyton-532 from 15 to 22 kiloparsecs, Peyton-627 from 7 to 12, Peyton-546 from 9 to 7. The neighbors were counted with the older redshifts. No ring was added, taken out or measured again.
- Version 1.1, December 24, 2026: credit for seven earlier listings that version 1.0 missed (Peyton-83, 230, 308, 352, 420, 488 and 508), and version 2 of the paper. The shape scores in `c_choose.py` are raw values and not percentages. No ring was added, taken out or measured again.
