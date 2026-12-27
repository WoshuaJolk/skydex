# The probable nova of 2007 in Pavo: files

`python3 numbers.py` works out the numbers of the entry again in about a second, without a network. `python3 numbers.py 2027-07-01` also prints the eclipses of that day, in UTC as seen from the Earth.

**About the predicted eclipses.** They use the published clock, middle of eclipse = BJD(TCB) 2457862.71868(58) + 0.144849117(31) × E, and turn it into UTC. That step agrees with the program library Astropy within about 4 seconds on four days of 2027. The error printed beside each time comes from the errors of the clock. It assumes that the period stays the same and that no leap second is added.

## Files

| File | What is in it |
|---|---|
| `gaia_passes.csv` | Gaia DR4, every pass from 2014 to 2019: star (`A` is the eclipsing one, `B` its neighbor, Gaia DR4 6647379746552422400), time (BJD, TCB), G magnitude, error. From our first study |
| `asas3.csv` | ASAS-3, all 768 pictures from 2001 to 2009: time (HJD), V magnitude in the smallest aperture, grade, field. An empty magnitude means that the picture exists and no star was measured there. From our first study |

## Not recalculated here

The program works out the period, the passes of Gaia, the light of ASAS-3 and the distance. These numbers of the page come from our study and are not worked out again: the clock of the eclipses (from Gaia and TESS together), the place of the light against the 70 control stars, the ultraviolet and infrared values and places, the 497 usable early pictures, the limits before the eruption, the tests and the comparison with other explanations.

## Two sets of numbers

We measured this star twice, with different programs. The page gives the numbers of the second version of our draft paper (24 December 2026). The first study is from 22 and 23 December. Both say the same about the star.

| What | On the page | First study |
|---|---|---|
| Period | 3.476379 ± 0.000001 hours, from Gaia and seven TESS sectors | 3.476384 ± 0.00001, from Gaia alone (first given with ± 0.000003, which was too small) |
| Light of 2007 and 2008, from A and from B | 0.26 and 5.86 arcseconds | 0.27 and 5.9 |
| Ultraviolet picture of 1 May 2008, from A and from B | 1.04 and 6.69 arcseconds (not on the page) | 0.79 and 6.5 |
| Ultraviolet light that was lost from 2008 to 2010 and 2011 | 0.49 to 1.01 arcseconds from A, 4.79 to 6.43 from B, 16 estimates | not measured |
| Near ultraviolet, May 2008 to August 2010 | 11.6 times fainter, from the magnitudes of the GALEX catalog | 2.54 ± 0.03 magnitudes, 10.4 times, by the second agent |
| Bluest smooth glow, far minus near ultraviolet | 0.84 magnitudes, with the full filter curves | 0.89, with one typical wavelength for each band |
| AKARI, from A and from B | 0.21 and 5.61 arcseconds | 0.22 and 5.66 |
| Distance | over 1.5 kiloparsecs at 99.7%, over 2.1 at 95%, both with Gaia's zero point | over about 2 at 95% |
| WISE at 4.6 micrometers, March and September 2010 | 0.185 and 0.096 millijansky, 1.9 errors (below) | 0.192 and 0.091, 2.3 errors |

## Small things that are not on the page

**Light curve.** The 151 measurements of 2007 and 2008 have 143 times the grade A, 3 B, 3 C and 2 D, and 23 more rows of those years are blank. All 65 rows of 2009 are blank. Two overlapping fields saw the star. The five apertures of the first point agree to 0.046 magnitudes. Overexposed readings do occur in ASAS-3, but they come out too faint, not too bright.

**Place.** The other ASAS-3 field has only 10 measurements of the star, 0.90 arcseconds from A and 6.38 from B. That is too few to help: 8 of its 64 control stars are as far off as B would require. In that field wrong places prefer the direction from B to A, and it alone would give 2.2% instead of less than 1%. The control stars of the main field lie 0.37 arcseconds from their true places in the middle case, 4.39 at most.

**Ultraviolet.** The two far ultraviolet values are 14.52 (1 May 2008) and 15.08 (22 July 2008). None of 51 field stars changed by more than 0.3 magnitudes from May 2008 to August 2010. A reviewer's cruder count allows star B at most 25% of the light, the finer one 10 to 14%. Swift's ultraviolet picture of 12 November 2012 has the source 0.17 arcseconds from A and 5.62 from B. On 13 November 2012 Swift saw the star brighten by about 0.8 magnitudes between two pictures. The first one was taken at the moment of an eclipse (phase 0.016). That fits an eclipse and does not prove it.

