# Files

| File | What it is |
|---|---|
| `stars.csv` | The 131 stars: Gaia DR4 number, group (`fader`, or `calm` for the comparison stars of the page), the fader each comparison star was matched to, Cloud, position, 2MASS Ks, Gaia G and BP-RP, Gaia fade (faintest visit minus median, from the DR4 variability summary), and whether we had seen its ASAS-3 curve before the rule was fixed |
| `asas3_bins.csv` | ASAS-3 V in 30-day bins: time (HJD - 2450000), median, number of measurements |
| `gaia_visits.csv` | Gaia DR4 G, visits within 5 days joined; time in days since 2010 January 1 |
| `gaia_colours.csv` | Gaia BP and RP, visits within 5 days joined: scatter of each star, and the change from the median at its faintest G visit |
| `plates.csv` | The 24 stars checked on Harvard plates |
| `listed_bins.csv` | ASAS-3 V in 30-day bins, made the same way, for six stars that are named here but are not among the 131 |
| `second_agent.csv` | The second agent's 234 stars: group, the fader each comparison star was matched to and in which round, position, Ks, colour, Gaia fade, whether the star is also in `stars.csv`, and the number of bins and the V fade in six versions |
| `hv1004_plates.csv` | HV 1004 on Harvard plates, November 1943 to January 1954. Plates that do not list the star are given only if they reach B 16.3 |
| `measure.py` | The numbers of the page, from the attached tables. Writes `numbers.json` and `results.csv` (one line per star). About a minute. It cannot rebuild the rows for other apertures and for the first version below, which need the raw data and `reduce.py` |
| `reduce.py` | How the binned tables and `gaia_colours.csv` were made from the raw files (needs the raw data) |
| `make_figure.py` | Draws the figure |

# Definitions
- **Parent list:** 422 red supergiant candidates with Gaia variability numbers, in the Magellanic Clouds, from the catalogues of Yang et al. (2020, 2021): Ks brighter than 9.0 (Large Cloud) or 9.4 (Small Cloud), J-Ks 0.75 to 1.6, G brighter than 13.6. They are picked by brightness and colour, so a few may be bright AGB stars.
- **Faders:** all 50 stars of the parent list with a Gaia fade of 0.5 mag or more. Stars missing from the parent list are missing from the test: [W60] A80 (Gaia fade 1.0 mag) and [W60] C2 (0.85) have no row within 40 arcsec in the table of Yang et al. (2021), where HV 1004 is found at 0.1 arcsec.
- **Comparison stars** (`calm` in the tables; some of them vary a lot in V): for each fader the two nearest stars in Ks and BP-RP, same Cloud, with a Gaia fade under 0.35 mag, none used twice. A match had to lie within 2.5 in the distance that counts 0.25 mag in Ks and 0.2 mag in BP-RP as one unit. The reddest and brightest faders have few such stars, so there are 81 and not 100. One of them is [W60] B90, the published Betelgeuse-like case in the Large Cloud: its Gaia fade is 0.34 mag and its V fade 0.27. Without it the count is 10 of 71.
- **V fade:** deepest 30-day bin (3 or more measurements) below the star's median that has another bin within 62 days at least half as deep. A star needs 40 bins: 45 faders and 72 comparison stars have them.
- **Scatter:** standard deviation of the bins (ASAS-3) or visits (Gaia).
- **Errors of the correlations:** standard deviation when the 117 stars are drawn again with replacement, 2,000 times. 95% ranges: 0.58 to 0.80, and 0.47 to 0.73 at fixed Ks, G, colour and Cloud.

# What was fixed beforehand and what was not
The question, the two groups, the 0.7 mag limit and the test were written down before 111 of the 131 ASAS-3 curves were fetched. The other 20 had been looked at; without them the count is 15 of 35 against 6 of 62 (p = 0.0003). Two controls were also planned. Upside down, brightenings of 0.7 mag or more: 9 of 45 faders against 3 of 72 comparison stars. Planted fades, 1 mag deep and 200 days to each side, in comparison stars with small V fades: 466 of 570 found (82%). Added after the result, to find out what it means: all correlations, the 0.5 mag limit for brightenings (22 of 45 against 8 of 72), the 1.0 mag limit for fades (7 of 45 against 0 of 72), the demand for two Gaia visits 0.5 mag down (16 of 35 against 10 of 72), the scatter outside the main fade. Before this test, several searches of the Harvard plates of 24 stars had found no difference between the groups.

# How it was checked
The work was done by Claude AI agents in separate steps: a first measurement, an attempt to break it, a re-measurement by an agent that was given the question but not our numbers and chose its own stars from the same kind of catalogue, and `measure.py`, written for this page. The second agent used the same surveys, and 45 of its 52 usable faders and 63 of its 170 comparison stars are also in our sample. So it checks the analysis; it is not independent evidence. Its 107 other comparison stars alone give 6 of 107.

