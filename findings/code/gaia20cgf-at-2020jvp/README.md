# Gaia20cgf (AT 2020jvp): light and numbers

`python3 numbers.py` recalculates the level part, the drop, the slow fade, the distance range, the gap to the galaxy and how much fainter the light of 2024 is than the older pictures reach. It needs Python 3 and nothing else.

**light.csv** (129 rows): Gaia's visits to two objects, as nightly means.
- `object`: Gaia20cgf is the light in Crux. Gaia18axx is SN 2018amc, a known supernova of Type II. We picked it because its curve looks much like this one, so the likeness is an illustration and no evidence.
- `utc`, `day` (days since 1 January 1970), `days_since_first_seen`
- `G_mag`: Gaia's G magnitude, larger means fainter. Empty means that Gaia looked and lists no brightness.

The rows are copied from a table of our study, which holds 184 more objects. We added the dates and left out 14 empty rows that lie within half an hour of a row with a brightness. The plot in the entry shows the magnitudes minus the one of the first night.

**Numbers in the entry that this program does not recalculate**, all from our study:
- the rise of at least 4.8 magnitudes and the empty place in the pictures of 2016 and 2017
- the true brightness, the dust and the infrared values
- how often an unrelated galaxy lies so close
- the tests with other objects (0 of 81, 1 of 27, 2 of 15, 3.5 of 100)
- the speeds of the galaxy, which the program takes as given
- everything about the pictures of 2024: the faint light, the practice places and planted stars, the shares of dwarf novae, and the second measurement

**Smaller numbers that did not fit into the entry**

*How often the kinds fade like this.* Rule: level for 50 days or more, then a sudden drop, then a straight fade near the cobalt rate for 80 days or more. Counted are Gaia curves with enough visits to show all three.

| Known label | Curves that could show it | Fade like this |
|---|---:|---:|
| Erupting binaries, mostly dwarf novae | 41 | 0 |
| Young stars | 40 | 0 |
| Classical novae | 8 | 0 |
| Type II supernovae | 27 | 1 |
| Other supernovae | 15 | 0 |

Five of the 40 young stars also had a level part, a drop and later points, but those points jump up and down, and Gaia had seen each star on 17 or more nights before. (Looked at after the test.)

*Had Gaia seen them before?* Counted afterwards, for objects that Gaia had visited on at least 10 nights more than 90 days before their brightest night.

| Known label | Visited often enough | Never seen in that time |
|---|---:|---:|
| Young stars | 36 | 0 |
| Erupting binaries, mostly dwarf novae | 40 | 3 |
| Classical novae | 8 | 4 |
| Type II supernovae | 27 | 27 |
| Other supernovae | 15 | 14 |

- *True brightness.* It holds for dust of strength E(B-V) 1.02 to 1.44. The first is the least that the color test finds, the last is an older scale of the dust map. The second session allows less dust and gets -15.5 to -17.4 for 14.5 to 20 megaparsecs.
- *Infrared true brightness on 8 July 2020,* 57 to 102 days after the explosion: -18.1 at 3.4 micrometers and -18.4 at 4.6 for 16 megaparsecs, 0.9 brighter for 24. SN 2004et had -18.4 and -18.5 on day 65, SN 2014cx -18.2 and -18.4 on day 53, SN 2014bi -16.1 and -16.3 on day 38 (Szalai et al. 2019). No other Type II-P supernova of that sample was measured between days 30 and 90. Five values of two others from days 98 to 123 are fainter than ours by 1.4 to 2.4 magnitudes at 3.6 micrometers.
- *January 2021, day 260:* -16.7 at 4.6 micrometers for 16 megaparsecs, give or take 0.3, by two separate measurements. Twelve measurements of eight Type II-P supernovae between days 200 and 300 have a middle value of -16.6 and range from -14.5 to -17.9.
- *Unrelated galaxies within 2.0 arcminutes.* Hydrogen galaxies of the same survey: 0.2% (second session, two ways) and 0.4% (ours, from 29 galaxies within 3 degrees). Extended 2MASS sources at least as bright, 99 within 3 degrees: 1.3%, an upper limit.
- *Speed of the galaxy as seen from the Sun:* 1,474 kilometers per second. The distances hold for a Hubble constant of 70 to 75. Other names: HIZOA J1221-59, ZOA J122134.197-594215.35.
- *Sizes of outbursts.* Young stars: 1 to 3 magnitudes (EX Lupi type) and 4 to 5 (FU Orionis type) in Giannini et al. 2026, up to 5 and up to 6 or more in Lucas et al. 2024. Dwarf novae 5.1 on average with a spread of 1.6, old novae 11.4 on average (Kawash et al. 2021). Outbursts of the FU Orionis type last for decades. This light faded within months.
- *Color against a dwarf nova.* The light had 4.2 magnitudes between Gaia's band and 3.4 micrometers. A hot disk behind all the dust of the map would show about 2 to 3.3 by our estimate.
- *Mergers.* The three in our Galaxy with a measured peak have -4.1, -6.6 and -9.8, the two brightest of the study -15.0 and -15.5 (Pastorello et al. 2019). V1309 Scorpii lost 3.1 magnitudes at 2.2 micrometers in 373 days, ZTF SLRN-2020 2.0 at 4.6 micrometers in 364 days.
- *Other reasons for the shallow drop:* more radioactive nickel than usual, or gas around the star.
- *Marks of the spectrum test.* We first thought of 12 of 15 as the mark. Practice showed that the rule finds only about half of the known ones, so before the test we lowered it to 35 in 100. It missed that, too. The second rule, for hydrogen alone, passed 6 of 15 Type II supernovae, but also 5 of 29 others, where at most 2 were allowed.
- *Color, a second program.* By the reviewer's own program 9 of 15 other Type II supernovae, 8 of 13 Type Ia, 6 of 13 erupting binaries and none of 7 young stars lie inside the color marks (ours: 6, 8, 7 and none). Of the Type Ib and Ic, 5 of 7 (ours: 4).
- *The rise.* 4.8 magnitudes is the least for dust of 0 to 8 magnitudes in front. Behind 3 magnitudes or more it is at least 5.1.
- *Order of the color test.* The file with the marks was on our disk 13 minutes before the plan, because the light curve came from it.

