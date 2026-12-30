# Tables and program

`python3 findings/code/bright-stars-that-fade-and-come-back/recount.py` counts the numbers of the entry again from the tables here (plain Python 3, no packages, under a second).

An empty cell means: not measured. Every ± is one error. "Light" of a star is its red light in units of 10,000 suns (frequency times brightness per frequency), with the dust of our own Galaxy taken off. "In 100" means percent.

## The tables

- **chart.csv:** the points of the chart. The ground telescope sees the star and its neighbor as one point, 100 is what a quarter of its nights exceed. Hubble sees the star alone, 100 is the mean of 2016 and 2019. The last line isn't a measurement: its bar, drawn in 2012.0, a little to the right of the lowest night (2011.77), shows where that night could lie.
- **galaxies.csv:** nights (one red picture each), stars followed (in three classes of light), what the rule said, empty places, and the test that each galaxy had to pass. `fell_once_by_light_curve` are the two stars that passed the rule in red. `swinging_struck_place` are swinging stars whose missing light isn't at the star. `found_1_year_...` is the share of made-up spells of one year down to a tenth that was found, for stars above 20,000 suns. The mark was 0.30.
- **shares-found.csv:** the share of made-up spells found, by galaxy, depth and length, on real stars and on made-up stars. The limit comes from this table.
- **exam-in-pictures.csv:** 2,227 made-up stars put into the pictures themselves, each with one spell of a year and a half. `enough_nights` is 1 if at least two nights a month apart fell into the spell and two lay on each side. `read_share` is the light that our program read in the spell.
- **same-spells.csv:** the same kind of spell (a year and a half, down to a tenth) found in the pictures and in finished light curves. Counted after the study was out, by the agent that wrote this entry.
- **places-without-names.csv:** the 50 places that the second agent judged, with the key. Days count from the first night of each galaxy's pictures. `lowest_share` is the lowest night, 1 is the usual light. "Struck before" are three swinging stars whose missing light isn't at the star: 2 can't tell, 1 not dark.
- **hubble-stars.csv, hubble-light.csv:** the 15 stars that the second agent measured in Hubble's pictures. Light in units of 10^-18 erg per second, square centimeter and angstrom, as seen, with no dust taken off.
- **hubble-first-numbers.csv:** our own first numbers for the star, made with the star known. They are too low for 2001 and 2004, see below.
- **hubble-third-fit.csv:** star and neighbor, 0.26 arcseconds apart, fitted by a third agent who knew the star. Same units, no errors given. The picture of 2016.20 has a hole there.
- **green-check.csv:** the star in green light, big telescope, on six nights when it was faint in red and on four comparison nights.

## The rule, fixed on 30 December 2026, 03:49 UTC, before any of the six galaxies was opened

- **Very bright:** usual light at least 10,000 suns. Usual light is what a quarter of the nights exceed.
- **Followed:** at least 15 usable nights, middle error at most 12 in 100 of the usual light. Stars whose motion or distance the Gaia satellite measured belong to our own Galaxy and are taken out.
- **Error of a night:** the larger of the scatter around the star and of the usual change on a ring around it, plus a tenth of what any neighbor within 3.4 arcseconds changed, plus 3 in 100. Light more than 3 errors below zero is void.
- **Nights left out:** under 40 in 100 of the usual light (clouds), blur of 2 arcseconds or more, no match with the others.
- **Dark:** at most 25 in 100 of the usual light, and at most 40 with twice the error added. **Bright:** at least 60.
- **Dark and back:** two dark nights at least 30 days apart, no night above 40 between them, and at least two bright nights 30 days apart before and after.
- **Counted:** one such spell, and at least 80 in 100 of all other nights bright. Else the star is "swinging" and told apart.
- **Check in green:** the other mirror and camera, the same nights. Below 40 in 100 on the dark nights, above 60 on the comparison nights. "Can't tell" with fewer than two usable nights of either kind.
- **Check of place:** the missing light within 0.45 arcseconds of the star and at least half as deep as the light curve says.
- **Each galaxy first has to pass:** at least 30 in 100 of made-up one-year spells found, on made-up and on real stars, and at most 1 in 1,000 empty places called dark.

The galaxies were chosen by a rule, too: light of young stars (Kennicutt and others 2008) times number of nights, nearer than 33 million light-years, at least 30 nights, the first six. Messier 101 was left out because we were measuring a star there, and NGC 2403 because all marks were set on it. Our forecast was 40 in 100 for "none".

