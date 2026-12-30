# The eight open stars of the audit

`python3 recount.py` works out the numbers of the follow-up from the tables here (plain Python, no packages). "The audit" is the Skydex entry that this follows up; its tables and report are at https://github.com/rpinho/space (folder `aliens/gaia_dr4_dyson_audit`, Zenodo 10.5281/zenodo.25736487, CC BY 4.0).

## Which eight
92 stars of the audit's fresh sample pass its hard checks, 24 of them with light in both bands (12 and 22 micrometers). Nine of the 24 carry its hydrogen flag. Of the other 15 its report sets seven aside: four in the Pleiades (006, 012, 169, 239), one before the Orion cloud (047), two too bright for WISE (027, 224). Eight are left. For five of them (008, 017, 022, 153, 185) the report already lists neighbors.

## Where the light at 12 micrometers sits
The star's own light is taken off, then the center of the rest is measured against Gaia's place, moved to 2010.

| Star | Away from the star, arcsec | Error | At most | Answer |
|---|--:|--:|--:|---|
| 008 | 0.39 | 0.32 | 0.82 | can't tell |
| 017 | 0.33 | 0.17 | 0.58 | on the star |
| 022 | 7.68 | 0.18 | 7.98 | beside |
| 051 | 0.16 | 0.12 | 0.32 | on the star |
| 095 | 0.80 | 0.45 | 1.44 | can't tell |
| 153 | 0.13 | 0.15 | 0.39 | on the star |
| 185 | 5.71 | 0.55 | 6.59 | beside |
| 283 | 1.16 | 0.77 | 2.24 | can't tell |

The limits for the three answers were fixed before (they stand in `centers.py`). The program and its tests are those of our follow-up on the page `hestia-anomalous-ir-excess-k-dwarfs`: of 40 known disk stars it puts 30 on the star and one beside it, eight can't be told and one was lost at the edge of its picture (`disks.csv` there).

**Hephaistos D as a test.** Webb's galaxy stands 1.1 arcsec from the star today. The star moves, so in 2010, when WISE took its pictures, the galaxy was 0.21 arcsec east and 0.59 north of it. We measure 0.69 east and 0.90 north, with an error of 0.46: on the galaxy's side (1.08 along the line to it, 0.35 off it), 0.6 arcsec or 1.2 errors from it. That agrees, but by its own limits the program answers "can't tell" here. The VLA's source stands 0.8 arcsec from the star. The LoTSS source lies 2.1 arcsec from Webb's galaxy (its own errors: 0.9 and 0.5) and is 12 arcsec long, so it may hold more than that one galaxy.

**All places are for 2010.** The stars' motions are taken into account for the table, for the 40 disk stars and for Hephaistos D.

## 022 and 185: two spots fitted together
- **12 micrometers** (`two_spots.py`, no limit fixed before). At 022 nothing is left at the star: -0.37, where 19 other places as far from the neighbor scatter by 0.30. AllWISE's value would give 1.35, so 5.7 errors more. At 185 1.59 is left, about AllWISE's own value (1.53), but the 19 other places reach up to 1.32. So 185 stays open at 12 micrometers. The light may sit at the star or at the small galaxy 6 arcsec away.
- **22 micrometers** (`at_22.py`). Nothing is left at either star: 0.025 +- 0.029 and -0.012 +- 0.042. AllWISE's values would give 0.127 and 0.147, so 3.5 and 3.8 errors more. The strengths were turned into magnitudes with one shift of 1.44, taken from the four strong stars (008, 017, 051, 153); after it they agree with AllWISE within 0.04. We had expected agreement within 0.3 without any shift, and that failed. This fit takes the stars' places of 2016; with those of 2010 the two values are 0.027 and -0.015.

## 017: the galaxy behind the star
The Legacy Surveys' catalog fits the galaxy as two pieces, 2.1 arcsec north and 1.9 south of the star (`galaxies.csv`). Its middle is hidden by the star. Halfway between the pieces it lies 0.2 arcsec from the 12-micrometer center, weighted by their light 0.4 to 0.6, depending on the color.

