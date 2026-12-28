# HD 168769 and the listed passes: tables and program

`python3 check_pass.py` (plain Python 3, no other packages, about 3 seconds) calculates again:

- the pass of HD 168769 for every motion in the first table of the entry, on a straight line and with the pull of the Milky Way
- the pass if both motions were wrong by about 3 mas a year in each direction, or if nothing were known about the companion's motion
- how far the companion should have moved against the bright star since 2016, and which motion a pass within 1 parsec would need
- the other listed passes from the plain motions, van Maanen's star with both speeds, HD 32816 with both speeds
- the count of the words

| File | What it is |
|---|---|
| `listed_passes.csv` | The 13 judged stars, two that can't have come that close at any speed ("not counted") and four without a 26-year motion ("not judged"). What each list says, our distance with its 90% range, the time, the word |
| `motions.csv` | What the program starts from: place, distance, three motions, speed |
| `companion.csv` | The companion of HD 168769 in Gaia's third and fourth release |

**Columns.** Distances of passes in parsecs. `when`: million years from now, minus means past. `parallax` in mas (thousandths of an arcsecond), distance in parsecs = 1000 / parallax. `pmra`, `pmdec`: motion across the sky to the east and to the north, mas a year. `_1991`: Hipparcos. `_26`: from the places of Hipparcos and Gaia, about 26 years. `_gaia`: Gaia's few years. All motions are turned into the frame of Gaia's fourth release, so they differ from the published tables by up to 0.1 mas a year. `speed`: along the line of sight, km/s, plus means going away. `ruwe`: Gaia's mark for the fit, 1 is good. `closest_listed`: the smallest value of the lists beside it. Empty: not in that list, or not calculated.

**The lists.** Bailer-Jones 2015 (arXiv 1412.3648), 2018a (1708.08595), 2018b (1805.07581), 2022 (2207.06258). StePPeD 3.3 (Dybczyński and others). Maeda (doi:10.5281/zenodo.24850995). Vats (doi:10.5281/zenodo.24885340). Taylor (doi:10.5281/zenodo.24995120). guillochon (github.com/guillochon/gaia-dr4-ideas). exploringtheuniverse (github.com/Zer0codestuff/exploringtheuniverse). Two more lists, by Fish (doi:10.5281/zenodo.24773407) and Ranzoni (doi:10.5281/zenodo.25665675), hold none of these stars. Bobylev and Bajkova 2021 (arXiv 2104.10487) came to our notice only after the calculation: HD 168769 at 0.97 parsecs, van Maanen's star at 0.97 to 1.02.

**Not calculated again here:** the 90% ranges and the chances, which need the search for unseen companions, the tests on real pairs and invented stars, and the search for passes that everybody missed. The program uses the star's 26-year motion without unseen companions. So its values differ a little from ours where such a companion may matter (HD 102928, HIP 85661, Gamma Microscopii), and its distances for HIP 85661 and HIP 91012 leave out the companions that Gaia sees there.

**Masses.** 0.89 and 0.54 Suns, from brightness and distance. The model of the Milky Way follows Bovy 2015.

**Credit.** Gaia (ESA, DPAC; fourth release through GAVO, dc.g-vo.org). Hipparcos (ESA 1997, van Leeuwen 2007). Motions: Brandt 2021 (VizieR J/ApJS/254/42). Speeds: Gaia; van Maanen's star after the table of Brandt 2021. Lists: their authors, see above. Our tables: CC BY 4.0. Program: Apache 2.0.