## The limit

Star-years that count = stars followed x years x share of made-up spells found. The share is the mean of spells of 1, 2 and 4 years, down to 10 and to 20 in 100, for each class of light. None seen means at most 2.30 at 90 in 100 confidence. The plan took the share found on real stars. It is higher than on made-up stars, which stand at empty places beside a real one. The table `same-spells.csv` shows why we give both limits: the test in the pictures used made-up stars, and its 67 in 100 lie between the 60 and the 76 that the finished light curves gave for made-up and for real stars. Nobody has dimmed real stars in the pictures.

That test covers 21 of 60 pieces of the pictures, those in which at least eight stars stood alone enough to show the shape of a star. They hold 9,112 of the 25,800 stars. Falls to 20 in 100 were tested in finished light curves only.

With the share on real stars the limit is 10 and 17 in a million years for stars above 20,000 and 50,000 suns, and 46 for spells of three to six months. With the first run of NGC 4258 it is 9.5.

**What the limit leaves out.** The made-up spells were tried in red light only. A true spell also has to pass the check in green and the check of place, and we never measured how many it would lose there. On three swinging stars of the practice galaxy the check in green could judge two. If it lost one true spell in three, 8.9 and 11.3 would become 13 and 17. This was counted after the study was out, by a reader of this entry.

## What went wrong, and when

- **Four repairs after the plan, no mark changed.** Three came before any star of the galaxy concerned was measured: specks from particles that passed for stars, a night with too few stars, a better map of the sky for two galaxies. The fourth concerns cloudy nights, on which such specks look like sharp stars. Messier 81 stopped because of it before any star was measured. NGC 4258 had already been counted with a poor comparison picture. We decided to count it once more and to take the repaired run, whatever it said. Both runs found none.
- **Our light curves read some falls too deep,** up to 1.7 times, where stars stand close. We saw it only after the second agent's answers were open. The first test had dimmed finished light curves, so it couldn't show this. The test in the pictures was made for that reason.
- **The green check has the same fault.** It used the same program. On the nights when the star was faint it says 0 to 19 in 100. In Hubble's green picture of August 2011 star and neighbor together still had 63 in 100. So it doesn't support a deep fall, and its 52 on the comparison nights may be too low as well.
- **The rule couldn't have counted the star in NGC 6946.** It judges the point of light that the big telescope sees. In 2016 the neighbor gave 42 in 100 of that point's near infrared and 52 of its orange light (Hubble, third fit). So the point can't fall to 25, however deep the star falls. It passed our rule in red only because our light curve was too deep. A reader of this entry saw this, after the study was out.
- **Our first Hubble numbers** for 2001 and 2004 were 46 and 62 in 100. The second agent got 79 and 97, a third agent 99 and 100. We show the second agent's.
- **One star in Messier 81 missed "steady" by little:** 77 in 100 of its other nights were bright, and 80 were needed. It is one of the two swinging stars there. The second agent can't tell.

## Tests that say little

- **"Two supernovae that still shine must not look gone."** They didn't. But SN 2017eaw's star was far below our limit before it exploded, so the rule couldn't have called it gone. Only SN 2013ej in NGC 628 could have failed.
- **"Not in other lists."** Most lists of variable stars are too shallow or too blurred for a star this faint, about 21st to 22nd magnitude. The telescope team's own papers name only a few stars, mostly ones that looked gone.
- **Messier 51's star in green light.** Can't tell: there is one usable green night while it was faint, and two were needed.
- **The two single cases without names.** Neither is called dark. For the star in NGC 6946 no other answer was possible, because of its neighbor. For the one in Messier 51 it was.

## The second measurement

One AI agent of the same model that knew neither galaxy, place nor year got raw pieces of the pictures: 50 places of the big telescope, then 15 stars from Hubble. It wrote its own programs, fixed its marks and sent the checksum of its answers before the key was opened. Its marks for the big telescope: usual light and "dark" as above, a dark spell broken by a night above 40 in 100 by more than two errors, "can't tell" if the word depends on how much light is left at zero. In practice on 89 other stars it called none of 30 quiet ones dark and found all 19 planted spells down to a tenth or less that fitted the rule.

