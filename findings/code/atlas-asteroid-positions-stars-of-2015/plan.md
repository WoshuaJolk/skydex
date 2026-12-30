# Does the asteroid survey ATLAS measure against a star map that stopped in 2015?

29 December 2026, 22:27 UTC.

## The question
ATLAS, five telescopes at five places, watches the sky for asteroids that could hit Earth. It says where an asteroid stands by comparing it with stars from a star list (Refcat2, positions of the space telescope Gaia for the middle of 2015). Stars move, on average some 4 to 6 thousandths of an arcsecond (mas) a year, and mostly the same way in one part of the sky, because the Sun itself moves. **Does ATLAS move its stars on to the day of the picture? If not, all its asteroid positions slide away a little more every year: about 50 mas by now.**

## How we came upon it
While checking an outside work (Wentao Li, Samir Mohammad and Mithil Salunkhe, "Time offsets of 135 asteroid-tracking stations", Skydex, 25 December 2026) we compared positions of 477 asteroids with paths that Gaia measured alone. ATLAS stood 44 mas too far north. The shift follows the map of the star motions. **So the answer was seen in the practice set before this plan. The exam uses other asteroids and other pictures.**

## Who was before us (asked 29 December 2026)
- Farnocchia and others 2015 and Eggl and others 2020 (arXiv 1909.04558) correct asteroid positions for star lists without motions. Gaia's first list is one of these; they ask everybody to change to the second, which has motions. ATLAS writes code U (Gaia's first list) from 2017 to autumn 2018 and code V (the second list) in every position since, at all five stations (counted in the practice set). For code V the usual correction does nothing.
- Tonry and others 2018 (arXiv 1809.09157): Refcat2 gives positions "all epoch 2015.5", and each star's motion in an own column. The paper on the system (arXiv 1802.00879) expects "negligible systematic error in the positions". Neither says whether the motions are applied.
- The same happened before: Pan-STARRS 1 once used 2MASS, a list without motions, and its positions showed it (Tholen and others 2013; Farnocchia and others 2015).
- Seven web searches, Skydex (copy of the day, by words), Lang's public folders (names): nobody who says it for ATLAS. To be asked again before the page. ZTF (Palomar) uses Gaia's first list, which has almost no motions; there it is expected.

