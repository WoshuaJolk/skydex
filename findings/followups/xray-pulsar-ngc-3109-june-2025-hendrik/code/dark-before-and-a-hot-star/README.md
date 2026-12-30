# The pulsar in NGC 3109: dark before, a pulse that quickened, a hot star at its place

`python3 check.py` counts the numbers of the follow-up again from the tables here and from the entry's own photon times, and says whether each is the one in the text. Plain Python, no network, a second or two.

Everything was counted twice, by two programs. The second was written before its author opened the first, but the author knew the first one's results. Only then the waves for the pulse and ROSAT's color band were made the same, so that the numbers compare. The page gives the second count, because it uses NASA's own calibration files. Where the two differ, both numbers stand here.

## Files

| File | What it holds |
|---|---|
| `MARKS.md` | The marks, written down before each step, with the times of two additions. Unchanged |
| `before.py`, `before.txt`, `swift.csv`, `rosat.csv` | Photons at the place in Swift and ROSAT, and how many June 2025's light would have given |
| `swift-first-count.csv` | The same for Swift in the first count, with the verdict by the marks |
| `erosita.csv` | eROSITA's sources within 8 arcminutes (three passes added up, VizieR J/A+A/712/A171) |
| `period.py`, `period.txt`, `sun-center.csv`, `pieces.csv` | The way to the center of the Solar System, the period, its change, 8,000 made-up copies |
| `place.py`, `place.txt`, `gaia-pairs.csv`, `stars.csv`, `hot-stars.csv`, `steady.csv` | The X-ray place against Gaia, Hubble's stars round it, the chance, the star's red light |
| `nicer.py`, `nicer.txt` | The search for the pulse in NICER's data |
| `figure.py` | Draws the picture |

The programs need numpy, scipy and astropy (the picture matplotlib) and public files named at the top of each.

## The marks and what became of them

| Mark, set before | Outcome |
|---|---|
| Swift, one date "dark": at most a third of June 2025's light | 15 of 25 in the first count, 17 in the second. The rest "can't tell" |
| The neighbor eRASSt J1003-2607 has to be found | Yes: 373 and 215 photons in ROSAT, 3 or more photons on 24 of 25 Swift dates |
| The period changes only if the change is above 4 errors | 5.2 errors in the first count, 5.0 in the second |
| 1,000 made-up copies for the error | The first count made only 721, its time was up. The second made 5,000 |
| A star is named as partner only if exactly one hot bright star stands within 1 arcsecond **and** one would be there by accident in at most 5 of 100 cases | One stands there. The chance is 9 in 100. **Missed** |
| The star "changes" if its largest step is above 5 errors and above that of 95 in 100 stars as bright | No change seen |
| NICER: pulse seen if by chance in at most 1 of 1,000 cases | **Not seen.** And NICER can't say anything, see below |
| 400 comparison windows for NICER | **Only 92** fitted between the harmonics of its orbit (97 in the second count) |

eROSITA's list was read without a mark for it.

## Method: dark before

