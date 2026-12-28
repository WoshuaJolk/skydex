# Files for "Is there a neighborhood where all stars give off too little light?"

`python3 numbers.py` works out the table, both checks and the counts from the two lists, in under a second, without a network. It doesn't measure the stars again. The programs of the search are not attached.

`regions.csv`: the seven regions. Offsets are in magnitudes; plus means too faint. An offset of 0.07 means that 6% of the light is missing.

| Column | Meaning |
|---|---|
| `place`, `toward` | number of the place and the constellation |
| `distance_pc`, `radius_pc` | distance of the center and radius, in parsecs |
| `first_map_all` | offset of all stars with the dust map of Vergely, Lallement and Cox 2022 |
| `second_map_all` | the same with the dust map of Edenhofer et al. 2024 |
| `first_map_yellow_orange` | offset of only the stars with good spectra, with the first map |
| `no_map_yellow_orange`, `no_map_error` | the same stars with the dust from their own spectra, and one standard error |
| `stars_region`, `stars_shell` | number of these stars in the region and in the shell around it |
| `map_dust_too_much`, `map_dust_too_much_error` | how much more dust the first map has in the region than the stars' colors allow |

`too-bright.csv`: the 21 regions that are too bright by as much as the marks ask, with the number of the place (closer than 40 parsecs counts as one place; these numbers have nothing to do with those in `regions.csv`), the offset, the offset divided by its error, and the dust in front in magnitudes.

## Small things that are not on the page

- **The regions.** Balls with a radius of 15, 20 and 30 parsecs around the points of a grid (79,244, 33,248 and 9,810), each compared with the shell around it. The centers are 30 to 200 parsecs away, the stars up to 263.
- **Brightness.** The dust is taken off, then the distance from the middle line of the main sequence is measured, where ordinary stars lie. Stars more than 0.45 magnitudes above or 0.6 below it are left out.
- **The marks.** Too faint by 0.085, 0.065 or 0.050 magnitudes on average (radius 15, 20, 30 parsecs) and by at least five errors.
- **Planted regions, clear sky and thick dust.** With less than 0.10 magnitudes of dust in front (89% of the regions) 100, 99 and 99 of 100 were found, with 0.25 or more (3 to 4% of the regions) 90, 51 and 54. Of regions that lack only 5%, 2 of 100 were found at 20 parsecs and 4 of 100 at 30. "Found" means: over the marks, and through the first three lines of the table of lookalikes (dust, odd stars, the same in all colors). The later lines weren't in this trial. In a rehearsal with weaker places the line for metals said "cannot tell" for 17 of 24.
- **No region with less than 0.25 magnitudes of dust in front passed the marks.**
- **The table of lookalikes.** Dust around the region explained the places in Scorpius and Serpens, the map itself the larger region in Taurus. For the smaller one in Ophiuchus the metals couldn't decide. The other three were left over.
- **Practice and order.** Everything was built on one quarter of the sky, and the place in Serpens lies in it, so we knew it before the plan was fixed. The plan of the look without a map was written after the search and fixed before it ran on the other four places.
- **The look without a map.** Stars with nearly no dust in front showed us which color belongs to a temperature and to metals. Region and shell are compared at the same temperature and metals. In the trial, of planted regions behind clouds 57 of 60 stayed open at 20 parsecs and 48 of 60 at 15, of 120 others none. At 20 parsecs undisturbed regions scattered by 1.8%.
- **The reviewer's own program,** without a map at any step, gave -0.052 to +0.014 magnitudes for the yellow and orange stars of the seven regions. Light taken away from the raw brightness came back to 73 to 100%.
- **The second map** did better than the first behind clouds in the practice quarter. None of the seven regions would have reached the marks with it. The whole search wasn't repeated.
- **Red stars.** The map's fault, as the spectra show it, makes a sixth to two fifths of the lack of all stars.
- **Young stars.** In the shells 11 to 16% of the red stars lie far above the usual line, in the regions 7 to 9%, as everywhere. Close pairs lie there, too. This isn't enough to explain the lack.
- **Red dwarfs.** At the place in Serpens 629 red dwarfs that weren't used before are too faint by 0.085 ± 0.019 magnitudes with the first map.
- **A mistake on the way.** The trial behind the Rho Ophiuchi cloud first ran on the wrong part of the sky and was repeated. No mark was changed.
- **What would settle it:** the 4MOST survey and later Gaia data will bring the spectra.
- **Where we looked for earlier work,** on 27 December 2026: this register, the list of 475 technology searches of seti-tools by Charles C. Norton, and four web searches.
- **What the earlier work asked.** Annis 1999 and Zackrisson et al. 2015 looked for whole galaxies too faint for their rotation. Lacki 2018 worked out how partly covered galaxies would look. Zackrisson et al. 2018 looked for single stars too faint for their color, Suazo et al. 2022 for such stars with heat, Carrigan 2010 for regions gone dark in another galaxy.
- **On Skydex,** Troy (https://skydex.org/wise-swarm-excess-limits-206k-nearby-stars) looked for the warmth of swarms that cover a part of a star: at most about 1 in 460 of 206,420 stars has one that takes a tenth. Haden Wasserbaech (https://skydex.org/dwarfs-too-faint-for-their-distance) checked single dwarfs too faint for their distance, names three earlier searches, and found unusual chemistry in a fifth of these dwarfs.
- **In seti-tools,** "Debris-disk voids" looked for regions of 20 parsecs whose stars lack dust disks.

This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), Data Releases 3 and 4, processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. Data Release 3 came from the copy at MAST (Space Telescope Science Institute). Dust maps: Vergely, Lallement and Cox 2022 (https://ui.adsabs.harvard.edu/abs/2022A%26A...664A.174V), from copies of the VizieR service (CDS, Strasbourg); Edenhofer et al. 2024 (https://zenodo.org/records/8187943, CC BY 4.0). It also uses the Two Micron All Sky Survey (2MASS), a joint project of the University of Massachusetts and IPAC/Caltech, funded by NASA and the NSF, from IRSA.

Text and tables: CC BY 4.0. Program: Apache 2.0.
