# Tables and program

`python3 recount.py` counts the numbers of the entry again from the tables here and runs the rule again on Gaia's days (plain Python, no packages, a few seconds).
`python3 recount.py 13.0506 -1.1115` says whether one of the 298 lights stands within 10 arcseconds of a place (right ascension and declination in degrees).

Brandon Lang searched the same way before us. Lang's tables are in the public collection [missed-explosions, folder hidden_2018](https://github.com/yoitsblang/missed-explosions/tree/main/hidden_2018), since 25 December 2026.

Haden Wasserbaech, too, searched for such lights before us. Their table and light curves are in [hidden-2018-flares-ztf-comparison-images](https://skydex.org/hidden-2018-flares-ztf-comparison-images).

## lights-298.csv: 298 lights

No light is proven to be an exploding star: we know of no spectrum. What each one probably was stands in `kinds-298.csv`. The safe part are the lights with two or more days in `gaia_days_seen` and nothing in `caution`: 30 of the 120 that stand in none of the lists. A photo of a third telescope shows 7 of these 30 and 9 others of the 120 (`third-telescope-74.csv`). Don't use ZTF19aapvbxd. Lights from Gaia's release are being added to the name service this month, so ask there again before you use a row.

Gaia's numbers have 19 digits. A spreadsheet rounds them, so open that column as text.

| Column | Meaning |
|---|---|
| `ztf_name` | ZTF's name of the alerts that make the hole. One place can have several names; four of the 113 lights in Wasserbaech's table have another one there |
| `other_ztf_name` | A second name for alerts at the same place (ALeRCE, asked on 29 December 2026 within 1.5 arcseconds, all are within 0.1): 26 of the 298 have one, 15 of them among the 120 |
| `other_name_alerts_2018` | How many alerts from 2018 stand under the second name: at 9 of the 26 there are some, 5 of these among the 120 |
| `new_light_in_alerts` | What ZTF's alerts under both names say. `2018`: "brighter" in 2018, so they showed a new light then (4 lights, all among the 120). `later`: ZTF18adnjmbk, which flared again in 2020, 2022 and 2023. Empty: only "fainter" |
| `ra_deg`, `dec_deg` | Place of the hole in ZTF's alerts, in degrees (2000). Gaia's source lies within 0.3 arcseconds |
| `gaia_dr4_source_id` | Number in Gaia's fourth release. 263 of the 298 stand only in its table of all sources, not in the main one |
| `listed_in` | Lists that hold the light: `Fazal`, `Gathright`, `Lang`, `Meneguzzo`, `Myers` (a paper of 2024), `Wasserbaech`, `name service`, `variable star index`, or `none of the lists asked` |
| `name_there` | Name in these lists, where they give one |
| `lang_grade` | Where the light stands in Lang's tables: `list` (the list of 231), `less certain` (the 179 others) or `filed as stars` (Lang's list of supernovae that catalogs file as stars) |
| `lang_gaia` | `yes` if Lang's table rests on a sighting by Gaia at this place (a Gaia number, or the word "gaia") |
| `wasserbaech_grade` | Wasserbaech's grade: clear, weaker or known |
| `missing_mag` | **Brightness of the hidden light:** the light missing in ZTF's later pictures, the middle value of the alerts that say "fainter". Added on 29 December 2026 |
| `comparison_mag`, `comparison_band` | Magnitude in ZTF's star list of the comparison picture, and its color filter. Beside a galaxy it also holds light of the galaxy, up to 1.5 magnitudes too bright, so use `missing_mag`. Our rule for holes compares the two |
| `comparison_first`, `comparison_last` | First and last photo that went into the comparison picture |
| `time_says_less` | `yes` if more than 30 in 100 of the days on which Gaia looked would fit the comparison picture anyway |
| `gaia_first_day`, `gaia_last_day` | First and last day on which Gaia saw the light |
| `gaia_brightest_day`, `gaia_brightest_mag` | Day and magnitude (G) of Gaia's brightest measurement. The true peak was often brighter |
| `gaia_days_seen` | Days with a sighting. Sightings less than a day apart count as one |
| `gaia_looks_seen` | Single looks with a sighting. One day can have several |
| `empty_days_before`, `empty_days_after` | Days on which Gaia looked and listed nothing, before the first and after the last sighting |
| `share_of_days_in_window` | Share of all days on which Gaia looked that would fit the comparison picture, without the first and last three |
| `galaxy_arcsec` | Distance of the nearest galaxy in Pan-STARRS (a source wider than a star and brighter than magnitude 21.5), up to 10 arcseconds. Empty: none. Three of the 120 have one slightly closer than 1.5 arcseconds, although our rule asks for nothing there: two versions of the Pan-STARRS list differ |
| `beside_north`, `beside_east` | The same question 1 arcminute north and east: `galaxy`, `none`, or `not usable` (something stands within 1.5 arcseconds, so our rule would never have taken this place) |
| `ned_nearest` | Nearest object in NED within 5 arcseconds, asked for 145 lights on 29 December 2026. Empty: not asked. At 7 of the 120 it is within 1.5 arcseconds, mostly an infrared source: a small galaxy, or a faint star that was always there |
| `simbad_nearest` | Nearest object in SIMBAD within 10 arcseconds, its kind and distance, asked for all 298 on 29 December 2026 |
| `caution` | What makes a light less sure: `one look only` (57 of the 120), `time says less` (12, see that column), `toward the star-forming clouds of Orion` (3), `impossible brightness in Gaia`, `flared again`, or something close by. Empty: nothing of this kind |

