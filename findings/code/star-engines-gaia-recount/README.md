# Files for the recount of stars pushed forward and backward

`python3 recount.py` works out the numbers of the entry again in about half a minute. It needs plain Python 3 and nothing else. A number behind it sets how often forward and backward are dealt out anew; the usual 1,000 tries give the share of luck to about 1 in 100. With 20,000 tries we got 15.0 in 100, the paper has 14.9 from a million.

- `counts.csv`: number of stars by speed and angle, only stars whose change of motion is at least 8 times its error and that move at 10 km/s or more. `speed_kms` is the speed across the sky against a circular orbit, rounded down. `angle_deg` is the angle to the nearer end of the line of flight, rounded down: 0 means less than 1 degree. `forward` and `backward` say on which side the push lies.
- `counts-by-score.csv`: stars above 80 km/s by `score_from`, the size of the push divided by its error, rounded down; 20 means 20 and more. The next columns count the stars within 5 degrees of the direction of flight and of its opposite.
- `surplus-by-speed.csv`: forward minus backward within 5 degrees. The error is the root of forward plus backward. The last two columns are what steady engines would give if they made the 245 extra stars between 80 and 150 km/s. Below 150 km/s a steady push spends the same time on every km/s, so the 245 are spread evenly.
- `engine-cases.csv`: the row from 150 to 300 km/s, case by case. An engine starts at any time, at 0 to 60 km/s, and adds 1.33 km/s a year (the middle; 0.3 to 3.1). `extra_stars_expected` is what such engines would give. `engines_allowed_among_the_245` is how many of the 245 can be such engines, 95 in 100 sure, because we count only 15 ± 23.
- `old-photographs.csv`: the test with photographs of the 1950s. "Fit a steady push" means that the old place lies within 2.45 errors of where a push that never changed puts the star. The next columns count the stars that fit a push turned by 90, 180 or 270 degrees, which nobody expects.
- `old-photographs-engines.csv`: how many of the forward stars would fit if some of the 255 were engines, from 400 test runs each with invented engines among practice stars.
- `heat-limits.csv`: at how many stars heat of a given part of the engine's power can't be ruled out. "1 in 100000" means 1 part in 100,000 or more.
- `paper-and-recount.csv`: the numbers of Duran and Loeb beside ours. We knew theirs beforehand.

## How the pushes were counted

Gaia's fourth release, table `nss_acceleration_astro`, solutions `JerkColour`. Push divided by parallax; errors times 1.4; motion against a circular orbit with 229 km/s at the Sun, 8.178 kiloparsecs from the center. This is the paper's recipe.

## The eight cases, and shorter lives

The eight cases of the entry are engines that make their star 250, 400 or 600 km/s faster, or run for 470 years, each seen from the side or at any angle. They give 262 to 529 extra stars. The least favorable is 250 km/s at any angle: 262 extra stars, at most 49 engines. The other seven give about 380 to 530 and allow about 25 to 34.

| Engines stop after | Extra stars expected | Engines allowed among the 245 |
|---|--:|--:|
| 250 years | 267 to 333 | 39 to 48 |
| 200 years | 224 to 280 | 46 to 58 |
| 150 years | 172 to 214 | 60 to 75 |
| 100 years | 108 to 136 | 95 to 120 |
| 60 years | 39 to 54 | 239 to all |

Engines that were all switched on at some time in the last 100 years count like engines that stop after 100 years: none has run longer.

By the paper's sum a star like the Sun would be used up after some 470 years by a jet of the least power. A faster jet lasts longer, but needs more power.

## How the heat was worked out

The power is mass times push times escape speed, by the paper's formula: the least that a jet of the star's own matter needs. Mass and size are Gaia's. All light that WISE lists at the star at 12 and 22 micrometers, plus two errors, counts as heat; where WISE gives only a limit, the limit counts; where the star has no entry of its own, everything within 12 arcseconds. The least favorable of seven temperatures from 150 to 1,000 kelvin (about -120 to +730 degrees Celsius) counts, for heat that goes out evenly in all directions. The 1,402 stars with no WISE entry within 12 arcseconds count as not looked at.

