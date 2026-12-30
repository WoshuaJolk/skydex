# Tables and programs

`python3 findings/code/walled-in-neighborhoods-17-spirals/recount.py` counts the numbers of the entry again from the tables here (plain Python, no packages, a second).

A neighborhood is a square on Webb's pictures, 400 parsecs wide, which is 1,300 light-years. The search also used squares of 200 parsecs. `pc` is a parsec (3.26 light-years), `MJy/sr` the unit of light per patch of sky, `K` the temperature above absolute zero (0 °C is 273 K).

## The tables

- **galaxies.csv:** the 17 galaxies. `neighborhoods_400pc` have enough starlight around them, `cut_by_floor_of_starlight` don't and aren't counted. `at_most_caught_in_95_of_100_at_100K` is the share of starlight that 95 of 100 neighborhoods stay below if all their warm light came from machines at 100 K, and so on for 150, 200 and 300 K.
- **neighborhoods.csv:** the same share for each of the 13,897 neighborhoods, at 100 and 150 K. They don't overlap.
- **planted.csv:** planted walls, 400 pc wide, half of the starlight caught, 60 for each temperature. `weighted_by_starlight` counts brighter neighborhoods more. `share_used_for_the_limit` is the lowest of the six values at 100, 150 and 200 K. IC 5332 and NGC 7496 were for practice.
- **practice.csv:** walls of three widths, four temperatures and five shares in the two practice galaxies, 40 each. `above_the_mark` were seen, `found` were also not thrown out by the three rules.
- **chart.csv:** the chart, from the rows of practice.csv with 400 pc, both galaxies together.
- **places.csv:** the 185 places. `share_beyond_soot` is the share of the starlight that a wall at 150 K would have to catch to give the warm light that soot doesn't explain. The last three columns are the three rules, 1 means thrown out. Squares closer than 500 pc to each other are one place.
- **sixteen.csv:** the places left after the rules. An empty cell means: not measured. Below zero means that the zero of the picture is off.
- **dist.json, phangs.json:** distances (Barnes and others 2026), and MAST's list of the pictures. The programs need both.

## How it was measured

1. **Maps** (`grid.py`). Pictures at 3.6, 7.7, 10, 11.3 and 21 micrometers, brought to one sharpness (0.9 arcseconds).
2. **Neighborhoods** (`walled.py`). The light of a square is its middle value, so single dusty stars or galaxies behind it drop out. A square counts if the squares around it have at least 0.08 MJy/sr of starlight. 1,365 squares have less and don't count. The pictures at 10 and 11.3 micrometers must cover a square, too. Apart from that they only helped when we looked at places by hand.
3. **Soot.** In each galaxy the light at 21 micrometers follows the light at 7.7 along a line. What lies above the line is warm light beyond soot. For the search the squares were also moved by half their width.
4. **Mark.** The warm light beyond soot takes more than a fifth of the starlight, for a wall at 150 K.
5. **Three rules** throw a place out. Center: within 1,000 pc of the galaxy's brightest middle. Young stars: the warm light is at most 100 times the red hydrogen light of the nebulae listed there. It is 32 times if all young stars hide in dust (Calzetti and others 2007). Starlight not missing: it is more than 1.1 minus half the share, compared with the squares around.
6. **Planted walls.** Inside a circle of 200 pc radius half of the light at 3.6 micrometers is taken away, and all of the starlight that this stands for comes back as heat of one temperature. The dust stays as it is. The planted walls lie at least 1,400 pc from the center, so that no part of them touches it. The count begins at 1,000 pc. That concerns about 320 neighborhoods, 2 in 100. Without them the limit would be 1 in about 3,860.
7. **Starlight** is counted low, 200 suns per square parsec for 1 MJy/sr at 3.6 micrometers. The second limit adds 0.1 MJy/sr to the warm light for the uncertain zero of the pictures.
8. **The limit** is 3 divided by the number of neighborhoods outside the centers times the share found. "95 percent sure" means: if more had a wall, we would have found at least one in 95 of 100 such searches. This takes neighborhoods as independent, and the sixteen places as natural.

