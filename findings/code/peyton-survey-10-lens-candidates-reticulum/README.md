# Peyton Survey, Data Release 10: candidates for gravitational lenses in Reticulum, seen by Roman and Euclid

Version 1.0, December 27, 2026. Jason Peyton, ORCID 0009-0000-3123-2144, ogiebo@gmail.com.

The Peyton Survey looks for anomalies, oddities and curiosities in public space data. This release holds 17 galaxies with faint arcs beside them that may be gravitational lenses: a heavy galaxy whose gravity bends the light of another galaxy far behind it. They are Peyton-4226 to Peyton-4242, 5 stronger and 12 weaker candidates. All lie in one field of 6.07 square degrees in the constellation Reticulum. NASA's Nancy Grace Roman Space Telescope photographed it in near-infrared light on November 11, 2026, while it was being tested, and ESA's space telescope Euclid has pictures of it in visible light. **Every find is a candidate. No professional astronomer has reviewed any of it yet.** AI models by Anthropic did the search: Claude Opus 5.6 designed and ran it, wrote the programs and drafted the paper, and copies of Claude Sonnet 5.6 and Claude Opus 5.6 judged the pictures. Jason Peyton started the survey and set its goals.

**A single arc is weak evidence, and many of the 17 may be no lenses.** A small galaxy that we see from the edge can lie beside a heavy galaxy by accident and look like an arc. The paper estimates that 80 to 100 of the 40,406 galaxies we ranked have a neighbor that would pass our tests. 11 of our 17 arcs also lie more than twice as far out as the stars of the galaxy let us expect, like most chance neighbors and unlike most published candidates. No arc in this list has a measured distance. Please do not cite these galaxies as confirmed lenses.

**Others were first for one of them.** The volunteer nathancbell had marked Peyton-4231 as a possible lens in the forum of Space Warps on February 28, 2026. The other 16 are on none of the lists that we could compare: the list of Euclid's lens team (ECLIPSE), the list of N. E. P. Lines from Roman's pictures, lenscat, the NASA/IPAC Extragalactic Database, the forum of Space Warps and the index Skydex. Two new lists from Euclid's pictures (Li et al. 2026, Ma et al. 2026) were not open to us. If you know of an earlier report, please write to us, and we will add the credit.

**On Skydex** this folder holds five of the tables and one program. Everything is at https://github.com/ogienet/peyton-survey, folder `data_release_10`.

## How to cite

- Paper: Peyton, J. 2026, The Peyton Survey X: 17 candidates for gravitational lenses in the field in Reticulum seen by both Roman and Euclid, alphaXiv, https://www.alphaxiv.org/abs/2612.peyton-survey-10-lens-candidates-reticulum
- Data: Peyton, J. 2026, Peyton Survey, Data Release 10, version 1.0.

## What is in here

| Folder | Holds |
|---|---|
| `paper` | The paper as a PDF |
| `tables` | The lists described below |
| `pictures` | One picture for each find, named by its number |
| `figures` | The three figures of the paper |
| `code` | The programs, what the judges of the pictures were told, and a notebook with the cells of this round |

## Tables

**`lens_candidates.csv`**, 17 rows. One row for each find.

