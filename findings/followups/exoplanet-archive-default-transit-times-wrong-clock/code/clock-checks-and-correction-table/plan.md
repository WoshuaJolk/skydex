# Follow-up plan: exoplanet-archive-default-transit-times-wrong-clock
Written 2026-12-27 before any of the new tests was run. Known from the parent entry: 55 cases are inferred only; averages of 692 more rest on a set, not on the planet; H6 offsets per planet are known and noisy. D = TDB minus UTC on the date (66.184 s from 2009 to June 2012, 67.184 s after). Offset always means: right-clock time minus printed time (positive = printed too early).

## A. The 55 inferred cases
A1 (papers with printed single transit times): time each printed transit in Kepler's repaired light curves (DR25), or use published right-clock single times (Holczer et al. 2016) of the same transit. Planet value = weighted mean over transits after 4-sigma clipping, error scaled to scatter if larger. A paper's value = weighted mean over all its transits.
A2 (papers without): refit the same quarters of data the paper used, at the paper's epoch and period.
A3 (KELT-14 b, HAT-P-12 b, and the HATNet/HATSouth sets): compare times in the authors' published light-curve tables with the exposure start times of the same frames in public telescope archives, or a joint fit to all independent right-clock transits.
Noise floor: before use, each method is run on control times known to be right (repaired-file catalogues) and on the same with D subtracted; its extra scatter is added in quadrature.
Verdict for a planet, or for a table printed by one paper: with Gaussian errors, odds R = L(D)/L(0).
- CONFIRMED UTC: R > 100, and within 3 sigma of D.
- CLEARED (on TDB): R < 1/100, and within 3 sigma of 0. The planet leaves our list and the parent entry is corrected.
- OTHER: more than 3 sigma from both. Stays only if the clock part is shown by its own table.
- UNDECIDED: the rest. Stays inferred. We report the number.
A planet whose listed T0 is a fit to a table of single times confirmed UTC counts as confirmed through its own table, if the T0 follows from that table to within its printed error.

## B. The sets (Rowe et al. 2014, Marcy et al. 2014)
Per planet, all right-clock information combined (light curves, later Kepler tables made with the same program, with correlated noise measured on Q1-Q8 plus D against Q1-Q12). Same verdict rule. Report how many are confirmed one by one, and the 95% upper limit on the unaffected fraction from a two-group fit. Test of the method: the same for Morton et al. 2016 (expected 0) and for Q1-Q8 (expected D).

## C. Impact on published claims
C1: search papers since 2013 that combine any of the 848 listed times, or their source papers, with later transits and claim or limit a period change, decay, precession or timing variation. For each: which value and clock was used, checked in tables or source.
C2: for claims that used a wrong value as if right: repeat their fit with their own numbers, first reproducing the published rate within 1 sigma, then with only the clock (or slip) corrected. "Changed" = the claim crosses 3 sigma in either direction or the rate moves by more than 1 of its sigma. Otherwise "not changed". All cases looked at are listed, also those not affected.
C3: for every UTC row: the false period change that would arise if the listed time were joined with today's best right-clock times, and how many would pass 3 sigma, using printed errors.

## D. Correction table
All rows of the archive's table ps (default or not) that belong to an affected source paper, in the archive's own column names: value now, proposed label or value, reason, evidence class, verdict of A and B. Checks: every current value equals the live archive; script validates it. No row enters as certain that is not confirmed. A short note to the archive is drafted, not sent.

Nulls and failures are reported. Changes to this plan go to DEVIATIONS.txt.