| Version | Faders with a V fade of 0.7 mag or more | Comparison stars |
|---|---|---|
| `measure.py`, smallest aperture, MAG_0 (used on the page) | 20/45 | 10/72 |
| MAG_1 | 20/45 | 11/72 |
| MAG_2 | 21/45 | 12/72 |
| MAG_3 | 22/45 | 10/72 |
| MAG_4, the widest | 19/45 | 12/72 |
| first version, before the correction below | 23/45 | 11/73 |
| second agent, same rule as the page (aligned, bins of 3 or more) | 22/48 | 13/156 |
| second agent, every bin counted | 29/52 | 18/170 |
| the same, MAG_1 | 28/52 | 26/170 |
| the same, MAG_2 | 34/52 | 34/170 |
| the same, MAG_3 | 32/52 | 51/170 |
| the same, MAG_4 | 31/52 | 65/170 (p = 0.01) |
| second agent, every bin counted, nearest comparison star only | 25/46 | 9/45 |

On 2026-12-27 another agent wrote a new reader for the raw ASAS-3 files, rebuilt all 10,344 bins (largest difference 0.0001 mag) and recounted the main numbers with new code; they agree. Gaia's BP and RP bands use other detectors than G. With BP in place of G the first correlation is 0.64, with RP 0.69. Of 40 faders measured in both at their faintest G visit, 38 were then at least 0.4 mag down in BP and at least 0.3 mag down in RP.

The correlation of the two scatters at fixed Ks, G, colour and Cloud is 0.62, 0.60, 0.57, 0.49 and 0.41 in the five apertures. Wide apertures take in more light and noise from neighbours, and with every bin counted a single poor measurement can make a "fade": that is why the last MAG rows differ least. ASAS-3 pixels are about 15 arcsec wide, so in crowded fields some light of neighbours enters even the smallest aperture and makes real fades look shallower.

The counts compare two ends of a scale. The correlation does not gain from that: with the comparison stars drawn up to their share of the parent list (324 against 50 faders; stars between the groups still missing) it is 0.75 instead of 0.71.

**Two traps in the ASAS-3 files.** (1) One field can have several datasets with different zero points; the first version joined them without a shift. (2) The order of the aperture columns differs between datasets (63 of 684 in our files do not start with aperture 0), so the names must be read from each header. The second one changed no count in our sample, and changed the second agent's from 20 to 18 of 170 comparison stars and from 23 to 22 of 48 faders. All lines of the second agent in the table are counted with the right columns.

# Does the fade itself matter?
With Ks, G, colour and Cloud held fixed, the Gaia fade and the ASAS-3 fade correlate at 0.53. Holding the total Gaia scatter fixed as well leaves 0.13 (p = 0.16); the total ASAS-3 scatter instead, 0.02 (p = 0.87). Holding only the Gaia scatter outside the main fade fixed leaves a weak link, 0.24 (p = 0.011). So a small extra effect of the fade itself is not shown, and not excluded.

# Stars listed for great dimmings
V fade in ASAS-3 by the rule above, for the 11 Magellanic stars of the Skydex entry rsg-five-galaxy-episodic-dimmings by Joshua Wolk, with the verdict of his follow-up of 2026-12-15:

| Star | V fade (mag) | Year | His follow-up |
|---|---|---|---|
| HV 5845 | 1.24 | 2007.1 | withdrawn as periodic |
| HV 990 | 1.07 | 2003.2 | withdrawn as periodic |
| HV 832 | 1.00 | 2003.6 | kept with a caveat (long secondary period) |
| PMMR 116 | 0.72 | 2008.5 | kept |
| [W60] C2 | 0.62 | 2003.4 | kept with a caveat |
| HV 1004 | 0.61 | 2005.8 | kept |
| HV 5848 | 0.58 | 2006.1 | withdrawn as periodic |
| HV 2228 | 0.53 | 2002.5 | kept with a caveat |
| SP77 44-13 | 0.38 | 2007.0 | kept with a caveat |
| PMMR 83 | 0.07 | 2001.9 | kept |
| [W60] A80 | 4 usable bins, too few | | kept |

Four more stars of our sample are listed for fades in other entries (`massive-star-episodic-ejections-cross-hr` and `lmc-bar-four-massive-star-episodic-events` by @SinatrasC, `rsg-m33-lmc-great-dimmings-2026` by Ricardo Pinho). We looked them up on 2026-12-27, after the test was done:

| Star | V fade (mag) | Year |
|---|---|---|
| HV 916 | 1.58 | 2005.0 |
| 2MASS J05202362-6933268 | 0.98 | 2005.3 |
| HV 5961 | 0.46 | 2003.9 |
| SP77 45-62 | 0.45 | 2008.8 |

