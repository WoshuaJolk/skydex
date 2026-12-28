# HD 7977 follow-up: tests and pass marks, written before the runs

Written 2026-12-27, before any HD 7977 position was computed from the Hamburg plates.
"Orbit" below means the 1,500 orbits published with the live entry (orbit_samples.csv). They are not changed until test D.
"Offset" means position minus the straight line of Gaia DR3 (2016.0, +0.144, +0.010 mas/yr).

## What had already been seen
- Offsets from AC2000.2, AGK2, AGK3, FONAC and Harvard (25 December, in the skeptic report).
- Raw catalogue rows for HD 7977 in UCAC5, 2MASS, URAT1, and four raw positions from the two Hamburg plates of 1985.
  Test B is therefore not blind. The 1985 plates are left out of test A and reported apart.
- Nothing else from APPLAUSE except which plates show the star, their dates, telescopes and filters.

## A. Hamburg plates 1922 to 1969 (APPLAUSE DR4), blind
Data: every plate with a scale finer than 140"/mm showing the star (Grosser Schmidt 1962-1969, Lippert 1922-1954, AG astrograph 1929 and 1956).
Method: own plate solution per scan from Gaia DR3 stars around the target, target left out. The same procedure is run on comparison stars of
similar brightness. Every choice (radius, magnitude range, degree of the solution, cuts, weights) is fixed on the comparison stars alone, by smallest scatter.
Result: amplitude A of the orbit's predicted offset (0 = the published line, 1 = the orbit), error = scatter of A among comparison stars.
- Supports the orbit: A within 2 sigma of 1 and more than 2 sigma above 0.
- Contradicts it: A more than 2 sigma from 1.
- Otherwise, or if sigma(A) > 0.5: undecided, and reported as such.

## B. The hook after closest approach of the two stars (about 1997), not blind
The orbit says the star stood WEST and SOUTH of the line in 2000 and 2003.7, the opposite side from the old plates (east).
Data: UCAC5 (2003.67), 2MASS (2000.01). Both recalibrated on neighbours of similar brightness, which also give the error.
Same amplitude and same marks as in A.

## C. Closest pass without Gaia's images
Data: Gaia positions, Tycho-2, velocities including the companion's from APOGEE, Harvard and Hamburg plates, AC2000.2, AGK2, AGK3, FONAC, UCAC5, 2MASS, URAT1.
No epoch image is used. Mass priors as in the live entry.
- Pass: 97.5% of the probability above 1 pc, and 3.0 pc inside the 95% range.
- Fail: 3.0 pc outside the 95% range. Then the images or the old positions are wrong, and the entry has to say so.

## D. Everything together
Same priors as the live entry. Report the new 95% ranges of closest pass, period and eccentricity, whatever they are.
Tension mark: each new data set may raise the best-fit misfit by no more than its number of values plus 2 sqrt(2 n).

## E. Known pairs measured again with the corrected image model
The live entry's test on eleven pairs used the first version of the model, and five of them moved faster than gravity allows.
- Pass: none faster than its escape motion by 3 sigma, at most one by 2 sigma, catalogue separations met within 10 mas (median).
- If it fails, the error of the companion's motion in HD 7977 has to be raised by the factor that makes it pass, and D is repeated with it.

## F. Third body
Add an outer body (star, white dwarf, neutron star) to the fit of all positions from 1890 to 2020 and to the image limits.
Report the chance that it brings the pass within 1 pc and 0.5 pc, and the mass against distance that is ruled out at 95%. No pass mark: it is a limit.
Sun Dec 27 09:21:28 UTC 2026

## Freeze of test A, 2026-12-27 09:47 UTC, before HD 7977 was measured
Ten settings compared on 111 comparison stars (G 8.0 to 9.8). Error of the amplitude 0.36 to 0.40 in all of them. Chosen by smallest scatter:
solution quadratic in place and in magnitude, linear in colour, radius 1.5 degrees, stars within 2.5 mag, reference stars pulled up to this minute.
Groups: Schmidt 1962-69, Lippert before 1940, Lippert 1954, AG 1929, AG 1956. Each group weighted by its own scatter. sigma(A) = 0.36.
Because the AG plates of 1929 and 1956 are the plates behind AGK2 and AGK3, those two catalogues are dropped from tests C and D.
Seen before the freeze: test B (amplitude 1.28 +- 0.49), and test C with the Harvard plates only (3.1 pc, 95% 1.9 to 4.3).
