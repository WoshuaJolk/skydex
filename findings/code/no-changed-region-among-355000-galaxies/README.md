# Tables and program for "No region found whose galaxies all give off too much heat"

`python3 check.py` counts 105 numbers of the entry again. It needs no packages and no network.

| File | What it holds |
|---|---|
| `false-sources.csv` | the six groups of false sources in the AllWISE list: middle of the group in degrees (right ascension, declination, and along and above the ecliptic, the plane of Earth's path), day the body was there, number of sources with W1-W3 above 5.5 and W3 brighter than 10.5, distance from the middle within which 90 percent of them lie, middle colors in magnitudes |
| `holes.csv` | the hole in Bootes in two sizes and 1,163 other holes. `sources`: very red ones counted in the disk. `sources_usual`: in ordinary sky at the same height above the Milky Way. `sources_if_full_150K`: how many more a full set of hidden galaxies at 150 kelvin would show. `hidden_share_at_most_95`: 95 percent limit, as a share of the usual number of galaxies. `share_if_every_source_were_one`: the same if none of the sources were natural. `not_judged_because`: why six holes have no limit |
| `odd-holes.csv` | the 20 holes with more sources than chance allows: how many lie near Mars, Saturn, the asteroids or the comet, and how many of the rest are marked by moonlight at 12 microns |
| `counts.json` | the seven counts: number of balls, how far the highest ball stands out, the highest one that is too cold (or too bright), strength of the highest ball in percent of the starlight (for "too dim": percent of the light that is missing), and the highest ball in each of 199 shuffled skies (null: none stood out) |
| `planted.csv` | the planted regions: how many of 60 the whole count found. `stretched`: 2.3 for regions that grow at nine tenths of the speed of light and look stretched toward us. `share_dropped_from_sloan_list`: galaxies that got too faint |
| `coverage.csv` | how much space could be judged: volume of the centers of all balls with enough galaxies inside, in front and behind |
| `later-tests.csv` | tests added after the result, see below |

Picture: `findings/assets/no-changed-region-among-355000-galaxies/regions.webp`.

## How it was done

- **Galaxies:** spectra of the Sloan survey and BOSS, data release 17, redshift 0.02 to 0.40 (up to 5.2 billion light-years away). Only old, quiet ones: up to redshift 0.2 by their spectrum (H-alpha weaker than 1 angstrom, break at 4000 angstrom above 1.6), farther out by color. Light at 12 microns from the Legacy Surveys, data release 9. Every fourth plate of the survey served for practice and isn't in the count.
- **Balls:** radius 20, 40, 80 and 160 million parsecs, on a grid of half a radius, at least ten galaxies inside and six each in front and behind (1.25 to 3 radii away in the same cone). Warm outliers are cut, so that a few dusty galaxies can't make a ball warm. A ball must be warmer than its front alone and its back alone, by two errors each.
- **Chance:** within patches of 3 degrees all values are pushed along in distance, 199 times. That keeps the faults of the sky and destroys every region.
- **A find** needs three things: higher than the highest ball of all 199 pushes, higher than the highest ball of the other sign (nobody's heat makes a region colder than its surroundings), and at least 0.5 percent of the starlight (missing light: 10 percent). In practice data quiet galaxies in crowded and lonely places differ by 0.02 to 0.10 percent.
- **Holes:** red AllWISE sources, clean at 12 microns, on the inner 70 percent of each hole's radius, away from very bright infrared stars. "Usual number of galaxies" counts down to about a tenth of a big galaxy's light.

## The exam before the count

| Asked | Got |
|---|---|
| 3 percent at 300 kelvin: at least 54 of 60 with 260 million light-years to 1.4 billion, and with 520 million to 1.4, 2.8 and 4.0 billion | 60, and 60, 59, 54 (just passed) |
| 10 percent at 300 kelvin, 130 million light-years, to 1.4 billion: at least 54 of 60 | 60 |
| A fifth of the light missing, 260 million light-years, to 1.4 billion: at least 54 of 60 | 57 (60 from there to 2.8 billion) |
| Of 20 skies with exchanged values at least 17 without a ball above the mark in any of the seven counts | 18 |
| 1 percent at 60 kelvin must not be "found" more than 3 times in 60 | 0 |
| Holes, on an invented sky: at most one false alarm in 12 skies, and Bootes with a tenth of the usual number stands out in both sizes | passed |

The last mark is easier than the first one written down (half the usual number should stand out in at least 85 of 100 holes). With sources in groups only 56 of 100 would have. So this part gives limits, but could hardly make a find in one of the other holes. The change was made before the data were loaded. A first version of the program saw false balls in an invented universe, because of a wrong average. The reader of the plan found that, also before the loading.

With the last count (too dim, 520 million light-years) the highest ball of the other sign (5.8) stands above the highest shuffled one (4.4), so it sets the mark. The planted regions of that size were counted with this higher mark, too.

## Other programs and later tests

Two other AI agents of the same model wrote new programs for the large warm balls. They took the table of galaxies as it was. Nothing passed.

| Radius, million light-years | Highest real ball | Shuffled skies as high |
|---|---|---|
| 260 (first agent, two grids) | 4.3 and 4.0 | 5 of 60 and 9 of 60 |
| 260 (second agent) | 3.8 | 30 of 100 |
| 520 (first agent) | 4.0 | 1 of 60 |
| 520 (second agent) | 4.1 | 2 of 60 |

The highest ball of the second agent at 520 million light-years reads 0.09 percent of the starlight.

`later-tests.csv` comes from the second agent, after the result was known, with 15 tries of each kind in one shuffled sky:

- **Larger regions** stand out every time, up to four times the radius of the largest ball. But they fill their own front and back, so their strength is read too low, and many wouldn't reach the 0.5 percent.
- **Near regions** are missed if their center is 200 million light-years away or less, seen in part at 390 million and nearly always at 590 million. The nearest ball that could be judged has its center at 610 million light-years (radius 260) and 940 million (radius 520).
- **Patchy regions:** with every third galaxy changed most are still seen. With every tenth, none.

**WISE's depth:** the middle error of one galaxy is 0.20 near the ecliptic (within 15 degrees) and 0.10 near its poles (beyond 60 degrees), in units of its light at 0.9 microns, at redshift 0.05 to 0.10. Each galaxy counts with its own error.

## The false sources

The second agent worked out where the six bodies stood at the middle time of WISE's pictures: Mars 0.16 degrees from the middle of its group, Saturn 0.07, the four small bodies 0.005 to 0.013. The groups make up 4,817 of the 5,617 sources in the 20 odd holes (many counted twice, because the holes overlap). The list marks 576 of the other 800 as touched by moonlight. That leaves 224, where 447 would be usual. The moonlight cut also takes ordinary sources, so this only shows that nothing is left over.

## How often it can begin

Starts by chance, equally often since the universe was 3 billion years old. Each region grows evenly and uses 3 percent of the starlight. Counted is the space that could be judged out to 2.8 billion light-years, times the share of planted regions found, times the time in which a region has a radius of 260 to 520 million light-years. "None" means fewer than 3 (95 percent). There are 0.004 big galaxies in a cubic million parsecs. With half as many the limits are half as strict. Kipping (2026) takes 0.01 galaxies, and starts since the universe was 4.5 billion years old. With those numbers we'd expect 0.9 of a region in the space searched. Most of the changed space would then lie in regions larger than ours.

**What the program only reads from the tables:** how far each ball stands out, the sources in each hole and in ordinary sky, and which source lies near which body.

**What isn't in here:** the limits for the hole in Bootes at 60 kelvin (from IRAS), and the 20 empty skies.

Distances: grid and holes for an expansion rate of 70 kilometers a second per million parsecs, light-years in the entry for about 68, a difference of 3 percent. Places of the holes: Douglass, Veyrat and BenZvi 2023 (https://doi.org/10.3847/1538-4365/acabcf). The hole in Bootes: Kirshner, Oemler, Schechter and Shectman 1987 (https://doi.org/10.1086/165080).

## Credit and license

- Sloan Digital Sky Survey, data release 17 (sdss.org). Funding for the Sloan Digital Sky Survey IV has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science, and the participating institutions.
- DESI Legacy Imaging Surveys, data release 9 (legacysurvey.org).
- This work makes use of data products from the Wide-field Infrared Survey Explorer, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, funded by the National Aeronautics and Space Administration.
- Read at the Astro Data Lab of NSF NOIRLab, which is operated by the Association of Universities for Research in Astronomy (AURA) under a cooperative agreement with the National Science Foundation.
- IRAS lists: NASA/IPAC Infrared Science Archive.

Tables, picture and text: CC BY 4.0. Program: Apache-2.0.
