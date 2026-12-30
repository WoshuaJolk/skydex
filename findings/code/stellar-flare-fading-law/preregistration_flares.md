# Frozen plan: inverse-square law for the fading of stellar flares (written before any held-out light curve was opened)
Law: F(t)/F_peak = (1 + t/tau)^-2, tau = 1.95 FWHM (t from the peak). Found on 386 clean flares of 216 stars (TESS 20 s, sectors 31-50).
PySR found 3.728/(t+1.948)^2 with + - * / only; with a free power it returned exponent 1.9994.
Seen already (exploratory, not a test): the 135 Kepler flares of GJ 1243, the published TESS shapes of Seli+2025.

Held-out sets
- H1: TESS 20 s light curves of stars that gave no training flare (hold.csv, at most 4 sectors a star), same code (get20.py, shape.py), same cuts.
- H2: Kepler 1-minute light curves of flare stars other than GJ 1243, same shape.py cuts.
Baselines, all published numbers unchanged: Davenport+2014, Tovar Mendoza+2022, Aizawa+2022 (Tomo-e), Seli+2025 (3000-3500 K).
Also: single exponential, and the two-exponential form refitted to the same training stack (4 constants).

Tests
 T1 exponent: fit A (1+x/tau)^-n to the median stack, x = 0.05 to 20 FWHM. Pass if n is within 0.2 of 2 in H1. H2 reported the same way.
 T2 no refit: weighted rms of stack minus formula, tau frozen at 1.95, A = 1. Pass if the law beats every published baseline in H1, and in H2.
 T3 single flares: each flare fitted with free height, free width and a straight baseline. Pass if the law has lower chi2 than Davenport+2014 and Seli+2025 for more than half of the flares in H1. Mendoza+2022 reported (in training it was level or slightly better).
 T4 reported either way: refitted two-exponential against the law; trend of n with flare width and height; bootstrap by star for all errors.
A failure is reported on the page.

Amendment 1 (2026-12-29 14:20 UTC, before any H2 file was opened): Kepler's 1-minute sampling needs FWHM of at least 5 minutes, baseline windows of at least 90 minutes (the 60-point rule cannot be met in 60 minutes), 5 flagged points instead of 8, stars below 1.05 Suns from the Davenport 2016 catalogue.

Amendment 2 (14:33 UTC, AFTER the first H2 result, which had only 10 flares): one missing Kepler minute already broke the 1.5-minute gap limit and threw out almost every flare. The limit is 3.6 minutes for 1-minute data. Both H2 results are reported.

Amendment 3 (14:47 UTC, after H1 and H2, before any H3 file was opened): planted flares show that the baseline subtraction eats part of the slow tail. A true power of 2.0 comes out as 2.2, a true 1.75 as about 1.95. Forward modelling through the same pipeline (inj.py, inj2.py, fwd.py) gives n = 1.81 +- 0.04 (training) and 1.72 +- 0.04 (H1).
CORRECTED LAW, frozen now: F = (1 + t/tau)^(-7/4), tau = 1.667 FWHM (so that rise 0.19 + decay 0.81 = 1 FWHM; one shape constant).
Set H3: hold3.csv, 1,092 TESS light curves (sectors not used in training or H1). New flares, mostly of stars already in H1.
 T5 forward-modelled n in H3, free height, width and power. Pass if n is within 0.15 of 1.75.
 T6 corrected law and all published formulas pushed through the same pipeline (op in fwd.py), height free for all, compared by chi2 on the H3 stack. Pass if the law has the lowest chi2 of all published ones. Two-exponential with 4 constants refitted to training reported.

Correction: the clock times in amendments 2 and 3 were written from memory and are up to 25 minutes late. The order of steps is right.

Amendment 4 (after H3, before any H4 file was opened): splitting all 1,103 TESS flares by length shows that long flares fade more steeply (planted flares do not do this, inj3.py). A second PySR search on height against time and flare length found forms whose power grows with length. The simplest that fits as well as any two-constant form has one constant:
  FINAL LAW: F = (1 + t/tau)^(-n), n = 1.91 sqrt(W / 6 min), W = FWHM, tau = 0.81 W / (2^(1/n) - 1).
Set H4: hold4.csv, 20-second light curves of flare stars never used (no strong flare in the Seli catalogue). Same code and cuts, but peak 20 times the noise instead of 30, because these flares are weaker.
Set H5: the Kepler flares (H2 and GJ 1243 together), a different telescope. Never split by length before.
 T7: split at 6 minutes. Pass if n (forward-modelled, h, n, tau free) is larger for the long half in H4 and in H5.
 T8: chi2 over the length bins, height free: the final law against the 7/4 law and every published formula. Pass if it is the lowest of all in H4. H5 reported the same way.