**The pictures of 2024**
- *What we found.* 20 pictures of 17 March to 11 May 2024 (Dark Energy Camera, filter i, 300 seconds each), lined up on Gaia's stars and added up. Our program finds a light of magnitude 24.4, 9.5 times the error of a lone star, 0.18 arcseconds west and 0.14 south of the place, together 0.23. Of planted stars as bright as this about 3 in 10 came out as far off or farther.
- *Single months.* March alone shows a light of 24.5, 0.34 arcseconds away, April alone one of 24.7, 0.27 away. Both are just outside the 0.25 we allowed. One faint star would look like that. So some light is probably there; whether it is a star, and exactly at the place, stays open. The two pictures of May are too shallow. In red light (three pictures) no star was found; a lone one of 24.5 would show.
- *The second measurement.* The agent wrote its own program, fixed its rules first and changed them once after a test beside the middles of the pictures. It found 11 of the 12 planted stars and called none of the 11 other places a star (one "can't tell"). At our place it gave the light to a faint point of about magnitude 24.9, 0.27 arcseconds off. With the crowd of neighbors counted in its error, only a star brighter than 23.3 would have counted there.
- *Neighbors.* Two stars about 65 times as bright stand 2.0 and 2.1 arcseconds away, and their light had to be taken off first. That alone does not make false stars: at 300 other places with such a neighbor the program finds one in 5 of 100 cases. (Counted after the look.)
- *The rule.* "A star fainter than 21.9 there takes 'very probably' back to 'probably'" went into the plan on 29 December 2026, after the practice and a few minutes before the place was opened at 05:11 UTC. A reader who was not involved had asked for it. What the second measurement says does not enter the rule, so its "no" does not bring the word back.
- *Dwarf novae.* The shares come from 1,617 known ones (Kawash et al. 2021), for a peak between 17.0 and 17.9 in this light, which nobody measured.

| A star there in 2024 | Dwarf novae that would leave one | Quiet places that have one by chance |
|---|---:|---:|
| any that is too faint for the pictures of 2016 and 2017 | 42 to 52 of 100 | 6 of 100 |
| one of about this brightness, 23.9 to 24.9 (counted after the look) | 4 to 9 of 100 | 2 of 100 |

**Which lists cover this place** (declination -59.7, galactic latitude +2.9). The Transient Name Server, Purdue's list of bright supernovae and the AAVSO's variable star index take reports from the whole sky, and all three have this light. The infrared catalog AllWISE covers the place and names nothing within 13 arcseconds, down to magnitude 14.5 at 3.4 micrometers and 15 at 4.6. The deep pictures of DECaPS2 cover it. Our notes show no question to a list of X-ray or radio sources.

**Chart.** `light-curve.webp` is our own. It shows single measurements, the table nightly means, and it ends at day 300.

**Credits.** We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts). Gaia20cgf was found by S. T. Hodgkin and others for the Gaia Alerts team (Transient Name Server report 70607, 13 May 2020). Pictures of 2024: Dark Energy Camera at the Blanco telescope, Cerro Tololo, program 2024A-444496 of Medina Toledo, taken for a search in a star stream, from NOIRLab's Astro Data Archive. The measuring was done with AI agents. The observations belong to the surveys. Text and results CC BY 4.0, program Apache 2.0.
