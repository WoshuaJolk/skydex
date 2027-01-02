# Frozen search rules (written 2027-01-02, before any spectrum was measured)

Question: which active galaxies changed their broad hydrogen lines within 3 to 18 months, using only DESI DR1's own repeat spectra?
(Earlier Skydex lists compare surveys, with gaps of at least 1.5 years.)

Sample: DESI DR1 tile-level spectra, 0.005 < z < 0.95, good fibre, same place within 1", same z within 0.003(1+z);
broad line found by the DESI AGN catalogue in any coadd (Ha S/N > 8 or Hb S/N > 6) or class QSO.
Search pairs: 90 days or more apart. Null control: pairs under 30 days apart, same cuts.

Measure: scale the two spectra on [O III] 5007 (needs S/N > 10 in both; otherwise no scaling and a 15% flux error is added).
Fit the DIFFERENCE spectrum with a straight line plus one Gaussian (FWHM 1500 to 12000 km/s, centre within 1500 km/s), narrow lines masked.
Errors inflated by the local scatter of the residuals.

Candidate (Hb or Ha):
1. change in broad flux > 6 sigma;
2. broad flux differs by a factor > 1.5 between the epochs, and by > 1.3 at 2 sigma;
3. change in broad flux > 3 x the change allowed by a 10% scale error.
Grade A: factor > 2 and, where both lines are covered, both move the same way.
Then look at every spectrum by eye, and test with WISE and ZTF light curves.

## Amendment 1 (2027-01-02, set from the null pairs only; candidates not yet inspected)
The null pairs passed in 1.5% of cases, mostly because a poor [O III] scaling changes line and continuum together. Added:
4. the factor (> 1.5) must hold both with the [O III] scaling and with no scaling;
5. fitted broad flux in the faint epoch must not be below -3 sigma; the scaling must exist;
6. where both Ha and Hb are measured, the other line must move the same way (its change > 0 in the same direction).
7. line width of the change at least 2000 km/s.

## Amendment 2 (2027-01-02, AFTER seeing the candidate list, so not blind)
Ratios recomputed with the same broad profile in both epochs; kept if the 2-sigma lower limit of the factor exceeds 1.5 with and without [O III] scaling.
Doubt flags in candidates.csv are by eye.

## Checks added 2027-01-02, after the list was final (nothing was added to or removed from the list)
- Fresh control: 2,439 galaxies under 30 days apart that were never used while setting the cuts. One passed.
- Known cases: 80 drawn by lot from the 561 of Guo et al. 2025, SDSS against DESI, through the same code. 59 had a usable [O III] scale; 38 of those passed, all in the published direction.
- Second method (free.py): flux summed above a straight continuum, no line fit. All 51 move the same way, 45 above 3 sigma.
- Brightness flag recomputed from the catalogued values: 24 agree at 3 sigma (an earlier draft said 27).