**Infrared.** AKARI: 0.989 jansky at 9 micrometers and 0.485 at 18. The place was scanned about 24 September 2006 and 22 March 2007, and we don't have the single times. In September 2006 the star was still faint in visible light, so March 2007 is far more likely. WISE, March 2010: 3.67 millijansky at 12 micrometers and 33.1 at 22, at 0.36 and 0.75 arcseconds from A. At 4.6 micrometers the light fell from 0.185 ± 0.037 to 0.096 ± 0.026 millijansky from March to September 2010. That is 1.9 errors, only a hint of cooling dust. A first version of this check had mixed two entries of the WISE lists and was corrected. Of 5,982 AKARI sources about as bright, away from the disk of the Milky Way and scanned at least five times, only this one was seen in less than a month in both colors. We chose that group after finding the source.

**The pair today.** In five TESS sectors light is already missing well before the middle of an eclipse. So some of the light that is eclipsed comes from at least 0.19 solar radii beside the white dwarf, about twenty times the size of a white dwarf. The old nova V728 Scorpii (3.32 hours) is similar. The shape of the light source stays open. In six of seven TESS sectors the missing light lies nearer to A than to B, but one TESS pixel is 21 arcseconds wide. Gaia caught two eclipses with a bright pass 107 minutes away: the star had lost 74.7 ± 1.0% and 74.4 ± 1.3% of its light, while B did not change. Outside the eclipses A flickers by 0.1 to 0.2 magnitudes, and from 2014 to 2019 it faded a little, by 0.04 ± 0.01 magnitudes a year (0.055 ± 0.018 by the second agent). In the first TESS test our sky pixels held some of the star's own light, so the first dips came out too shallow. The marks were passed before that was corrected.

**The star before 2007.** A list made from old photographic plates (GSC 2.3.2, middle year 1995.6) has a star 0.3 arcseconds from A, at magnitude 18.4 in red and 20.5 in blue light. We did not look at the plates ourselves.

**Other explanations.** A dwarf nova with this period would stand at 52 parsecs, or at 132 if it were two magnitudes brighter than usual. A black hole or neutron star with this period would stand at 329 to 656 parsecs. The average old nova at 7.6 kiloparsecs has a range of 4.8 to 12 for one magnitude either way, and the first point would then have a true brightness of -6.8 (-5.8 to -7.8). Novae peak at -7.5 ± 1.3. An ordinary nova and one that returns within decades can't be told apart here.

**Before the eruption.** The Solar Mass Ejection Imager (SMEI) looked at the place in five weeks from 27 September to 31 October 2006 and saw nothing. A light as bright as the first ASAS-3 point is excluded for October as a whole at 3.3 errors, or 2.1 if the scale of the survey is off by 0.3 magnitudes. It has no pictures of the place from early November 2006 to the middle of February 2007.

**Lists that could not have had it.** ASAS-SN, the Transient Name Server and Gaia's alerts began after 2007. K. Mukai's list of unconfirmed novae has only two entries from 2006 to 2008. That none of them names the star says nothing about the eruption.

**X-ray lists.** The lists of Swift, XMM-Newton and eROSITA have no entry within 15 arcseconds. eROSITA's public list covers this half of the sky, but that telescope was launched in July 2019 (Predehl et al. 2021, arXiv:2010.03477), twelve years after the eruption. For the other two we did not check at the time whether the telescope had looked here, so the lists alone say nothing. What says something is measured in the follow-up `no-x-rays-from-2006-to-2009`: Swift's monitor watched the place in every month from September 2006 to December 2008, and XMM-Newton passed over it in 2003, 2008 and 2009. Swift also had it in its pictures for 4,962 seconds in 2012 and 2013, while it looked for another source: 1 X-ray, where 1.2 are expected by chance.

**Spectra.** We found none that shows the lines of A in the archives of ESO, NOIRLab, SALT, SDSS-V, the Anglo-Australian Telescope and Las Cumbres. For Gemini we could not tell.

**A rule we did not follow.** The plan for Gaia said: no true brightness unless the parallax is 5 times its error. The page gives only limits.

**How blind the second agents were.** The one who searched the period again had seen the names of some of our files, not our number. The one who measured the ultraviolet pictures knew "probable nova" and the period of 3.48 hours, no ultraviolet result.

**Who asked for the test with star B.** An AI agent that had no part in the measurements and read the draft of our paper asked how often ASAS would place the light of B on A. That was after the results were known.

## Pictures

- `nuv-2008.webp`, `nuv-2010.webp`: NASA's GALEX, near ultraviolet, 1 May 2008 and 30 August 2010, through MAST. Cutouts of 41 by 41 pixels of 1.5 arcseconds, enlarged, both on the same scale of brightness. On the first one every star is stretched, because the place lay near the edge of the picture. The exposures differ (124 and 1,648 seconds), so the first one is grainier.
- `light-curve.webp`: our own figure.

## Credits

ASAS-3: G. Pojmański and the ASAS team, Warsaw University Observatory. Gaia: ESA/Gaia/DPAC. GALEX, TESS, WISE and Swift: NASA. AKARI: JAXA. Siding Spring Survey: Catalina Surveys. SMEI: UCSD. This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium, and of the SIMBAD database and the VizieR service, CDS, Strasbourg, France.

Our text and tables: CC BY 4.0. Program: Apache 2.0.
