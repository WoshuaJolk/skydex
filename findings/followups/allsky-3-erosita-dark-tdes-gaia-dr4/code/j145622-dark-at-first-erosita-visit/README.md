# Files

`python3 recount.py` needs no packages. It counts the photons of the first visit again, repeats the test with ten sources, and works out the dates, the days at rest and the factors.

- `photons.csv`: the photons of 0.2 to 2.3 keV within 240 arcseconds of J145622 and of each of the ten test sources, from the first pass (tile 225120), 2,296 rows. A photon near two of the places has two rows. East and north are arcseconds from the place. `day_mjd` is the time of arrival.
- `places.csv`: the eleven places. `photons_by_the_list` and `light_by_the_list` (erg/s/cm²) are from eROSITA's first catalog (Merloni and others 2024, VizieR J/A+A/682/A34). `seconds_in_view` is from the public exposure map.
- `neighbors.csv`: known sources 30 to 300 arcseconds from the places. The background leaves out 45 arcseconds around each.
- `visits.csv`: the five visits to J145622, in 10⁻¹³ erg/s/cm². All values but one are from eRO-ExTra (Grotova and others 2025, VizieR J/A+A/693/A62). "Our count" is the limit that `recount.py` prints.
- `j064449.csv`: the four visits to J064449 in the same catalog.
- `marks.md`: the question, the way and the marks, unchanged, as written on 30 December 2026 before any photon was counted. "Ground" there means background.
- `make_tables.py`: cuts the first three tables out of the public files. The photon list has 19 MB, the exposure map 36 MB.

**How the test sources were chosen.** From the catalog's sources within 45 arcminutes of J145622: seen clearly (likelihood above 10), inside the tile, no neighbor within 90 arcseconds, and of these the ten nearest in brightness to J145622 in August 2020.

**The share in the circle.** A circle of 30 arcseconds catches only part of a source's light. The usual share, 0.71, is the middle value of the ten. It goes into the 126 photons and into the limit alike.

**The conversion.** 1.074 × 10¹² photons per second for 1 erg/s/cm², the factor of both catalogs. It assumes a photon index of 2.

**Exposure.** The map is the one for 0.6 to 2.3 keV. The one for 0.2 to 2.3 keV gives 267 seconds instead of 269. With it the 126 photons become 125, and the factor of ten stays.

**The limit.** 12.5 photons, one-sided (Poisson). Other usual ways give 12.5 (Bayes, flat), 12.8 (Feldman and Cousins) and 13.4 (two-sided), so factors of 10.1, 9.8 and 9.4.

**The two wide test sources.** The first catalog's column EXT gives them 39 and 17 arcseconds, and 0 for the other eight.

**Second release.** 103 ± 11 photons in all three passes together: 3eRASS J145622.7-283851 in VizieR J/A+A/712/A171 (Ramos-Ceja and others 2026). It has no photon lists.

**Older X-ray looks.** eRO-ExTra lists three, all without a detection: MJD 48102 (ROSAT), 53775 and 55406 (XMM-Newton).

**Optical peak.** MJD 58673 is the brightest of Gaia's looks in `gaia_hostsub.ecsv` of the page's first follow-up. The looks before and after it are on MJD 58661.2 and 58710.3.

**Not counted again here:** the count of the second agent (5 photons, 2.7 expected), which is copied from our records.

Data: eROSITA-DE first data release (HEASARC's copy), VizieR. Tables and programs: CC BY 4.0.
