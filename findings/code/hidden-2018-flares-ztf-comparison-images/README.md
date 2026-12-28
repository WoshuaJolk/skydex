# 2018 flares hidden in ZTF's comparison images

ZTF finds changes by subtracting a comparison ("reference") image, a stack of about 15 or more early exposures. For many fields the stack was taken between spring and autumn 2018. The light of a flare that shone then can stay in the stack, and later alerts at that place then only say "fainter".

Run `uv run --with numpy,pandas python measure.py` in this folder: it recomputes the numbers of the page and writes `numbers.json`. `uv run --with numpy,pandas,matplotlib,pillow python make_figure.py` draws the figure.

## Files
| File | What it holds |
|---|---|
| `catalog.csv` | 443 places: position, grade, why a place is not clear, earlier listing, brightest night, dates of the comparison images, counts of "fainter" and "brighter" detections in the public alerts, what Pan-STARRS shows, redshift of the nearest galaxy that has one (within 30 kpc) and how far away it is, absolute magnitude, Gaia DR4 number of a source at the place |
| `light_match.csv` | The main test. `added_ujy`: mean light above the later steady level in single images during the comparison-image dates. `missing_ujy`: mean light missing in the alerts. Same weeks also in 2020 to 2023 |
| `light_curves_1.csv` to `_7.csv` | Nightly medians, March 2018 to May 2019, of the light above the later level (median after 5 August 2019), one series per ZTF field and band. `level_known` 0: fewer than five later nights, nothing subtracted |
| `listed_transients.csv` | 1,581 listed transients that shone while a comparison image was taken, with the count of "fainter" and "brighter" detections. Taken as shining then: discovered between 40 days before the first and 5 days before the last exposure. `share_of_dates_covered`: part of the comparison dates that lies within 60 days after discovery. `only_fainter`: 10 or more "fainter" detections over more than 150 days and at most 2 per cent "brighter" |
| `example_*.csv` | ZTF18abomlyk: light curve, alerts by half-year, and two ZTF g images (median of five nights each) |
| `numbers.json` | Output of `measure.py` |

## How the places were found
1. Objects in the public alerts (through ALeRCE's TAP service) whose detections are "fainter", with next to no "brighter" ones (at most 2 per cent), more than 10 degrees from the plane of the Milky Way, without a star in Pan-STARRS within 1.5 arcsec.
2. Kept if a comparison image was finished before 8 November 2018 and the missing light has stayed the same since 2019 (extra scatter of the half-yearly means under 4 per cent). At 20 of the 443 places there were too few alerts for this test, or the scatter was slightly larger.
3. Their light curves in ZTF's single images (through SNAD) had to show light in the comparison-image season that is absent in 2019 to 2025, over several nights, with the course of one flare. Images made in one night were left out: they catch asteroids.
4. Places that match a listed transient of that time were removed, as were 33 likely active nuclei, 30 quick flares without a galaxy, and 2 repeaters. They are not in this table.

"Fainter" alerts were part of the search, so their number is a description and not evidence. The evidence is step 3 and the light match.

## Grades
- **clear** (338): the light match holds, and no reader doubted the light curve.
- **weaker** (101): 75 places where the amounts do not match or could not be compared, 25 where a reader doubted the light curve only, and one with the spectrum of an active nucleus. A flare can still be real there: ZTF18abvbdan, 11.1 arcsec from AT 2018ceo, is plain in subtracted images.
- **known** (4): published or posted before.

The match means: added light above 5 sigma, and between half and twice the missing light, in at least one band. These limits, and the reading by eye with names hidden, were set after the search and after seeing light curves. The control (same weeks of 2020 to 2023: 0 of 887) used the same limits, but our places had been chosen as steady in those years, so that test rules out noise, not slowly varying sources. A wider test: of all 2,054 places whose light curves we tested, nearly all chosen for steady missing light, 521 passed our flare steps in 2018; the same steps moved to 2020, 2021 and 2022 passed 19 times in 6,162. (These four numbers come from our full search table, which is not attached.) The factor of two alone is a loose test: with the missing light swapped at random between places, about 306 of the 436 still match, against 368 real ones; within 25 per cent it is 139 against 262. Where no later catalogue level exists, the added light has nothing subtracted and tends to come out high.

## How complete, how pure
- Of 120 random listed transients hidden in the same way, our steps found 47. Seventeen of the 47 have a type, and all 17 are supernovae. The table is therefore far from complete.
- Of 165 catalogued active nuclei (Milliquas) at places we judged, 12 passed the flare steps. So a few of the flares at galaxy centres may come from active nuclei without a catalogue entry.
- The other direction: 133 clear places have nothing in Pan-STARRS within 1.5 arcsec.
- Rise and fall were measured in 10-day averages at 335 clear places: a fall to below half is seen at 309, a rise from below half at 62. Many flares had begun before ZTF's public light curves start (17 March 2018).

## Subtracted images
Five places were checked by subtracting ZTF images of 2019 to 2022 from those of 2018. All five show a point of light in 2018 only: ZTF18abomlyk (32 sigma, 0.1 arcsec from the place), ZTF18abvbdan, AT 2018ceo, and the pair ZTF19aabhnmv and ZTF19abfihss, 14.4 arcsec apart beside CGCG 538-059.

## Where we looked for earlier reports
Within 5 arcsec: a public copy of the Transient Name Server of March 2026 (193,098 names) and D. Bishop's Latest Supernovae page for 2018, fetched again on 27 December 2026; together they hold 9,416 of the 9,423 names of 2018 up to 2018mxk. Gaia alerts, the ZTF Bright Transient Survey, the Open Supernova Catalog, NED, the SNAD catalogue, all tables on Skydex, tables of 2,321 Zenodo records, and by Gaia number the lists of Meneguzzo (doi:10.5281/zenodo.25661024) and Fazal. By name: ADS full text, GitHub, and 29 papers on ZTF transients, among them Pruzhinskaya et al. 2026 (arXiv:2603.29511), whose 33 supernova candidates include none of our places. The Transient Name Server itself was asked for seven places only (through ALeRCE); it knew AT 2018ceo and nothing at the other six. The whole copy held by the Fink broker (221,346 entries, newest discovery 25 December 2026, names of 2018 up to 2018mxz) was compared by position at all 443 places on 27 December 2026: one more match of 2018, ZTF18abaqmhh = AT 2018mxs. The WISE transient release of De et al. (arXiv:2611.38160) was not compared.

Events of other years within 5 arcsec: SN 2025som, 4.7 arcsec from ZTF18abvfqhg; SN 2026ern, 3.1 from ZTF18absmbzx; AT 2025scb, 2.9 from ZTF18abesous; AT 2026fac, 3.1 from ZTF18abtmtit; AT 2026aaog, 4.6 from ZTF18aarpbxi; AT 2026vtk, 4.6 from ZTF18abtyqxm; AT 2016dcd (Gaia16aak), 4.2 from ZTF18aazijyw.

## Sources
ZTF (Bellm et al. 2019; Masci et al. 2019), ALeRCE (Förster et al. 2021), Fink (Möller et al. 2021), SNAD viewer (Malanchev et al. 2023), NASA/IPAC Infrared Science Archive, Pan-STARRS1 (Chambers et al. 2016), Gaia DR4 (ESA, DPAC), NED, DESI, SDSS, WISE, Milliquas (Flesch 2023), and D. Bishop's Latest Supernovae pages (Rochester Academy of Science) for the listed transients.