| Column | Meaning |
|---|---|
| `number`, `name` | Number of the find, and the name of the galaxy in Euclid's style, made from its position |
| `constellation`, `ra_deg`, `dec_deg` | Position of the galaxy in Euclid's catalog, degrees, J2000 |
| `grade` | `stronger` or `weaker`. Stronger means that three things hold: the last look gave a 3 or a 4; the arc is bent around the galaxy by at least 2.5 times the error of the bend, or a second image lies on the other side, within 30 degrees of straight across; and the ring would be at most twice as wide as expected. Peyton-4238 passes, but its arc is bent the wrong way, so it counts as weaker |
| `what_is_seen` | The arcs in words |
| `what_else_it_may_be` | What the judge of the last look, or we, thought of besides a lens |
| `redshift`, `redshift_low`, `redshift_high`, `redshift_from`, `redshift_source`, `euclid_object_id` | Redshift of the galaxy, estimated from its colors, with the range that holds the true value with a chance of 70% by Euclid's catalog, and the entry there |
| `magnitude_h` | Brightness of the galaxy in Euclid's H filter (AB magnitudes) |
| `log_stellar_mass`, `redshift_used_for_mass` | Mass of its stars from Euclid's catalog, as the logarithm of solar masses, and the redshift that Euclid used for it, which can differ a little from `redshift` |
| `expected_ring_radius_arcsec` | Radius of the ring that the galaxy would make as a lens, from the mass of its stars, a published relation between that mass and the speed of the stars (Zahid et al. 2016), and a source at redshift 2 |
| `arc_distance_arcsec`, `arc_direction_deg` | Distance of the arc from the center of the galaxy, and its direction, counted from north through east |
| `distance_over_expected` | That distance divided by the expected radius |
| `ring_radius_if_a_lens_arcsec` | For galaxies with images on two opposite sides, half the sum of the two distances, which is the radius of the ring of a simple lens. For all others the distance of the arc is the best guess, and the field is empty |
| `arc_length_arcsec`, `arc_width_arcsec` | Length and width of the arc in a simple model of a bent streak |
| `arc_tilt_deg` | Angle between the arc and the direction that a ring around the galaxy has at that place |
| `arc_bend`, `arc_bend_error` | 1 if the arc curves like a ring around the galaxy, 0 if it is straight, negative if it curves the other way |
| `measured_in` | The picture in which the arc was measured: F146 (Roman) or VIS (Euclid) |
| `arc_sigma_vis`, `arc_sigma_f146` | How strongly the arc shows in each picture, in units of the noise |
| `arc_magnitude_vis`, `arc_color_vis_minus_f146`, `arc_color_error`, `galaxy_color_vis_minus_f146` | Brightness of the arc in VIS, its color VIS − F146 (AB magnitudes, higher is redder), and the color of the inner part of the galaxy. Such faint light beside a bright galaxy is hard to measure, so the true errors are larger than the ones given |
| `second_image_distance_arcsec`, `second_image_direction_deg` | Distance and direction of a second image or arc, where there is one |
| `group`, `place_in_the_ranking` | Whether the galaxy belongs to the heavier or the lighter group (see `ranking.csv.gz`), and its place there |
| `first_look`, `second_look` | Grades of the two judges in each of the first two looks, 1 (no lens) to 4 (almost surely a lens). Empty if the galaxy was not shown |
| `last_look`, `last_look_said` | Grade and words of the last look. Its sheets were not turned to north, so left, right, upper and lower in these words do not fit our pictures |
| `listed_before`, `listed_by`, `listed_date`, `listed_link` | Who had noted it before |
| `name_in_ned` | Name of the object at this place in the NASA/IPAC Extragalactic Database |
| `roman_program`, `sky_cell`, `mosaic`, `mirrored_in_the_file` | The observing program, the cell of Roman's sky map, the file of the Roman archive, and whether the archive stores this cell as a mirror image. Our pictures are turned right |

**`left_out.csv`**, 42 rows. Galaxies that at least one look noticed and that we studied in large pictures, but that got no number, with the reasons. Three of them look like good lenses, but the ring would have to be more than four times as wide as expected.

**`looks.csv`**, 2,499 rows. All galaxies that were looked at, with the grades of all looks: the 2,379 that the search put forward, and 120 test pictures (80 ordinary galaxies, and 40 published candidates that were added by hand, because they do not belong to our galaxies or stood too low in the ranking). Six candidates were added by hand in one round and came from the ranking in the other. They count as search here, so the numbers for single rounds are a little higher than in the paper. `eclipse_grade` is the grade of the Euclid team (A a sure lens, B a probable one, C a possible one, X no lens), `lines_2026` the one of Lines (2026), and `outcome` says what became of the galaxy. The made-up lenses among the tests are not in the table.