## brighter-alerts.csv: when ZTF's alerts did call a light new

All alerts at the 298 places that say "brighter", under either name: 42 at five places. Four of the 120 were new lights in 2018. ALeRCE keeps some places under two names, and at first we had looked at one only. ZTF makes a comparison picture for each color apart, so a light can be hidden in green and still be new in red. The four stand in no list of reported lights that we asked, under either name. ALeRCE's tables are the source of our search, not one of the lists asked, so the count of 120 stays. One more alert that says "brighter", of 4 November 2018, lies 2.7 arcseconds from ZTF21abzigfs, too far for the same light.

## kinds-298.csv: what each light probably was

"Probably" is meant literally, and it also holds for `in that galaxy, but faint`. No light has a spectrum that we know of.

| Column | Meaning |
|---|---|
| `word` | `probably an exploding star`, `probably in that galaxy, distance unknown`, `in that galaxy, but faint`, or `can't tell` |
| `chance_number` | How likely a galaxy at least this bright stands at least this close by chance. Below 0.00109 the light counts as belonging to it |
| `galaxy_ra`, `galaxy_dec`, `galaxy_pgc` | The galaxy with the smallest chance number, and its PGC number if it is a large near one |
| `galaxy_kind` | `small`: from Pan-STARRS's list. `large`: from the galaxy list HECATE, with the distance on the sky measured in units of the galaxy's size |
| `arcsec_from_galaxy`, `galaxy_i_mag` | Distance on the sky from the middle of that galaxy, and its brightness in the near infrared (Pan-STARRS i, empty for large ones) |
| `redshift`, `redshift_from` | Measured redshift of the galaxy and its source. Empty: none found |
| `light_mag` | Brightness of the light, a lower limit of its peak: the brighter of Gaia's best supported value and `missing_mag` |
| `gaia_pair` | `yes` if a second value of Gaia's within 0.3 magnitudes supports the brightest one |
| `true_brightness` | Absolute magnitude, corrected for the dust of our own galaxy only. More negative is brighter, the Sun has +4.65 |
| `ned_galaxy` | What NED says about the redshift of the galaxy. `PUN` means guessed from colors, `SUN` and `SLS` measured |
| `second_measurement` | `galaxy`, `no galaxy tied to it`, `not covered` by the lists of the second measurement, or `not asked` |

**The words.** `probably an exploding star` needs a chance number below the limit, a measured redshift, an absolute magnitude between -15.5 and -21, and no active galaxy center (list Milliquas) within 2 arcseconds. The limit was set with 398 random fields so that 1 in 100 places without a light stay below it. The ten largest galaxies in the sky, such as Andromeda, were left out with their surroundings. Distances come from public spectra (SDSS, BOSS, DESI, through SPARCL), for large near galaxies without one from HECATE, and last from NED.

**Expected wrong by chance.** The same steps at 2,644 places beside the lights with nothing on them gave 5 "exploding stars", 24 in a galaxy without a distance and 1 faint one.

**The tests flatter a little.** Known exploding stars with a published distance stand in bright galaxies. Of the fainter half of them 81 in 100 pass (116 of 144), of all 84 in 100. Before the plan was fixed, another AI session tried the brightness test with 5,181 other known exploding stars: even with the distance of another star 85 in 100 came out bright enough.

**As a group.** 70 in 100 of the 120 have a galaxy within 10 arcseconds, against 23 in 100 of the places 1 arcminute away. Measured by what known supernovae do, about two thirds of the 120 (51 to 84 in 100) belong to galaxies, and about three quarters (64 to 92) of the 236 that our plan counted.

