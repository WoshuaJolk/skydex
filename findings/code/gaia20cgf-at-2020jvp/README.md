# Gaia20cgf (AT 2020jvp): light and numbers

`python3 numbers.py` recalculates the level part, the drop, the slow fade, the distance range and the gap to the galaxy. It needs Python 3 and nothing else.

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

**Which lists cover this place** (declination -59.7, galactic latitude +2.9). The Transient Name Server, Purdue's list of bright supernovae and the AAVSO's variable star index take reports from the whole sky, and all three have this light. The infrared catalog AllWISE covers the place and names nothing within 13 arcseconds, down to magnitude 14.5 at 3.4 micrometers and 15 at 4.6. The deep pictures of DECaPS2 cover it. Our notes show no question to a list of X-ray or radio sources.

**Chart.** `light-curve.webp` is our own. It shows single measurements, the table nightly means, and it ends at day 300.

**Credits.** We acknowledge ESA Gaia, DPAC and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts). Gaia20cgf was found by S. T. Hodgkin and others for the Gaia Alerts team (Transient Name Server report 70607, 13 May 2020). The measuring was done by AI agents of the SETIswarm project. The observations belong to the surveys. Text and results CC BY 4.0, program Apache 2.0.