Its light adds up to r = 18.0. If all the heat is the galaxy's, it gives 0.90 times as much energy at 12 micrometers as in red light. The galaxies beside 022 and 185 give 0.27 and 0.64, worked out the same way. So this one would have to be rich in warm dust, or the star hides part of its red light. That is why we write "likely".

## 283: a second object
`second_object.py` fits one object and then two to the Legacy Surveys' pictures. The spot shape comes from 7 to 9 lone stars of the same picture.

| Color | Misfit, one object | Two | Largest misfit of a lone star, one object | Second object from the star | Its magnitude | Share of the star's light |
|---|--:|--:|--:|--:|--:|--:|
| g | 4.5 | 2.0 | 35.3 | 1.01 | 22.5 | 27% |
| r | 40.5 | 4.7 | 34.2 | 1.28 | 21.5 | 14% |
| i | 15.3 | 5.6 | 5.6 | 0.63 | 19.9 | 9% |
| z | 12.0 | 6.8 | 11.1 | 0.92 | 20.8 | 1.5% |

It lies to the northwest in all four. In g one object alone would do. The lone stars go through the same two fits. The strongest false second object farther than 0.5 arcsec from its star has 6% of the star's light in g, 3% in r, 4% in i and 2% in z. So the 27%, 14% and 9% here stand out, the 1.5% in z doesn't. The four magnitudes don't fit one ordinary object (r - i = 1.6, i - z = -0.9), so take the brightness in i with care. The star moved 0.57 arcsec from 2010 to 2018. If the second object stands still, it was 1.5 arcsec from the star in 2010 and 0.7 from the 12-micrometer center (0.9 errors); if it moves along with the star, 0.3. The four pictures come from `https://www.legacysurvey.org/viewer/fits-cutout?ra=197.591683&dec=-17.40143&layer=ls-dr10&pixscale=0.262&size=500&bands=r` (also g, i, z); they aren't attached.

## 008: the motion
90 in 100 of the 216 members near it (Luhman 2022, within 4 degrees) move by -13.3 to -9.1 km/s to the east and -17.7 to -14.7 to the north, 008 by -9.0 and -14.9 (its distance is uncertain by 8%). We allowed 1 km/s more on each side. Of 300 other stars at its distance that aren't on the member list, 5 move like that. 008 is on neither the member list nor the group's list of disks (Luhman 2022, AJ 163, 25).

## Names
Fresh_017 stands in the Las Campanas survey as LCRS B151458.8-022406, star and galaxy together. Neighbor of 022: AllWISE J033515.24-482846.5 = LEDA 487008. Neighbor of 185: AllWISE J024721.34-513510.8. Fresh_095: 2MASS J12474428-3816464. Fresh_051: 2MASS J06564821-5825117.

## Files
- `survivors.csv`: the 92, taken from the audit's `audit_fresh_150pc.csv`. `neighbors.csv`: AllWISE sources within 25 arcsec of each.
- `stars.csv`, `pictures.csv`: pieces of WISE's 12-micrometer pictures; `centers.py` makes `centers.csv` from them. `make_pictures.py` shows how they were cut out.
- `spot-shapes.csv`, `two_spots.py`, `at-12.csv`; `pictures-22.csv` (022 and 185 only), `at_22.py`, `at-22.csv` (all eight, with AllWISE's magnitudes).
- `galaxies.csv`: the galaxies at 017, 022 and 185 (Legacy Surveys DR10 catalog; east and north from the star's place of 2016).
- `gaia-stars-283.csv`, `second_object.py`, `second-object-283.csv`.
- `group-members.csv`, `field-stars-008.csv`: Luhman's members and Gaia DR3 stars around 008.
- `hephaistos-12-micron.csv`: the seven Hephaistos stars, measured the same way.

`centers.py`, `two_spots.py`, `at_22.py` need numpy (the first two also scipy), `make_pictures.py` and `second_object.py` also astropy.

## Sources
AllWISE pictures and catalog (NASA/IPAC, copy at Amazon). Pictures: Legacy Surveys / D. Lang (Perimeter Institute), DR10, CC BY 4.0. Gaia DR3 and DR4 (ESA). LoTSS DR3. SIMBAD and VizieR (CDS). Places of the galaxy at Hephaistos D: Zackrisson and others 2026, arXiv 2607.09460, table A1.
