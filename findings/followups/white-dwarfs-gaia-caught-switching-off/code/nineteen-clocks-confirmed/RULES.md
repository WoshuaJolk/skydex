# Follow-up on `white-dwarfs-gaia-caught-switching-off`: rules fixed before measuring anything
Written 2026-12-27, 09:28 UTC, before any brightness was measured in the ATLAS images or in the TESS sectors listed below.

## Data never used for the published clocks
- ATLAS survey images (30 s, public PDS archive, 2015 to 2026), about 1,900 to 5,500 per star. Forced brightness at the Gaia position.
- Older TESS sectors (1,800 s and 600 s): every sector below 56 that covers a star. (Sectors 9, 45, 46 of 3803... and 7, 34 of 5602... were already used as a test in the live entry; 14, 15, 41 of 1831... were looked at and gave no decision.)

## Clocks under test (frozen)
13 stars: `systems.json` of the live entry. Two unclaimed periods:
- 1831493390690161536: P = 5.245968 h, mid-eclipse 57015.41199 (barycentric MJD UTC), half length 320 s.
- 4978552130464190976: P = 10.962506 h, mid-eclipse 57100.25296, half length 600 s (length poorly known, 45 to 600 s allowed).

## Test 1: are the periods right?
"Borderline" means the two unclaimed periods and the two weakest published ones: 5036140117120855936 (133.4 min, 4.8 sigma) and 5431432684953300992 (135.0 min, 5.9 sigma). The other 11 get the same test as a check.
- Brightness: forced PSF fit, neighbours from Gaia included, normalised per site and filter to the median outside eclipse. Images are dropped by quality only (seeing, depth, cloud, fit), never by orbital phase.
- Statistic: weighted mean depth of exposures whose middle falls inside 0.8 of the half length, over its error; errors scaled to the scatter outside eclipse.
- The clock may move only within its own error: for the 13, the published errors carried to the date; for the two unclaimed ones, a grid of +-3 times 60 s divided by the span. The null gets exactly the same freedom.
- Null: 1,500 wrong periods (0.3 to 8 percent away) at random phases.
- CONFIRMED: at least 5 sigma, larger than all 1,500 wrong periods, and depth at least half of what Gaia saw.
- REFUTED: the data could have shown half the Gaia depth at 5 sigma or better, and the measured depth is below that by 3 sigma or more.
- Otherwise UNDECIDED, and reported as such.
- If refuted: a new search uses Gaia plus the ATLAS nights with even MJD only; a new period counts only if the odd nights then pass the same three conditions.

## Test 2: do the clocks drift?
- One mid-eclipse time per season (at least 3 sigma depth), by sliding the published eclipse shape blurred by 30 s; errors from the likelihood, checked by injecting eclipses at other phases.
- For the 45.56-minute pair, the DECam exposures of 2013 to 2016 are fitted as another epoch.
- A drift is claimed only if a parabola beats a line by 25 in chi-square (5 sigma) and survives leaving out any one epoch. Otherwise a 95 percent limit is given.
- Expected beforehand: gravitational waves change the 45.56-minute period by roughly 1e-13 s per s, a shift of only a second or two in ten years, so a null is the likely outcome; what the limit can exclude is change about 100 times faster.

## Test 3: gravitational waves
- Strain and 4-year signal-to-noise for the LISA curve of Robson, Cornish and Liu (2019), averaged over direction, for the mass range allowed by Test 4. "LISA source" is used only if the signal-to-noise is above 5 for the whole range. Expected: well below.

## Test 4: hidden bodies and discs
- From eclipse length alone: smallest size of the hidden body in units of the separation, and for a body no larger than its Roche lobe the smallest mass ratio. White dwarf sizes from the crossing times.
- ATLAS depth in the cyan and orange filters separately: light left in eclipse is light of the companion or an uneclipsed disc. A colour difference counts only at 3 sigma.
- Spectra: double-peaked lines and their widths in the SDSS-V and DESI spectra give a disc speed, compared with the largest possible speed at the white dwarf's surface and with the outer disc speed at the orbit's size.
- Outbursts: any ATLAS night more than 5 sigma and 0.5 mag brighter, seen in at least 2 exposures of one night and checked on the images.

## Reporting
Every star and every test is listed, passed or not. Nothing is published or sent without the submitter's yes.

## Note added 09:32 UTC (before any ATLAS brightness was measured)
Six TESS sector files turned out to hold empty border pixels because the star fell off the working part of the detector: 5036... sectors 3 and 108, 5569... sectors 61 and 87, 5899... sector 38, 4978... sector 96. Their false low noise gave them a huge weight. Sectors 108, 61 and 87 were part of the published fits. They are dropped everywhere and the affected fits repeated.

## Second note, 09:36 UTC (before any ATLAS brightness was measured)
The dead border pixels had also spoiled the first period search for 6132691069323722112 (sector 101), listed in the notes as "no period". Without that sector the same search gives P = 1.886980 h, mid-eclipse 57075.75681, half length 250 s. It is claimed only if TESS sectors 10 and 37 (not in the search) and ATLAS each pass the conditions of Test 1.

## Third note, 09:48 UTC (before the spectra were opened)
SDSS DR20 holds public BOSS spectra of four stars, with single exposures: 5569113672717935104 (5.85 h, 3 exposures in one night), 6491800015151849984 (3.89 h, 2 + 2 exposures on two nights), 6394026463344744448 and 6703185008242300416 (no period yet).
- Speeds: the red dwarf from its molecular bands, sodium doublet and hydrogen emission; the white dwarf from the wings of its hydrogen lines. Speed against time must follow V = gamma + K sin(2 pi phase) with the phase FIXED by the eclipses (red dwarf receding just after it covers the white dwarf). Only gamma and K are free.
- A mass is quoted only if K differs from zero by 3 sigma. With one speed amplitude and an eclipse, the mass function gives a limit; a mass of both stars needs both amplitudes. Otherwise a limit is given.
- Wavelength zero point: checked with night-sky lines; error floor 10 km/s.

## Fourth note, 10:41 UTC (after 5822429297667454720 was seen, before the other stars were searched this way)
Stars without a period: the first search (depth inside a box) put a sub-multiple of the true period of 5822... on top (24.50 h), because it does not punish full light inside the box. A second search uses the likelihood of "dark inside, normal outside" with Gaia's visits included. It is run on the ATLAS nights with even MJD only. A period is claimed if the odd nights then show the dip at 5 sigma or better (after scaling to the scatter of wrong periods), above all 1,500 wrong periods, at half of Gaia's depth or more. 5822... was first seen with all nights; the even-only search is repeated for it.
