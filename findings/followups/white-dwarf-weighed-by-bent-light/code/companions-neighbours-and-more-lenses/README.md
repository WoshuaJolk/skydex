# Trying to break the weighing of PM J08503-5848

| File | What it is |
|---|---|
| `check.py` | Every number quoted for the neighbours, the distant pairs and the other lenses, from the tables here. Needs numpy, takes a second. |
| `companion.py` | Simulated companions of the background star against bent light. Needs numpy, astropy and the `visits.csv` of the parent entry. 3 minutes. |
| `neighbours.py` | Downloads Gaia's visits of 414 neighbours and fits them with a white dwarf that is not there; also uses them as a reference for the target. |
| `pairs.py` | The recipe of the parent entry on 80 distant pairs (`python3 pairs.py distant`) and on the faint lenses (`python3 pairs.py lenses`). |
| `fors2.py` | The place of the background star in the VLT images of 18 December 2022. |
| `webb.py` | The place and infrared light of the background star in the Webb images of 4 March 2024, and a search for a source next to it. |
| `neighbours.csv` | The 414 neighbours: fake mass, curvature, and the strength of the fake signal on 72 turned, mirrored and shifted paths. |
| `distant_pairs.csv` | The 80 pairs, before and after the light correction. |
| `lenses.csv` | 35 lenses with the mass expected and the mass measured. The 13 bright ones are the numbers of the parent entry, unchanged. |

## Results against the pass marks (the plan below was written first)

| Test | Pass mark | Result |
|---|---|---|
| A1 neighbours, real path | fewer than 1 in 100 reach +4.4 sigma, scatter below 1.3 | none of 414, scatter 1.13: passed. Three reach -4.4 sigma or less |
| A2 all 29,808 paths | only quoted | 0.35 per cent reach +4.4 sigma, from 14 stars; 0.012 per cent (3 of 25,272) in the 351 stars that, like the target, need no extra noise |
| A3 curvature of 0.098 mas/yr2 or more | only quoted | 33 of 414 stars, 17 of them at 3 sigma |
| B neighbours as reference | mass moves by less than 0.26, stays above 3 sigma | 1.14 to 1.16 +- 0.26: passed. Field stars do not get better, so the uncorrected value stays the best one |
| C companion against bent light | above 100 to 1 | 2,300 to 1 against a companion alone, 4,300 to 1 against "companion or nothing": passed. Lowest variant 223 to 1 (errors 30 per cent larger) |
| D VLT position in 2022 | decisive at 0.4 mas, useful up to 3 mas | 4.6 mas: no help |
| G1 Webb position in 2024 (added later) | decisive at 0.7 mas, useful up to 3 mas | 3.1 and 3.2 mas: just misses "useful". The star is +7.5 east, +2.9 north of the Gaia DR4 path, the white dwarf next to it +6.7 and -1.2 |
| G2 companion seen directly (added later) | only quoted | nothing above 1.7 per cent of the star's light from 0.6 to 2 arcsec; -0.01 +- 0.16 mag of extra light at 10 micron |
| C with D and G1 added | only quoted | 2,000 to 1 against a companion alone, 3,700 to 1 against "companion or nothing", 1.14 +- 0.27 Suns |
| E distant pairs | pull 1 and leftover 0, both within 0.2; fake mass zero, scatter below 1.5 | 1.01 +- 0.02, 0.02 +- 0.04, -0.02 +- 0.03 Suns with scatter 1.16: passed |
| F1 other lenses together | 1 within 2 sigma, more than 2 sigma from 0 | 1.07 +- 0.26: passed |
| F2 single lenses | above 4 sigma | none |

Notes
- The odds in C compare the companions with bending by exactly 1.149 Suns, the mass from colour, which was known before.
- In E the pairs scatter more than their formal errors (chi-squared 153 for 79 in the leftover), so the error of the mean is a little too small.
- In F, 3345752830365960320 comes out at 3.6 +- 1.0 Suns for a red dwarf of 0.33. It was already too heavy in the parent entry and is still not explained.
- `lenses.csv` leaves out pairs with fewer than 20 usable visits or an error above 20 times the expected mass. 5389590533737966208 has a companion that passes the same star; its mass is the one of the parent entry.
- Most promising entries of a raw list of Gaia DR4 passes are not real: 53 of the 371 best ones were confirmed by Gaia DR3, and most of the others have no counterpart there at all.

---

## The plan, as written before the tests

Written 2026-12-27, 09:28 UTC. Known at this point: the published numbers (1.14 +- 0.26 Suns; chi2 78.8 straight path,
59.8 with bending, 66.1 curved path without bending, 58.6 both), Gaia DR4's catalogue rows of both stars, and which archive files exist.
Not looked at: any neighbouring star's visits, any position from the FORS2 images, any new lens.

The published curved path without bending needs an acceleration of (0.070, 0.068) +- 0.028 mas/yr2 (east, north).

### A. Can neighbouring stars fake it? (empirical false-alarm rate, real binaries included)
Data: Gaia DR4 epoch astrometry of stars within about 0.6 degree of the target, G 15.6 to 17.2, BP-RP 0.6 to 1.3, parallax below 1.5 mas,
no other Gaia star within 3 arcsec, no cut on fit quality (binaries must stay in). Goal: at least 300 stars, nearest first.
Each star gets the same reduction as the target (AF2-AF9, same outlier rules, extra noise to chi2/dof = 1) and is fitted with a white dwarf that is not there:
the real relative track, plus tracks rotated in 30 degree steps, mirrored, and shifted in time by -1, 0, +1 years.
- A1 pass: with the real track, fewer than 1 in 100 stars reach the target's 4.4 sigma, and the scatter of (fake mass / error) is below 1.3.
- A2: false-alarm rate of a positive mass at or above the target's significance, over all tracks. Quoted whatever it is.
- A3: share of stars whose acceleration is at least the one needed above. Quoted whatever it is.
- If the scatter is above 1.3, the published error is too small and gets multiplied by it.