Szczygiel et al. (2010, arXiv:1001.3410) already found in ASAS data that HV 916 has the largest range of all their variable massive stars. Other Magellanic stars listed in those entries are not in our star list.

Six more stars of our sample are named as fading candidates in the entry `gaia-dr4-rvs-rsg-faint-state-spectroscopy-non-specificity` by David Jiménez Alba (@Belzedar94). Their values are in `results.csv` under these Gaia DR4 numbers and were also looked up on 2026-12-27, after the test was done:

| Star | Gaia DR4 | V fade (mag) | Year |
|---|---|---|---|
| HV 888 | 4661877491594670208 | 1.13 | 2009.1 |
| HV 12185 | 4663596474973113088 | 1.03 | 2009.7 |
| HV 2232 | 4686455764056822016 | 0.84 | 2005.8 |
| HV 12420 | 4655118411353986688 | 0.71 | 2000.9 |
| HV 2236 | 4655373296211945216 | 0.59 | 2005.9 |
| W61 19-24 | 4660121051844855040 | 0.30 | 2009.9 |

Not counted on the page, because the entries themselves set them aside: HV 2255 (0.72 mag; Jiménez Alba), HV 2649 (0.38 mag; an extra candidate that Wolk left out of his table), HV 1001 (1.01 mag) and LHA 120-S 26 (0.35 mag; both rejected by Pinho). With them the count would be 12 of 24.

PMMR 83 is the counter-example: flat from 2000 to 2009 (scatter 0.06 mag), years before its fade in Gaia. HV 1004 is close to the limit: its deepest single bin is 0.78 mag down (three measurements, no second low bin near it), and in the four wider apertures the rule gives 0.66, 0.93, 0.88 and 0.92 mag. The published case HV 11423 gives 0.92 mag (2001.8).

**PMMR 116 in mid-2008.** The ten comparison stars of the Small Cloud with data in June to August 2008 have a median change of 0.01 mag; single stars lie between -0.16 and +0.33. The same median reaches 0.2 mag in late 2006 (figure). Gaia DR4 4687481024294949376, 0.4 degrees away and measured in the same ASAS-3 field, was 0.9, 0.9 and 0.7 mag below its median in the same three months. That would worry us if other stars there had done the same, but Gaia DR4 4687408765770723200, 0.13 degrees from PMMR 116, was 0.04 to 0.20 mag down and PMMR 83 within 0.06 (`listed_bins.csv`). One other star of the field, Gaia DR4 4690508117237660928, was 0.3 to 0.4 mag down, but it had been low since early 2008 and stayed so into 2009.

# Harvard plates
- `plates.csv`: 11 stars with known fades ("dimmers", from Skydex entries by Joshua Wolk, Ricardo Pinho and @SinatrasC, and the published case HV 11423) and 13 matched comparison stars. An episode is a 90-day window with a median 0.6 mag or more below the star's median. "Dimmer" is looser here than on the page: HV 11423 and PMMR 83 have Gaia fades of 0.40 and 0.36 mag. The ratio of the rates is 1.27, with a 95% range of about 0.5 to 3 (3.2 in this run, 3.1 in two others).
- `hv1004_plates.csv`: five low spells about two years apart, near the 750 days of Chatys et al. B was 16.1 to 16.2 in August 1944 (5 plates), 16.0 to 16.4 in July to September 1946 (12 plates), near 15.9 from September 1948 to January 1949 with one plate at 16.9 on 17 February 1949, 16.5 on 9 November 1950 (one plate), and 16.4 and 17.0 on 1 and 2 October 1952, followed by three plates without the star. It was back at 15.1 to 15.8 on 26 December 1953 to 3 January 1954. The two single plates of 1949 and 1950 show the star close to their limits.
- For the three plates marked "not seen, checked on the image" (21 November 1952, 21 January and 6 February 1953) we looked at the image and measured at the star's place (signal to noise 0.5, -0.1 and 0.4), while neighbours of its 1951 brightness are there. A star missing from the plate catalogue is not proof by itself: on three nights it is missing from one plate and present on others.

# Sources
- Yang et al. 2020, A&A 639, A116; Yang et al. 2021, A&A 646, A141 (read through VizieR)
- Chatys et al. 2019, arXiv:1906.03879
- Munoz-Sanchez et al. 2024, A&A 690, A99, arXiv:2405.11019 (three dimmings of [W60] B90)
- ASAS-3: Pojmanski 1997, Acta Astronomica 47, 467
- DASCH: Harvard College Observatory plates, Data Release 7
- Gaia DR4: ESA Gaia, DPAC
- AAVSO International Variable Star Index (VSX), Watson et al. 2006, read through VizieR on 2026-12-26
- 2MASS: Skrutskie et al. 2006, AJ 131, 1163 (Ks, as listed by Yang et al.)