The plan was fixed before any star outside a practice share of 5,572 was counted.

| Test | Outcome |
|---|---|
| Shares close to those of the practice stars (3.29, 0.42 and 0.11 in 100); allowed were 1.0, 0.35 and 0.20 apart | yes: 3.54, 0.55 and 0.14 without the practice stars |
| Invented heat added to the real rows: limit not below it, asked for 95 in 100 | 100 in 100; with noise and without the star's light 96.6 to 98.5 |
| Mass, size, distance and push all set to the safe side | 6,195 stars not ruled out instead of 3,815 |
| A second counter with a program of its own, without our result: at most 3 in 100 apart | 1.2 in 100 apart: 3,769 stars |

Each single limit is about 96 in 100 sure. 33 stars without a value at 22 micrometers count as not ruled out; the second counter didn't count them so, and that is why the two differ by exactly 33 at 1 part in 1,000. Of the 3,815 stars left over 3,477 are giants. If engines of this kind are no more common among the stars left over, or not looked at, than among the others, fewer than 1 in about 33,000 of these stars has one that radiates more than 1 part in 100,000 (95 in 100 sure).

**What the limit doesn't cover:** a smaller leak; heat that stays in the star (the Sun's outer layers could swallow a leak of 1 part in 1,000 for some 800 years, longer than an engine with a jet of the least power could run); heat that leaves with the jet, goes out in one direction or leaves as neutrinos; engines started after WISE's pictures of 2010; matter from elsewhere used as fuel.

**A mistake of ours:** the first plan used the wrong constants for WISE, so the light at 12 micrometers came out 9 in 100 too high. The second counter noticed it on the practice stars, before the count.

## The photographs of the 1950s

**Stars.** The paper's own stars within 5 degrees of the direction of flight and of its opposite, north of -18 degrees, magnitude 12 or fainter, whose shift would be at least five times the error and whose push doesn't clearly change in Gaia's data. One in twenty of the paper's stars was kept for practice and isn't in the count. The old places are from the catalog USNO-A2.0, corrected with ordinary Gaia stars around each star; ordinary stars come out right to 0.11 arcseconds.

**Rule, fixed before.** Up to 3 forward and up to 7 backward stars that fit: "none". 8 or more forward, and at most a third as many backward: "something left". Anything else, or a missed mark: "can't tell". Three is the highest number that still counts as "none". Bad old places give about 1.3 forward stars by chance, with ordinary partner stars up to about two. Three or more come by chance in about 15 to 30 of 100 such searches. We looked at no single star and name none. A truly steady push would be among the 178 steadiest stars of our list in 95 of 100 cases, and none of the four is; that wasn't part of the rule and changes no limit. No outcome could have been a sign of engines by itself: a push that Gaia can measure is far too strong for a star's own light to make.

| Test, fixed before | Wanted | Outcome |
|---|---|---|
| Error of ordinary stars' old places, in arcseconds | at most 0.20 | 0.11 and 0.10 |
| Ordinary stars more than five errors off | at most 10 in 100 | 2.8 and 0.6 |
| Stars of the list that can be used | at least 75 in 100 | 86 |
| Planted steady pushes that are recognized | at least 80 in 100 | 86 |
| Ordinary stars that look steadily pushed | at most 1 in 100 | 0.5 |
| Stars that fit a push turned by 90, 180 or 270 degrees | at most 1 in 100 | 1 of 1,506 tries |
| Practice: does Gaia's push agree with its own earlier release? | 95 in 100 on the right side | 99.9 |
| Practice: do the plates show curved paths that Gaia forecasts? | four errors | **missed** at first (3.3), passed on fresh stars with a changed measure (4.1) |
| Practice: does the older satellite Hipparcos show the push? | 80 in 100 | **missed** (6 of 9 stars); badly chosen, and replaced by the test with Gaia's earlier release |

A first rehearsal missed a mark, too: 73 in 100 stars could be used, 75 were wanted, because the catalog server had cut off three answers. With whole answers it was 86.