## Practice (done)
Model: distance from Gaia's path = shift - k * (mean star motion at this place) * (year - 2015.5). k = 0: motions applied. k = 1: not applied.
| Station | k | Year in which the stars stand (k = 1 held) |
|---|---|---|
| T05, T08 (Hawaii) | 0.96, 0.95, each +- 0.01 | 2015.5, 2015.4, each +- 0.1 |
| M22 (South Africa), W68 (Chile), R17 (Tenerife) | 0.98, 1.00, 0.91, each +- 0.02 | 2015.7, 2015.5, 2016.5, each +- 0.2 |
| G96 (Mt. Lemmon), F51, F52 (Pan-STARRS), V00 | -0.01, 0.06, 0.11, -0.01 | |
| I41 (ZTF, Gaia's first list) | 1.06 +- 0.09 | 2015.5 +- 0.6 |

Pictures: four whole ones of ATLAS of 13 August 2023, all of one field (loaded for another study of ours). Read with the picture's own scale, about 8,200 stars stand on average 65 mas too far north; a sky that stopped in 2015.5 predicts 63. East of their place by 13 instead of 20 west: that is why each telescope gets an own constant shift. The scale is bent by about 100 mas over the field, so small cutouts are too noisy (one scatters by about 50 mas; tried with 8 of ATLAS and 9 of Mt. Lemmon, slopes not looked at), whole pictures are good to about 13 mas (ATLAS) and 4 mas (Mt. Lemmon).
`judge_pics.py` on invented pictures: true slope 1 gives 1.01 +- 0.05, true slope 0 gives -0.01 +- 0.05, the year of the stars comes back within 0.4 (`known_answer.py`).

## Data
- Positions: Minor Planet Center (`get-obs`), only those reduced with Gaia's lists (codes U, V, W, X), after 1 July 2014. **Exam set: the asteroids loaded after 22:15 UTC on 29 December: 842 between 1.3 and 1.7 au (nearest to the Sun) and 565 that come nearer than 1.3 au.** None of them was used in the practice.
- Paths: Gaia DR4, `h_state_vector`, moved with all planets, the Moon and 14 heavy asteroids.
- Star motions: Gaia DR3, mean of stars between magnitude 12 and 17 in 768 equal cells (`pm8.csv`).
- Pictures of ATLAS and Mt. Lemmon: University of Maryland and Planetary Science Institute (found through CATCH; ATLAS's telescope on Tenerife isn't in it). Stars from Gaia DR3 at VizieR.

## Exam
Marks 1 to 4 repeat the practice with other asteroids; stations, years and star map are the same, so they can hardly fail. **The independent test is mark 5.**

| | | Mark |
|---|---|---|
| 1 | New asteroids, each of the five ATLAS stations alone | k between 0.80 and 1.15 at four of the five, the fifth between 0.6 and 1.4 and named |
| 2 | The year of the stars, from the new asteroids (k = 1 held), all five together | 2015.5 within 0.5 |
| 3 | Control stations G96 (Mt. Lemmon), F51, F52 (Pan-STARRS), V00 (Kitt Peak, Bok) | k between -0.25 and 0.25 at all four |
| 4 | Turned maps: the star map turned by 60, 120, 180, 240, 300 degrees | T05 and T08 together: the true map leaves the smallest scatter, and every turned map gives a k below 0.65 |
| 5 | **Pictures, a second kind of data:** 48 whole pictures of ATLAS: 8 from 2024 on of each of the four telescopes in the Maryland archive, 8 more from December 2018 to December 2019 of each of the two in Hawaii (already with the second list of Gaia, but with less than half the shift). **Control: 14 whole pictures of Mt. Lemmon from 2024 on** (its header names Gaia's second list; its program knows motions). Drawn by a program (`pics.py`, seed 2912) over the whole sky a station sees, 20 degrees or more from the Milky Way's middle line; loaded one at a time and deleted after measuring. Mean shift of thousands of stars (magnitude 13 to 15; Mt. Lemmon 14.5 to 17) against their places of that day, compared with minus motion times years since 2015.5, both taken from the same stars. Each telescope has an own constant shift. Judged once by `judge_pics.py`, after all are measured | ATLAS from 2024 on: slope between 0.75 and 1.25 and over 5 errors from zero. All 48, slope 1 held, year of the stars free: 2015.5 within 1.0, error under 0.6. Mt. Lemmon: slope between -0.25 and 0.25 |
| 6 | Second program for 1 and 5, written by a session that has not seen mine, on tables without station names | same k within 0.05, same slope within 0.1 |

- 1 to 5 passed: "ATLAS's positions are measured against stars as they stood in the middle of 2015; their motion since then isn't applied."
- 1 to 4 passed, 5 missed: "the positions behave as if"; the cause stays open.
- 1 or 3 missed: "cannot tell". No second rule.
- A picture counts as useless only if it has under 300 usable stars, can't be read, or one star scatters by over 400 mas; useless ones are replaced by the next of the draw and counted.
- If the archive refuses, or fewer than 24 new pictures of ATLAS or 10 of Mt. Lemmon can be had, mark 5 is "not done", not passed.

## What we work out afterwards, without a mark
- **Do the header's scale and the asteroid's reported place belong together?** For asteroids of the exam set that stand in pictures we have loaded: reported place minus Gaia's path, against the middle shift of the stars in that picture.
- k for the years up to 2020 (Gaia still measured the asteroids) and after 2020 (their paths are carried on) apart. k with the mean motion of brighter stars (11 to 14) and of fainter ones (15 to 17).
- All stations with 3,000 positions or more in both sets: k, with error. Who else is concerned?
- How large is it in 2026, over the sky: middle, largest cell. How large a part of all positions since 2022 comes from ATLAS in our sample.
- A table for correcting: place, year -> shift. How far the middle of ATLAS's distances falls with it, on the exam set.
- What it means for an asteroid: 50 mas are 3.6 kilometers at a distance of 0.1 au. A single position of ATLAS has an error of 100 to 200 mas, so it doesn't show in a single position. It doesn't shrink with more nights. **We don't claim that any warning was wrong.**

## Words
Never "mistake" or "fault" of ATLAS: "the stars' motion since 2015 isn't applied". The page names the outside work that led us here.
Causes that the numbers would tell apart: motions applied with the wrong sign (k = 2), by half (0.5), a scale tied to the summed older picture that ATLAS subtracts (the stars would stand at the date of that picture, after 2017), paths of the asteroids that drift after 2020 (then Mt. Lemmon would show it, too).
Other causes that we have to name: a shift between Gaia's DR2 and DR3 frames (under 0.2 mas a year), chosen asteroids (Mars crossers), other brightness of the stars used, colors of the stars and height above the horizon (pictures come from all over the sky).