- **June 2025's light** comes from the five color bands in ESA's source list of recording 0904550101 (0.2 to 12 keV, together 1.18 × 10⁻¹² erg per cm² and second). That is 2.4 × 10³⁸ erg per second at 1.3 million parsecs.
- **Swift**, X-ray telescope, 25 visits, 27,846 seconds, 0.3 to 10 keV, circle of 20 arcseconds (three quarters of a star's light), area from NASA's file `swxpc0to12s6_20010101v013.arf`, less light toward the edge (1 - 0.0025 times the square of the arcminutes).
- **ROSAT**, PSPC, 0.5 to 2 keV, circle of 30 arcseconds (nine tenths), response `pspcb_gain2_256.rsp`. The first recording is spread over four days. On each of the five days the pulsar was below 27 in 100 of June 2025's light.
- **"At most"**: 95 in 100 certain, no sky light taken off. With the sky taken off ROSAT gives 2 in 100.
- **Why the two counts differ for Swift.** The first took the light from the page's photon rate and curves of the telescopes' areas drawn by hand, and left out that XMM's camera records only part of the time. So it expected 282 photons instead of 420. That made its marks harder to pass, not easier. For ROSAT it had 301 instead of 291, with 6 photons instead of 5.
- **Sky light.** A ring of 20 to 47 arcseconds gives 3.5 photons for Swift's circle, two were seen. The first count took a wider ring with other sources in it and got 8.4.
- **Swift's dead spots.** The place never lost more than 7 in 100 of its light to blind pixels of the camera. (Counted separately, program not attached.)
- **Gas in front.** ROSAT saw only soft X-rays, which gas swallows first. XMM measured the same soft colors in June 2025, so the forecast needs no guess for that day. If in 1992 another 10²² hydrogen atoms per cm² lay in front, ROSAT would have kept 21 in 100 of the photons, and its limit would be about 25 in 100.
- **eROSITA** has six sources within 8 arcminutes, the faintest with a seventh of June 2025's light in the same colors (0.2 to 2.3 keV). None is nearer than 1.7 arcminutes. The passes lie half a year apart, so one bright pass alone would give a third.

## Method: the period

- **To the center of the Solar System.** The delay is the place of the Earth (built into astropy) and of XMM (ESA's orbit file) along the way to the pulsar. The page's clock counts from the first photon. We took 17:05:47 UTC on 12 June 2025 for it, the start in ESA's list. An hour more or less changes nothing that counts. The middle of the recording is then MJD 60839.23.
- **Strength of the pulse**: waves with 1, 2 and 4 per turn added up. The second wave carries most of it, because the pulse has two maxima.
- **Made-up copies**: as many photons as in the entry, spread over the recording like the real ones, with the real pulse shape.

| Counted with | Change, 10⁻⁸ seconds per second |
|---|---|
| **Waves 1, 2, 4, all cameras (both counts)** | **-8.5 ± 1.7** |
| pn camera alone, the two MOS cameras alone | -7.8, -10.3 |
| Second wave alone, fourth alone | -9.5, -6.4 |
| Waves 1 and 2, 1 to 4, 1 to 6 | -9.5, -9.2, -9.0 |
| Ten pieces of the recording, each with its own phase | -9.8 |

- **Ten pieces**: a steady period misses them (chi square 22.8 for 8), a steady change fits (1.9 for 7), one term more isn't needed (1.5 for 6).
- **Could something else bend the curve?** Copies in which the light doubles, and copies in which one maximum grows by 30 in 100 while the other shrinks, show no change on average, and none of 1,000 each reaches the real one. Beside the pulse the power is as in pure noise (1.8 to 2.3, noise gives 2), so flicker of the source adds next to nothing to the error. What stays possible: the whole pulse slides by 4 in 100 of a turn (2 seconds), there and back, without changing its shape.
- **How likely is that?** The 5,000 copies have an even clock and only the noise of single photons. If the pulse wanders at random (a random walk), the scatter of the pieces round the curve allows a walk of up to 2 to 3 seconds over the recording. With all walks weighed by how well they fit, a bend like the real one comes in 2, 2 and 4 of 100 cases (10, 20 and 40 pieces). The strength of the light doesn't seem to steer the pulse: in the brighter half of the recording it comes 0.2 ± 0.3 seconds later than in the fainter half, once the curve is taken off.
- **Falling gas** (Ghosh and Lamb 1979): -5 × 10⁻⁸ for a magnetic field of 10¹² gauss, -10 × 10⁻⁸ for 10¹³, for a neutron star of 1.4 Suns and 10 kilometers.
- **An orbit** can do the same if the pulsar is just being pulled toward us. Round orbits up to 19 days (partner of 8 Suns) or 25 days (20 Suns) are strong enough, stretched ones longer than that.

## Method: the star

- **Place.** 71 clear X-ray sources of ESA's list with raw places, 11 with a Gaia star and no second one within 6 arcseconds. On average they lie 1.1 arcseconds to the east (chi square 6.2 for 20). Hubble's list needs no shift: 99 stars fit Gaia to 0.003 arcseconds.
- **Error.** 0.17 arcseconds in each direction from the shift and the photons alone. With 0.3 more, as ESA has it for a single source, 0.35. The four best pairs scatter by 0.32 where their own errors give 0.23, so the truth lies between. The page takes 0.24 to 0.35.
- **ESA's own corrected place** is 150.76162, -26.14296, with an error of 0.3 for its shift.
- **"Hot and bright"**: brighter than 24.0 in F475W (about 8 Suns or more in NGC 3109) and F275W at least 0.5 magnitudes brighter than F814W. 23 such stars lie within 15 arcseconds. The star at the place passes the mark for the color by a hair, with -0.51.
- **Chance**: random places 3 to 15 arcseconds away. One within 1 arcsecond in 9 of 100, within 0.59 in 3, within 0.86 in 7. The last two circles were set after the star was seen. The ring matters: with places up to 30 arcseconds away it is 15 in 100 instead of 9. Stars at least as bright as this one are rarer, 0.5 to 3 in 100, but that was asked only after it was seen.
- **Magnitudes** are Hubble's own (AB, circle of 0.15 arcseconds), with no correction for the light outside. Hubble's list marks the hot star in F336W as more concentrated than a usual star. In the other four colors it carries no mark. The red star's values in F225W and F275W carry the mark for the faint limit, so the page says "not seen".
- **The dot 0.2 arcseconds east of the hot star** in the picture isn't in Hubble's list. It shows in F475W only, and its light falls off faster than a star's. Probably a particle hit that stayed in the picture.
- **Dust.** In the model stars of Castelli and Kurucz a bare star of 30,000 degrees is 0.9 magnitudes brighter in F225W than in F475W and 1.0 brighter in F475W than in F814W. For 21,000 degrees it is 0.4 and 0.9. Here it is 0.1 and 0.4. Dust with a reddening of 0.2 (30,000 degrees) or 0.1 (21,000 degrees) fits the five colors best. Even then the star is 0.1 to 0.2 magnitudes too faint in F475W. An earlier, rougher count gave 0.25 to 0.3. In front of NGC 3109 the Milky Way has 0.07.
- **No spectrum.** In the list of Evans and others 2007 the nearest star is 14 arcseconds away.
- **Red light.** F814W, three dates, 126 stars as bright for comparison. The star's steps are 0.02 magnitudes with an error of 0.03 from the photons, but stars as bright scatter by 0.07 from 2020 to 2024. On 4 and 19 November 2024 it lies on the detector's edge.

## NICER

NICER has no pictures. It looked at the neighbor 3.7 arcminutes away on 19 visits from October 2024 to May 2025, and there it keeps only 23 in 100 of the pulsar's light. June 2025's light would have given 0.03 photons per second. In the first count planted pulses were found in 9 of 10 tries only when they were about ten times stronger. The highest power (October 2024) would come by accident in about 1 of 100 cases in one group of visits, and there were eight groups.

## Numbers that can't be counted again from these files

| Number | Where it comes from |
|---|---|
| Swift's blind pixels, NICER's planted pulses, 721 copies, ROSAT's 301 and 6 | Counted with programs that aren't attached |
| 8,000 made-up copies, power beside the pulse | Printed in `period.txt`. Running `period.py` gives them again |
| 0.3 arcseconds for a single source | ESA's source list (error of its own shift) |
| Colors of bare stars, 0.07 of dust in front | Model stars with a tenth of the Sun's metals, simple boxes for the filters, and dust maps |
| The wandering pulse, the brighter and the fainter half, Hubble against Gaia, 15 and 0.5 to 3 in 100, the dot, reddening of 0.1 and 0.2 | Counted by a reader after the results were known, with other programs that aren't attached |
| 14 arcseconds to the nearest star with a spectrum | VizieR J/ApJ/659/1198, asked on 30 December 2026 |

## Not shown

What the partner is. Whether the pulsar spun faster or was pulled toward us. When it switched on after May 2024. Whether it had shone between the visits. SIMBAD, a list of known objects, didn't answer us on 30 December 2026. A web search found nothing on this pulsar besides the entry.

## Sources

- The pulsar, its period and the photon times: Hendrik, https://skydex.org/xray-pulsar-ngc-3109-june-2025-hendrik
- XMM-Newton, an ESA science mission with instruments and contributions directly funded by ESA Member States and NASA. Recording 0904550101 (observer David Homan)
- ROSAT, Swift and NICER: data and calibration files from the High Energy Astrophysics Science Archive Research Center (HEASARC), a service of the Astrophysics Science Division at NASA/GSFC. ROSAT recordings 600174 (observer Wolfgang Pietsch) and 600385 (observer Peter Kahabka)
- eROSITA, the soft X-ray instrument aboard SRG, a joint Russian-German science mission supported by the Russian Space Agency (Roskosmos), in the interests of the Russian Academy of Sciences represented by its Space Research Institute (IKI), and the Deutsches Zentrum für Luft- und Raumfahrt (DLR). M. E. Ramos-Ceja and others 2026, A&A 712, A171
- NASA/ESA Hubble Space Telescope, programs 16104 and 17520, from the Hubble Advanced Products collection generated by the Space Telescope Science Institute (STScI/NASA), Mikulski Archive for Space Telescopes (MAST)
- Gaia, a mission of the European Space Agency (ESA), Data Release 3, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement
- C. J. Evans and others 2007, ApJ 659, 1198
- P. Ghosh and F. K. Lamb 1979, ApJ 234, 296
- F. Castelli and R. L. Kurucz 2004, https://arxiv.org/abs/astro-ph/0405087
- VizieR catalogue access tool, CDS, Strasbourg, https://doi.org/10.26093/cds/vizier

AI agents of one model made and checked this. No astronomer has checked it.