**`arcs_of_known_candidates.csv`**, 25 rows. Arcs of published candidates in this field that our program found and measured without help, for comparison.

**`strangers.csv`**, 660 rows. The test for accidents: long, narrow neighbors that point at a galaxy, and so cannot be arcs, each measured twice against a made-up galaxy, once on each side (`side`). `passes` says whether it would have passed for a bent arc: a tilt of at most 20 degrees, a bend between 0.2 and 2, and a bend of at least 2.5 times its error.

**`ranking.csv.gz`**, 40,406 rows. The heavy galaxies with old stars in the order in which we would look at them, in two groups: `heavier` (expected radius above 0.5 arcseconds) and `lighter` (0.3 to 0.5). `looked_at` says which ones were shown to the judges. Only 2,379 were, so there is more to find.

## Pictures

Each picture has three parts, all 4.6 arcseconds wide, with north up and east left. Left: color, Roman's near-infrared light in orange and Euclid's visible light in blue. Middle and right: what is left in Euclid's and in Roman's picture after a smooth model of the galaxy was taken off. White and black blobs in the middle are leftovers of the galaxy, and fine rings there come from the telescope. The bar is 1 arcsecond long. Each part has its own brightness scale.

## Programs

- `lx_roman.py` and `lx_euclid.py` cut the galaxies out of the mosaics of the two telescopes, onto one grid. They use `roman.py` and `pslib.py` from Data Release 1 and `euclid_tiles.json` from Data Release 8.
- `lxlib.py` takes the red light of a galaxy off its Euclid picture and measures what is left. `lxsim.py` makes made-up lenses, and `lx_run.py` runs both over all galaxies.
- `rings_a.c` and `rings_b.c` hold the smooth model of a galaxy made of rings of light. The first version served the second ranking and the second look, the second one the pictures and the measurements of the arcs. Compile them with `gcc -O3 -march=native -shared -fPIC -o iso2.so rings_a.c -lm` and the same for `rings_b.c` into `iso3.so`. `lx_iso.py` uses the model for all galaxies.
- `lx_emb.py`, `lx_run.py` and `lx_iso.py` need the galaxy network Zoobot, version "nano" trained on Euclid's pictures, turned into a file `nano160.onnx` that takes pictures of 160 pixels.
- `lx_chance.py` lists all separate streaks of light beside the galaxies, for the test for accidents.
- `looks` holds what the judges of the pictures were told, word for word.
- `peyton_tenth_round.ipynb` holds the cells of this round as they were run, with what they printed, without pictures. The rankings, the tests, the measurements of the arcs, the tables and the figures were made in these cells. Choices made by eye stand there as lists of numbers.

## Where the data come from, and terms

Pictures and measurements were made from public mosaics of the Nancy Grace Roman Space Telescope (NASA, STScI, Caltech/IPAC), taken from the archive at the Space Telescope Science Institute, and from Euclid Data Release 1, as served by the NASA/IPAC Infrared Science Archive. If you use them, please acknowledge these projects as they ask. Our own part, the lists, measurements, text, figures and programs, is under the license CC BY 4.0. The pictures contain Euclid data and are free for noncommercial use only (see `LICENSE.txt`).

## Known limits

- Nothing here is confirmed. Arms or rings of the galaxy itself, narrow neighbors, tails and leftovers of the smooth model can look like arcs. Every find with a single arc could be a chance neighbor.
- The list is far from complete. Of the 24 best candidates (grade A) of Euclid's lens team that Roman has photographed as well, 16 belong to the galaxies we ranked, and the looks noticed 16 of the 24.
- Redshifts and masses are estimates from colors, and the expected radius depends on both. The relation behind it was measured for galaxies up to redshift 0.7, and seven of the finds lie beyond that.
- AI models of one maker did all the work, and they may share blind spots.