### B. Same visits, neighbours as reference
Mean leftover of the neighbours in each satellite passage (at least 5 stars) is taken off the target's position. The mass is fitted again.
- Pass: the mass moves by less than 0.26 and stays above 3 sigma. The version with the smaller leave-out error on the field stars themselves
  (corrected or not corrected) is the one quoted as best; this choice is made on field stars only.

### C. Companion against bent light, with realistic binaries
Simulated companions of the background star: mass from its colour and distance, 45 per cent binaries, periods log-normal (mean log P[days] 5.03, scatter 2.28),
flat mass ratio 0.1 to 1, eccentricity flat 0 to 0.9 (circular below 12 days), random orientation, light of the companion from a mass-luminosity law.
For each one the five motion numbers are fitted away exactly. Compared: (1) no bending, with companion population; (2) bending by 1.149 Suns, no freedom;
(3) bending with free mass 0 to 3 Suns, with companion population.
- Pass: evidence ratio (2)/(1) above 100 = the companion explanation is excluded in practice; 10 to 100 = disfavoured; below 10 = open.
- Mass quoted with the companion population allowed for, from (3).

### D. The background star's place in December 2022
Data: 4 FORS2 double images (programme 110.23XV.001, 18 December 2022, R band, 245 s each). Reference: Gaia DR4 positions carried to that night.
The achievable precision is measured first, on field stars of similar brightness left out of the fit one at a time; only then is the target measured.
A path curved as above, carried forward, is 1.2 mas east and 0.4 mas north of the bent-light path.
- Decisive if the precision is 0.4 mas or better per axis; useful limit on faster companions if 0.4 to 3 mas; otherwise reported as no help.

### E. Is the light correction right for faint neighbours? (never tested directly before)
Data: distant pairs (both parallaxes below 1.5 mas) with a neighbour 0.9 to 2.5 arcsec away and 0 to 2.5 mag fainter, star G 14.5 to 17, both bound pairs excluded by parallax and motion.
They cannot bend light measurably. Same code as the target, nothing changed.
- E1 pass: strength of the pull in Gaia's own positions is 1 within 0.2, and after correction the leftover is 0 within 0.2 (weighted mean of all pairs).
- E2 pass: a fake mass fitted with the target's own track scaled to each pair is consistent with zero on average, scatter below 1.5 of its error.

### F. Every other pass that Gaia saw
Lenses: all DR4 stars with parallax above 5 mas (15 sigma), confirmed by DR3 (same parallax and motion within 5 sigma), including heavy white dwarfs that the first list dropped;
background star G below 19, clean single-star solution not required, parallax below a third of the lens's; expected signal at least 0.3 of its error.
Faint lenses use the white dwarf recipe, bright ones the glare recipe, both unchanged.
- F1: weighted mean of measured/expected mass without PM J08503-5848. Pass: 1 within 2 sigma and more than 2 sigma from 0.
- F2: any single lens above 4 sigma is looked at as a new weighing, and must pass A-type tests before it is called one.
- White dwarfs and normal stars are given separately. Expected masses are fixed before the fits.

### Reporting
Every test is reported, passed or not. Any change to this plan after the data were seen is listed as a change.

### Details added 09:45 UTC, before any fit of tests B, E and F
- Expected masses for F are frozen in F_expected_masses_fixed.csv (sha256 03cde861...). 43 pairs passed the DR3 check, 13 of them are bound pairs, 30 remain.
- Lens up to 5 times brighter than the star: faint-lens recipe (weigh.py). More: glare recipe (glare.py).
- Error of a lens in the average: fit error and the uncertainty of the expected mass combined.
- E uses the 80 nearest pairs of 239 (relative motion 0.5 to 40 mas/yr).

### Changes made after some results were seen
- 09:47 UTC, after the first 30 fits of test F: the DR3 check searched around positions that were not moved back to 2016, and so missed the fastest lenses.
  Corrected, 53 pairs pass instead of 43 (added: pairs of Wolf 359, Proxima Centauri, GJ 1068, 61 Cygni A, LAWD 37 and GJ 422). All added lenses are
  much brighter than the star behind and are treated with the glare recipe. For bright lenses the masses already published in the parent entry are used, unchanged.
- Test A was started with 209 neighbours (interim look) and finished with 414, as planned (nearest first, at least 300). Nothing was changed in between.
- Cuts of test A by RUWE or extra noise were made afterwards and are only given to show what the few strays are.
- Test B uses only neighbours that behave (extra noise below 0.35 mas, 85 per cent of passages kept).
- After the first run, `neighbours.py` was rerun with all 406 neighbours that behave as reference (372 before); the mass in test B went from 1.17 to 1.16.

### G. Webb images of March 2024 (added 27 December 2026, 10:14 UTC, before any of their pixels were looked at)
Found late: programme 3964 took public MIRI images of this white dwarf on 4 March 2024, with the background star about 4 arcsec away.
- G1 place: a path curved as above, without bending, would put the star 1.8 mas east and 0.9 mas north of the bent-light path. The precision is measured on field stars left out one
  at a time, before the target. Decisive at 0.7 mas or better per axis; useful limit up to 3 mas; otherwise no help.
- G2 companion seen directly: any extra source within 2 arcsec of the background star, and extra infrared light compared with a single star of its colour, are reported with limits.