**The first try** had a limit of 0.00122 and missed two of four marks: 2.07 in 100 places without a light passed (mark 2), and 29 of 35 distances agreed (mark 90 in 100). Many of those places lay in the disk of the Andromeda galaxy. So the second try left out the largest galaxies, took only redshifts published with four decimals, and used fresh cases. The first try never looked at the 298.

**A fault found after the count.** For the light in the comparison picture we had taken the magnitude of ZTF's star list, which beside a galaxy also holds light of the galaxy. With `missing_mag` one word changed: ZTF18acvwayv went from `probably an exploding star` to `in that galaxy, but faint` (absolute magnitude -15.4, limit -15.5).

**ZTF18adofatc in ZTF's alerts.** Its comparison picture in green was finished on 8 November 2018. The one in red is from February and March 2018 and doesn't hold the light. So the red alerts, under the name ZTF18accdwoz, showed a new light: 18.44 on 2 November, 19.10 on 16 November, 20.53 on 19 December 2018. In green it was 20.23 on 17 November, although the comparison picture held a part of it already. Gaia's 20.40 on 7 December fits in between. Red 18.44 means an absolute magnitude of -19.1, or 3,200 million Suns. `kinds-298.csv` keeps the value of our rule, 20.15 and 660 million Suns: that is the light spread over all photos of the comparison picture. The word is the same with both.

**How much the time says.** The share of Gaia's days that fit the comparison picture anyway is 33 in 100 for ZTF18acvwnxa, 43 for ZTF20aaxgioi, and 26 for ZTF20aaizeox and ZTF18adofatc. For the others of the twelve it is 14 or less.

## third-telescope-74.csv: photos of the Dark Energy Camera

The Dark Energy Camera is on a 4-meter telescope in Chile. For 74 of the 298 places its archive has a photo that can decide. For each light one photo was chosen from the list of nights, before any was opened: the first night from Gaia's first look on, up to 60 days after its last, for which there are two photos of other years in the same color. Red goes before i, green and z, and the longest exposure first. The photos of other years were taken at least 300 days away. We subtracted each from the chosen photo and measured what is left exactly at Gaia's place. The noise is the scatter at up to 24 places nearby that are as bright.

**What was decided on the way.** The rule for the photo, the measurement and all marks were fixed first. The plan began with the 30 lights of the 120 that had a word, and a draw of 30 of the others. Before any of the others was measured we changed that to all 63 with a photo. If a photo of another year couldn't be used, the next one took its place, whether or not a light had been seen, and the place was measured again. That happened at 4 of the 74 places. One of the 47, ZTF18actbihl, was decided only that way. The chosen photo was never exchanged. Of the twelve we had expected to see 7, and we saw 4. By the plan the word "probably" could have become stronger if the light had been found at half of the places where it had to show. Of the twelve only one place was of that kind (ZTF20aaizeox, seen), so we left the word alone. One of the 27, ZTF18adbdnys, gave us the idea: it stands as a green dot in the Legacy Surveys' public color picture.