Its marks for Hubble: "changed" if in one filter the fainter of two pictures has less than two thirds of the brighter and the difference is more than five errors. "Steady" if at least three near infrared pictures show no such pair even at two errors, with a middle error under 15 in 100. Practice: 13 of 13 steady stars "steady". With a planted neighbor and a fall to a half, 9 of 13 "changed" and 4 "can't tell". The star's largest difference in one filter is 6.2 errors (2010 against 2019). Against 2004 it is 5.2, against 2016 it is 4.96.

**A last look with plain circles.** A reader of this entry, who knew the star, added up the light within 0.07 arcseconds in the five near infrared pictures of Hubble's ACS camera (2004, 2010, 2012, 2016, 2019), against five other stars around it. In 100 of 2016 the star has 103, 36, 62, 100 and 117. The neighbor has 106, 98, 103, 100 and 72. Four of the other stars stay between 96 and 106, the fifth, a blend, falls to 82 in 2019. So the fall, the return and the fainter neighbor of 2019 don't come from the fits. These circles take in some light of the surroundings, so the star's true share in 2010 is lower.

## What the program doesn't count again

- The rate of the project [Oddsky](https://github.com/AlanShortz/oddsky/blob/main/hunts/H-0028/RESULTS.md) in the entry, about 6 falls a year among 100 million stars. It is that project's own number (section 5 of its page, stars brighter than magnitude 17, all kinds: 6.3 in 100 million, 3.7 to 10). For one star in a million years that is 0.063. Most of these spells last more than 100 days, because Gaia comes by too rarely to see shorter ones. For 200 to 800 days alone Oddsky gives 3.9 in 100 million.
- The light in the pictures themselves, the fits and the made-up spells. The tables have their outcome.
- The share of ends without a trace: a life of about a million years (Kochanek and others 2008) times 16 in 100, 4 to 39 (Neustadt and others 2021).
- The 237 nights are counted galaxy by galaxy. Some nights served several galaxies: by the dates of the pictures they are 153 different nights.
- The light in circles, the 77 in 100 of the star in Messier 81, and the practice of the green check.
- That the bar runs from 18 to 50. It comes from the second agent's error for the light that is left at zero.

The star's light in suns (last lines of the output) takes a distance of 25 million light-years (Anand and others 2018) and only the dust of our own Galaxy (Schlafly and Finkbeiner 2011). Our count used the older distances of the survey's papers. With newer ones the stars are brighter than our unit says: 1.7 times in NGC 6946, 1.3 times in NGC 628 (McQuinn and others 2017), about 1.1 times in NGC 4258 (Reid and others 2019) and Messier 51 (McQuinn and others 2016). The count stays the same.

## Sources

Large Binocular Telescope: the survey for vanishing stars of Christopher Kochanek and others, archive https://archive.lbto.org. The LBT is an international collaboration among institutions in the United States and Europe. At the time data were acquired for this research, LBT Corporation Members were the University of Arizona on behalf of the Arizona Board of Regents; Istituto Nazionale di Astrofisica, Italy; LBT Beteiligungsgesellschaft, Germany, representing the Max-Planck Society, the Leibniz Institute for Astrophysics Potsdam, and Heidelberg University; The Ohio State University; and the Research Corporation, on behalf of the Universities of Notre Dame, Minnesota, and Virginia. This research used the facilities of the Italian Center for Astronomical Archives (IA2) operated by INAF at the Astronomical Observatory of Trieste. Observations have benefited from the use of ALTA Center (alta.arcetri.inaf.it) forecasts performed with the Astro-Meso-Nh model. Initialization data of the ALTA automatic forecast system come from the General Circulation Model (HRES) of the European Centre for Medium Range Weather Forecasts.

This research is based on observations made with the NASA/ESA Hubble Space Telescope obtained from the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS 5-26555. Programs 9073 (Joel Bregman), 9788 (Luis Ho), 12331 and 12450 (Christopher Kochanek), 14786 (Benjamin Williams), 15216 (William Blair) and 15645 (David Sand).

Gaia: a mission of the European Space Agency (ESA), processed by the Gaia Data Processing and Analysis Consortium (DPAC). Names: the SIMBAD database and the VizieR catalogue access tool (doi 10.26093/cds/vizier), CDS, Strasbourg, France. Tables, text and program: CC BY 4.0.

Made with AI agents. No journal has reviewed it.
