# Tables and program

`python3 findings/code/sixteen-old-supernovae-webb-red-points/recount.py` counts the numbers of the entry again from the tables here (plain Python, no packages, a second).

All light is in microjansky. It is only the core of each point, about half of all its light, except where a table says otherwise.

## places.csv: the 16 supernovae and two of type Ia

| Column | Meaning |
|---|---|
| `ra_deg`, `dec_deg`, `place_from` | Published place (J2000), good to about an arcsecond. The exact place comes from Hubble's picture, see below |
| `kind` | With hydrogen, with little hydrogen, or stripped: the star had lost its hydrogen before |
| `found_on`, `webb_day`, `years_after` | Day of the supernova's discovery, day of Webb's picture in the main filter, years between them |
| `hubble_picture` | The Hubble picture from which the place was carried over |
| `main_filter` | Webb's filter in which the point was looked for: F360M (3.6 microns), F356W, F444W (4.4) or F300M (3.0) |
| `word` | `red`: a point within 0.06 arcseconds, surely cooler than 1,500 kelvin. `not red`: surely hotter. `nothing`: no point above 5 scatters there |
| `arcsec_from_place` | Distance of the point from the place |
| `F300M_ujy` and so on, with `_error` | Light at the place in each filter. Where the word is `nothing`, this is what the program measured on empty or uneven ground |
| `found_if_like_sn_2009hd` | Of 100 planted red points as bright as SN 2009hd would be at this distance, how many were found. Taken from the next fainter step of the planting, so at least that many |
| `found_if_like_sn_2013ej` | The same for a light like SN 2013ej's |
| `distance_mpc` | Distance in megaparsecs, as commonly used. SN 2009hd: 11.3 |
| `luck_in_100` | Chance of an ordinary red point within 0.06 arcseconds, for places drawn in proportion to the light of Hubble's picture |
| `bright_points_red`, `bright_points_looked_at` | The brightest points of the same Hubble picture, judged the same way |

SN 2006X and SN 2014dt are exploded white dwarfs. They were looked at beside the count and show nothing.

## sn-2013ej.csv: the light of its point

Webb's two visits, and Hubble. `ordinary_points_against_july` tells how much brighter ordinary points came out in January 2023 than in July 2022. The program takes that off before it compares the two. All the light at 2.0 microns is about 0.45, the same as Pierel and others announced (0.44). F187N is the narrow filter at 1.87 microns.

The error of the ratio of 1.15 to 1.5 microns: 4 to 6 in 100 from the pictures alone. Steady points scatter by 10 in 100 at 1.15 microns and 4 at 1.5 between the visits. With that it is 11 to 13 in 100 of the ratio: 2.53 ± 0.32 in July 2022 and 2.85 ± 0.33 in January 2023 as measured. Our scale for the ratio is 10 in 100 too high; put right it is 2.3 ± 0.3 and 2.6 ± 0.3. The rule, fixed before the second look: "line light" if the ratio lies above 1.69, the value of the hottest star, by more than twice this error.

## nameless-places.csv and nameless-line.csv

Two repeats by other AI agents of the same model, each with a program of its own, from small pictures with numbers and no names.

- **Places:** 48 pairs of pictures (one long filter, one short). `our_word` stands only at the 16 real places.
- **Line:** 18 sets of four pictures, twice. `planted_ratio` is the true ratio of 1.15 to 1.5 microns where a point was planted. Set `1` was spoiled by wrong widths in our task sheet, `1, own widths` is the same agent's second table, and set `2` went to another agent with the rules for judging fixed before.

## How it was measured

1. **Which 16.** Of 55 massive supernovae in Webb's near-infrared pictures, three years or more after the explosion, those that Hubble photographed while they shone.
2. **The place.** The supernova's center in Hubble's picture was carried to Webb's by 12 to 508 points that both telescopes see. It is good to 0.011 arcseconds or better.
3. **Red.** Light in the long filter against that in a short one (2.0, 1.5 or 1.15 microns), with both errors stretched to twice their size against us. At 3.0 microns the word for SN 2013ej is "unclear", at 3.6 and 4.4 "red".
4. **Order.** Limits were set with the 16 places covered. The first plan was fixed on 29 December 2026 at 14:19 UTC, before the look. The second, for the two finds, was written before its look (14:59), but its public record is from 15:05, four minutes after it.

## What the program doesn't calculate again

- Places, light and chances of single points. They need the pictures.
- The planted stars and empty places (2 of 1,920 and 0 of 960 called red).
- The numbers for Wolf-Rayet stars rest on line strengths from table 3 of Crowther and others 2006 (arXiv astro-ph/0608356), star A.

## Data

- Webb, camera NIRCam, finished mosaics: programs 1783 (Angela Adamo), 1995 (Wendy Freedman), 2107 (Janice Lee), 2875 (Adam Riess), 3435 (Karin Sandstrom), 3707 (Adam Leroy), 4793 (Eva Schinnerer).
- Hubble, for the places: programs 5777, 9041, 9733, 10187, 10498, 10877, 11119, 11603, 12888, 13341, 13364, 14645, 15151, 15654, 16179, and others for the light of SN 2013ej.
- All from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute. Places from SIMBAD (CDS, Strasbourg) and the Transient Name Server.

Tables, chart and text: CC BY 4.0. Program: MIT.
