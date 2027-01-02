# Landi survey: notes on single objects and fields

This file holds the detailed text that was on the page https://skydex.org/decam-archive-32-tnos-landi until 30 December 2026: how each field was searched, the tests for each object, and the full list of changes. The page now gives the general method and the main results. Current positions and orbits are in positions.csv and catalog.csv.

## Fields, in the order they were added

Archival images taken for other purposes still hold Kuiper belt objects with no public identification. This page lists all the candidates of my search, and I update it when I find new ones. The first 32 objects I listed came from DECam fields near the ecliptic, mostly from 2014 to 2016. Two more DECam fields gave nine others: one from April 2016 ([SLLTNE3](https://skydex.org/slltne3)) and one from early 2022 ([SLLTNW0 to SLLTNW7](https://skydex.org/a763-field-tnos-landi)). Nine more, SLLTNU1 to SLLTNU6 and SLLTNU8 to SLLTNU10, come from Subaru images of Taurus. The faintest three, SLLTNV1 to SLLTNV3, come from DECam images of Sagittarius taken in 2021. Ten more, SLLTNU11, SLLTNU12 and SLLTNU14 to SLLTNU21, come from four more Subaru fields in Taurus, and six, SLLTNU22, SLLTNU23 and SLLTNU26 to SLLTNU29, from another three. Two more, SLLTNU30 and SLLTNU31, are in the same Subaru images but their motion is outside the usual range. The newest four, SLLTNU32 to SLLTNU35, are in the same images too: my first search had wrongly rejected them. For the same reason I went back to the 2022 field, and found three more there: SLLTNW8 to SLLTNW10. The newest six, SLLTNZ1 to SLLTNZ6, come from DECam images of Sagittarius taken on three nights of June 2018. Images of July 2019 then added four more, SLLTNZ7 to SLLTNZ10, and gave orbits to three objects: SLLTNZ2, SLLTNV4 and [SLLTNZ3](https://skydex.org/slltnz3), which goes much farther from the Sun than all the others. A second look at the 2021 images added SLLTNV5, now linked across three oppositions, and SLLTNV6 to SLLTNV8. Another check of the Subaru images added SLLTNU36. Another 29, SLLTNX1 to SLLTNX29, come from two more DECam fields in Sagittarius, photographed in 2021 and in 2019. I then compared the tracks of all the seasons: three objects already on this page now have an orbit, one new object, SLLTNX30, comes with its orbit, and SLLTNX31 has been added without one. Ten more, SLLTNX32 to SLLTNX41, come from another field in Sagittarius, photographed in 2021 and 2022, and each has an orbit. The same field gave [SLLTNX42](https://skydex.org/slltnx42), on a long and tilted orbit, and, after a deeper search, SLLTNX43 and SLLTNX44. SLLTNX45 to SLLTNX72 come from CFHT images of Aquarius taken in August and September 2022, and 17 of them were found again in 2023. Two more, [SLLTNX73](https://skydex.org/slltnx73) and SLLTNX74, come from DECam images of 2023. SLLTNX73 is on a long orbit. The latest 15, SLLTNX75 to SLLTNX89, come from CFHT images of Taurus taken in October and November 2022. The pages of SLLTNE3 and SLLTNW0 to SLLTNW7 explain their search and tests. They describe the same objects, so they should not be counted twice.

Five of the objects I listed were not new. Zesen Huang and the OpenRSI Astronomy team had already published them in their [DECam candidate catalogue](https://huggingface.co/datasets/huangzs/decam-tno-candidates), first released on 25 November 2026, which I had not checked. Credit for them goes to that team, and I no longer count them here.

## Search methods, field by field

This section describes the search for the first 32 objects. I subtracted the fixed sky and searched for moving sources, both in single exposures and by adding exposures along trial motions. Each track then gave predicted positions for other nights and years, which I searched with the same measurement repeated on shifted control tracks. In a blind test, this step detected 8 of 10 known objects, and none in 10 empty control regions. Only 6 of the 8 had the right position on every night, below the 90% I had set beforehand. In two other controls on shifted sky, 3 of 110 and 5 of 110 gave a chance link.

SLLTNN26 and SLLTNN1 were extended later, with CFHT MegaCam images that I had not used before. For SLLTNN26 I first fitted 2014 and one night of 2015, then measured the light at the positions this orbit predicted for 2013 and 2016, where the uncertainty was 0.2 to 0.6 arcsec. I repeated the measurement at 1,000 shifted positions.

SLLTNU1 to SLLTNU10 were found in three Subaru HSC fields, each photographed three times a night on 16, 17 and 18 November 2015 (z, i and r filters). I made a list of the sources in every exposure, removed those seen in the same place on different nights, and joined the rest into slow, nearly straight tracks. Three checks followed: the same search on shifted nights, the motion inside each single night compared with nearby stars of similar brightness, and a fit with no assumption about distance. A second search started from the sources that move inside a single night. It gave back most of the first five and added SLLTNU6, SLLTNU8, SLLTNU9 and SLLTNU10, which the first search had missed. With its final cuts, chosen after looking at the data, 9 tracks pass, counting objects already found. Shifted nights gave 5 in 40 trials per field, or about 0.1 by chance. One object, SLLTNU7, is held back until more images are checked.

I then ran the second search, with the same final cuts, on four more fields photographed on the same three nights. This time the cuts were fixed before looking. They passed 12 tracks, against about 0.7 expected by chance from the shifted nights (11 against about 0.2 with a stricter limit on the motion inside single nights). One is the known object 2003 UY291. Another, SLLTNU13, was rejected because a fixed star lies at its position on 17 November. The other ten are listed here.

The same search with the same cuts then ran on three more fields. It passed 9 tracks, against about 0.3 expected by chance from the shifted nights. One is the known object (148780) Altjira. I rejected two others because a fixed star lies at one of their positions: the light is still there on another night. The other six are listed here. This search only accepts motion typical of the Kuiper belt, so it misses much more distant, much closer or steeply tilted objects.

I therefore ran a third search on the same images, with no condition on direction or orbit, for any motion up to 9 arcsec per hour. The motion inside each night has to agree with the motion between nights. All ten fields are done. Outside the usual range of motion most tracks are chance alignments, as the shifted nights show. Two stand out, because they are in all 9 exposures with nearly perfect agreement. The shifted nights give about 0.1 such tracks in the first eight fields, but I chose this limit after seeing the list. They are SLLTNU30 and SLLTNU31.

The third search also returned tracks with ordinary Kuiper belt motion that were not in my list. My first search had seen most of them, but fixed limits in the later steps had removed them. For example, SLLTNU32 had a value of 12.0 where the limit was 12. I checked ten such tracks again, one by one, and added four: SLLTNU32 to SLLTNU35. The ten shifted skies never gave a track as good as three of these, and gave one as good as SLLTNU34. I chose these four after seeing the data, so these counts are not strict probabilities.

SLLTNV1 to SLLTNV3 are too faint for single exposures. I subtracted the stars from 34 exposures on each of three nights (14 June, 8 August and 11 August 2021) and added them along many possible motions. I first joined the two August nights. Among pairs moving like typical Kuiper belt objects there were 17, against 0.5 expected by chance; I chose that motion window after seeing the list, so this is a guide, not a test. The August tracks then predicted where each object should be on 14 June, within about 10 arcsec. Images cover 12 of the 17 predicted places, and at 6 of them I found a faint moving source of the right brightness. At shifted places about 0.1 would be expected in all. I list only the three that look clean in both halves of every night. The other three lie beside star residues, in June or in August. I held them back, and later confirmed one of them, SLLTNV4, in other years.

## Results, group by group

| Group | Objects | Positions | What is known |
|---|---|---|---|
| Two or more oppositions | 48 | 647 | Orbits with a from 34.9 to 52.7 au, about 89 au for SLLTNX73, about 110 au for SLLTNX42 and about 210 au for SLLTNZ3 |
| One season, 2 to 11 days | 7 | 71 | Slow motion typical of the Kuiper belt, orbit not determined |
| One season, 36 or 37 days (SLLTNW0 to SLLTNW10) | 11 | 83 | Distance 34 to 48 au, orbit not determined |
| One season, 3 nights in a row (SLLTNU2 to SLLTNU6, SLLTNU9 to SLLTNU12, SLLTNU15 to SLLTNU18, SLLTNU20 to SLLTNU23, SLLTNU26 to SLLTNU29) | 21 | 170 | Distance about 32 to 47 au if the orbit is typical of the belt, orbit not determined |
| One season, 3 nights in a row, recovered from the rejected tracks (SLLTNU32 to SLLTNU36) | 5 | 34 | Distance about 30 to 47 au if the orbit is typical of the belt, orbit not determined |
| One season, 3 nights in a row, unusual motion (SLLTNU30) | 1 | 9 | Distance about 26 to 38 au, orbit not determined |
| One season, 4 nights over 51 days (SLLTNU31) | 1 | 13 | First orbit estimate: a 35 to 47 au, e 0.21 to 0.42, i 3.3° |
| One season, 3 nights over 3 days, DECam 2019 (SLLTNZ7 to SLLTNZ10) | 4 | 20 | Distance not determined, orbit not determined |
| One season, 3 nights in a row, DECam 2018 (SLLTNZ1, SLLTNZ5 and SLLTNZ6; SLLTNZ4 now has an orbit, see the twenty-eighth update) | 3 | 16 | Distance about 40 to 47 au if the orbit is nearly circular, orbit not determined |
| One season, 3 nights over 58 days (SLLTNV1 to SLLTNV3) | 3 | 18 | Distance about 40 to 43 au, orbit not determined |
| One season, 3 nights over 58 days, second look (SLLTNV7; SLLTNV6 now has an orbit, see the twenty-fourth update) | 1 | 5 | Distance about 30 to 34 au if the object is bound to the Sun, orbit not determined |
| One season, 4 nights over 62 days (SLLTNX1 to SLLTNX5, SLLTNX7 to SLLTNX13) | 12 | 86 | Distance about 29 to 49 au, orbit only sketched |
| One season, 3 or 4 nights over 2 to 3 days, DECam 2019 (SLLTNX15 to SLLTNX19, SLLTNX21 to SLLTNX25, SLLTNX27 and SLLTNX28) | 12 | 82 | Distance about 26 to 53 au if the object is bound to the Sun and goes round it in the usual direction, orbit not determined |
| One season, 3 nights over 3 days, faster motion (SLLTNX29) | 1 | 6 | Distance about 10 to 18 au if the object is bound to the Sun, orbit not determined |
| One season, 3 nights over 3 days, DECam 2021 (SLLTNX31) | 1 | 6 | Distance about 31 to 43 au if the object is bound to the Sun, orbit not determined |
| One season, 4 nights over 51 days (SLLTNU19) | 1 | 10 | Distance 33 to 35 au, orbit not determined |
| One season, 4 or 5 nights over 31 to 46 days, CFHT 2022 (10 of SLLTNX45 to SLLTNX72 not linked to 2023) | 10 | 94 | Distance 26 to 47 au for the objects followed for 46 days, orbit only sketched |
| One season, 3 nights over 55 days, DECam 2023 (SLLTNX74) | 1 | 6 | Distance about 40 au, orbit not determined |
| One season, 4 nights over 25 days, CFHT 2022 (SLLTNX75 to SLLTNX89) | 15 | 119 | Distance about 28 to 52 au if the orbit is not very elongated, orbit not determined |

### Rediscovered objects: a blind check of the method

Seventeen of the objects found by this search already have an MPC designation. The search did not use that information, so they are a blind check: the method finds real objects, at the right place. My positions typically agree with the published ones within 0.2 arcsec (0.6 in the worst case).

For 13 of them the published observations cover a few nights of one season, and my positions link them to other years. This gives an orbit to objects that would otherwise be hard to find again. SLLTNN2 (2014 HF209), for example, had two published nights, and is now followed from 2014 to 2022. SLLTNN27 links two designations, 2014 HJ209 and 2014 HZ210, that appear to be the same object.

| My label | MPC designation | Published observations | My positions | a (au) |
|---|---|---|---|---|
| SLLTNN1 | 2014 HE209 | 2 nights, 2014-04-30 to 2014-05-01 | 11 nights, 51 days in 2014 | not determined |
| SLLTNN2 | 2014 HF209 | 2 nights, 2014-04-30 to 2014-05-01 | 10 nights, 2014 to 2022 | 55.34 |
| SLLTNN25 | 2014 HA209 | 2 nights, 2014-04-30 to 2014-05-01 | 5 nights, 11 days in 2014 | not determined |
| SLLTNN27 | 2014 HJ209 = 2014 HZ210 | 2 nights, 2014-04-30 to 2014-05-01; 3 nights, 2014-04-24 to 2014-04-26 | 12 nights, 2014 to 2022 | 47.73 |
| SLLTNN3 | 2014 HQ209 | 2 nights, 2014-04-30 to 2014-05-01 | 3 nights, 4 days in 2014 | not determined |
| SLLTNN32 | 2014 HK209 | 2 nights, 2014-04-30 to 2014-05-01 | 10 nights, 2014 to 2021 | 43.41 |
| SLLTNN4 | 2014 HP209 | 2 nights, 2014-04-30 to 2014-05-01 | 12 nights, 2014 to 2019 | 43.77 |
| SLLTNN5 | 2014 HN209 | 2 nights, 2014-04-30 to 2014-05-01 | 10 nights, 2014 to 2021 | 47.66 |
| SLLTNA2 | 2015 HF197 | 3 nights, 2015-04-18 to 2015-04-21 | 8 nights, 2014 to 2024 | 42.96 |
| SLLTNQ32 | 2015 HK195 | 2 nights, 2015-04-25 to 2015-04-26 | 8 nights, 2013 to 2016 | 39.38 |
| SLLTNT5 | 2015 HK196 | 2 nights, 2015-04-25 to 2015-04-26 | 8 nights, 2014 to 2016 | 42.56 |
| SLLTNX46 | 2022 PV45 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 43.79 |
| SLLTNX54 | 2022 PK45 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 43.72 |
| SLLTNX61 | 2022 QO301 | 5 nights, 2022-08-22 to 2022-09-20 | 4 nights, 31 days in 2022 | not determined |
| SLLTNX68 | 2022 PO45 | 5 nights, 2022-08-05 to 2022-09-20 | 8 nights, 2022 to 2023 | 43.86 |
| SLLTNX70 | 2022 PU45 | 6 nights, 2022-08-05 to 2022-09-20 | 7 nights, 2022 to 2023 | 43.84 |
| SLLTNX72 | 2022 PT45 | 6 nights, 2022-08-05 to 2022-09-20 | 8 nights, 2022 to 2023 | 45.04 |

The first report of these objects belongs to the teams that observed them, and I do not count them among the 160. The published observations are those in the MPC database on 30 December 2026. These objects were not in the copy of the MPC orbit catalogue that I use. I found them with the MPC service that compares positions with all the published observations, which is now part of my checks before every update.

Five other objects were published first by Huang et al. My orbits agree with their positions to 0.2 to 0.35 arcsec (median for each object). For SLLTNN29 only their predicted positions were available. It also has an MPC designation, 2014 HX208:

| My label | Huang et al. | Reported by them to the MPC |
|---|---|---|
| SLLTNP9 | C001 (ZHTNO01) | yes, 19 November 2026 |
| SLLTNN29 | C002 (ZHTNO02) | yes, 19 November 2026 |
| SLLTNS18 | C684 | no, as of 4 December 2026 |
| SLLTNY32 | C762 | no, as of 4 December 2026 |
| SLLTNP2 | C814 | no, as of 4 December 2026 |

Median magnitudes of the 48 objects, in different filters, run from 22.2 to 26.3. SLLTNZ3 has the widest orbit (a about 210 au), then SLLTNX42 (a about 110 au), then SLLTNX73 (a about 89 au), and SLLTNN16 the longest arc (2014 to 2022).

**SLLTNN26** now has 42 positions from March 2013 to June 2016: a 45.081 ± 0.002 au, e 0.1178, i 7.159°, chi-square 47.6 for 78 degrees of freedom. At the predicted 2013 positions the evidence for a source is about 23 powers of ten; the highest of the 1,000 shifted positions gave −3.4. In 2016 alone the test is weak: one of the 1,000 did better. With any one year left out, the orbit predicts that year within 0.17 arcsec. On two nights, 1 and 3 February 2014, the object looks fainter than expected (signal-to-noise 2.1 and 2.9, against 4.9 and 6.4), and I have no explanation yet.

**SLLTNN1** was found in all five CFHT images that cover it, from 4 April to 25 May 2014. I have not found it in 2015.

**The first nine Taurus objects** have magnitudes from 22.4 to 24.4 in r. Each appears in 7 to 9 of the 9 exposures, and no steady source is seen at its position on the other two nights. Each also moves inside the single nights, at about the speed found between the nights. Combining the nights, the motion is 5 to 25 times its formal error, a figure somewhat inflated because the second search selects on motion. In a grid of distances from 0.3 to 90 au, the closed orbits that fit lie between 34 and 64 au from Earth. Likely inclinations, which depend on the assumed orbits, are about 2° for SLLTNU2 and SLLTNU9, 3° for SLLTNU4 and SLLTNU6, 5° for SLLTNU3, 16° for SLLTNU5, and near 26° for SLLTNU10. SLLTNU1 and SLLTNU8 now have fitted orbits, described below. The search also recovered two known objects, 2014 UQ224 and 2003 UN284.

**The ten objects from the four new fields** have magnitudes from 23.3 to 24.3 in r. Each appears in 7 to 9 of the 9 exposures. At the position of each night, the catalogues of the other two nights hold no source above signal-to-noise 4 within 0.6 arcsec. Combining the nights, the westward motion inside single nights is 3.5 to 16 times its formal error. This figure is again inflated, because the search selects on that motion. Its value is mostly a little larger than the motion between the nights (by 2.7 formal errors for SLLTNU15), as such a selection would produce. In the same grid of distances, the closed orbits that fit lie between 30 and 60 au from Earth.

SLLTNU12 is the weakest of the ten: its motion inside the nights is the least certain. I therefore measured the light at its three positions in every exposure. On the right nights all 8 exposures show it, with signal-to-noise 3.8 to 6.2. On the other nights the 16 measurements never exceed 1.3. The same test on SLLTNU21, which lies in a crowded field, gave 9 detections on the right nights and at most 1.9 on the others.

**The six objects from the last three fields** have magnitudes from 23.2 to 24.5 in r. Each appears in 7 to 9 of the 9 exposures, and I measured the light at each night's position in every exposure. Combining the nights, the westward motion inside single nights is 3.3 to 9.4 times its formal error, inflated by the selection as above. The closed orbits that fit lie between 29 and 60 au from Earth. Two cases needed a closer look. Near the 16 November position of SLLTNU26 there is one bright signal in a single exposure of 18 November, 1.2 arcsec away. It is gone about 5 minutes later and is not in the 17 November images, so it is not a star. A faint red star lies 0.9 arcsec from the 18 November position of SLLTNU28. It is too faint in r to be the object, but it may shift those positions slightly, so I widened their errors to 0.15 arcsec.

**SLLTNU32 to SLLTNU35** (r 23.4 to 24.9) are each in 6 to 8 of the 9 exposures. In the others they mostly fall in a gap or near an edge of the detectors. The motion inside the single nights fits a moving object better than a fixed one. The evidence is strong for SLLTNU32 and SLLTNU34. It is weaker for SLLTNU33, where only the r night shows the motion clearly, and for SLLTNU35. At the place of each night I measured the light in the other nights, and found no fixed star. I put the chance that SLLTNU35 is real at about 96 percent, and the other three at 98 percent or more. These are my own estimates. **SLLTNU36** (r 23.6) was held back at first, because one catalogue had a source near its place on another night. The two usable r exposures give signals of 2.9 and 0.5 times the noise there, so I cannot exclude a faint fixed source at that place. However, the motion inside each of the three nights agrees with the motion between nights. On the i and r nights SLLTNU36 is seen at 7.5 to 11.6 times the noise in each exposure.

**SLLTNW8 to SLLTNW10** (r about 24.2) are in the same 2022 field as SLLTNW0 to SLLTNW7. In the new search each detection has a weight, learned from artificial objects added to the images, instead of passing or failing fixed limits. The same search on 27 shifted skies gave nothing as good as these three, but I set the limit after seeing the list. The best test is on nights that the search did not use. On 31 January (UTC) all three are at the predicted place, at 9.2, 9.5 and 14.3 times the noise, and none of 200 shifted positions is as bright. One orbit fits all the positions of each object, 7 to 9 over 37 days. If the radial speed is small, the distances are about 34, 41 and 43 au. SLLTNW10 is less secure in March: on 7 March it falls in the halo of a bright star and I could not measure it. I put the chance that each object is real at 99 percent or more. This is my own estimate.

**SLLTNZ1 to SLLTNZ6** (magnitude about 24.2 to 25.1 in the wide VR filter) are in 28 DECam exposures of 5 minutes taken on 16, 17 and 18 June 2018 (UTC). I added the exposures along many possible motions, gave each faint source a weight learned from artificial objects, and joined the three nights. Seventeen tracks scored 9 or more. The best chance track in 12 shifted skies scored 5.6. I had loosened two tolerances after seeing which artificial objects were lost, so this is not a strict test. Three of the tracks are known objects: 2018 MF13, 2004 LW31 and 2023 PJ5. My positions of 2018 MF13 agree with those at the MPC within about 0.1 arcsec.

I then removed the fixed stars, using the other two nights, and looked at the images again. The six objects are visible on every night, at 4.7 times the noise or more. In 38 tracks shifted by 25 to 60 arcsec, none reaches 4 on all three nights. This check uses the same images as the search, so it is not independent. I put the chance that each object is real at 96 percent or more. This is my own estimate. I left out five other likely tracks. One may be GCT0669 (Cerati), whose positions are not public. Another could formally be 2021 NS71, which has a very uncertain orbit. The other three are less certain. Two days of motion say almost nothing about the orbit: the distances above only hold for nearly circular orbits. The images were taken by the New Horizons team to find Kuiper belt objects. They reported 2018 MF13 and 2018 MG13 from the same nights, so they may have seen some of these six without publishing them.

**Images of July 2019.** I searched one more field of Sagittarius in the same way, photographed through the g, r and i filters on four nights from 3 to 6 July 2019 (UTC). Eighteen tracks scored 6 or more, and the best chance track in 12 shifted skies scored 3.2. Two of them are probably the known objects 2018 MF13 and 2025 NS88. I then looked for the others in the images of 2018 and 2021.

- **SLLTNZ3** is seen in June 2018, July 2019 and August 2021. The first two seasons gave a narrow strip for 10 August 2021 (UTC), 92 arcsec long (1 sigma) and 0.2 arcsec wide. In 134 exposures there is one good source on that strip, at 18 times the noise and 37 arcsec from the predicted centre. One orbit fits the 7 positions, with a 212 ± 15 au, e 0.80, i 13.5° and a closest distance to the Sun of 41.7 au. It has [its own page](https://skydex.org/slltnz3).
- **SLLTNV4** is one of the three objects of 2021 that I had held back because of star residues. The July 2019 track fits the same orbit. The two seasons together predicted its place in June 2018 within 7 arcsec along a line. On both nights with usable images there is a source 7.8 arcsec from the prediction and within 0.2 arcsec of the line, at 5.3 and 6.4 times the noise. The orbit has a 45.96 ± 0.01 au, e 0.112 and i 1.95°, with chi-square 7.7 for 12 degrees of freedom. The positions of July 2019 are the ones of the search, less precise than the others.
- **SLLTNZ2** is seen in June 2018, July 2019 and June 2021. In 2021 it is 54 arcsec from the prediction (1.4 sigma) and on the predicted line, on four nights out of four, at 3 to 6 times the noise. The orbit has a 44.16 ± 0.22 au, e 0.057 and i 4.99°, with chi-square 13 for 18 degrees of freedom. I gave larger errors to 12 and 13 June 2021, after seeing that they fit less well: on the 13th a star lies 2 arcsec away. The position common to the four nights was also chosen after seeing the images.
- **SLLTNZ7 to SLLTNZ10** (magnitude about 24.0 to 24.8) are visible on three nights, 3, 5 and 6 July 2019, at 5 times the noise or more in each. On 4 July the images are less sharp and I could not measure them. They move by 2.8 to 3.1 arcsec per hour, as expected for objects beyond Neptune. Three days are not enough to know the distance or the orbit. I put the chance that each is real at 94 percent or more. This is my own estimate.

**A second look at August 2021.** In my first search of the 2021 field, fixed limits on distance and on image coverage had removed some bright tracks. I joined the images of 9 and 12 August 2021 (UTC) again, with a score instead of fixed limits. Seventeen pairs scored above 5, where shifted skies give 0.17 by chance. I then looked for the new ones on 15 June 2021 (UTC), in 40 exposures, inside the area where each orbit could be.

- **SLLTNV5** is seen in June 2018, July 2019, June 2021 and August 2021. The 2021 observations matched a track of July 2019 that I had left aside, because it was measured on only two nights. Together they predicted the place in June 2018 within about 4 arcsec along a narrow strip. On 16 and 17 June 2018 (UTC) there are sources within 0.5 arcsec of the predicted places, among crowded stars. On 18 June there was no significant detection. One orbit fits the 11 positions, with a 42.705 ± 0.003 au, e 0.038 and i 4.74°, and chi-square 20.7 for 16 degrees of freedom. The uncertainty is formal. This fits a classical Kuiper belt orbit.
- **SLLTNV6, SLLTNV7 and SLLTNV8** (magnitude about 24.2, 24.0 and 24.4) are found on all three nights, at 13, 12 and 10 times the noise in June. None of 774, 664 and 747 shifted search areas gave an equally high score. These areas overlap, so they are not independent trials. In August 2021, the best orbits bound to the Sun are at about 32 to 34, 30 to 32 and 34 to 37 au. These ranges are only indicative, and the shape and size of the orbits are not determined. In June, stars lie close to SLLTNV6 and SLLTNV7. I left out one half-night of SLLTNV7 and one of SLLTNV8, because the signal was too weak. SLLTNV8 has since been linked to July 2019 (see below).

**Two more fields in Sagittarius.** I searched them in the same way, by adding the exposures of each night along many possible motions and then joining the nights.

- **SLLTNX1 to SLLTNX13** (VR magnitude about 23.9 to 25.6) come from 36 exposures on each of four nights: 12 and 14 June, 11 and 13 August 2021 (UTC). I searched June and August separately, two nights each, then joined the two lists. Sixteen pairs fit a single orbit. In 20 copies of the sky with the August tracks shifted, no pair does. This puts the expected number of chance pairs in the whole search below 0.15 (95 percent upper limit, if the shifted copies are representative). The distances are fairly well known, but the shape of the orbits is not. SLLTNX2 is close to 29 au and its orbit is tilted by about 23°. SLLTNX7, at about 49 au, is tilted by about 22°. I held back three of the 16 pairs, because stars spoil one of their nights.
- **SLLTNX14 to SLLTNX28** (SLLTNX14 turned out to be SLLTNV8, r about 23.9 to 25.1) come from four nights in a row, 3 to 6 July 2019 (UTC), with 30 to 34 exposures a night. Eighteen tracks appear on three or four nights, and none in 24 shifted copies of the sky. I held back three, because nearby stars spoil the measured positions or hide the object in single exposures. Three days are too short for an orbit.
- **SLLTNX22** is the odd one of this group. Among the orbits bound to the Sun that I tried, nearly all are tilted by at least 28°, and the nearly circular ones by more than 40°. It has only five good half-night positions, so this needs new images.
- **SLLTNX29** (r about 24.5) is in the same field but moves about 8.5 arcsec per hour, two to three times faster than the others. It is probably closer to the Sun than Neptune, so it may be a Centaur and not a trans-Neptunian object. Saturn was 1.3° away. SLLTNX29 is not one of its moons: it moves across the sky at almost 6 km/s relative to Saturn, against an escape speed of 1.5 km/s at that distance.

I measured all of them again on the single exposures, separately for each half of every night. As a check, I repeated the same measurement at 102 other places, 35 to 55 arcsec away. In the sum of a full night, none has a signal above 4 times the noise within 0.6 arcsec of the centre on more than one night. The objects have one on three or four nights. This uses the same images as the search, so it tests the measurement and is not independent proof. I have not established how complete this search is.

**Joining the seasons.** I compared 20 tracks of August 2021 with 31 tracks of July 2019, looking for pairs that fit a single orbit. Two pairs fit with chi-square below 4 and three below 8. In 120 copies of the sky with shifted tracks, the average numbers are 0.03 and 0.13 per copy. I also tried other pairs of seasons, so these figures are a guide and not a strict test. Afterwards I measured all the positions again and left out those spoiled by a star.

- **SLLTNV8 and SLLTNX14 are the same object.** I had listed them separately, from August 2021 and July 2019. It keeps the name SLLTNV8. An orbit fitted without the position of June 2021 predicts it to about 1.3 arcsec, with a formal uncertainty of about 1.9 arcsec. The orbit has a 36.56 ± 0.08 au, e 0.144 and i 12.43°, from 15 positions on 8 nights, with chi-square 16.9 for 24 degrees of freedom.
- **SLLTNX20** is seen on four nights of July 2019 and three of August 2021: a 43.97 ± 0.06 au, e 0.043, i 2.74°, chi-square 10.9 for 20 degrees of freedom. I left out one half-night of July 2019, where a nearby star makes the object look 1.8 magnitudes too bright.
- **SLLTNX30** (magnitude about 24.2) is new: three nights of July 2019 and three of August 2021, a 43.95 ± 0.07 au, e 0.065, i 2.11°, chi-square 6.6 for 12 degrees of freedom. Stars are close to it on several nights, and I left out 4 of its 13 half-night positions. Without the four affected nights a becomes 44.10 au, so the real uncertainty is larger than the formal one. I think it likely that all its positions belong to one object, at about 96 percent. This is my own estimate, not a calibrated probability.
- **SLLTNX6** was seen in June and August 2021. Its orbit gave a line about 1,000 arcsec long for late August 2022. On 26 and 28 August 2022 (UTC) there is a source on that line, at 6.5 and 6.8 times the noise, and the two agree with one orbit: a 43.9 ± 0.3 au, e 0.04 ± 0.04, i 3.62°. If chance sources are spread evenly along this line, an accidental alignment within 3 arcsec has a probability of about 2 percent. The same search on six other objects found none.
- **SLLTNX31** (magnitude about 24.0) is new, with three nights of August 2021 and no orbit. On a fourth night a star covers it.

The search also returned 2025 NO547, a known object. Its uncertain orbit falls 2.4 arcsec from one of my tracks, which I therefore left out of this page.

**A deep field seen in 2021 and 2022.** I searched one more field in Sagittarius, with 40 exposures of 2 minutes on each of two nights, 24-25 and 27-28 August 2022 (UTC). Adding the exposures along many possible motions, I found 70 tracks above my score limit, against 7.4 in shifted skies. After looking at the images I kept 54 of them. Two nights are not enough for an orbit, so I looked for the same objects in 80 exposures of 13 June and 9-10 August 2021 (UTC). I searched each of those nights on its own. For each 2022 track I then asked whether any orbit joins it to one source on each 2021 night, with the right motion and brightness.

With 2021 sources above 7.3 times the noise on both nights and chi-square below 10, 14 tracks find a partner. In 40 shifted skies the average is 0.5. I set these limits after a first look at the results, so this is a guide and not a strict test. Fainter sources give many chance matches, and I did not use them.

Of the 14 objects, one is the known object 2025 NX551. Another matches unpublished detections already held by the MPC, so I do not claim it. A third is SLLTNX26, already on this page. I hold back a fourth, the weakest, because 11 links as good as its own, in chi-square and signal, appeared in the 40 shifted skies. The other ten are new here:

| Object | Magnitude (VR) | a (au) | e | i (°) | Chi-square (10 degrees of freedom) |
|---|---|---|---|---|---|
| SLLTNX32 | 25.3 | 44.17 ± 0.05 | 0.091 ± 0.005 | 1.75 | 2.9 |
| SLLTNX33 | 25.6 | 39.28 ± 0.14 | 0.183 ± 0.010 | 5.26 | 3.0 |
| SLLTNX34 | 25.7 | 42.31 ± 0.19 | 0.169 ± 0.014 | 2.77 | 2.1 |
| SLLTNX35 | 25.5 | 39.52 ± 0.13 | 0.210 ± 0.008 | 11.56 | 3.6 |
| SLLTNX36 | 24.4 | 42.77 ± 0.14 | 0.046 ± 0.026 | 1.56 | 0.4 |
| SLLTNX37 | 26.0 | 44.92 ± 0.25 | 0.117 ± 0.019 | 2.12 | 5.2 |
| SLLTNX38 | 24.7 | 39.30 ± 0.02 | 0.203 ± 0.001 | 1.30 | 1.4 |
| SLLTNX39 | 24.9 | 39.37 ± 0.15 | 0.185 ± 0.008 | 1.35 | 0.6 |
| SLLTNX40 | 24.5 | 44.02 ± 0.07 | 0.084 ± 0.006 | 3.38 | 0.7 |
| SLLTNX41 | 25.5 | 43.50 ± 0.07 | 0.032 ± 0.013 | 2.31 | 4.2 |

I measured each object separately in the two halves of each night, 8 positions in all. If I leave out one night of 2021, the other three nights only give a line on the sky, 37 to 97 arcsec long (1 sigma) and 0.1 to 0.2 arcsec wide. In the best fit of each test, the mean position of the night left out falls within 0.12 arcsec of that line. Where it falls along the line says little, because three nights do not fix the orbit. The errors in the table are formal and hold only if all four nights show the same object. SLLTNX37 is the faintest and least certain. I put its chance of being real and correctly linked at about 96 percent, and the others higher. This is my own estimate.

**SLLTNX26** now has an orbit from three seasons. I had seen it on three nights of July 2019. The orbit fitted to 2021 and 2022 alone predicts a line about 22 arcsec long (1 sigma) for 2019, and the mean of its 2019 positions lies about 0.1 arcsec from that line, and within about 1 arcsec of the best prediction. All 13 positions together give a 39.378 ± 0.004 au, e 0.288 and i 4.85°, with chi-square 10.5 for 20 degrees of freedom.

Five of these eleven objects, SLLTNX26, SLLTNX33, SLLTNX35, SLLTNX38 and SLLTNX39, have a near 39.4 au. That is where objects go round the Sun twice while Neptune goes round three times, like Pluto. I have not tested whether they are really locked in this resonance.

**SLLTNX42** comes from the same 2022 field. I linked its two nights of August 2022 to 8-9 and 11-12 August 2021 in the field next to it, then found it where the orbit predicted on 15 June 2021 (UTC), in images I had not searched. The orbit has a 110.2 ± 0.3 au, e 0.712 and i 21.86°, with a closest distance to the Sun of 31.7 au. It has [its own page](https://skydex.org/slltnx42).

**SLLTNX43 and SLLTNX44** come from a deeper look at the same field. I added all 100 exposures of each 2021 night instead of 40, and joined them again with the 2022 tracks. With 2021 search peaks above 10 times the noise on both nights and search chi-square below 6, 14 distinct tracks find a partner, against 0.85 on average in 40 shifted skies. Most were already on this page. I had held back one of the new ones (SLLTNX43) and rejected the other as a possible chance match, because 40 exposures did not show them well enough. SLLTNX43 has a 45.09 ± 0.08 au, e 0.070 ± 0.009 and i 6.77° (magnitude 25.9, chi-square 4.8 for 10 degrees of freedom). SLLTNX44 has a 43.71 ± 0.13 au, e 0.067 ± 0.015 and i 0.83° (magnitude 25.9, chi-square 3.8 for 8 degrees of freedom). SLLTNX44 passes both cuts. SLLTNX43 does not: its search peaks are 11.2 and 9.1 times the noise and its search chi-square is 7.0, so its link between the years is less secure. For SLLTNX44 I left out the first half of one 2021 night, because the position there is 0.75 arcsec off and the brightness is wrong. The errors of both orbits assume that the links are right. I looked at six other new links and left them out, after checking their positions in the two halves of each night and their orbits.

**A CFHT field in Aquarius.** SLLTNX45 to SLLTNX72 are in MegaCam images of one square degree around right ascension 334.6° and declination −12.3°, taken in run 22BP34 and public since February 2023. I used 32 exposures of 5 minutes on each of five nights in 2022: 5 August, 20, 23 and 29 August, and 20 September (UTC). I first searched the three nights of 20 to 29 August, adding the exposures of each night along many possible motions and then joining the nights. Twenty-four tracks scored above 9, against 1.0 in shifted skies. I kept 26 tracks of 30 after measuring them on the single exposures. The same measurement at 102 empty places never gave a similar result. These 26 are SLLTNX45 to SLLTNX70.

I then searched 5 August and 20 September on their own, without using the first three nights. For each track I listed all the orbits that fit August and looked for a source on the predicted strip, about 20 arcsec long, with the right motion. I found 23 of the 26 on 5 August and 22 on 20 September, 25 different objects in all. The last one, SLLTNX53, was found on 20 September only in the first pass described below. The same comparison on 20 shifted skies gives 0.85 chance matches per sky on 5 August and 0.35 on 20 September, for all the objects together. I had loosened the star calibration for these two nights after a first pass, because half of the detectors had too few usable stars, so the first pass and the second are not independent tests.

SLLTNX71 and SLLTNX72 were too weak in the August search alone. I took all the fainter August tracks, looked for sources on both 5 August and 20 September, and kept those where one orbit fits everything. Among tracks with search peaks above 7 times the noise on both of those nights, and with chi-square below the degrees of freedom plus four, 21 pass, against none in four repeats with independently shifted sources. Nineteen of the 21 were already in the list, and the other two are these.

**Seventeen of them again in 2023.** I looked for the same objects in MegaCam images of 13 August, 15 September and 18 September 2023 (UTC), 32 exposures per night, now public. Each night was searched on its own. The 2022 orbit of each object, with its uncertainty (about 100 to 180 arcsec for most, 600 to 750 arcsec for SLLTNX63 and SLLTNX68), says where to look and how fast the object should move. As a test of the method I hid the night of 20 September 2022: 24 of the 28 objects were found again, against 0.03 expected by chance.

On the two September nights together, 12 objects have a source on both nights that fits one orbit with 2022. In 300 pairs of shifted skies, 11 of them never have a chance pair as strong. SLLTNX68 has one in 4 of the 300. I then searched 13 August, using orbits already fixed by 2022 and September, with errors of about 1 arcsec. Nine objects appear there, seven of them among those 12, at the predicted place, against 0.02 expected by chance. This settled SLLTNX56, SLLTNX63 and SLLTNX68, which I had left in doubt. SLLTNX70 rests on 13 August and 15 September. SLLTNX52 rests on 15 September alone, with a signal of 16 times the noise. SLLTNX57 and SLLTNX69 were seen without help on 15 September and then measured at the predicted place on 18 September.

| Object | Magnitude | Nights | a (au) | e | i (°) | q (au) | Chi-square / degrees of freedom |
|---|---|---|---|---|---|---|---|
| SLLTNX46 | 25.2 | 7 | 43.790 ± 0.089 | 0.0640 ± 0.0132 | 3.67 | 41.0 | 10.9 / 22 |
| SLLTNX47 | 25.8 | 7 | 43.516 ± 0.086 | 0.0595 ± 0.0137 | 2.11 | 40.9 | 9.1 / 22 |
| SLLTNX48 | 25.7 | 8 | 44.7540 ± 0.0053 | 0.0208 ± 0.0022 | 2.10 | 43.8 | 9.8 / 26 |
| SLLTNX50 | 25.7 | 8 | 44.0374 ± 0.0044 | 0.0592 ± 0.0006 | 1.80 | 41.4 | 26.9 / 26 |
| SLLTNX51 | 26.1 | 6 | 43.94 ± 0.17 | 0.0778 ± 0.0258 | 2.30 | 40.5 | 10.3 / 18 |
| SLLTNX52 | 25.2 | 6 | 42.77 ± 0.11 | 0.0663 ± 0.0147 | 3.81 | 39.9 | 14.9 / 18 |
| SLLTNX54 | 25.4 | 7 | 43.722 ± 0.079 | 0.0589 ± 0.0124 | 2.31 | 41.1 | 9.3 / 22 |
| SLLTNX55 | 24.8 | 8 | 39.376 ± 0.011 | 0.1157 ± 0.0012 | 15.12 | 34.8 | 7.4 / 26 |
| SLLTNX56 | 25.6 | 7 | 45.4359 ± 0.0073 | 0.1284 ± 0.0005 | 1.77 | 39.6 | 20.5 / 20 |
| SLLTNX57 | 25.4 | 8 | 42.9292 ± 0.0042 | 0.0279 ± 0.0014 | 2.23 | 41.7 | 34.5 / 26 |
| SLLTNX60 | 26.0 | 7 | 43.302 ± 0.064 | 0.0456 ± 0.0109 | 2.00 | 41.3 | 9.6 / 22 |
| SLLTNX63 | 26.3 | 8 | 42.9565 ± 0.0066 | 0.0522 ± 0.0013 | 1.88 | 40.7 | 18.4 / 24 |
| SLLTNX65 | 25.6 | 8 | 45.5672 ± 0.0039 | 0.0295 ± 0.0010 | 1.71 | 44.2 | 10.4 / 26 |
| SLLTNX68 | 26.1 | 8 | 43.862 ± 0.034 | 0.1921 ± 0.0020 | 8.04 | 35.4 | 14.5 / 24 |
| SLLTNX69 | 25.7 | 7 | 39.299 ± 0.092 | 0.2649 ± 0.0036 | 9.23 | 28.9 | 8.1 / 22 |
| SLLTNX70 | 26.2 | 7 | 43.844 ± 0.011 | 0.0429 ± 0.0022 | 1.90 | 42.0 | 17.3 / 20 |
| SLLTNX72 | 25.9 | 8 | 45.0420 ± 0.0072 | 0.1057 ± 0.0008 | 2.50 | 40.3 | 38.0 / 22 |

The uncertainties are the formal ones of the fit. They assume that the images show the same object and that my position errors are right, so the true ones are larger. These are provisional orbits over two oppositions, and a third year would test them. SLLTNX63 and SLLTNX68 change most: with 24 days of 2022 their orbits could have been much longer, and with 2023 they are ordinary, with a near 43 and 44 au. For SLLTNX56 I left out the night of 15 September, where another source disturbs it. For SLLTNX72 I left out the first half of 5 August 2022, and the fit is still the poorest of the 17. SLLTNX69 comes inside the orbit of Neptune at its nearest point (q 28.9 au). With a near 39.3 au it is probably in the 3:2 resonance with Neptune, like SLLTNX55, but I have not tested this.

For SLLTNX45, SLLTNX58 and SLLTNX66 I have a possible source in 2023 on one night only, or one that a second night does not support, so I do not give an orbit. The 2023 images were taken in runs 23BP34, 23BT05 and 23BF10.

**What 2022 alone says about the other 11:**

| Object | Magnitude | Nights | Days | Approximate barycentric distance (au) | a (au) | e | i (°) |
|---|---|---|---|---|---|---|---|
| SLLTNX45 | 25.6 | 5 | 46 | 42.8 to 43.4 | 40.4 to 45.9 | 0.01 to 0.10 | 2.8 to 3.0 |
| SLLTNX49 | 25.7 | 5 | 46 | 38.2 to 38.8 | 42.1 to 49.6 | 0.11 to 0.27 | 10.1 to 10.9 |
| SLLTNX53 | 25.4 | 4 | 31 | not determined | not determined | not determined | not determined |
| SLLTNX58 | 26.2 | 5 | 46 | 41.3 to 42.2 | 39.1 to 47.7 | 0.01 to 0.16 | 3.1 to 3.5 |
| SLLTNX59 | 25.0 | 5 | 46 | 45.9 to 46.6 | 40.9 to 47.0 | 0.02 to 0.15 | 1.2 to 1.3 |
| SLLTNX61 | 25.0 | 4 | 31 | not determined | not determined | not determined | not determined |
| SLLTNX62 | 26.3 | 5 | 46 | 34.7 to 35.3 | 71.6 to 94.9 | 0.52 to 0.64 | 21.7 to 23.5 |
| SLLTNX64 | 25.8 | 5 | 46 | 44.2 to 44.8 | 41.0 to 46.2 | 0.01 to 0.14 | 2.1 to 2.1 |
| SLLTNX66 | 25.2 | 5 | 46 | 46.4 to 47.1 | 41.0 to 45.0 | 0.06 to 0.25 | 1.9 to 1.9 |
| SLLTNX67 | 24.4 | 5 | 46 | 38.1 to 38.5 | 61.5 to 74.2 | 0.40 to 0.52 | 28.4 to 29.9 |
| SLLTNX71 | 25.7 | 4 | 46 | 26.1 to 26.4 | 47.7 to 53.8 | 0.45 to 0.51 | 6.5 to 6.7 |

The ranges hold the central 95 percent of the weight on a fine grid of orbits bound to the Sun. The grid is uniform in the inverse of the distance from the observer (20 to 95 au) and in the radial speed as a fraction of the escape speed. A full numerical integration gives almost the same ranges. They depend on the errors I assumed for the positions, so take them as approximate: I have not calibrated how often they hold the true value. They are shown only for objects followed for 46 days. With one season these orbits are only sketched, and I do not count them among the fitted ones. Magnitudes are in the r and gri filters, calibrated on Pan-STARRS1 r, and can be wrong by about 0.2.

Some of them do not look like ordinary belt objects:

- **SLLTNX71** (magnitude 25.7) was only about 26 au from the Sun in 2022, closer than Neptune, and close to its nearest point. Its orbit is long, with a between 48 and 54 au. It was seen on four nights.
- **SLLTNX62** (magnitude 26.3) is on a wide orbit tilted by about 23°, with a between 72 and 95 au and a closest distance of about 34 au.
- **SLLTNX67** (magnitude 24.4) has a between 61 and 74 au, a tilt of about 29° and a closest distance of about 36 au.
- **SLLTNX61** (magnitude 25.0) is tilted by 28° to 40°. It was seen on four nights over 31 days, too few to know the size of its orbit.

I did not find these four in 2023: they were outside the three fields, or, for SLLTNX61, there were too many possible matches. These orbits need images from another year.

These images were taken to find Kuiper belt objects, by the Classical and Large-a Distant Solar System (CLASSY) survey. That team has probably already seen many of these objects, so I present them as independent recoveries from public images and not as first detections. Six of the 28 (SLLTNX46, SLLTNX54, SLLTNX61, SLLTNX68, SLLTNX70 and SLLTNX72) have an MPC designation from the same images, and are listed among the rediscovered objects. For the other 22 I found no public identification. The nearest object in the MPC orbit catalogue is about 12 arcmin from any of them. Some unidentified detections in the MPC file lie near the possible paths, but where they have a magnitude they are clearly brighter. Four objects listed near this field (1999 KL17, 2002 PN147, 2002 PT152 and 2002 PW152) were followed for 90 days or less, and their orbits are too poor to say where they were in 2022. I cannot exclude that some of the 22 are among them. If the CLASSY team reports them, the credit for the discovery is theirs, and I will say so here.

**SLLTNX73 and SLLTNX74** are in DECam images of 11 June, 4 August and 5 August 2023 (UTC), near right ascension 307° and declination −28.5°. I found them on the two August nights, which gave a narrow strip of possible positions for June, and in June each has a source on that strip with the right motion. The signal-to-noise on the three nights runs from 8 to 12. In 200 shifted skies a source as strong and as well placed appears 14 times for SLLTNX73 and 7 times for SLLTNX74, so the June link is likely but not certain. The magnitudes, near 25.0 and 25.1, agree between the nights, but SLLTNX74 is about 0.4 brighter in June, perhaps because of a nearby source. The orbit of SLLTNX74 is not determined.

[SLLTNX73](https://skydex.org/slltnx73) was then found again on 26 August 2022, at 14 and 15 times the noise in the two halves of the night and with the same brightness. Its provisional orbit is long: a 89.0 ± 0.7 au (formal), e 0.64, i 13.1°, perihelion 31.7 au. The size of the orbit depends on the night of June 2023, which is the weakest. It has its own page, with the details. For SLLTNX74 the same search gave no acceptable source.

The same search found again four objects published by others: E23L01, E23L02, E23L04 of the [DECam and Euclid survey](https://skydex.org/outer-solar-system-decam-euclid-survey) and C792 of Huang et al.

**A CFHT field in Taurus.** SLLTNX75 to SLLTNX88 are in MegaCam r-band images of one square degree around right ascension 60.1° and declination +19.9°, also from run 22BP34. I used about 30 exposures of 5 minutes on each of four nights: 31 October, 1 November, 24 November and 25 November 2022 (UTC). I searched the two pairs of nights separately, with the same method as in the Aquarius field. I then asked which tracks of late November lie where the orbits allowed by the first pair would put them, with the right motion and similar brightness. Twenty tracks have a match on a single orbit. In 20 repeats with the November tracks shifted by 2 to 12 arcminutes there is no match at all.

I measured the 20 again on the single exposures, separately for each half of every night, at the position given by one orbit. All of them appear on all four nights, and the positions agree with one orbit within 0.25 arcsec. As a check, I repeated the measurement at 38 other places, 35 to 55 arcsec away: none has a signal above 4 times the noise on more than one night, while the 14 objects listed here have one on all four. This uses the same images as the search, so it tests the measurement and does not replace new nights. One of the 20 is the known object 2015 VX169. Three were published before by Cerati: GCT0450, GCT0471 and GCT0472. The other 16 have no published counterpart that I could find. I list 14 of them, and I keep back two that are too weak on the last night. Two more tracks seen only on the first pair of nights are GCT0477 and GCT0484, also by Cerati.

**SLLTNX89** was in the same images, and my first search missed it. The program that links two nights tried too few distances. It had a gap around 78 au and a narrow one near 52 au, which hid this object. After I corrected it, the pair of 24 and 25 November showed one more track. The orbits it allows led to a source on 31 October and 1 November. On the single exposures it has a signal of 7 to 9 times the noise on each of the four nights, the positions agree with one orbit within 0.2 arcsec, and six control places nearby show nothing. It was about 52 au away if its orbit is nearly circular. I repeated the linking on 15 fields already searched, and no other new object came out.

A 25-day arc gives the distance and roughly the tilt of the orbit, not its size or shape. If their orbits are not very elongated, they were between about 28 and 52 au away. SLLTNX81 is the nearest, at 28 to 31 au: it may be about as far as Neptune, and not beyond it. The faintest, SLLTNX83, SLLTNX84, SLLTNX85 and SLLTNX88, have a signal of 4.6 to 8.2 times the noise on single nights and are the least certain. Images of the same field from October 2022 and October 2023 are public, and I am using them to look for real orbits.

**SLLTNU30 and SLLTNU31** move faster than the other Taurus objects, 4.3 and 4.1 arcsec per hour, so they are probably closer to the Sun than most of the belt. Both are in all 9 exposures of November 2015. On the other nights, the 36 measurements at their positions never exceed 2.1 times the noise. For these two I fitted closed orbits with no assumption about their size or shape.

- **SLLTNU30** (r 23.8) moves almost parallel to the equator, not along the plane of the planets. With all closed orbits allowed equal weight in distance and radial speed, its inclination is above 25° in 97 percent of the solutions. The full range that fits is about 23° to 129°, so a backward orbit is not excluded. The distance is 26 to 38 au from Earth.
- **SLLTNU31** (r 22.6) is the brighter one, with signal-to-noise 52 to 100 on each night of November 2015. After those three nights its orbit could still be almost anything. I then found it in Subaru images of 6 January 2016, in 4 of 5 exposures. In the fifth it falls in a gap between detectors. It is 20 arcsec from the center of the predicted area (about 15 arcsec of uncertainty on each axis), with the same brightness and the expected motion. No equally strong match appeared in 1000 overlapping offset searches, although their image coverage varied. One orbit fits all 13 positions, with chi-square 3.2 for 20 degrees of freedom. The approximate 95 percent ranges are: semi-major axis 35 to 47 au, eccentricity 0.21 to 0.42, inclination 3.2° to 3.4°, perihelion 27.2 to 28.1 au. In 2015 it was 27.9 au from the center of the solar system, close to perihelion and a little inside the orbit of Neptune. The fit strongly favors a forward orbit with a semi-major axis larger than Neptune's. A 3:2 resonance with Neptune, like that of Pluto, remains possible but unconfirmed. CFHT images of 3 and 4 November 2010 cover about half of the sampled orbital predictions, and I did not find it there.

**SLLTNU1** now has 17 positions in two seasons, on five nights from November 2014 to January 2016. The 2015 track had led to one faint source in three CFHT images of 18 November 2014. The orbit then predicted where to look on 6 January 2016. In all five Subaru exposures of that night a source lies 3.6 arcsec from the predicted place, with an expected error of 3.8 arcsec, and it follows the predicted 11 arcsec of motion in 4.6 hours. None of 400 shifted positions gave as much. As a check, the 2015 and 2016 positions alone predict a strip 0.9 arcsec wide for November 2014, and the CFHT source is 0.5 arcsec from its centre line. The orbit has a 53 ± 6 au, e 0.39 ± 0.10 and i 1.651°, at 41.8 au from the Sun. Chi-square is 57 for 28 degrees of freedom, so the measured errors are too small. I widened the uncertainties by 1.43 to allow for it.

**SLLTNU14** now has 17 positions in two seasons, on five nights. I found it in six Subaru i-band exposures of 24 January 2015, moving at the expected speed, with a combined signal-to-noise of 29. The next night it appears within 0.1 arcsec of the predicted place in two z-band exposures. The two seasons are linked by one orbit (chi-square 19 for 28 degrees of freedom), with i 4.39° and a distance of 40.7 au from the Sun. The size of the orbit is still loose: a is between 43 and 53 au and e between 0.06 and 0.44 (95% ranges). The three nights of November 2015 leave a strip about 36 by 1 arcmin for January 2015. By position alone, another distant object could fall there by chance about 7 times in 100. The matching speed and brightness make that less likely.

**SLLTNU8** now has 26 positions from March 2011 to January 2016, in four oppositions: a 43.2961 ± 0.0006 au, e 0.1442, i 24.851°, chi-square 24.0 for 46 degrees of freedom. The uncertainties are formal: they hold if all the images show the same object. Starting from the three nights of November 2015, I found it in all seven Subaru exposures of 24 and 25 January 2015 that cover it, with signal-to-noise 53 and 38 for the two nights. The same search at 100 shifted positions gave nothing above 30. The new orbit then led to two CFHT images of 2 October 2013 and three of 30 and 31 March 2011. It is also in all five Subaru exposures of 6 January 2016, within 0.1 arcsec of the predicted place. With any one group of nights left out, the orbit predicts a middle position of that group within 0.13 arcsec. No object in the MPC catalogue lies within 85 arcmin of it, and the closest orbital plane in the lists of Giorgi and Huang et al. is 3.8° away.

**SLLTNU19** gains three positions from 6 January 2016, in three of five exposures, 2.9 arcsec from the predicted place (expected error 4.4). Two of the three detections are faint, with signal-to-noise near 5. Its orbit is still not determined.

**SLLTNV1 to SLLTNV3** have magnitudes near 24.6, 25.0 and 24.9 in the wide VR filter. The six positions of each are stacks of half a night, measured against Pan-STARRS1 stars. One low-eccentricity orbit fits all six within 0.2 arcsec. With such orbits assumed, the distances are about 40 to 43 au and the inclinations about 2.3°, 3.3° and 0.5°. The shape and size of the orbits are not determined. The images were taken by a team that was searching for distant objects, so they may have seen these three without publishing them.

I compared the positions and orbital planes with the published lists named above and found no compatible identification for the 160 objects. For SLLTNX75 to SLLTNX88 I compared positions with the Isolated Tracklet File, the Skydex tables and the Huang et al. orbits, I moved the 16 objects of Cerati in this field back to 2022, and I tested 61 MPC objects with uncertain orbits nearby. None matches these 14. SLLTNX89 passed the same comparisons, with 79 MPC objects of uncertain orbit. For SLLTNX32 to SLLTNX42 I also compared the orbital planes with the MPC catalogue, Cerati, and Giorgi, and compared them with 80 known objects that have short arcs and similar planes: none comes close to the new orbits. As a check, two objects already published by Cerati matched the planes listed there within 0.0012°. Among the first 21 orbits, the closest plane in those lists is 0.028° away (SLLTNN4 and GCT0591), and its perihelion points elsewhere. For SLLTNE3, no listed orbit matches. The CFHT images come from the Outer Solar System Origins Survey (OSSOS), so I also checked its full release, including its uncharacterised detections: neither SLLTNN26 nor SLLTNN1 is there. SLLTNN26 is close to the faint limit of that field (r 24.1). Among the 9,689 distant objects in the MPC catalogue, none comes within 9 arcmin of either on the three dates I tested. The first 9 single-season objects could be compared only through positions. For the eight from 2022, I also compared the orbital planes where no positions are published; for SLLTNW6 that check is not conclusive. For SLLTNW8 to SLLTNW10 I compared positions only. For the objects of July 2019 I compared positions, and for SLLTNZ3 also the orbital planes. For SLLTNZ1 to SLLTNZ6 I compared positions, and also the orbits listed by Cerati for the 121 objects without public positions: none matches these six. For the Taurus objects, I also refitted the orbits of the unnumbered objects near the field. Only 2000 YW1, observed for two days in 2000, could formally be linked to one of them (SLLTNU3), but its orbit is too uncertain to say.

In the 3D view, red is the lead object, SLLTNN26, with the years of its observations. Amber marks four orbits in resonance with Neptune (SLLTNR16, SLLTNN2, SLLTNN5 and SLLTNN27), and grey-blue the other 56. Each dot shows where an object was when it was first photographed, so the groups of dots mark the parts of the sky that I searched. The view includes the 17 rediscovered objects. There are 94 dots: for the other 83 objects the distance is not known or not plotted.

The images show SLLTNN26 on 30 April 2014. The three exposures cover the same patch of sky: the stars stay in place and the object shifts by 4.9 arcsec in 1.7 hours.

## Limits and cautions, object by object

- **Candidates only:** the MPC has not accepted or designated any of the 160. I have not measured the false-discovery rate of the whole list.
- **Weakest cases:** the 112 objects without a determined orbit, then SLLTNN13, SLLTNS12, SLLTNV8, SLLTNU1, SLLTNU14, SLLTNX6, SLLTNX20, SLLTNX30, SLLTNX32 to SLLTNX44, SLLTNX73 and the 12 CFHT objects with orbits, which have only two oppositions. Among these, SLLTNX30, SLLTNX6, SLLTNX37 and SLLTNX43 are the least certain. SLLTNE3 narrowly missed a confirmation test that I had set beforehand. SLLTNU3 lies beside a very bright star in one of its three nights, and SLLTNU4 is faint in the first. SLLTNU4 was too faint for CFHT images of 7 December 2015, which neither confirm nor exclude it.
- **SLLTNU1 and SLLTNU14:** each orbit rests on two seasons only. If one season showed a different object, the orbit would be wrong. An image from another year would settle it.
- **Orbits to treat with caution:** with one year left out, the orbit misses that year by 14.6 arcsec for SLLTNQ31 (2016) and by 0.18 arcsec for SLLTNQ32 (2014). This is 2.5 and 3 times the expected error.
- **Possible earlier reports:** Cerati withholds the positions of about 110 objects.
- **Already published objects left out:** SLLTNR48 is GCT0070 (Cerati) and NSC0769 (Giorgi). SLLTNN17 is F4-TNO-2 (N. V. Sharma).
- **Next test:** new detections at the predicted positions, in images not used here. State vectors are in catalog.csv. Covariances for the first 32 objects are on [Zenodo](https://doi.org/10.5281/zenodo.25697852) (version 1.1).

Search software, measurements and text were produced with the AI assistant Claude Code (Anthropic).

## All changes to the page

- **2026-12-30, sixth update:** 17 objects that have an MPC designation now have their own table, as rediscoveries with longer arcs. Earlier versions counted them among the new candidates. The total is now 160 candidates, 48 of them with orbits. IDs added for SLLTNX89, and replaced for 281 positions that I sent again to the MPC on 30 December: the first files had been returned for a format problem or an expired station code. CFHT positions after 3 October 2022 now carry the station code T14. No coordinates changed.
- **2026-12-30, fifth update:** SLLTNX89 added, from the same CFHT images of Taurus, without an orbit. The total is now 177 candidates, 61 of them with orbits. IDs added for the 111 positions of SLLTNX75 to SLLTNX88 sent to the MPC on 30 December. No earlier position changed.
- **2026-12-30, fourth update:** 14 objects added from CFHT images of Taurus, SLLTNX75 to SLLTNX88, without orbits. The total is now 176 candidates, 61 of them with orbits. IDs added for the 96 positions sent to the MPC on 30 December (SLLTNX73, SLLTNX74 and 82 CFHT positions). No earlier position changed.
- **2026-12-30, third update:** SLLTNX73 found again in August 2022, with two new positions and a provisional orbit. It now has its own page. The total stays at 162 candidates, 61 of them with orbits.
- **2026-12-30, second update:** orbits for 17 of the 28 CFHT objects, found again in August and September 2023, with 82 new positions. SLLTNX73 and SLLTNX74 added. The total is now 162 candidates, 60 of them with orbits. One position of SLLTNX72 (5 August 2022, first half of the night) is now marked as not used. IDs added for the 280 positions sent to the MPC in the early hours of 30 December (UTC). The values of the earlier positions have not changed.
- **2026-12-30:** 30 objects added: SLLTNX43 and SLLTNX44, with orbits, and SLLTNX45 to SLLTNX72 from CFHT images of 2022, without. The total is now 160 candidates, 43 of them with orbits. IDs added for the 97 positions sent to the MPC on the evening of 29 December. No earlier position changed.
- **2026-12-29, fifth update:** SLLTNX42 added, with an orbit and [its own page](https://skydex.org/slltnx42). The total is now 130 candidates, 41 of them with orbits. No earlier position changed.
- **2026-12-29, fourth update:** ten objects added, SLLTNX32 to SLLTNX41, all with orbits. The total is now 129 candidates, 40 of them with orbits. SLLTNX26 now has an orbit from three seasons. IDs added for the 26 positions sent to the MPC later on 29 December. No earlier position changed.
- **2026-12-29, third update:** SLLTNX14 is the same object as SLLTNV8, so its rows now carry the name SLLTNV8. They were sent to the MPC as SLLTNX14, and I told the MPC on the same day. Two objects added, SLLTNX30 and SLLTNX31, for a total of 119. New orbits for SLLTNV8, SLLTNX6 and SLLTNX20. IDs added for the 201 positions sent to the MPC on 29 December. My earlier comparison with the other tables of Skydex skipped about 760 tables: I repeated it for every object on this page, and nothing matches. No earlier position changed.
- **2026-12-29, second update:** 29 objects added, SLLTNX1 to SLLTNX29, for a total of 118. IDs added for the 33 positions sent to the MPC on 29 December. No earlier position changed.
- **2026-12-29:** probable images of SLLTNZ3 from June 2005 described on [its own page](https://skydex.org/slltnz3), its orbit here is unchanged. Five objects added, SLLTNV5 to SLLTNV8 and SLLTNU36, for a total of 89. IDs added for the 86 positions sent to the MPC on 28 December. No earlier position changed.
- **2026-12-28:** five objects added, SLLTNV4 and SLLTNZ7 to SLLTNZ10, for a total of 84. SLLTNZ2 and SLLTNZ3 now have orbits from three seasons. I had written that SLLTNZ1 to SLLTNZ6 are at about 40 to 47 au on nearly circular orbits: SLLTNZ3 is at 45 au, but its orbit is very elongated. IDs added for the 52 positions sent to the MPC on 28 December. No earlier position changed.
- **2026-12-28:** six objects added from DECam images of June 2018, SLLTNZ1 to SLLTNZ6, for a total of 79. No earlier position changed.
- **2026-12-28:** three objects added from the 2022 DECam field, SLLTNW8 to SLLTNW10, for a total of 73. No earlier position changed.
- **2026-12-28:** four objects added from the Subaru fields in Taurus, SLLTNU32 to SLLTNU35, for a total of 70. My first search had rejected them. No earlier position changed.
- **2026-12-28:** SLLTNU31 found again on 6 January 2016: four new positions and a first orbit estimate. MPC submission ID added for the 22 positions of SLLTNU30 and SLLTNU31. No earlier position changed.
- **2026-12-28:** two objects with unusual motion added, SLLTNU30 and SLLTNU31, for a total of 66. MPC submission ID added for the 47 positions of SLLTNU22, SLLTNU23 and SLLTNU26 to SLLTNU29. No position changed.
- **2026-12-28:** six objects added from three more Subaru fields in Taurus, SLLTNU22, SLLTNU23 and SLLTNU26 to SLLTNU29, for a total of 64. MPC submission IDs added for the 103 positions of the other SLLTNU objects sent on 28 December. No position changed.
- **2026-12-28:** SLLTNU1 and SLLTNU14 now have orbits, and SLLTNU8 and SLLTNU19 have more positions: 21 new positions in all. The positions already listed did not change.
- **2026-12-28:** ten objects added from four more Subaru fields in Taurus, SLLTNU11, SLLTNU12 and SLLTNU14 to SLLTNU21, for a total of 58. MPC submission IDs added for the 90 positions of SLLTNU1 to SLLTNU6 and SLLTNU8 to SLLTNU10. Two magnitudes of SLLTNU8 (CFHT, 2 October 2013) removed: they had been calibrated to the r band but labelled i. No position changed.
- **2026-12-28:** three faint objects added from DECam images of 2021, SLLTNV1 to SLLTNV3, for a total of 48.
- **2026-12-28:** SLLTNU8 now has an orbit (21 positions from 2011 to 2015 instead of 9 over two days). The positions already listed did not change.
- **2026-12-28:** four more objects added from the same Subaru images, SLLTNU6 and SLLTNU8 to SLLTNU10, for a total of 45.
- **2026-12-28:** five objects added, SLLTNU1 to SLLTNU5, for a total of 41. MPC submission IDs added for the 30 newer positions of SLLTNN26 and SLLTNN1. The other rows did not change.
- **2026-12-27:** five objects are no longer counted, because Huang et al. had published them first: SLLTNN29, SLLTNP2, SLLTNP9, SLLTNS18 and SLLTNY32. The earlier version of this page said that no match had been found, but that catalogue had not been searched. The total goes from 41 to 36, and the lead object is now SLLTNN26 instead of SLLTNS18.
- **2026-12-27:** SLLTNN26 now has an orbit (42 positions instead of 17), and SLLTNN1 has 22 positions over 51 days instead of 17 over 11. The positions already listed did not change.
- **2026-12-27:** nine objects added, for a total of 41: SLLTNE3 and SLLTNW0 to SLLTNW7. The rows of the first 32 did not change. New colours and dots in the 3D view.
- **2026-12-27:** close-up images replaced with wider ones that show the motion. No measurement changed.


## Added on 30 December 2026, eighth update

**Three nights added together (SLLTNX90, SLLTNX91).** I added the CFHT images of 20, 23 and 29 August 2022 in the Aquarius field along about 626,000 bound orbits per tile, at distances from 25 to 85 au, after subtracting the local background and scaling to the local noise. In tests with artificial objects on two tiles, at about two false peaks per tile, the share recovered rose from 36% to 55% at magnitude 26.0 to 26.25, and from 5-8% to 26% at 26.25 to 26.5. The peaks were then searched on 5 August and 20 September 2022, nights not used in the sum. The search found again 27 of the 28 objects already known to me in the field. Two confirmed peaks are the known objects 2022 PS45 and 2022 PX45. Two more matched nothing: SLLTNX90 and SLLTNX91. They are not among the faintest: at magnitude 25.2 and 25.5 the night-by-night search had missed them. On the single exposures they have a signal to noise of 11 to 15 (SLLTNX90) and 6 to 25 (SLLTNX91) per night. Both were then found in 2023, on one night (SLLTNX90) and three nights (SLLTNX91). With a few hundredths of a chance match expected on each September night, SLLTNX90 is the less certain of the two orbits. On 15 September 2023 and on 13 August 2023 its predicted place falls in a gap between detectors, so those nights say nothing about it.

**DECam, November 2025 (SLLTNX92 to SLLTNX99, SLLTNG1 to SLLTNG5).** Two fields at right ascension 18.3 and 19.9 degrees, declination 0, on 22, 24 and 25 November 2025 (Chilean dates), g and r filters. All 13 appear on the three nights. A four-day arc does not give an orbit: with the radial motion set to zero, bound orbits fit at distances between about 32 and 48 au. SLLTNG3 is weak on the third night (signal to noise 4). The magnitudes mix g and r.


## Added on 30 December 2026, ninth update

**Pairs of nights added together (SLLTNG6 to SLLTNG17).** In the CFHT field in Taurus I added the images of 31 October and 1 November 2022, and separately those of 24 and 25 November, along straight motions. I then linked the peaks of the two pairs, 24 days apart, trying distances between 27 and 75 au. Above a combined signal to noise of 10 there were 21 links, against 4.9 expected by chance (measured on eight copies of the field with shifted positions). These are raw links: they include duplicates and objects already on this page, so the numbers do not give the share of false objects among the 12. Most of the new ones had been seen before in only one of the two pairs of nights, and so had been left out.

I then measured each object on the single exposures, in two halves of each night. All 12 appear on all four nights at the predicted place, with residuals below 0.2 arcseconds from one orbit and a signal to noise per night between 3.6 and 19. The measurement looks for a source within 1.3 arcseconds of the predicted place, on the same images used for the search, so it is a check and not an independent detection. SLLTNG14, SLLTNG15 and SLLTNG17 are the weakest: below 4 on one of the four nights. For SLLTNG12 the first half of 24 November is not used: the object lies next to the residual of a star there, and the position was off by 0.9 arcseconds. Three weaker links are kept aside and not listed.

The distances from the fits go from about 27 to 51 au, with formal errors of 5 to 11%. With the 25 days of 2022 alone the size and shape of the orbits are not determined. A later test with 9,600 artificial objects gives how often the sum of a pair of nights sees them, between 40 and 80 au: 80 to 88% at magnitude 25.5, 70 to 76% at 26, 36 to 42% at 26.5 and 2 to 4% at 27. At 100 au it is 6 to 10%, and beyond 150 au the search is blind, because it does not try such slow motions. These are upper limits: they do not include what is lost when the two pairs are linked.

The 12 were compared with the observations published by the MPC, the MPC orbit catalogue, the isolated tracklet file, the positions on Skydex and the orbits of Huang et al. (none of their 725 orbits passes within 1.5 degrees of the field in November 2022). As a check of this comparison, one of the links is GCT0472 by Gioele Cerati, recognised 0.3 arcseconds from its published position. SLLTNG11 was 28 arcseconds from GCT0471 around 1 November 2022 and 63 around 25 November: they are two different objects.

**Two years later (SLLTNX75, SLLTNX76, SLLTNX83, SLLTNX84, SLLTNG7, SLLTNG8).** The 2022 arcs predict the places at the end of 2024 only within about 1000 arcseconds along a narrow strip, too wide for one night. I searched two CFHT nights together, 29 November and 1 December 2024 (run 24BP34, gri filter), asking for the same orbit on both. On 40 copies of the sky with shifted positions, a pair at least as strong appears by chance in none for SLLTNX75, SLLTNX76 and SLLTNG8, in about 3% for SLLTNX83 and SLLTNX84, and in 5% for SLLTNG7. As a check, GCT0472 was found again with a semi-major axis of 42.9 au.

Measured on the single exposures, the six objects have on both nights of 2024 the magnitude they had in 2022, within about 0.5, and one orbit fits all the positions with residuals below 0.2 arcseconds. With these orbits SLLTNX75 was also seen at the predicted place, within one arcsecond, in the sum of the images of 5 September 2022, when it was almost stationary (signal to noise 5.7, 3% by chance); that position is not used. The orbits of SLLTNX83, SLLTNX84 and SLLTNG7 are the least certain of the six. A match for SLLTNG17 in 2024 is weaker (12% by chance) and is not used. The semi-major axis errors come from the fit alone and assume that the 2022 and 2024 sources are the same object.


## Added on 31 December 2026, tenth update

**Three nights added together, DECam (SLLTNG18 to SLLTNG29).** In the two fields of November 2025 I added the images of 22, 24 and 25 November (Chilean dates) along about 87,000 possible motions, for distances from 25 to 400 au. Each peak was then measured on the single exposures, night by night. I kept those seen on all three nights, with a signal to noise of at least 2.8 on each night and 3.5 on two of them, and of at least 2.5 on four of the six half nights, with consistent magnitudes and one common motion. The measurement uses the same images as the search, so it is a check and not an independent detection.

The search recovered the 13 objects of these two fields already on this page. It also found four objects first reported by others: 2006 SG415, 2013 RA158, 2016 QC135, and FMG1513 by F. Giorgi. They are not counted here.

As a control I repeated the search with the middle night shifted by 30 arcseconds, and measured its 117 candidates in the same way. One passed the signal cuts, and its magnitudes differ by more than 3 between nights, so it would have been rejected. Three real peaks are kept aside and not listed, because their positions scatter too much.

**A fourth night, not used in the search.** Eight g exposures per field, taken in about one hour on 12 November 2025, cover the same fields ten days before. The three later nights predict each position within about 5 arcseconds (one sigma). I looked for a source inside that ellipse, with the stars removed using other nights. Fourteen objects appear with a signal to noise of 5 or more: SLLTNX92, SLLTNX93, SLLTNX94, SLLTNX96, SLLTNX97, SLLTNX99, SLLTNG1, SLLTNG4, SLLTNG5 and, among the new ones, SLLTNG18, SLLTNG19, SLLTNG23, SLLTNG24 and SLLTNG27. In the rest of each image cutout, about 20 times larger than the ellipse, there is no other peak as strong, except one for SLLTNX92. One motion fits all four nights, so for these the observed arc grows from 3 to 13 days. SLLTNG27 lies next to a bright galaxy, so I checked that the source moves: adding the images along the predicted motion gives a signal to noise of 6.3, against 4.7 if it were still, and it is visible in both halves of the hour. Its position has a larger error. For the other objects this night gives no firm answer, which is not evidence against them.

If the orbits are close to circular, the distances go from about 36 to 60 au. The arc is too short to give the shape of the orbit. SLLTNG21, SLLTNG25, SLLTNG26 and SLLTNG28 are the weakest, and the positions of SLLTNG21 and SLLTNG22 scatter more than their errors. SLLTNG25, the farthest at about 60 au with an error of 5, was seen on three nights only.

All positions were compared with the MPC observation database, the MPC orbit catalogue, the isolated tracklet file, the positions on Skydex and the orbits of Huang et al. On the same day I compared every object on this page with all the distant orbits in the MPC catalogue, computed at the time of each observation. None coincides: the closest is 56 arcseconds away.

**June 2018 for SLLTNV8, SLLTNX20 and SLLTNX26.** The orbits predicted where these three objects should have been on 16 and 17 June 2018, within 0.2 to 4.6 arcseconds along a narrow strip. DECam images of those nights (programme 2018A-0177, PI Parker, VR filter) show a source inside the strip on both nights, with a signal to noise from 4.6 to 10.8, and at the same small distance from the prediction each time: 3 arcseconds for SLLTNV8, 1.8 for SLLTNX20 and 0.2 for SLLTNX26. The orbits now include these positions. The error on the semi-major axis of SLLTNV8 falls from 0.08 to 0.003 au, and that on the perihelion of SLLTNX20 from 0.3 to 0.02 au.


## Added on 31 December 2026, eleventh update

**Three nights of June 2018 added together, DECam (SLLTNG30 to SLLTNG40).** The images are 30 VR exposures of 300 seconds from programme 2018A-0177 (PI Parker), in a crowded field at right ascension 286 and declination -22, taken on 15, 16 and 17 June (Chilean dates). I added them along the possible motions for distances from 25 to 440 au. The sum shows 33 peaks above a signal to noise of 7.5. As a control I repeated the search with the middle night shifted by 30 arcseconds: no peak passes 7.5. One control with no event is compatible with up to 3 false peaks (95% limit), so a few of the peaks could still be false.

Three peaks were dropped because the signal is not shared by the three nights, and three are SLLTNV8, SLLTNX20 and SLLTNX26, already on this page. The other 27 were measured on the single exposures of 16 and 17 June. On 15 June the seeing and the residuals of the stars spoil that measurement, so the position of that night comes from the filtered images used in the search, at the place predicted by the other two nights alone. Each listed object is there, with a signal to noise from 4.7 to 6.7 and within about one arcsecond. This is a check and not an independent detection, because the search had already used that night.

I list only the 11 objects with a signal to noise of at least 4.5 on 15 June and one motion that fits all the nights. Four more are SLLTNX19, SLLTNX25, SLLTNX27 and SLLTNX28, described below. Twelve others are kept aside: too faint, with positions that scatter too much, or with a doubtful link. SLLTNG37 has only four exposures on 15 June. SLLTNG39 and SLLTNG40 change by more than one magnitude between half nights, probably because of nearby stars. SLLTNG33, the brightest at magnitude 22.9, could be closer than Neptune.

If the orbits are close to circular, the distances from the Earth go from about 27 to 58 au, with errors of 2 to 3 au. Three nights in a row cannot give the shape of an orbit.

The positions were compared with the MPC observation database, the isolated tracklet file, the positions on Skydex, the orbits of Huang et al. and all the distant orbits of the MPC catalogue computed at the time of each observation. No match. The nearest is 2022 LR15, 25 to 59 arcseconds from SLLTNG31: it moves at a different speed and should have been three magnitudes fainter.

**Two years for SLLTNX19, SLLTNX25, SLLTNX27 and SLLTNX28.** These four were known only from July 2019. I looked for orbits that join them to the tracks of June 2018. The four orbits fit all the positions, with a chi squared of 14.8 for 14 degrees of freedom, 18.5 for 20, 25.8 for 16 and 13.3 for 20. As a control I moved the 2019 positions by 5 to 25 arcminutes in 100 different ways and searched again. Apart from the same pairs, which fit again when the shift runs along the orbit, bound orbits with a chi squared below 25 appeared twice in 100 trials, for a single pair. The control does not measure the probability that one given link is wrong. SLLTNX27 is the least certain: one position of July 2019 is 0.4 arcseconds away from the orbit. Two other possible links, for SLLTNX23 and SLLTNX24, fit badly, and one for SLLTNX21 rests on too few positions: they are not used.

SLLTNX25 has a long orbit, with a semi-major axis of about 63 au, between 59 and 70 at 95%, and a closest distance of about 32 au. The orbit predicts where it should be in CFHT images of 24 October 2019: there is a source at 1.3 arcseconds from that place, inside the error, with a signal to noise of 5.0. On 29 October there is a weak one, 3.3, and on 25 October none. It is a promising sign and not a confirmation, and these positions are not used in the orbit.


## Added on 31 December 2026, twelfth update

**Two nights of July 2019 added together, CFHT (SLLTNG41, SLLTNG42 and a second year for SLLTNG37).** The images are 82 exposures of 205 seconds in the wide gri filter, from run 19AC24 (PI Edward Ashton), taken on 3 and 4 July 2019 at right ascension 288 and declination -22. The sum of the two nights shows 13 moving sources above a signal to noise of 8 between about 25 and 65 au. As a control I repeated the search with one night shifted by 40 pixels: above 8.7 there are 12 sources in the real sky and none in the shifted one.

The same field was observed by DECam from 3 to 6 July (UT). My earlier search of those images had found three tracks that I had kept aside, two of them because the measurements on the single images did not agree well and one because it could not be measured. Three of the CFHT objects fall on those tracks. For each object I computed the place expected on the DECam nights from the CFHT positions alone, and looked in the list of DECam sources within one arcsecond. In 200 trials per night with a shifted place, no source with the right motion was found. SLLTNG41 is seen on four dates and SLLTNG42 on three. One DECam position of SLLTNG41, on 3 July, comes from the older track, because it falls just outside the search radius.

**How the positions were measured.** The DECam images of this field are no longer on my disk, so the DECam positions are those of the summed images of each night. I compared 54 such positions of 15 other objects with the careful measurements already published here: the difference is 0.18 arcseconds on each axis, and I use this as the error. The CFHT positions in this wide filter have a small shift, because the atmosphere bends blue and red light in a different way and the field is low in the sky from Hawaii. Six objects of this page measured by both telescopes give a shift of 0.23 arcseconds in declination and 0.06 to 0.12 in right ascension, with a scatter of 0.09 between objects. The CFHT positions are corrected for it and the scatter is included in the errors. My other CFHT positions were taken in a narrower filter and are not changed.

**SLLTNG37.** The third CFHT object is SLLTNG37, found in June 2018. One orbit fits the 13 positions of the two years, with a chi squared of 8.3 for 20 degrees of freedom. The semi-major axis is about 47 au, between 46 and 51 at 95%. As a control I moved the 2018 positions of all my tracks by 5 to 25 arcminutes in 2000 different ways: SLLTNG37 itself fits as well as the real one in about 1% of the trials, and no other track ever does. I consider the link probable, to be confirmed in a third year.

SLLTNG41 and SLLTNG42 have no orbit. They were compared with the MPC observation database for both telescopes, the isolated tracklet file, the positions on Skydex, the orbits of Huang et al. and all the distant orbits of the MPC catalogue computed at the time of each observation. No match. Eight other CFHT sources are kept aside, because they are seen in two nights only or have a single weak DECam source.


## Added on 31 December 2026, thirteenth update

**Five nights of August 2021 added together, DECam (SLLTNG43 to SLLTNG52, and a third year for SLLTNX25).** The images are 89 VR exposures from programme 2021A-0062, at right ascension 291 and declination -22, taken from 8 to 12 August 2021 (Chilean dates). The first and the fourth night are long, the other three are short. I had already searched the nights one by one. The sum of the five nights goes a little deeper, and shows 29 moving sources above a signal to noise of 8.2 between about 25 and 65 au. Ten of them are objects already on this page, found again within one arcsecond, and one more is SLLTNX25, described below.

As a control I repeated the search with alternate nights shifted. In the part of the field covered by both searches there are 23 sources above 10 in the real sky and 5 in the shifted one, 33 and 14 above 8.5. The control still contains real objects that are bright in the unshifted nights, so it overestimates the false ones, and it cannot say how many of the single candidates are false.

**A stricter test on the short nights.** For each candidate I computed the orbit from the two long nights alone. Then I measured the signal at the predicted place on the three short nights, without moving the point to the nearest peak, and compared it with 300 empty places nearby. For nine of the ten listed objects no empty place is as strong as the object. For SLLTNG48 three of the 300 are, so it is the least certain. The combined signal to noise of the short nights goes from 4.8 to 9.9, and the weakest are SLLTNG51 and SLLTNG52. The search had already used these nights, so this is a check and not an independent detection.

I list the objects seen on at least three nights, with positions that agree with one motion within 0.6 arcseconds. On the short nights a position is used only if its signal to noise is at least 4. One half night of SLLTNG44 is left out, because it is 1.2 arcseconds away from the motion given by all the others, probably for a nearby star. In SLLTNG48 and SLLTNG50 too, a star may add light on the first night. Eight other candidates are kept aside. One of them fits badly with SLLTNX23 and could be the same object.

If the orbits are close to circular, the distances go from about 35 to 45 au, with errors of several au. Four days cannot give the shape of an orbit.

The positions were compared with the MPC observation database, the isolated tracklet file, the positions on Skydex, the orbits of Huang et al., the uncertain orbits of the MPC catalogue and all its distant orbits computed at the time of each observation. No match.

**SLLTNX25.** The orbit published in the eleventh update came from 2018 and 2019. It predicted the place of August 2021 inside a strip 40 arcseconds long and only 0.1 wide (one sigma). The object is there, 20 arcseconds from the centre along the strip. I use the four positions of the two long nights. The position of 10 August is left out: it is about one arcsecond away from the orbit, and it comes from a short night. With three years the semi-major axis is 62.2 ± 0.1 au, instead of 63 ± 3, with a chi squared of 28.7 for 28 degrees of freedom. The closest distance to the Sun is 32.7 au and the farthest about 92.


## Added on 31 December 2026, fourteenth update

**SLLTNG44 and SLLTNZ9 are the same object.** I had listed them separately, from August 2021 and from July 2019. It keeps the older name, SLLTNZ9. The positions of August 2021 were sent to the MPC as SLLTNG44.

First I looked for five of the ten new objects of August 2021 in 21 DECam exposures of 14 June 2021, from the same programme. The cleaning of the stars was adjusted only on three objects already on this page: two of the three came out as the strongest source at the right place, and SLLTNV2 did not. With the settings fixed, three of the five new ones were found: SLLTNG44, SLLTNG45 and SLLTNG46. The same search in displaced places gives a source as strong in 1 of 219 trials for the first, and in none of about 310 for each of the other two. SLLTNG47 and SLLTNG50 gave no clear result, and the other five were outside the images, or almost.

With June and August together I compared these three with my tracks of 2018, 2019 and 2022. Only SLLTNG44 has a match, SLLTNZ9 of July 2019. One orbit fits the 10 positions of the two years, with a chi squared of 8.2 for 14 degrees of freedom and typical differences of 0.1 arcseconds. As a control I moved the 2019 tracks by 2 to 25 arcminutes in 1600 different ways: none fits as well, and 11 come close. The semi-major axis is 42.96 ± 0.03 au and the eccentricity between 0.02 and 0.08, an ordinary orbit of the main Kuiper belt.

The known object 2018 MF13 passes 85 to 91 arcseconds from SLLTNZ9 in July 2019. No single orbit can join its published positions to mine: it is another object.


## Added on 31 December 2026, fifteenth update

**SLLTNG53** is new. It is in DECam images of 15, 16 and 17 June 2018 (UT dates 16 to 18 June), programme 2018A-0177, found by adding the three nights together. At magnitude about 22.5 it is bright enough to be seen in all the 20 single images I looked at. My first search missed it because it moves at 4.8 arcseconds per hour, just above the limit of that search.

One orbit fits its positions within 0.1 arcseconds. With three consecutive nights only the present distance can be estimated, about 20 to 35 au from the Sun. So it could be a Centaur, or an object with a longer orbit now close to its nearest point to the Sun. I cannot tell the two cases apart yet.

As a control, I repeated the whole sum in nine displaced skies. None gives a signal above 7.7, the threshold fixed before looking; SLLTNG53 has 9.05. Two weaker signals of the same field also passed that threshold, but their positions, measured on the single nights, are disturbed by stars. I do not list them.

I found no match in the MPC orbit catalogue, in the isolated tracklets, in the MPC service for near duplicates, in the lists of Huang et al. or in the tables on Skydex, checked again on 31 December. The comparison with objects whose orbits are poorly known is limited by their large uncertainties.

The MPC submission ID is added to the three positions of June 2021 of SLLTNZ9, SLLTNG45 and SLLTNG46.


## Added on 1 January 2027, eighteenth update

**Two DECam fields of March 2014 (SLLTNG54 to SLLTNG66).** The images belong to programme 2014A-0313 (PI Vivas), made for another purpose: 155 exposures, mostly in the g and r filters, on the nights of 7, 8 and 9 March 2014 (Chilean dates), at right ascension 152.3, declination -2.4 and right ascension 154.3, declination -0.8. I added the images of each night along the possible motions, then kept the motions that one orbit can explain on all three nights.

Each field gave 13 tracks above the limit that I use for these fields. In 24 copies of the sky, where the nights are shifted and no real link can exist, 0.2 and 0.3 tracks are expected by chance. All 26 appear as points in the images when I follow their motion, and are weaker or absent when I add the same images without following it. In a few cases one night is weak. This check uses mostly the same exposures as the search, so it is not an independent detection.

**Two weak cases.** SLLTNG58 and SLLTNG59 have the lowest linking scores of the 13 (13.2 and 11.4, where the limit is 10), in the range where a chance link is less unlikely. For SLLTNG58, one night is faint and the signal of the last night is 1.6 arcseconds from the place that the search gave. SLLTNG59 is a moving object of the outer Solar System, but its distance is so uncertain that it could be a Centaur, inside the orbit of Neptune on average, and not a TNO. Both need another date.

**Objects that are not mine.** Eleven of the 26 are already known or reported:

- 2019 AO142, 2014 FJ70 and 2026 EY139 have MPC designations. For 2026 EY139, designated in 2026, one orbit fits its published positions and mine of 2014. J. Cody had already found it in these images.
- One is the tracklet FPmq1QV in the MPC isolated tracklet file, observed on the same nights.
- Six are GCS0158 to GCS0163, reported by Gioele Cerati (arXiv:2611.14330) in December 2026 from the same images. My search found all six of his objects in that field, within 0.6 arcseconds.
- One is [GCD0001](https://skydex.org/gcd0001), also by Gioele Cerati, with an orbit from 2014 to 2018. My three nights alone put it 77 to 102 au from the Sun; his orbit gives about 83 au.

Two more tracks are kept aside, because I could measure their positions on two nights only. The other 13 are listed here.

**Positions.** I measured each object again on the exposures, in two halves of each night when it is bright enough. The coordinates of the images agree with Gaia DR3 within 0.01 arcseconds. For the three objects with a designation, the differences from an orbit that does not use the MPC positions of those nights, fitted together with mine, are 0.04 to 0.08 arcseconds. Three half nights, one each for SLLTNG57, SLLTNG59 and SLLTNG60, are not used: no orbit can explain them together with the others, and a star or a galaxy lies close to each. I chose them after seeing the misfit, so the small residuals of these three objects are partly a result of that choice. The agreement with Gaia is measured on stars; faint objects have larger errors, about 0.1 arcseconds or more.

**Distances.** Three nights cannot give an orbit. They only limit the distance from the Sun in March 2014, if the object is bound to the Sun (eccentricity below 0.95). These are the limits of the orbits that I tried, not confidence intervals. The last column is the signal to noise on the three nights, for the better half of the night when there are two.

| Object | Magnitude | Distance from the Sun (au) | Signal to noise |
|---|---|---|---|
| SLLTNG54 | 24.9 | 58 to 80 | 5 / 6 / 7 |
| SLLTNG55 | 25.5 | 50 to 72 | 5 / 7 / 6 |
| SLLTNG56 | 25.1 | 38 to 58 | 7 / 7 / 6 |
| SLLTNG57 | 25.1 | 36 to 54 | 7 / 6 / 6 |
| SLLTNG58 (weak) | 25.4 | 40 to 60 | 6 / 5 / 6 |
| SLLTNG59 (weak) | 25.0 | 23 to 40 | 6 / 6 / 8 |
| SLLTNG60 | 24.6 | 43 to 64 | 6 / 12 / 12 |
| SLLTNG61 | 24.6 | 32 to 50 | 8 / 18 / 11 |
| SLLTNG62 | 25.0 | 40 to 60 | 7 / 8 / 8 |
| SLLTNG63 (orbit added later, see below) | 24.7 | 37 to 53 | 6 / 8 / 10 |
| SLLTNG64 | 24.6 | 47 to 69 | 5 / 16 / 9 |
| SLLTNG65 | 25.1 | 39 to 59 | 6 / 12 / 8 |
| SLLTNG66 | 24.8 | 40 to 59 | 8 / 9 / 7 |

**Comparison with known objects.** I found no match for the 13 in the MPC orbit catalogue, in the isolated tracklets, in the MPC service for near duplicates, in the lists of Cerati, Giorgi and Huang et al. or in the tables on Skydex as they were on 1 January 2027. There are limits. Two objects of Cerati, GCT0166 and GCT0732, have no public positions and could not be excluded from their orbits alone. Three objects that the MPC lists from two to seven days of data in February 2015 (2015 DY249, 2015 DN249 and 2015 DL249) do not fit any of the 13, but their orbits are so uncertain that the test is not final. The positions were sent to the MPC on 1 January 2027 and received.

## Added on 1 January 2027, twentieth update

**Six more objects in the images of July 2019 (SLLTNG67 to SLLTNG72).** They are in the fields of Sagittarius already searched, programme 2019A-0915 (PI Peña), r filter, about 50 to 70 minutes of exposure a night from 3 to 6 July 2019 (UTC). My first search joined the nights by using the motion measured inside each night. With nights this short that motion is poorly known, and the search missed objects that are clear in the images. The new one looks for sources on a straight line over three nights, within 0.8 arcseconds, that are stronger when the images are added along the motion than when they are not. SLLTNG68, SLLTNG69 and SLLTNG70 were already on my list, but I had held them back because only two nights were accepted.

Without being told, the same search found eight objects of this page again and two that are probably 2018 MF13 and 2025 NS88. From copies of the sky with shifted nights, 0.02 to 0.2 chance tracks as strong as each of the six are expected in a whole field, and about zero for SLLTNG71.

**Images.** I downloaded the original images again and added each night along the motion, with the stars removed. In about 4700 false tracks placed near the objects, none reached 3 times the noise on three nights. The table gives the signal to noise of a second measurement, with a narrower star mask. The star mask was added after a first measurement, in which star residues were too strong; it is the same for real and false tracks. An independent review by a second AI model (Claude) repeated these tests and accepted all six as candidates, with the cautions below.

| Object | Magnitude | Distance from the Sun (au) | Signal to noise | Nights (UTC) |
|---|---|---|---|---|
| SLLTNG67 | 24.0 | 38 to 57 | 15 / 14 / 11 | 3, 5, 6 July |
| SLLTNG68 | 24.2 | 41 to 61 | 9 / 4 / 7 | 3, 5, 6 July |
| SLLTNG69 | 24.4 | 31 to 48 | 7 / 7 / 10 | 3, 5, 6 July |
| SLLTNG70 | 23.8 | 34 to 53 | 12 / 6 / 8 | 3, 5, 6 July |
| SLLTNG71 | 23.9 | 29 to 46 | 7 / 7 / 8 | 3, 4, 5 July |
| SLLTNG72 | 24.3 | 38 to 57 | 14 / 13 / 11 | 3, 4, 5 July |

The distances are the limits of the orbits that I tried, if the object is bound to the Sun (eccentricity below 0.95). Three days cannot give an orbit.

**Cautions.**

- The nights used by the search are the same images shown here, so they are not independent evidence. SLLTNG67, SLLTNG70 and SLLTNG71 are also seen on a night that the search did not use. For SLLTNG68 and SLLTNG69 that night is 4 July, which decides nothing (see below). SLLTNG68 is also faint on 5 July, next to a bright star. SLLTNG72 has no such night, because a star covers it: it is the least certain.
- On 4 July the images of the field of SLLTNG67 to SLLTNG70 are less sharp. The result there depends on how the stars are removed: 7 to 10 times the noise with one method, 0 to 3 with the other, where the noise is two to eight times larger. With the first method the positions are off by up to 0.3 arcseconds. That night is therefore not counted and not listed. The position of SLLTNG71 on 6 July, close to a star, is also left out because it is off by about 0.4 arcseconds. I made these choices after seeing the differences.
- Each position is the mean of two measurements with different star masks, which differ by 0.02 to 0.16 arcseconds; the listed errors are at least 0.10 arcseconds and at least that difference. The positions agree with a straight line within 0.12 arcseconds in each coordinate. Measured in the same way, SLLTNX20 agrees with its published positions within 0.1 arcseconds.

**Comparison with known objects.** There is no match in the MPC orbit catalogue, the isolated tracklets, the MPC service for near duplicates, the lists of Cerati, Giorgi and Huang et al. or the tables on Skydex. This does not prove that they are new. Many Rubin orbits of Huang et al. rest on a few weeks, and their places in 2019 are uncertain by degrees: R-m7_79.rel0-13 passes about 1 degree from SLLTNG67 and SLLTNG68 and could be one of them, and others of that list cannot be excluded for SLLTNG69, SLLTNG70 and SLLTNG72. The GCT catalogue of Cerati gives no position along the orbit for its objects, so that it could be compared only in part. The positions were sent to the MPC on 1 January 2027 and received.

**SLLTNX27 is also [DSO0252](https://skydex.org/dso0252-tno-milky-way-field-2018)**, found independently by Frank Liao in images of June 2018 and published on Skydex on 30 December 2026. The two sets of positions agree within about 0.3 arcseconds. It supports the object, which was among the least certain here.

## Added on 1 January 2027, twenty-first update

**SLLTNG63 has an orbit.** The object was seen on three nights of March 2014. I looked for it in public DECam images of February and March 2015, where it is too faint to show on a single night. I added the images of many nights along the paths allowed by the 2014 positions.

- **February 2015.** About 40 million paths were tried. The best one reaches a signal to noise of 7.5 (7.2 when the position is refined). The same search on six copies of the sky with shifted nights gives at most 6.5. Six copies are too few to say how rare the signal is.
- **March 2015.** The orbit from 2014 and February predicts a place on the nights of 21 and 22 March, inside an area of 17 by 2 arcseconds. There is a signal of 5.3 in that area, at the same point on both nights (3.1 and 4.3). Fifty other areas of the same size reach at most 3.8. These images had already been searched once in another way, without finding the object, so this test is only partly independent.
- **Test of the method.** Four known objects in the same images were all found again. They are brighter than SLLTNG63. SLLTNG65, searched in the same way, was not found.

The orbit is fitted to 10 positions with the planets included: chi-square 9.1 for 14 degrees of freedom. The position of 3 March 2014 and the four of 2015 each come from the sum of several images. The signals of 21 and 22 February and of the last days of February were too weak for a position and are not used.

| Fit | Semi-major axis (au) | Eccentricity | Tilt (°) | Closest distance (au) |
|---|---|---|---|---|
| All 10 positions | 44.90 ± 0.23 | 0.181 ± 0.015 | 10.92 | 36.8 ± 0.5 |
| Without 3 March 2014 | 44.69 ± 0.46 | 0.166 ± 0.033 | 10.92 | 37.3 ± 1.1 |

The errors assume that the 2015 signal is this object and not another faint one. A third year is needed to confirm it. I found no match in the MPC orbit catalogue, in the isolated tracklets from 2009 to 2020, in the MPC service for near duplicates, in the lists of Giorgi, Cerati and Huang et al. or in the tables on Skydex as they were on 1 January 2027. An independent review by a second AI model (Codex) accepted the orbit as a candidate, with these cautions, and found an error in the times of the 2015 positions that I corrected before publishing. Three of the 2015 positions (19 February, 22 and 23 March) were sent to the MPC on 1 January 2027 and received. Those of 3 March 2014 and 18 February 2015 add two nights each and are not sent. A third year was found later the same day, see the next update.

**SLLTNG67 to SLLTNG72.** Their positions were sent to the MPC on 1 January 2027 and received.

## Added on 1 January 2027, twenty-second update

**SLLTNG73 and SLLTNG74, in images of the ESO VLT Survey Telescope.** They are in a field at right ascension 15.5 h, declination -21, observed with OmegaCAM from Paranal (MPC station X11) between 24 February and 29 April 2023 (ESO programmes 110.25A9, 110.25AC, 110.25AE and 110.25AK). I reduced the original images and searched two blocks of nights separately: 24 to 28 February, and 28 to 29 April. This is the first field of this telescope in the survey.

- **SLLTNG73** is the strongest unknown source in both searches, which did not use each other's detections (signal to noise 18.8 and 13.2). One orbit fits both blocks of nights, with differences of about 0.1 arcseconds at most.
- **SLLTNG74** was found in February (10.7). Among the orbits allowed by that motion, one passes 3 arcseconds from a source of the April search (6.2) with the same motion. The same procedure links SLLTNG73 and the known object 1999 GS46 correctly. Chance matches are not negligible in this first step; the link rests on the later fit of all the nights.
- **Test of the search.** Artificial objects of magnitude 23.5 to 24 in the April images were all found (9 of 9), and 12 of 15 between 24 and 24.5. The known objects 1999 GS46 and 2014 HB200 were found again.

| Object | r magnitude | Positions | Nights | Distance from the Sun (au) | Tilt (°) | Semi-major axis (au) | Eccentricity |
|---|---|---|---|---|---|---|---|
| SLLTNG73 | 23.6 | 9 | 8 | 44.55 ± 0.04 | 13.5 | 41.5 to 44.6 | 0.08 to 0.28 |
| SLLTNG74 | 24.3 | 10 | 9 | 43.06 ± 0.03 | 5.2 | 39.0 to 62.0 | 0.30 to 0.64 |

The ranges of semi-major axis and eccentricity contain 68% of the orbits that agree with the positions (16th to 84th percentile). They come from 64 days of one season, so I list both objects without an orbit. The distance and the tilt are much better known. Chi-square: 3.1 for 12 degrees of freedom and 14.4 for 14.

**Cautions.**

- For SLLTNG73 I left out a weak measurement of 18 April (signal to noise 4.6, close to a bright star). I saw its effect before deciding: with it the best semi-major axis is 43.0 au instead of 41.4.
- For SLLTNG74 I accepted measurements down to signal to noise 4, because the two weak ones of 30 and 31 March carry much of the information. Without both, the orbit is almost free. The limit was chosen after seeing the data.
- The images were calibrated on Pan-STARRS1 stars. All positions are corrected to Gaia DR3 with proper motions (0.04 to 0.06 arcseconds in each coordinate). Exposures are added for each night along the motion, with fixed sources subtracted. The two searches share some of the images used to model the fixed sky, so they are not fully independent.
- Objects fainter than magnitude 24.5 in this field may be missed.

I found no counterpart in the MPC orbit catalogue, the isolated tracklets, the MPC service for near duplicates, the lists of Cerati, Giorgi and Huang et al. or the tables on Skydex. An isolated tracklet of July 2024, 29 arcseconds from the place predicted for SLLTNG74, moves ten times faster and is another object. An independent review by a second AI model (Codex) accepted both as candidates with these cautions. The positions were sent to the MPC on 1 January 2027 and received, except two of SLLTNG74 with signal to noise below 5.

**SLLTNG63, a third year.** The orbit from 2014 and 2015 predicts its place in DECam images of 15 and 16 February 2013 (programmes 2013A-0609 and 2013A-0611) within about 4 arcseconds along one direction. There is a source 0.9 to 1.0 arcseconds from that place on both nights, in three filters and on three detectors. Each place is empty on the other night. The brightness is 1.08 ± 0.07 times the expected one.

| Fit | Semi-major axis (au) | Eccentricity | Tilt (°) | Closest distance (au) |
|---|---|---|---|---|
| 2014 and 2015 | 44.90 ± 0.23 | 0.181 ± 0.015 | 10.92 | 36.8 ± 0.5 |
| 2013 to 2015 | 44.848 ± 0.008 | 0.1775 ± 0.0006 | 10.92 | 36.89 ± 0.03 |

Elements are barycentric. Chi-square is 15.1 for 18 degrees of freedom. The errors come from the fit alone: a common error of 0.1 arcseconds in each year would raise the one on the semi-major axis to about 0.015 au. The 2013 places are about 2 standard deviations off the predicted line. In April 2013 the images show a weak signal (0.63 ± 0.17 of the expected brightness), which I do not use. In two single images of April 2019 the best source in the predicted area reaches 4.6, where I expected about 6, and 8% of empty areas do as well: it neither confirms nor excludes the object there. The two positions of 2013 have not been sent to the MPC yet. The review by Codex accepted the third year.

## Added on 1 January 2027, twenty-third update

**SLLTNG73 has an orbit.** The VST images of February to April 2023 left one direction of the orbit open. I looked for the object along that line in public DECam images of other years.

- **2021 to 2023.** I added all the DECam images of these years along the orbits allowed by the VST positions. The best orbit has a signal to noise of 8.6, where I expected 7.4. Each image gives about the signal it should. In 24 copies of the search, shifted by 12 to 27 arcseconds, none is as good. I added a penalty for images that disagree with each other after a first run; the best orbit was the same before and after.
- **2015 and 2019, a test on images not used before.** The orbit from 2021 to 2023 left a line of about 4 arcseconds (one standard deviation) in 2019 and 16 to 18 in 2015. Along that line the signal is 10.1 in 2019 (9.5 expected) and 13.1 in 2015 (13.9 expected). The two years are independent and point to the same orbit within 0.01 standard deviations. In 2019 none of 48 shifted searches is as good; in 2015 seven are, because of stars that were not masked.
- **One year left out at a time.** Without 2015, the orbit predicts the two best positions of January 2015 within 0.2 arcseconds. Without 2019, it predicts the positions of 2019 within 0.4. Without May 2022, it predicts that one within 0.1.
- **Empty sky on other dates.** I measured the same ten places in deep DECam images taken at other times. The light there is zero within the errors: between -0.4 and 0.1 of the brightness of the object, with errors of 0.1 to 0.3. So these are not fixed stars.
- **An independent catalogue.** The NOIRLab Source Catalog DR2 lists two sources at the places of 30 January 2015 (magnitude 23.6 and 23.7 in VR, 3 minutes apart and already displaced) and one at the place of 20 August 2019 (r 23.5). My magnitude is r 23.6. The catalogue has no measurement on any other date at the places of the ten images I checked outside 2014, although other DECam images cover them.

| Fit | Semi-major axis (au) | Eccentricity | Tilt (°) | Closest distance (au) |
|---|---|---|---|---|
| VST 2023 only | 41.5 to 44.6 | 0.08 to 0.28 | 13.5 | |
| 2015 to 2023 | 41.604 ± 0.002 | 0.0921 ± 0.0001 | 13.49 | 37.771 ± 0.005 |

The orbit rests on 21 positions on 16 nights in five oppositions: chi-square 17.0 for 36 degrees of freedom. This is low, because in each image I take the best point within 0.8 arcseconds of the prediction. The errors include 0.1 arcseconds added to each position; without 2015, 2019 or May 2022 the semi-major axis changes by 0.001 au at most. DECam programmes: 2013A-9999, 2014B-0375, 2019A-0272, 2019A-0305, 2019B-0323 and 2021A-0149.

**What I left out.** In five short images of 26 April 2014 there is light at the predicted place, but a star of magnitude 22 is 2 arcseconds away and the motion cannot be seen. In March 2016 the object seems visible, but the place is masked at the edge of the detector. Three weak images of August 2022 and June 2023 agree with the orbit and are not used in the fit. An independent review by a second AI model (Codex) accepted the recovery and asked for these exclusions.

I found no match in the isolated tracklets of the MPC (within one arcminute of the path from 2011 to 2026), in the MPC service for near duplicates on the nights used, or in the lists on Skydex. The 12 DECam positions have not been sent to the MPC yet.

**SLLTNG74** was searched in the same way in DECam images of 2021 to 2024 and not found: its orbit is still open.

**Station code.** The VST positions of SLLTNG73 and SLLTNG74 were sent to the MPC under code 309, Cerro Paranal. The telescope has its own code, X11. The tables here now use X11. The effect on the positions is negligible.

## Added on 1 January 2027, twenty-fourth update

**SLLTNV6 has an orbit.** It was known only from three nights between June and August 2021. I looked for it in public DECam images of other years.

- **June 2018.** The positions of 2021 allow a strip about 2 degrees long and 2 arcminutes wide. I added the images of 16, 17 and 18 June along the orbits allowed by that strip. A source with the brightness expected (magnitude 24.0 to 24.4) is there on all three nights, at 15, 10 and 18 times the noise, in each of the 12 images good enough to show it. This was not the highest score in the strip, and it did not pass the selection threshold I had set in advance: defects present on a single night scored higher, also in the searches with the wrong motion. I chose it because it is the only one of the 40 highest peaks clearly present on all three nights, so this step alone was not a proof.
- **July 2019, the test.** The orbit from 2018 and 2021 predicts the place in July 2019 within 2 arcseconds along one line and 0.04 across it. I then downloaded 43 images of 3 to 6 July 2019 that I had never used for this object. The source is there on all four nights, with a combined detection score of 17.6, 3 arcseconds from the prediction along the line and less than 0.2 across it. The next highest point has 7.3. Searches with the wrong motion give nothing above 4.
- **A second test, in another filter.** I then measured 48 images of 4 to 6 July 2019 in the i band, also never used before, only within a radius of 0.5 arcseconds around the predicted position, fixed in advance. The object is there at 29 times the noise, within 0.15 arcseconds on every night, and on each of the three nights (19, 19 and 13). The highest of 48 comparison points around it has 5.0. The orbit already included the r positions of the same nights, so this confirms the source and its motion, not the orbit of the other years.
- **One year left out at a time.** Without 2019 or without 2021, the mean offset of the missing positions along the main direction of uncertainty is at most 1.4 times the predicted one. Without 2018 the difference is 10 arcseconds along the line, 2.4 times the predicted uncertainty.

| Fit | Semi-major axis (au) | Eccentricity | Tilt (°) | Closest distance (au) |
|---|---|---|---|---|
| 2018 to 2021 | 42.138 ± 0.003 | 0.23234 ± 0.00004 | 5.10 | 32.3476 ± 0.0009 |

The elements are barycentric, at epoch 15 June 2021. The orbit rests on 15 positions on 9 nights in three oppositions: chi-square 30.4 for 24 degrees of freedom. The errors above are formal and have been multiplied by 1.13; systematic errors in the positions are still possible. One weak position, from a single image of 3 July 2019, is left out. At that epoch the object was 32.55 au from the barycentre of the Solar System, close to its closest point. DECam programmes: 2018A-0177 and 2019A-0915.

I found no match in MPCORB, in the isolated tracklets of the MPC, in the MPC service for near duplicates on the nights used, or in the lists on Skydex. The nine new positions were sent to the MPC on 1 January 2027 and received.

**SLLTNG73.** Six of its 12 DECam positions have now been sent to the MPC. The other six are weaker and I keep them back.

## Added on 1 January 2027, twenty-fifth update

**SLLTNG75, a new candidate with an orbit from 2013 to 2023.** I found it in DECam images of a field in Sextans taken on 11 nights of February and March 2015. At magnitude 24.2 it is hard to see in one image: I add the images of several nights along many possible motions. In this search it has a signal to noise of 14.3. Forty-eight comparison places reach at most 3.5.

I then looked for it in images of other years, with the same kind of comparison places.

| Images | Signal to noise | Highest comparison place | Artificial objects found |
|---|---|---|---|
| 22 and 23 March 2015 | 16.2 | 4.4 | 6 of 8 |
| March 2014 | 11.4 | 4.0 | 7 of 8 |
| 15 and 16 February 2013 | 33.8 | 16.4 | 3 of 8 |
| December 2022 to April 2023, test | 20.6 | 10.1 | 8 of 8 |
| 7 to 31 January 2024, test | 6.8 | 3.6 | 4 of 8 |
| 2016 to 2024, second test | 10.9 | 4.3 | 8 of 8 |

- **The test.** I fixed the orbit from 2013 to 2015 and the rules before downloading the images of 2022 to 2024. In the winter of 2022 to 2023 the object is 13 arcseconds from the prediction along one direction, where the expected error was 6.4, and 0.15 across it. The expected signal was 20.2. In January 2024, with the updated orbit, it is 0.2 arcseconds from the prediction. But only 4 of 8 artificial objects passed the limit there, and my rule asked for 6, so this part of the test was not passed.
- **The second test.** I therefore took 23 more images from 2016 to 2025, never used for this object, and fixed a new rule before downloading them: a signal to noise of at least 5 within one arcsecond of the prediction. Seventeen images on nine nights, from 2016 to 2024, could be used. The object is there at 10.9 (8.4 expected), 0.4 arcseconds from the prediction. On single nights the signal is often weak: on 8 February 2018, for example, it is 0.1 where I expected 2.0.
- **2013.** A first search found nothing. The two nights were so short that the subtraction of the fixed sky also removed the object. I changed the method after seeing that result, and the object then appeared on both nights.

| Fit | Semi-major axis (au) | Eccentricity | Tilt (°) | Closest distance (au) |
|---|---|---|---|---|
| 2013 to 2023 | 41.238 ± 0.007 | 0.0626 ± 0.0001 | 11.35 | 38.66 ± 0.01 |

The elements are barycentric. The orbit rests on 16 positions on 16 nights in four oppositions: chi-square 7.0 for 26 degrees of freedom. The low value means that the errors I assign to the positions, 0.15 and 0.20 arcseconds, are larger than needed. Each position is the sum of the images of one night along the orbit. I left out the weaker nights, and the one of 19 December 2022, which is 0.5 arcseconds off. I have not tested how the orbit behaves over millions of years.

DECam programmes: 2015A-0608 (discovery), 2015A-0615, 2014A-0608, 2013A-0609, 2013A-0611, 2022B-297190 and 2023A-881453; 2014B-0404, 2021B-0909, 2019A-0305, 2021A-0149 and 2021A-0922 for the second test.

I found no match in MPCORB, in the isolated tracklets of the MPC, in the MPC service for near duplicates on the nights used, in the lists of Huang et al., Cerati and Giorgi or in the tables on Skydex. An independent review by a second AI model (Codex) twice asked for more evidence and accepted the object after the second test. The 16 positions were sent to the MPC on 1 January 2027 and received.

## Added on 2 January 2027, twenty-sixth update

**SLLTNG33 is 2025 NS88.** I had listed it as new from three nights of June 2018. The MPC has 2025 NS88 from 27 observations between 2025-07-01 and 2025-08-11, all made by others. My check compared positions of the same dates, so it could not see the match. I then fitted one orbit to the observations of 2025 and to my five positions of 2018.

- The five positions raise the chi-square by 18.6 for 10 measurements. In 1200 trials with the 2018 positions moved at random, the smallest increase was 53.5.
- The object is also in the DECam images of July 2019, at 50 times the noise, about 7 arcseconds from the place predicted from 2018 and 2025 (expected error 5) and with the same brightness. This is not an independent test: I had already seen that source in the same images on 28 December and noted it as probably 2025 NS88, without connecting it to SLLTNG33.
- All the positions together give a = 39.407 ± 0.004 au, e = 0.2472 and i = 5.146° (barycentric), with chi-square 46.3 for 64 degrees of freedom. The semi-major axis is close to the 3:2 resonance with Neptune. I have not tested whether the object is in it.
- My first position of 16 June 2018 is about 0.6 arcseconds from the orbit and is doubtful. Without it the orbit changes very little.

The first report belongs to the observers of 2025. The positions of July 2019 are not in positions.csv and have not been sent to the MPC: I want to measure them again first.

**SLLTNG71 is SLLTNV6.** I found SLLTNG71 in images of July 2019 when SLLTNV6 was known only from 2021. Later I followed SLLTNV6 back to the same nights and did not notice that it was the same object. The orbit of SLLTNV6, without its own July 2019 positions in the same filter, predicts the three positions of SLLTNG71 within 0.05, 0.06 and 0.09 arcseconds. In positions.csv they are now under SLLTNV6, marked as not used in the orbit because they come largely from the same images. The MPC received them under the name SLLTNG71.

An independent review by a second AI model (Codex) repeated the calculations and agreed with both identifications. It pointed out that the July 2019 images were not an independent test for SLLTNG33.

## Added on 2 January 2027, twenty-seventh update

**Four new candidates of 2015 (SLLTNG76 to SLLTNG79).** They are in DECam images of Sextans. The images of 17 to 24 February 2015 are short exposures of 86 seconds, mostly in the g filter, from programme 2015A-0608, and those of 20 to 22 March 2015 are longer exposures in g and r from programme 2015A-0615. I added all the nights of a field along the possible slow motions, from about 30 au outwards, and then measured the best signals again night by night, without the stars.

| Object | Magnitude | Signal to noise of all the nights | Nights with a position | Distance |
|---|---|---|---|---|
| SLLTNG76 | 24.7 | 21.6 in March, 11.9 in February | 17, 18, 19, 22 February; 20, 22 March | about 41 to 42 au |
| SLLTNG77 | 23.7 | 20.2 | 17, 18, 19, 22 February | about 37 to 40 au |
| SLLTNG78 | 24.5 | 9.9 | 17, 18, 19, 22 February | about 43 to 53 au |
| SLLTNG79 | 24.5 | 9.9 | 17, 18, 19 February | about 50 to 63 au |

The distances assume that the object is bound to the Sun and that its orbit is not extremely elongated. The nights are too few for an orbit, and the tilt is not known: for SLLTNG79 and SLLTNG78 the positions even allow orbits in the opposite direction. The magnitudes are brought to the r filter with an assumed colour.

- **Checks.** For each object, 48 places around it, measured in the same way, give at most 3.2. These places did not go through the whole search, so they do not say how often the search itself produces a false object. I have not yet repeated the whole search on a sky with the motion reversed, which would tell.
- **SLLTNG76** was found in March and then in February, close to where the March motion pointed. I left out 21 March, which is 0.7 arcseconds from the orbit of the other nights, and two weak nights, 20 and 24 February. I also looked in March 2014 and found nothing, but the images cover only part of the area and lose half of the artificial objects, so this says little.
- **SLLTNG77** is the clearest: it has the same brightness on all four nights.
- **SLLTNG78** is between 4.5 and 6.4 times the noise on each night. I looked for it in March 2015 and did not find it, but that test did not find the known objects either.
- **SLLTNG79** is between 4.7 and 6.6 times the noise on three nights. On 22 February there is a weaker signal, slightly off the place, which I did not use.

**Already known?** I compared the four with the MPC orbit catalogue, using the uncertainty of each orbit, with the observations published by the MPC for the same hours, with the isolated tracklets, with the lists of Huang et al., Cerati and Giorgi, and with the tables on Skydex of 2 January 2027. I found no match. As a control, the known object 2015 DP249, in the same images, is found by the MPC comparison. The teams that took these images have reported other objects from them, so they may already have seen these four without publishing them.

An independent review by a second AI model (Codex) repeated several measurements and accepted the four as candidates. It advised against sending the positions to the MPC until they are measured again more carefully, and I follow that advice.

## Added on 2 January 2027, twenty-eighth update

**SLLTNZ4 has an orbit from three years, and SLLTNG50 is the same object.** The first orbit of SLLTNZ4 is not mine: Frank Liao found it in CFHT images of June and July 2019 and [published it here on 30 December 2026](../../followups/decam-archive-32-tnos-landi/sllt-z1-z4-orbits-2019.md). What I add is one more night in 2019, from a different telescope, and the link with SLLTNG50, which I had listed separately from August 2021.

- **How I found the link.** I compared my one-season objects of different years in pairs, thousands of them, and this was one of the few that one orbit could fit. That alone was weak evidence: 11 of 60 random shifts of the 2021 positions fitted as well.
- **The night of 4 July 2019.** The joint orbit of 2018 and 2021 predicts a place for that night. In 70 public DECam images the object is there at 20 times the noise, 1.4 arcseconds away (expected error about 5), in both the r and the i filter and moving at the predicted speed. Earlier attempts of mine on the nights around it had given no valid result, because of a saturated star and of a fault in my test with artificial objects, now corrected.
- **Chance.** With the 2019 positions included, I replaced the 2021 positions with 3000 tracks placed at random nearby. Only one fitted. From the density of objects in that field I expect fewer than 0.01 false links among all my objects of 2018.
- **The orbit.** a = 43.90 ± 0.09 au, e = 0.0785 ± 0.0012, i = 0.997° and closest distance 40.46 ± 0.04 au (barycentric), with chi-square 22.0 for 22 degrees of freedom. This uses a minimum error of 0.15 arcseconds for each position, larger than the errors in positions.csv. With a minimum of 0.10 the chi-square would be 44.8. Almost all the excess comes from the positions of 2021.
- **Comparison.** Liao gives a = 43.95 ± 0.03 au, e = 0.071 and i = 1.00°. The semi-major axis and the inclination agree. The eccentricity differs by 0.008, and its error is not given. My positions of 2018 and 2019 alone accept both values, so the difference depends on the 2021 link. I do not have the individual CFHT positions and have not combined them with mine.

Images of June 2015 could not test the orbit: on the best night the object falls in the gap between two detectors. The two positions of 2019 were sent to the MPC on 2 January 2027 and received. The positions of 2021 were sent earlier under the name SLLTNG50.

**SLLTNG76 and SLLTNG77.** I measured their positions again, two per night where the signal allows it, and sent 8 and 6 of them to the MPC, which received them. They replace the ones listed here before; the differences are below 0.1 arcseconds. SLLTNG78 and SLLTNG79 have not been sent, because their signal is weaker and they need more nights.

**2026 EH136**, found by others in 2026, is also in the DECam images of February 2015. I sent five positions to the MPC, which received them. It is not one of my candidates and is not in the tables.

An independent review by a second AI model (Codex) repeated the measurement of 2019 and the orbit, agreed with the link, and pointed out the earlier work of Frank Liao, which I had overlooked.

## Added on 2 January 2027, twenty-ninth update

**Thirty-five candidates were not new.** I compared all the objects on this page with the observations published by the Minor Planet Center, one point every 110 seconds on every night with a position listed here, within 6 arcseconds. An independent review by a second AI model (Codex) agreed with the 35 identifications and found a fault in my first version of the check, which skipped some nights and misplaced a few objects. I corrected it and repeated it: no other match appeared. Thirty-five of my candidates coincide with designated objects, within 0.5 arcseconds on two to four nights. All of them come from the CFHT images of August to November 2022 and were reported to the MPC from the same telescope and nights, with tracking names starting with FbAS and ON2: apparently by the team that took the images. SLLTNX89 coincides with observations of the same series, ON20023, on two nights, and has no designation yet.

- **Why I missed them.** My check of 30 December did not show these observations. I do not know for certain when they became public.
- **What changes.** They move to the table of rediscovered objects and the credit for their first report goes to those who reported them. The column earlier_report gives each designation. Their positions and orbits stay in the files.
- **What remains.** Of the 51 candidates from the CFHT images of 2022, 15 have no earlier report that I could find. Since most of the others had already been reported, these may be known to the same team too.
- **Limits of the check.** It sees only observations already published, and only on the nights it compares. Of the 23 objects already known, it found 18: four of the others are in the lists of Huang et al. and not at the MPC, and one was observed by others only in 2025.

SLLTNX42 had one point 2.1 arcseconds from a single observation of a numbered asteroid. This is a chance passage and not an identification.

## Added on 2 January 2027, thirtieth update

**Four orbits from CFHT images of two years.** All the images are public. Elements are barycentric, and the errors come from the fit alone, with a minimum error of 0.10 arcseconds for each position.

- **SLLTNG6:** a = 39.54 ± 0.06 au, e = 0.216 ± 0.003, i = 17.86°, closest distance 31.0 ± 0.1 au (26 positions on 13 nights, chi-square 10.7 for 46 degrees of freedom).
- **SLLTNX78:** a = 45.64 ± 0.14 au, e = 0.040 ± 0.013, i = 1.58°, closest distance 43.8 ± 0.5 au (19 positions on 10 nights, chi-square 10.3 for 32 degrees of freedom).
- **SLLTNX82:** a = 45.55 ± 0.22 au, e = 0.080 ± 0.019, i = 2.73°, closest distance 41.9 ± 0.7 au (18 positions on 10 nights, chi-square 14.3 for 30 degrees of freedom).
- **SLLTNX64:** a = 43.35 ± 0.04 au, e = 0.048 ± 0.007, i = 2.13°, closest distance 41.3 ± 0.3 au (15 positions on 8 nights, chi-square 8.0 for 24 degrees of freedom).

**How the three objects in Taurus were followed.** I knew them from 25 days, 31 October to 25 November 2022. I first found them on 5 and 6 October 2022, inside a zone about 11 arcseconds wide, then searched the larger zone allowed in November and December 2024.

- **Signal in 2024.** SLLTNG6 reached 30 times the noise on 29 November and 1 December, against 6 for the highest control. SLLTNX78 reached 16 on 27 November, against 5.5, and SLLTNX82 28 on 3 December, against 14. For these two the second year rests on one night only.
- **Tests on nights not used before.** SLLTNG6 is at the predicted place, within 0.1 arcseconds, on 30 November and 3 December 2024, nights set aside before looking. All three are at the predicted place on 29 August, 4 and 5 September 2022, within 0.2 arcseconds and at 6 to 19 times the noise; the highest of 48 controls is 5.3.
- **Does 2022 predict 2024?** With all the nights of 2022, the predicted place in 2024 is 2.0, 1.4 and 0.4 arcseconds from the source found, with expected errors of 6, 4 and 3. The August and September positions were measured where the two-year orbit puts them, so this is not a fully independent test.
- **Departures from my own rules.** One night, 28 November 2024, was excluded after I had seen it, because the star positions could not be calibrated. On the night set aside for SLLTNX78, 3 December 2024, the object falls on a badly subtracted star, and that night says nothing. In October 2022 and August to September 2022 the objects measure 0.6 to 1.5 magnitudes fainter than in the discovery images, more than my limit of 0.6. Different filters and the subtraction of slow objects from themselves may explain it. I give no magnitudes for the new positions.

**SLLTNX64.** In September 2023 the zone allowed was several arcminutes long. My first search failed: a test with artificial objects showed a fault in how the sky background was treated. After the correction, and after I also allowed detections from a single night, a source appeared on 18 September 2023, at 15 times the noise against 10 for the highest control of that night. So it came out of the fourth version of the search, not the first. In the run that also included 11 September, leftovers of a bright star gave controls up to 35. The evidence that counts is the next test. Adding it to the orbit predicts the place on 9 and 10 September within 0.4 arcseconds. In 76 images of those nights, not used before, the object is there within 0.1 arcseconds, at 8 and 6 times the noise. Five of 48 controls are higher, all on one bright star 20 arcseconds away.

In the table, the 2022 positions of SLLTNX64 carry station code 568 and the new ones T14, because the first were sent to the MPC with the general code for Maunakea. The telescope is the same.

**SLLTNG6 and Neptune.** I followed 48 orbits allowed by the errors for 400,000 years with the four giant planets. All stay in the 3:2 resonance, with a typical swing of 75 degrees around 180. An independent run over 10 million years keeps the best orbit in resonance, but one at two standard deviations leaves it from time to time. So it is a probable member of the group of Pluto, and a third year is needed to be sure.

**SLLTNX82 may change in brightness.** On 3 December 2024 it brightens steadily by about 0.9 magnitudes in 3.3 hours, from 5 to 23 times the noise. Eight artificial objects of constant brightness, measured in the same way, change by 0.2 to 0.4 magnitudes, without the same steady rise. A very elongated body, or two bodies in contact, could do this. It is one night only, and needs to be checked.

**Comparison with known objects.** There is no match in the MPC orbit catalogue, in the MPC service for near duplicates on the nights used, or in the tables on Skydex as they were on 2 January 2027. The team that took these images has reported most of the other objects in the same fields, so it may know these too.

**SLLTNG12 is 2022 QR305.** I repeated the comparison for every object before this update. Between two checks about an hour and a half apart, SLLTNG12 began to match a designated object, within 0.2 arcseconds on four nights. Its published observations come from the same CFHT images, from 28 August to 26 November 2022. The first report belongs to others, and the candidates go from 209 to 208. New designations are still appearing, so more objects of these fields may turn out to be known.

An independent review by a second AI model repeated the fits from different starting orbits, estimated the chance of a wrong link at about 1 in 1,000 or less for each object, and asked for several of the cautions above.

## Added on 2 January 2027, thirty-first update

**Who sent the positions first?** I asked this for the 42 objects from CFHT images of 2022 that now have an MPC designation based on observations of others.

- **Method.** Each observation published by the MPC has an identifier. Four of its characters look like the sequence number that also ends every submission receipt. In my 58 receipts, from 25 December 2026 to 2 January 2027, this number always grows with time. So it can be placed between my own submissions.
- **Taurus, 16 objects:** SLLTNX75, X77, X79, X81, X83 to X88, SLLTNG9, G11, G12, G13, G16 and G17. The other set has the number CTq9, between my receipts of 31 December, 10:39 UT, and 1 January, 14:44 UT. Mine were sent on 30 December at 14:38 UT (SLLTNX) and 20:11 UT (SLLTNG).
- **Aquarius, 26 objects.** The other set has the number CSqW, between my receipts of 29 December, 00:38 and 07:46 UT. Mine were sent on 30 December at 00:01 UT, and SLLTNX90 later that day.
- **Limits.** The MPC does not document this use of the identifiers. A file that was sent again, or processed again, could have a later number than its first version. Old observations, of 2014 and 2015, follow a different numbering and cannot be compared. An independent review by a second AI model (Codex) found the order consistent, but not proof of priority. The MPC assigns the discovery credit.

In the tables, the column earlier_report gives the MPC designation also for these 42 objects. It does not mean that the other report came first.

## Added on 2 January 2027, thirty-second update

**Official submission times.** The MPC service "Where are my observations" (WAMO) gives the submission time of each published tracklet. These times replace the estimate above, and agree with it.

| Objects | Other submission (UT) | My first submission (UT) |
|---|---|---|
| 16 in Taurus | 2026-12-31 22:56:45 | 2026-12-30 14:38:31 (SLLTNX), 20:11:12 (SLLTNG) |
| 26 in Aquarius | 2026-12-29 01:39:52 | 2026-12-30 00:01:36 (SLLTNX90: 18:00:26) |

On 2 January 2027 none of my observations had been published by the MPC. Most were in the processing queue that the MPC calls "whatcode". Some were marked as near-duplicates or as needing manual attention.

## Added on 2 January 2027, thirty-fourth update

**SLLTNZ3 in CFHT images of July 2019.** The orbit from DECam gave its place on 1 and 2 July 2019 (UTC) to better than 1 arcsec. I then looked there in 80 exposures of CFHT MegaCam (run 19AC24, gri filter, 205 s each) that had not been used before.

| Night (UTC) | Exposures | Signal to noise |
|---|---|---|
| 1 July 2019 | 40 | 23.6 |
| 2 July 2019 | 40 | 29.1 |
| Both | 80 | 37.2 |

- The best of 48 control places, measured with the same motion, gives 5.7.
- Two separate stacks per night give four positions. All four lie within 0.15 arcsec of the place predicted from DECam alone.
- One of the four stacks is about 0.4 mag brighter than the others. I have not found the reason, so I give no magnitudes.
- The two nights are in a season that DECam had already covered. They confirm the object with a second telescope, but they do not add an opposition.

**SLLTNG15 = 2022 QS305.** The published observations cover 8 nights, from 29 August to 26 November 2022, under the MPC program code of W. Fraser. My 7 positions were sent on 30 December 2026 at 20:11 UT. The other set was sent on 31 December at 22:56 UT. It is now one of the independent discoveries.

## Added on 2 January 2027, thirty-fifth update

**SLLTNG80, a new candidate in the field of the galaxy cluster Abell 2670.** The public DECam images of programme 2014B-0608 were taken on four nights, from 20 to 23 August 2014 (UTC), to study galaxies. I added the nights along many possible slow motions, and then measured the best signals again, night by night and without the stars.

| Half night (UTC) | Exposures | Signal to noise | Magnitude |
|---|---|---|---|
| 20 August, first half | 8 | 14.2 | 24.7 |
| 20 August, second half | 7 | 16.0 | 24.7 |
| 21 August, first half | 8 | 9.4 | 24.8 |
| 21 August, second half | 7 | 7.4 | 24.7 |
| 22 August, first half | 3 | 4.6 | 24.6 |
| 22 August, second half | 3 | 6.2 | 24.8 |

- **Checks.** All the images together give 23 times the noise. The best of 48 places around it, measured in the same way, gives 2.9. It moves within each night as well as between nights, and one motion fits the six positions (chi-square 3.7 for 7 degrees of freedom).
- **23 August.** The object is not seen on this night. Those images are in the g filter and much less sharp, so this is not surprising, but I have not measured how faint they go at that place.
- **Distance.** Roughly 41 to 54 au, if the object is bound to the Sun. Two days are not enough for an orbit.
- **Other dates.** I found no other DECam or CFHT image that could contain it in the months around August 2014.
- **Already known?** I found no match in the observations published by the MPC for the same hours, in the isolated tracklets, in the lists of Huang et al., Cerati and Giorgi, or in the tables on Skydex. The nearest objects in the MPC orbit catalogue, 2004 PB108 and 2002 PP149, have long arcs and are 44 and 77 arcminutes away. 2025 OB737 has a short arc, but none of the possible orbits of SLLTNG80 comes within 15 degrees of it in July 2025.
- **Rejected.** Two other signals of the same search changed in brightness by about 3 magnitudes from one night to the next, so I do not list them. So far 11 of the 25 parts of the field have been searched properly. The rest will follow.

An independent review by a second AI model (Codex) accepted SLLTNG80 as a candidate and asked for the measurement by half nights given above, before sending it to the MPC.

**SLLTNX64 = 2022 PN47.** The published observations cover 6 nights, from 5 August to 20 September 2022, under the MPC program code of W. Fraser, in the same submission as the other Aquarius objects (number CSqW). That set was sent on 29 December 2026 at 01:39 UT. My positions of 2022 were sent on 30 December at 00:01 UT, and those of September 2023, which give the orbit, on 2 January 2027. It is now the 27th independent discovery in Aquarius.

## Added on 2 January 2027, thirty-sixth update

**SLLTNG81, a second candidate in the field of Abell 2670.** It comes from the same public DECam images as SLLTNG80 (programme 2014B-0608). The search of this field is now complete: all 25 parts. It recovers 107 of 125 artificial objects of magnitude 25 or brighter.

| Half night (UTC) | Exposures | Signal to noise | Magnitude |
|---|---|---|---|
| 20 August, first half | 8 | 9.6 | 25.1 |
| 20 August, second half | 7 | 8.2 | 25.3 |
| 21 August, first half | 8 | 4.9 | 25.5 |
| 21 August, second half | 7 | 4.6 | 25.3 |
| 22 August, first half | 4 | 5.2 | 24.9 |
| 22 August, second half | 4 | 4.9 | 25.2 |

- **Checks.** All the images together give 15 times the noise. The best of 48 places around it, measured in the same way, gives 4.0. One motion fits the six positions (chi-square 10.6 for 7 degrees of freedom).
- **Measured again in two other ways.** With a search area twice as wide in each direction, the six positions do not change. With the fixed stars taken only from the other nights, they move by 0.28 arcsec at most.
- **Distance.** The bound orbits that fit are mostly between 40 and 60 au. Two days are not enough for an orbit.
- **Already known?** I found no match in the observations published by the MPC for the same hours, in the isolated tracklets, in the lists of Huang et al., Cerati and Giorgi, or in the tables on Skydex. The nearest object in the MPC orbit catalogue is 2002 PQ149, 79 arcminutes away. It was followed for three months only, so I tried to fit one orbit to both. No orbit fits, and the same is true for SLLTNG80.
- **Other signals.** I measured the 36 best signals of this field in the same way. SLLTNG80 and SLLTNG81 are the only two that pass. The other 34 are seen on one night at most, or change strongly in brightness between nights.

An independent review by a second AI model (Codex) accepted SLLTNG81 as a candidate without an orbit. It asked for the two new measurements given above before sending it to the MPC.