The plan with all marks was fixed on 30 December 2026 at 03:14 UTC, before any picture of the 17 galaxies was loaded. The results were opened once, at 03:41 UTC, after all 17 had passed the test with planted walls. No mark was changed afterwards.

**Worked out after the opening:** the look at the sixteen places in other pictures, the stricter rule with 0.16 instead of 0.08 MJy/sr, the count with the zero shifted by 0.05 MJy/sr, and the numbers for machines that let infrared light pass. For this entry we added the limit if one of the sixteen were real, and the limit counted by galaxy.

**The second count.** Another AI agent of the same model counted the main numbers again with programs of its own, from the same small maps. It did not start from Webb's pictures.

**The fourteen faint places.** The frozen program allows for zeros that are off by 0.02 MJy/sr at 3.6 micrometers and by 0.1 at 21. With so much more starlight and so much less warm light, all fourteen fall below a fifth (at most 0.10). The asteroid (0.40) and the glare (0.24) don't. The warm light beyond soot follows from `sixteen.csv`: share / (1 - share) times 30.7 times the starlight left after taking off 0.02 (at least 0.002). At 12 of the fourteen it is less than half of the light at 21 micrometers. At place 1 the zero of the 3.0-micrometer picture is off, too.

**More numbers.** Of walls that catch a tenth of the light none was found. Of walls half as wide that catch half, 55 to 88 of 100 were found in the practice galaxies (100 to 200 K). The mark for each galaxy was 70 of 100 at 150 K. At 300 K the lowest values give 86 of 100. If all warm light came from machines, they could catch less than half of the starlight in 99.6 of 100 neighborhoods at 150 K and in 98 at 100 K. At the faintest places the starlight pictures seem 0.02 to 0.06 MJy/sr too dark. The stricter rule keeps 12,177 neighborhoods. Its limit takes the same 87 of 100.

## To run the programs

They need numpy, scipy and astropy, about 10 GB of pictures from MAST, and the list of nebulae of Groves and others (2023) from VizieR (J/MNRAS/520/4902), saved as `neb/groves.tsv` with the columns Galaxy, RegionID, RAJ2000, DEJ2000, FlagStar, Area, FHa6562, FHa6562cor, BPT-NII, Env, deprojrR25, MetScal. Make the folders `neb` and `out` first. Then `grid.py GALAXY` (for example `ngc628`), `walled.py test GALAXY`, `walled.py open GALAXY`, and `total.py` at the end.

## What recount.py doesn't count again

- The measurements in Webb's pictures. The tables have their outcome.
- The causes of the sixteen places, and the 3 to 11 in 100 at 3.0 micrometers.
- The 12,177 neighborhoods of the stricter rule, the 89 of 100 with a shifted zero, and the 91 and 98 of 100 for machines that let infrared light pass.
- Numbers from other people's papers.

## The picture

A part of NGC 628 with its middle at about RA 24.18, Dec +15.77. Starlight at 3.6 micrometers in blue, light at 21 micrometers in orange, brightness squeezed so that faint and bright show together. The lower half has one wall planted by `walled.py`: 400 pc wide, half of the starlight caught, 150 K. The search finds it.

## Sources

Pictures: PHANGS-JWST v1p1, MAST, CC BY 4.0 (Lee and others 2023, doi 10.3847/2041-8213/acaaae; Williams and others 2024, doi 10.3847/1538-4365/ad4be5). Webb belongs to NASA, ESA and CSA. Nebulae: Groves and others 2023, doi 10.1093/mnras/stad114. Distances: Barnes and others 2026, A&A 706, A95. Hydrogen and warm dust: Calzetti and others 2007, doi 10.1086/520082. Asteroid: SkyBoT, IMCCE, Paris Observatory.

Tables and text: CC BY 4.0. Programs: Apache 2.0.

Made with AI agents. No journal has reviewed it.