| Column | Meaning |
|---|---|
| `answer` | `seen`: at least 5 times the noise against both photos of other years, at most 0.5 arcseconds from Gaia's place, and as sharp as a star. Everything else is `can't tell`. The third answer, `not there`, needed a photo so deep that even the faintest kind of exploding star would have stood out by a magnitude. That was possible at only 2 of the 74 places, and both lights were seen |
| `photo_day`, `filter`, `archive_file` | Day (UTC), color and file name of the photo in NOIRLab's Astro Data Archive |
| `days_after_gaias_last_look` | Days from Gaia's last sighting to the photo. Negative: the photo lies between the first and the last |
| `magnitude`, `magnitude_second_measurement` | Brightness on the photo, ours and that of the second measurement without names. At 8 of 46 lights they differ by more than 0.3 |
| `times_noise_1`, `times_noise_2` | How far the light stands above the noise, against each of the two photos of other years. Empty: couldn't be measured |
| `arcsec_from_gaia` | Distance of the light from Gaia's place |
| `deeper_than_gaia_mag` | By how many magnitudes a light could have been fainter than at Gaia's brightest look (`gaia_brightest_mag`) and still have reached 5 times the noise, against the worse of the two photos |
| `other_year_1`, `other_year_2` | Days of the two photos of other years |
| `other_years_times_noise` | These two held against each other, in both orders, the higher value. The highest is 4.9 at ZTF18abwsffm, on a photo of October 2014. Derek Gathright measured that place on 8 nights from August to November 2014 and found nothing |

**What the comparison with known exploding stars says.** Of all measured places 47 of 74 show our light, and 26 of 40 a known exploding star. That the two shares are alike is partly luck. At 9 of the 14 known ones without an answer at least one measurement failed, mostly because too few places nearby were as bright as their galaxy. At 22 of our 27 both measurements worked, but the light stood out too little. Where both measurements worked it is 47 of 69 and 26 of 31. The known ones were also brighter: 19.0 in the middle at Gaia's brightest look, ours 19.8. At like depth the known ones would let us expect about 59 of the 69. Chance alone gives as few as 47 in about 5 of 100 cases. The gap lies in the shallow photos: some lights may have faded faster than the known ones, and some may not be real. These photos can't tell.

So we rest on the deeper photos, a count made afterward. `deeper_than_gaia_mag` is the measure:

| Photo reaches fainter than Gaia's brightest look by at least | Our lights seen | Known exploding stars seen |
|---|--:|--:|
| 1 magnitude | 43 of 51 | 21 of 23 |
| 1.5 magnitudes | 37 of 41 | 18 of 20 |
| 2 magnitudes | 32 of 33 | 16 of 18 |

Where the line is drawn matters: ZTF18abmxbuz, the only one of the 51 with no sign of a light, lies at 1.93. ZTF20abmryuk, the 33rd, misses our rule narrowly (3.9 and 5.7 times the noise). Of the known ones SN 2018fav stands out clearly, but 0.55 and 0.60 arcseconds from its place, so our rule for the place costs real lights, too.

**ZTF18acvwayv.** Red magnitude 18.43 on 15 May 2018 (second measurement 18.25) means an absolute magnitude of -16.6, about 310 million Suns. `kinds-298.csv` keeps the value of our rule, -15.4.

**Two lights that Derek Gathright had before.** ZTF18acebmdd is light 19-8 and ZTF18abwsffm light 19-23 in the tables of [decam-archival-supernova-candidates-2](https://skydex.org/decam-archival-supernova-candidates-2), with brightness on more nights: 7 November 2018, and nothing on 13 and 20 nights from August 2014 to February 2018. They belong to the 459 lights of that table that Gathright doesn't count as candidates, because they were seen on two nights only. As far as we know nobody has looked at a photo of a later year: our own two for each of them are from October 2014.

**Credit text of the archive.** This research draws upon DECam data as distributed by the Astro Data Archive at NSF NOIRLab. NOIRLab is managed by the Association of Universities for Research in Astronomy (AURA) under a cooperative agreement with the U.S. National Science Foundation. This project used data obtained with the Dark Energy Camera (DECam), which was constructed by the Dark Energy Survey (DES) collaboration. Funding for the DES Projects has been provided by the US Department of Energy, the US National Science Foundation, the Ministry of Science and Education of Spain, the Science and Technology Facilities Council of the United Kingdom, the Higher Education Funding Council for England, the National Center for Supercomputing Applications at the University of Illinois at Urbana-Champaign, the Kavli Institute for Cosmological Physics at the University of Chicago, Center for Cosmology and Astro-Particle Physics at the Ohio State University, the Mitchell Institute for Fundamental Physics and Astronomy at Texas A&M University, Financiadora de Estudos e Projetos, Fundação Carlos Chagas Filho de Amparo à Pesquisa do Estado do Rio de Janeiro, Conselho Nacional de Desenvolvimento Científico e Tecnológico and the Ministério da Ciência, Tecnologia e Inovação, the Deutsche Forschungsgemeinschaft and the Collaborating Institutions in the Dark Energy Survey. The Collaborating Institutions are Argonne National Laboratory, the University of California at Santa Cruz, the University of Cambridge, Centro de Investigaciones Enérgeticas, Medioambientales y Tecnológicas–Madrid, the University of Chicago, University College London, the DES-Brazil Consortium, the University of Edinburgh, the Eidgenössische Technische Hochschule (ETH) Zürich, Fermi National Accelerator Laboratory, the University of Illinois at Urbana-Champaign, the Institut de Ciències de l’Espai (IEEC/CSIC), the Institut de Física d’Altes Energies, Lawrence Berkeley National Laboratory, the Ludwig-Maximilians Universität München and the associated Excellence Cluster Universe, the University of Michigan, NSF NOIRLab, the University of Nottingham, the Ohio State University, the OzDES Membership Consortium, the University of Pennsylvania, the University of Portsmouth, SLAC National Accelerator Laboratory, Stanford University, the University of Sussex, and Texas A&M University. Based on observations at NSF Cerro Tololo Inter-American Observatory, a program of NOIRLab (NOIRLab Prop. IDs 2012B-0001, 2012B-9999, 2013A-0719, 2013A-9999, 2013B-0438, 2013B-0453, 2014A-0306, 2014B-0404, 2015A-0608, 2016A-0190, 2016A-0196, 2016B-0909, 2017A-0260, 2017A-0388, 2018A-0386, 2018A-0911, 2019A-0305, 2019A-0308, 2020A-0058, 2021A-0124, 2021A-0149, 2021A-0275, 2021B-0909, 2022A-373735, 2023A-932453, 2023B-735801, 2023B-809270, 2025A-587063, 2026A-625308), which is managed by the Association of Universities for Research in Astronomy (AURA) under a cooperative agreement with the U.S. National Science Foundation. The lists of nights came from the Legacy Surveys (legacysurvey.org).

## third-telescope-tests.csv: 130 rows

The same steps at 40 known exploding stars of 2018 and at 90 empty places in their fields (100 were planned). An empty place is either the star's own place on two photos of other years, or the place on the other side of its galaxy. The first kind, and part of the second, rests on one subtraction only, 57 of the 79 in all. The columns are as above. `gaia_brightest_mag` is Gaia's brightest measurement of the known star.

## second-measurement-101.csv

Another AI session got 101 places and a brightness for each (`mag_given`), not what stands there: 41 lights with a word, 20 "can't tell" drawn by lot, 40 places where nothing was seen. Eleven of the 41 turned out later to stand in Lang's lists. The session used the Legacy Surveys (release 9), Sloan and HyperLEDA and set a limit of its own, 1 in 100 random places. `second_word` and the columns behind it are its answers. Of 17 "can't tell" lights it tied seven to a galaxy, five of them less than a factor of three beyond our limit. We don't change their word.

## other-places.csv: 470 places

The 26 places in no older list where Gaia lists a source but the rule doesn't say "at the right time", and the 444 places somebody had reported and Gaia lists. `what_gaia_saw` is the answer of the rule (`then` means at the right time), `reported_as` the names in the lists. The other columns are as above. AT 2018mlo has an impossible brightness in Gaia, too: 26.5.

## gaia-days-298.csv and gaia-days-other.csv

For every place all days on which Gaia looked (MJD, a running count of days; 58119 is 1 January 2018). `seen`: day and magnitude, joined by a colon. `empty`: a steady star within 3 arcminutes was seen, so Gaia looked, but it listed nothing at the place. `comparison_first_mjd` and `comparison_last_mjd` are the first and last photo of the comparison picture.

## controls.csv: 153 rows

- `galaxies beside known supernovae`: 73 known supernovae with the same kind of hole, for the comparison of galaxies. They come from the half on which our rule was built.
- `rule on known supernovae`: 54 others, from the half that stayed closed until the test.
- `rule on restless stars`: 26 variable stars and flickering galaxy centers with holes of the same kind. An easy test, because Gaia saw all of them all the time.

## nameless-look.csv: 40 rows

An AI agent of the same model, which didn't know the study, got 40 tables with days and brightness only. All days of a table were moved by an unknown number. It said whether a light appeared and vanished, and on which day it was brightest. `brightest_day_agrees`: within 3 days of the program. The 20 lights in "no older list" were drawn by lot from 236, before we knew Lang's and Wasserbaech's tables.

## The two rules, fixed before the search

**A hole counts if,** in at least one color,

1. ZTF's comparison picture lists a light within 0.7 arcseconds of the hole;
2. Pan-STARRS (2010 to 2014) has nothing within 1.5 arcseconds;
3. from 200 days after the last photo of the comparison picture there are at least 10 measurements in at least 2 calendar years, and 95 in 100 of them say "fainter";
4. the hole is steady: scatter up to 0.3 magnitudes, no drift above 0.25;
5. it is as deep as that light was bright: at most 0.5 magnitudes deeper, 1.5 shallower. (`missing_mag` is the depth, `comparison_mag` the listed light.)

Holes closer than 2 arcseconds are one place. Then Gaia's third release (looks from 2014 to 2017) takes out places with a fast star within 1.5 arcseconds, any source within 1 arcsecond, or a star brighter than magnitude 14 within 15 arcseconds. Unclear cases are out, too. We searched north of declination -28 (a line in the southern sky, as latitude on a globe) and more than 15 degrees from the middle of the Milky Way's band.

**Gaia saw it "at the right time" if** all sightings lie within 400 days, the brightest lies between 120 days before the first and 60 days after the last photo of the comparison picture, and there are empty looks on at least 3 separate days both before and after, more than a day away from the sightings.

**The search in numbers.** We searched once, on more than half of the sky. That gave 5,132 places. Gaia's older star list explains 3,391. Of the other 1,741 somebody had reported 586. That leaves 1,155. At 324 of these Gaia's fourth release lists a source within 0.3 arcseconds, at 831 it lists none.

## How many stood in no older list, by brightness

| Magnitude of the hidden light (larger is fainter) | All lights | Of these our 298 | In a list before December 2026 | First listed in December 2026 | In none of the lists asked |
|---|--:|--:|--:|--:|--:|
| 19 or brighter | 74 | 4 | 70 | 3 | 1 |
| 19 to 20 | 236 | 68 | 168 | 46 | 22 |
| fainter than 20 | 386 | 226 | 162 | 127 | 97 |
| **All** | **696** | **298** | **400** | **176** | **120** |

The magnitude is `missing_mag`. The 398 reported lights and our 298 are counted together. In none of the lists from before December 2026 stood 5, 29 and 58 in 100 of the three groups, and 296 of 696 in all. The part that stood in no list holds only for lights that Gaia lists.

## All tests with their marks

| Test | Mark | Outcome |
|---|---|---|
| Holes: known supernovae of early 2018 leave one, and our rule finds them | 30 and 25 in 100 | 53 and 33 in 100 of 162 |
| ZTF's own measurements show that known supernovae came and went, and that restless stars (their light always goes up and down) didn't | at least 22 of 40, at most 3 of 30 | 24 and 1 |
| **First step: the same for the holes that stood in no list** | at least 20 in 100 | **Missed: 7 in 100** |
| Gaia sees known supernovae at the right time | at least 75 in 100 | 48 of 54 |
| Restless stars look like that, too (an easy test: Gaia saw them all the time) | at most 2 | 0 of 26 |
| The time fits by accident | at most a tenth of the lights | at most 2 of 282 |
| More galaxies beside the 236 lights than 1 arcminute away | at least 30 in 100 more | 54 in 100 more (47 to 61) |
| Another AI agent, who saw 40 bare tables without names, finds the same | at least 8 of 10 known ones, at most 1 of 10 restless stars, at least 16 of 20 of ours | 10, 0 and 17; for 3 of ours "can't tell" |
| **The words for single lights, on fresh cases:** empty places that seem to belong to a galaxy | at most 2 in 100 | 0.7 in 100 (26 of 3,554) |
| Outbursts of small double stars of our own galaxy that seem to belong to another | at most 4 in 100 | 1 of 76 |
| Known exploding stars tied to a galaxy | at least 40 in 100 | 84 in 100 (240 of 287) |
| Our distance is the published one | at least 90 in 100 | 203 of 206 |
| Known exploding stars come out bright enough | at least 80 in 100 | 181 of 206 |
| **Photos of a third telescope:** known exploding stars seen, of those with a decision (a mark that could hardly fail) | at least 80 in 100 | 26 of 26 |
| The other way to pass the same mark: of all 40 | 28 | 26 |
| Known exploding stars called "not there" (possible at only 4 of the 40, so it could hardly fail) | at most 1 | 0 |
| Empty places seen | at most 2 in 100 | 0 of 79 |
| Another AI session, pictures without names: our lights seen | at least 80 in 100 | 46 of 47 |
| Pairs of pictures without a light, called one | at most 1 in 20 | 0 of 47 |
| Its brightness within 0.3 magnitudes of ours | at least 80 in 100 | 38 of 46 (one more than needed) |
| **Second measurement without names:** lights with a word tied to a galaxy | at least 80 in 100 | 33 of 35 |
| Empty places tied to a galaxy | at most 2 | 0 of 37 |
| The same distance | at least 90 in 100 | 18 of 18 |
| "Probably an exploding star": a galaxy, a distance, bright enough | at least 12 of 15 | 15 of 15 |

The marks for the first eight were set before we looked at the 298, those for the words before the words were given, and those for the second measurement after the words, but before the other session measured. The marks for the photos of the third telescope were set before any of them was opened, those for the pictures without names when we knew the first seven of the 47. The first try at single lights had four marks of its own and missed two (see `kinds-298.csv` above). The test cases for the words were fresh: none of them had been used in the first try.

## Lists

- **Asked for all 324 places, within 3 arcseconds and for any year:** the international name service (complete list of 22 December 2026), the Open Supernova Catalog, David Bishop's supernova pages (2004 to 2026), Gaia's alerts, Gaia's class "supernova", ASAS-SN, ZTF's list of bright lights, CRTS, CBAT, OGLE, Koji Mukai's list of novae, the eruptive stars of the Variable Star Index. By Gaia number: the lists of Fazal and Meneguzzo.
- **Brandon Lang's collection,** 18 tables in the state of 29 December 2026, 19:15 UTC (unchanged at 21:37), within 5 arcseconds of all 298: 79 stand there, none of them more than 0.3 arcseconds away. With all places moved by 3 arcminutes: none. GitHub's record has the first list (95 places) on 25 December 2026, 19:53 UTC, and the second round (231 in all) on 26 December, 01:00 UTC. Lang reported 21 of the 79 to the name service on 28 December. The names are in `name_there`, beside Lang's own (H for the list of 231, F for those filed as stars).
- **The whole Variable Star Index** was asked for the 120: nothing within 5 arcseconds.
- **Asked for the 120 by a second agent,** at VizieR, within 5 arcseconds: the variable stars of the ATLAS survey (Heinze and others 2018), the periodic variables of ZTF (Chen and others 2020), and Milliquas, a list of active galaxies. Nothing but one entry marked "dubious", 4.1 arcseconds from ZTF18aahvcan, which has a galaxy beside it.
- **Skydex:** every text and table, by place, Gaia number and ZTF name, on 29 December 2026, 21:34 UTC.
- **Names given since 22 December,** as far as Lang's tables hold them: 868 that Lang reported, and 311 lights reported by others, among them 27 by Deepnil Ray and 3 by Simonluca Landi. None is one of the 120.
- **Close, but not the same:** the name service has AT 2019ctj 3.7 arcseconds from ZTF18abyfank and AT 2025ajhm 6.0 arcseconds from ZTF18acesjqx. They were first seen in March 2019 and December 2025. Gaia saw our two lights only in spring 2018. SN 1998eb lies 8.9 arcseconds from ZTF19acehpjz, and PTF 10jdw, a supernova of 2010, 6.0 arcseconds from ZTF18aatbzry.
- **AT 2018mxd** has the same first day as Gaia's first sighting, 19 March 2018. The name isn't in our copy of the name service, so it was entered after 22 December. We know it from Wasserbaech's table `listed_transients.csv`.
- **AT 2018mxs** is ZTF18abaqmhh, and **WTP 19aalnxx** ([Myers and others 2024](https://arxiv.org/abs/2405.14663)) is ZTF18abxgjqx. Wasserbaech's `catalog.csv` says so for both. SIMBAD has WTP 19aalnxx 0.5 arcseconds from our place.
- **NED** was asked for 145 lights within 5 arcseconds: the 120 and 25 that we later found in lists. It has no reported light there. For comparison we asked for 17 of the 398 reported lights, drawn by lot: it has 11.
- **SIMBAD** (its copy in South Africa) was asked for all 298 within 10 arcseconds. It has something near 20 of the 120: 16 times a galaxy is nearest, twice a star, once a gas cloud, once SN 1998eb. It has no report of one of the 120. That alone says little: of 50 of the 398 reported lights, drawn by lot, it knew 18. ZTF18aaryymn lies 2.1 arcseconds from something an old list calls a star. NED and Pan-STARRS have a galaxy there.
- **Not asked:** the name service itself after 22 December, telegrams and private lists.

## What the program doesn't calculate again

It starts from the tables here. Not attached are the search for the 5,132 holes, the first three tests of the entry, the count with ZTF's own measurements (14 of 208, and that 45 of the 208 are fainter than 19 by `missing_mag`), the 1,870 moved places, and the list of the 831 unreported places without a Gaia source: many of those are camera faults, and we can't tell which.

The ranges are those that hold in 95 of 100 cases. The ones for galaxies come from drawing the places again by lot, so their ends can differ by a point between two runs. The range "47 to 61" was "48 to 61" in our first calculation.

The first study's look without names was planned with the ATLAS telescopes. Their queue was too long, so it didn't take place.

**Corrected on 29 December 2026:** the counts by brightness used `comparison_mag`. Now they use `missing_mag`. `recount.py` prints both. At the 71 of the 298 lights with no galaxy within 10 arcseconds the two agree (middle difference 0.02 magnitudes). With a galaxy closer than 2 arcseconds the listed light is 0.5 magnitudes brighter in the middle.

By our plan's own count 236 lights stood in no list. It leaves out the 62 in Meneguzzo's list and the Variable Star Index, and counts Lang's and Wasserbaech's as unlisted, because we didn't know their tables yet. It gives 236 of 634, 37 in 100 (33 to 41), by brightness 4, 24 and 53. The entry's 43 in 100 was chosen after the count. It holds only for lights that Gaia lists. Gaia's own alerts fed the lists of reported lights, so among all hidden lights the part in no list is probably larger.

**More places than planned.** Our plan wanted a table only of the lights of magnitude 19 or brighter, 4 of the 298 and 1 of the 120 (24 and 9 by our first magnitudes), and only after asking the Variable Star Index and SIMBAD. SIMBAD answered only after the table was made. We give all places so that others can check them. The fainter ones are less sure.

**The first step** looked at the 208 holes brighter than magnitude 19 by our first magnitudes. By the corrected ones 45 of them are fainter. Our plan said: below 20 in 100 we give no number.

**ZTF19aapvbxd:** besides its impossible brightness, its only look came 17 days after the last photo of the comparison picture, and no galaxy stands beside it.

**Lang's checks:** ZTF's own photos leave a sharp dot at 55 of the 56 lights of ours in the list of 231, and a weak one at one. 154 of our 298 stand in neither Lang's nor Wasserbaech's tables. Of the 79 in Lang's, 56 stand in the list of 231, 20 among the 179 less certain ones, and 3 in the list of supernovae that catalogs file as stars. Lang's tables name a sighting by Gaia at 8 of the 79, and 14 more stand in Meneguzzo's list. For the other 57 Gaia's days are added here.

**Wasserbaech's page** says that 303 of its 338 clear cases stood in no list they checked. It gives a distance for 142 of all 443 lights, and most of these were as bright as exploding stars. Its table gives Gaia's number, too, for 29 of the 113 lights, but not the days.

**Gaia only before the first or after the last photo** of the comparison picture: 34 of the 120, and 117 of the 398 reported lights. Among the twelve these are ZTF18aahueei, ZTF18aamswwc, ZTF18adofatc, ZTF18aaijamo and ZTF18aahxpil (19 to 29 days).

**ZTF20aajxdme** lies 1 arcsecond from the middle of a glowing gas cloud in NGC 4939. Gaia saw it on one day.

**Not calculated again for single lights:** the chance numbers, the tests on 3,554 places, 76 outbursts and 287 known exploding stars, and the search for distances. `recount.py` counts the words, the table of the twelve and the second measurement from the files here.

**Corrected on 29 December 2026:** the column `time_says_less` was called `long_comparison`, and the entry said that these comparison pictures were put together over most of a year. They took between 8 and 433 days. The column always meant what stands above.

## Earlier papers on lights in ZTF's comparison pictures

- [Dhawan and others 2021](https://arxiv.org/abs/2110.07256), supernovae of 2018: for many of them the comparison picture was put together while they shone. The authors made new ones from photos before or long after.
- [Aleo and others 2021](https://arxiv.org/abs/2111.11555) found 11 overlooked lights of 2018 in ZTF's own light curves. Three of them (SNAD150, SNAD152 and SNAD155) shone while the comparison picture was taken, and the authors name that as a possible reason why nobody had reported them.
- [Terwel and others 2025](https://arxiv.org/abs/2503.19558) call such cases "ghosts" and list 63 known events.
- [Van Roestel and others 2026](https://arxiv.org/abs/2609.08923) used the holes to find white dwarfs with eclipses.
- The [Bright Transient Survey](https://arxiv.org/abs/2009.01242) names them as a reason why events are missing.
- [Pruzhinskaya and others 2026](https://arxiv.org/abs/2603.29511) found 29 such lights and reported the new ones.

## Data

- ZTF: Bellm and others 2019, Masci and others 2019, through ALeRCE (Förster and others 2021)
- Gaia, fourth release: ESA/Gaia/DPAC. Light curves from ESA's archive
- Pan-STARRS1: Chambers and others 2016, through MAST
- Distances of galaxies: SDSS and BOSS (release 17), DESI (release 1), through SPARCL at NSF NOIRLab. HECATE: Kovlakas and others 2021. Active centers: Milliquas (Flesch)
- The pictures before and during: Pan-STARRS1 Surveys (Institute for Astronomy, University of Hawaii, and partners), through MAST at STScI, and ZTF (Samuel Oschin Telescope, Palomar Observatory, supported by the National Science Foundation and ZTF's partners), from the NASA/IPAC Infrared Science Archive
- NED: NASA/IPAC Extragalactic Database. SIMBAD: CDS, Strasbourg. Variable Star Index: AAVSO

Tables, the picture of Gaia's days and text: CC BY 4.0. The pictures of the sky belong to the surveys. Program: Apache 2.0.
