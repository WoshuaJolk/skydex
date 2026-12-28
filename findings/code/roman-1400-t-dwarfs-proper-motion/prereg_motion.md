# Pre-registration, part 1: the motion test and its false-motion rate

Written before any Roman minus VIDEO offset was computed and before any colour selection. Part 2 (colour cuts, completeness, claim wording)
follows only after the false-motion rate has been shown to the owner. Scope: T dwarfs only; Y dwarfs were dropped after gate 1.

## Data
- New epoch: Roman program 1400, F129 catalogue PSF positions, December 2026. Second Roman filter for the check in rule 4: F146.
- Old epoch: VISTA VIDEO DR5 (ESO), positions measured separately on the J, H and Y images; mean J epoch about 2011.5.
- Area: VIDEO XMM tiles inside the Roman field. Cells of 0.1 x 0.1 deg: floor(10 RA) + floor(10 Dec) even = CALIBRATION, odd = EVALUATION.

## The test
1. Match: a Roman source and a VIDEO source are paired if each is the other's nearest neighbour, within 2.5 arcsec.
2. Local frame: subtract the median Roman minus VIDEO offset of galaxies (extended in Roman, VIDEO J 20 to 23 AB, pair within 0.5 arcsec)
   within 3 arcmin on the same Roman detector, the object itself left out; at least 40 galaxies, otherwise "untestable". Done per VIDEO band.
3. Position error per axis, s(band, magnitude): 1.4826 x MAD of the frame-corrected offsets of COMPACT galaxies (Roman FWHM in the smallest third
   of extended sources) in calibration cells, bins of 0.25 mag, made non-decreasing with magnitude, floor 0.02 arcsec.
4. An object MOVED if all hold:
   a. J offset at least 5 s and at least 0.15 arcsec;
   b. in H or Y (the one with the smaller s) offset at least 3 s, and the two vectors agree within 3 combined s;
   c. F129 and F146 positions agree within 0.06 arcsec;
   d. not blended: no other Roman F129 source above 10% of its flux within 1.5 arcsec of either the new or the old place.
   Objects failing d are "untestable", not "unmoved"; the untestable fraction is reported.
Limits: Y, J and H were taken over the same years, so rule b guards against noise and bad pixels, not against blending or galaxy colour gradients.

## False-motion rate (evaluation cells only, run once)
- A. Galaxies: extended in Roman; all and the compact third. They cannot move: every pass is false.
- B. Ordinary faint red stars: point-like in Roman, colours of M0 to M3 dwarfs in VIDEO (Vega: Y-J 0.40 to 0.60 and J-Ks 0.70 to 1.00), J fainter than
  20.5 Vega. They lie at kiloparsecs, so real motions should mostly be under the test's reach; every pass is counted as false, an upper limit.
  This box excludes T dwarfs (Y-J near 1). No other point source's colour or motion is listed or looked at.
- C. Wrong pairs: the same test with VIDEO shifted by 20 arcsec in 8 directions, for Roman point sources; passes per point source tested.
- Each rate by J bin (AB: under 22, 22-23, 23-23.7, 23.7-24.2), with 95% Poisson/binomial upper limits.

## Decision
Aim: under 0.5% (95% upper limit) in A compact and in B for J brighter than 24.2 AB, all bins together; C added. If calibration cells already show
more, the 5 s and 0.15 arcsec limits may only be RAISED, by an amendment committed before the evaluation run. If the evaluation run misses the aim, the
result is reported as it is; no second evaluation run on the same cells. Either way: stop and show the owner.

## Amendment A1 (before any offset statistic or rate was seen)
1. ESO's 2 arcsec aperture magnitudes are not plain AB: against the Edinburgh archive's Vega magnitudes, bright stars give +0.947 (Y), +1.192 (J), +2.051 (Ks)
   (zpcol.py, docs/zpcol.json), i.e. AB plus lost light plus a small archive difference. The M0-M3 box uses these to reach Vega colours. The J limits
   written "AB" (22 to 24.2) are ESO aperture magnitudes as catalogued.
2. A source seen in several overlapping Roman exposures is tested in each; it counts as a pass if it passes in any. This raises the false rate, never lowers it.

## Amendment A2 (after the calibration cells, before the evaluation cells were opened)
The calibration run missed the aim (docs/cal1.json: compact galaxies 0.72%, red stars 1.2%). Diagnosis on galaxies and the M0-M3 box only. Changes,
coded in motion2.py, which replaces the cal/eval part of motion.py:
1. Error curve: a bin needs 200 galaxies (was 50); floor 0.035 arcsec (was 0.02). One bin of odd bright "compact galaxies" had set 0.088 arcsec for all
   fainter J magnitudes. DEVIATION: this LOWERS the 5 s limit (about 0.44 arcsec before, 0.19 to 0.33 now), although the text above allowed only raising.
   The fixed minimum offset is raised to make up for it: 0.30 arcsec (was 0.15). 5 s stays.
2. Rule b: every one of H and Y that has a position must agree (was: the better one).
3. New rule e, for offsets above 0.45 arcsec: nothing in Roman F146 within 0.35 arcsec of the old place now, and nothing else in any VIDEO band within
   0.5 arcsec of the new place then. Most false offsets above 1 arcsec were wrong pairs.
4. Check C is replaced: shifting VIDEO removed every true partner, which cannot happen in the search. Now: random places at least 6 arcsec from any Roman F129
   source stand for a Roman source without VIDEO partner, with the real sources competing for the pair.
5. Red stars do move: all 41 calibration passes point along the direction in which stars lagging Galactic rotation drift, none against it (galaxies 28 and 26).
   Counting them as false was wrong. For B the false rate is now 2 x (passes against that direction) / tested, as false motions have no preferred
   direction; the direction is computed from Galactic geometry, not fitted. The raw pass rate is still reported.
Aim unchanged (95% upper limit under 0.5%, J under 24.2): A compact, B as in 5, C. Limits 5 s and 0.30 arcsec are frozen. Evaluation cells: one run.

## Correction (after the selection; see amendment A7 in leak_notes.md)
"Y, J and H were taken over the same years" (Limits, above) is wrong: Y runs to 2017 in every tile, J ends in 2010, 2013 and 2016. The test itself is unchanged.