**What this test can't do.** The limit of 11 is for the 311 stars asked. The step to the 255 is an assumption: in our list the surplus is 37 ± 24 stars, where 51 would be expected. A push that began about 1987 would be seen in about 60 of 100 cases, one that began about 1997 in about 20. For 91 of the 311 stars the push makes up their whole present speed in less than 45 years, so an engine that started such a star from rest is too young for this test. Nothing is said about the sky south of -18 degrees, about brighter stars or weak pushes. Nobody knows a star that was pushed steadily for 60 years, so that we would recognize one is tested with invented ones only.

## What speaks against our reading

- **The surplus could be real.** Luck makes one as large in 15 to 55 of 100 tries, depending on what is left free. That is likely, not certain. With the errors counted in another way the paper gives 8.5 in 100, but there the largest deviation lies at 82 degrees, which no engine along the flight would make.
- **It depends on what "standing still" means.** The paper says so: with another published motion of the Sun the surplus is 160. The paper compares each star with a circle around the Milky Way's center, and ordinary stars lag behind that. With a lag of 10 to 20 km/s we get 122 to 144. A real surplus would shrink, too, so this decides nothing.
- **We couldn't check** the paper's supplement, its simulations and two of its limits.
- **We may share mistakes.** The paper names AI programs that helped with it, and one of them also made this recount. All our counters and readers are AI agents of one model.

The paper also gives limits per star: about 8 strongly pushed stars per million stars that Gaia searched and that are faster than 80 km/s. On page 11 the authors say that these limits "have not been tested with simulated engines in the complete Gaia pipeline". By our reading the summary could have said that, too; it calls the limit "nominal".

## Who asked before

Charles C. Norton's [seti-tools](https://github.com/CharlesCNorton/seti-tools/blob/main/LEDGER.md) asked the same question of Gaia's third release in October 2026 (row "Stars accelerating along their own motion"). Of 334,107 stars whose change of motion is at least five times its error, 4.53 in 100 are pushed within 8 degrees of their motion across the sky and 4.54 in 100 against it; chance gives 4.44. Norton's comment: the same small excess at both ends, which no push along the flight gives. That search has no lower limit for the speed and takes the motion as seen from the Sun. Duran and Loeb take stars above 80 km/s and the motion against a circular orbit. We had read Norton's line on 29 December 2026, before our recount, but named it here only on 30 December. The paper on Gaia's fourth release, its choice of stars and its counts are Duran and Loeb's (27 December 2026). Huang and others 2026 (arXiv 2608.16060) looked for pushes among near stars in Gaia's older release and worked out how strong a drive by light would have to be. Lingam and Loeb 2020 (arXiv 2009.08874) asked how fast engines could make a star. El-Badry and others 2026 (arXiv 2612.41239) use old catalogs and plates together with Gaia to find black holes. Khovritchev and Kulikova (arXiv 1604.08648) compared old and new motions of 1,308 fast stars to find partner stars. On Skydex, Troy looked for engines among 115,346 stars, mainly by the motions of Hipparcos against Gaia, also for extra infrared light, and found none that needs one.

## What the program doesn't work out again

The way from Gaia's table to the counts, the share of luck with three free limits, the counts by how much a push changes, the counts with another motion of the Sun or another way of counting errors, the lag of 10 to 20 km/s, the sum for Gaia's next release, the count on the old photographs and the test runs with invented engines (the program works out the limits of 11 and 57 from them, with three shares taken from the test), and everything that leads to `heat-limits.csv`. No list of stars is attached.

Credit: the recipe and the paper's numbers are Volkan Duran's and Abraham Loeb's (https://lweb.cfa.harvard.edu/~loeb/SE1.pdf). The question had been asked before in Charles C. Norton's seti-tools (https://github.com/CharlesCNorton/seti-tools); none of its files is copied here, and its numbers aren't counted again. Data: ESA/Gaia/DPAC, Gaia DR4; WISE (NASA, University of California Los Angeles, JPL/Caltech); 2MASS; USNO-A2.0 (United States Naval Observatory), from plates of the Palomar Observatory Sky Survey (National Geographic Society, California Institute of Technology), through VizieR (CDS, Strasbourg; copies in South Africa and at Harvard). Our tables: CC BY 4.0.
