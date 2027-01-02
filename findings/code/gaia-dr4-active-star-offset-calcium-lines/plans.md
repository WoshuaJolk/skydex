# Plans written before the second half was analysed

Four files joined in the order they were written, unchanged. SHA-256 of each original file is given above it. File names inside refer to the working folder, not to this package: measure.py is now part of spectra.py, and indep.py and extra.py became second.py. "explore" is the first half, "confirm" the second.

---
sha256 833cbce79d0c53fc6cbfafd01294ca8f5f78602facd850912e2f946988c6136e

# Pre-registration: why are Gaia DR4 velocities of active cool dwarfs too negative? (written 2027-01-02, before any spectrum was analysed)
Known beforehand: the published offset (-0.87 APOGEE, -0.72 GALAH, both halves), spectrum format of ONE star, RVS metadata columns.
Data: Gaia DR4 mean RVS spectra (DataLink MEAN_SPECTRUM_RVS) of half=explore stars only. half=confirm: no spectra, no RVS metadata fetched.
Frame: the mean spectra are shifted by Gaia's own velocity. A star whose Gaia velocity is too negative by b shows its true photospheric lines at +b.
Templates: median stacks of INACTIVE stars in bins of reference-survey temperature (so zero point = inactive stars). A star never enters its own template.
Model per star: quadratic continuum x template, Gaussian-broadened (free width) and shifted (free v), least squares with flux errors. Same wavelength edges for all.
Masks: ALL; NOCORE (Ca cores +-0.06 nm removed); NOCA (Ca lines +-0.8 nm removed); CAONLY (only within +-0.8 nm of Ca).
Statistic: D(mask) = median v(active) - median v(inactive, matched in ref temperature and Grvs), bootstrap errors. Active >=0.05, inactive <0.03.
Predictions
 H1 (emission in Ca cores pulls Gaia's velocity): D(NOCA) = +0.5..+1.0 km/s and D(NOCORE) likewise, D(CAONLY) near 0 or negative. Supported if D(NOCA) > 0 at 4 sigma and v(NOCA) correlates with (ref - Gaia) star by star.
 H0 (spectra agree with Gaia's velocity): D(NOCA) = 0 within errors of <=0.25 km/s. Then the offset is NOT due to the Ca lines.
Second check: Gaia + v(NOCA) against APOGEE/GALAH: does the active-inactive offset shrink to 0 (within 2 sigma)?
Controls: injected shifts (-3..+3 km/s, with added broadening and noise) recovered to <0.1 km/s in the mean; inactive split in random halves gives 0; inactive stars artificially broadened to the active widths, and with measured active-minus-inactive emission residual (symmetrised) added, pushed through the same fit.
Asymmetry: red minus blue half of (active stack - broadened inactive stack) for each Ca line, in the non-Ca velocity frame.

## Addendum 1 (still before any spectrum was analysed; only metadata medians of the explore half seen)
Seen in metadata: Gaia used template vsini = 0 for these stars, while active stars have vbroad ~31 km/s against ~12 for inactive.
Competing causes and the sign each predicts. v = shift measured in Gaia's rest frame, D = active minus inactive.
| Cause | D(NOCA) | D(NOCORE) | D(CAONLY) | Other signature |
|---|---|---|---|---|
| H1 asymmetric emission filling the Ca cores | + (0.5-1) | + | ~0 or - | Residual excess on the RED side of the cores (pushes absorption blue). Symmetric filling gives NO shift |
| H2 weaker convective blueshift in active stars (photospheric lines move red, high Ca cores do not; APOGEE and GALAH lines follow the photosphere) | + but small (<=0.3 in K dwarfs) | + smaller | ~0 | Grows with temperature from M to G; weak lines shift more than strong; independent of rotation and of Gaia's template |
| H3 Gaia's template (wrong temperature, no rotation) measured wrongly | + | + | + , equal in all masks | Offset follows template error and vbroad; reproduced by running broadened INACTIVE spectra against an unbroadened wrong-temperature template. Sign not predictable by me beforehand |
| H0 cause outside the line shapes (calibration, selection) | 0 | 0 | 0 | |
H2 and H1 share signs, so they are separated by size, temperature trend, line strength and red/blue residual; if that fails, I will say they are not separated. More than one may act.

## Addendum 2 (metadata only, explore half; no spectrum analysed yet)
Seen: (Gaia - reference) grows with Gaia's own vbroad: active -0.95/-1.20/-2.09 (APOGEE) and -0.77/-1.17/-1.65 (GALAH) for vbroad 15-25/25-40/40+; inactive -0.05/-0.10/-0.17 and -0.16/-0.23/-0.41 for <10/10-15/15-25.
This favours H3 in the form "rotation against a vsini=0 template" (H3-rot). Prediction for the spectra if H3-rot is the cause: (a) ALL mask against a properly broadened matched template gives D>0 and close to the offset; (b) inactive stacks broadened to vsini 20-50 km/s and correlated with an UNbroadened template give about -0.5 to -2 km/s, growing with vsini, with no activity added; (c) at fixed vbroad the activity index adds little.
Independent later test: stars with fast rotation and NO activity (F and early G dwarfs) should show an offset of the size that (b) predicts at their temperature.

## Deviation 1 (after a first run on 115 stars, 58 active)
The registered model (continuum x template, width fitted on all pixels) failed: filled Ca cores made the fit choose vsini = 80 km/s for the median active star, and too much broadening alone moves the NOCA velocity by several km/s (simulation: 2-4 km/s). That run gave ALL +0.59+-0.36, NOCORE +1.01+-0.31, NOCA +3.9+-0.8, CAONLY -1.6+-0.7 for active stars; NOCA is an artefact of the width and is discarded.
New model, fixed before rerunning: y = quadratic + depth x broadened template (depth free per mask); vsini and template temperature chosen on the NOCA pixels only, then kept for all masks. Templates are stacks of 3-8 bright slow dwarfs (S/N>400) rather than of the faint inactive stars, whose pixel noise biased sub-pixel shifts.
Also learnt: simulation with an unbroadened template gives only -0.05 to -0.5 km/s for K dwarfs at vsini 30-60: H3-rot has the right sign but is too small to explain -1 to -2 km/s.

## Addendum 3 (after 133 explore stars, 67 active; written before the larger run)
Seen: NOCA +0.76+-0.27 (active) against -0.11+-0.09; v(NOCA) follows (reference - Gaia) star by star (rho 0.59, p 3e-6); adding v(NOCA) changes the offset from -1.34+-0.42 to +0.14+-0.38. Ca cores of active stars are filled by 0.3-0.4 of the continuum. Simulation: that emission, even when made SYMMETRIC, moves a vsini=0 correlation by -0.5 to -2 km/s at vsini 15-30 (my table above said symmetric filling gives no shift: wrong, because the lines left over are asymmetric blends).
Rules for the larger explore run, one pass at the end of the download, same code: (a) D(NOCA)>0 at 4 sigma; (b) offset after adding v(NOCA) consistent with 0 within 2 sigma and smaller in size than before; (c) Spearman(v_NOCA, ref-Gaia) > 0.3 in active stars, for APOGEE and GALAH separately; (d) null: v_NOCA permuted among active stars gives no correlation.
H2 (convection) expectation from Allende Prieto et al. 2013: 0.03 (Ca windows) to 0.18 km/s (between the lines) in solar models, <0.1 in late K. H2 can therefore supply at most ~0.2 of the offset. Check: D(NOCA) against temperature (H2 wants more in the hottest bin).
Rotation control (different stars): F/G dwarfs (5700-6400 K) with GALAH vsini 25-50 and no selection on activity should show |offset| < 0.3 km/s relative to vsini 12-15 stars, if emission rather than rotation is the cause (simulation: +0.02 to +0.1).

## Outcome of the larger explore run (458 stars, 229 active) and FROZEN plan for half=confirm
Rules (a)-(c) passed: D(NOCA) +1.27+-0.09; offset -1.21+-0.19 -> +0.17+-0.16; Spearman 0.53 (APOGEE), 0.58 (GALAH). (d) passed: permuted |rho| max 0.41 and 0.27.
The rotation control FAILED as written: Gaia-GALAH rises by +0.86+-0.16 km/s from vsini 12-15 to 35-60 (predicted < 0.3). The sign is opposite to the active-star offset, and GALAH-APOGEE falls with vsini in 180 shared stars, so GALAH is the likelier culprit, but this was looked at afterwards.
Confirm run: same code (hashes in FREEZE.sha256), stars with half=confirm, all active plus matched inactive. Claims to test: D(NOCA) = +1.0 to +1.5 at >= 5 sigma; catalogue offset after adding v(NOCA) within 2 sigma of 0 and smaller than before; red-minus-blue of the emission residual > 0 in all three Ca lines (explore: 5.5+-2.1, 7.9+-1.7, 5.9+-1.8 x 1e-3).
No confirm-half spectrum or RVS metadata has been downloaded or looked at. Selection caveat to test there: stars chosen by GALAH H-alpha instead of Gaia's activityindex.

---
sha256 1d83c2bbe3daeb59d829f2dbeb449c95cf150ac9bf84871b133cfc5566e95780

# Confirm run: rules fixed before any confirm-half spectrum or RVS metadata was downloaded (2027-01-02)
Checked first: all 26 frozen hashes match; the frozen code reproduces the explore result exactly (-1.21+-0.19 -> +0.17+-0.16); 5,120 stars, none in both halves; no confirm star among the 565 downloaded spectra; no template star is in either half.
Code changes: only the word for the half, in common.py (1 place) and meta.py (2 places).
Sample: every confirm-half active star with a reference temperature, each with its matched inactive star (getcdn.py, seed unchanged). The download runs to the end of that list. No analysis is run on a partial list. If more than 10% of spectra are missing, that is reported as a weakness.
One pass: measure.py, final.py, asym.py, in that order.

PRIMARY, all three must hold (numbers from the "all" line of final.py, and asym.py):
 1. D(NOCA) between +1.0 and +1.5 km/s, at 5 sigma or more.
 2. Catalogue offset after adding v(NOCA) within 2 sigma of 0, and smaller in size than before.
 3. Red minus blue of the active stars' Ca residual above 0 in all three lines. To call the glow "lopsided" in public I also require 2 sigma in each line, in both velocity frames.
Also reported, pass or not: Spearman(v_NOCA, reference-Gaia) > 0.3 for APOGEE and for GALAH; the inactive half-against-half null; the matched D(NOCA).
If 1 or 2 fails: the lead is dropped or reported as failed. If only 3 fails: the "calcium lines cause it" part stands, the "lopsided" part does not.
No rule, cut or mask is changed after seeing the result.

SECONDARY (run after the primary, different selection): stars in the lowest 1% of GALAH H-alpha at their temperature, flag_sp=0, whatever Gaia's own index says, minus every star already downloaded for the explore half; compared with matched stars at H-alpha percentile 0.2-0.6. Up to 200 + 200 stars, chosen by a fixed random seed. Expected if the cause is right: the offset after adding v(NOCA) is within 2 sigma of 0, and v(NOCA) follows (GALAH - Gaia) with Spearman > 0.3. If the offset before correction is itself within 2 sigma of 0, the first half of this test says nothing, and I will say so.

---
sha256 80c03de18cbacdc6e5831fadce178d1815b6fe4d41daf5ed1fc95bdce8bdb933

# Addendum, written while the confirm spectra were downloading and before any was analysed (2027-01-02)
Found by reading, after CONFIRM_PLAN.md was frozen:
- Zerjal et al. 2013 (RAVE) already said that filled calcium lines shift automatic velocities, and re-measured active stars with the calcium lines cut out. Their corrections averaged zero. The mechanism is theirs, not ours.
- Kounkel et al. 2022 suspected unmodelled activity behind bad Gaia DR3 velocities of young stars.
- Gagne 2026 (Zenodo 25456198, 20 Dec 2026) measured a DR4 offset of about -0.5 to -1.7 km/s in young cool stars and tabulated it by RVS template temperature.
Two more tests, code frozen below:
A. indep/indep.py, a second program that shares no code with measure.py and takes its templates from explore-half inactive stars. Explore gave D +1.20+-0.14, offset -1.21+-0.18 -> -0.05+-0.16. Confirm must give, for "cut 0.8 nm", D > 0 at 5 sigma and an offset after correction within 2 sigma of 0. The other cuts and the two spectrum pieces are reported whatever they give.
B. confirm/template_test.py: inactive stars with the same RVS template. Explore: 4250-5250 K inactive -0.07+-0.03 (APOGEE), -0.20+-0.03 (GALAH), active minus inactive -0.94+-0.20 and -0.66+-0.19. Confirm must give active minus inactive < 0 at 3 sigma in both surveys, and inactive stars that lie further from 0 after subtracting the table than before. This test uses catalogue velocities, whose overall offset was already known in both halves; only the split by template is new.

---
sha256 bb2dd6e3ea69e4ef4ceedd06762ea10c539f02b2e884e8218894e13a6ff907a7

# Addendum 2, written 2027-01-02 while the confirm spectra were still downloading, none analysed
Three checks suggested by a second analysis thread of the same user, which has already run a similar test on all these stars. It sent methods only. Its thread has not been opened and its results are not known here. It uses the same stars and spectra, so it is a second analysis, not independent confirmation.
Explore-half values are from before this freeze.
C. Placebo (indep/extra.py): gaps of the same width moved +2.0 and -2.0 nm off the Ca lines, widths 0.8 and 0.3 nm each side. Explore: the offset stays at or beyond its catalogue size after "correction" (-2.2 to -2.8). Confirm must leave the offset after every placebo cut below 0 by 3 sigma, while the real cut brings it within 2 sigma of 0.
D. Slow rotators (indep/slow.py): GALAH DR4 vsini < 10 km/s in both groups, matched in G_RVS and rv_template_teff, against GALAH velocities. Explore -0.74+-0.22 (109 stars). Confirm must give an offset below 0 at 2 sigma. APOGEE has too few such stars for a test; reported anyway.
E. Spectrum split at 858 nm with the Ca lines cut (indep/extra.py), for each survey separately, widths 0.8 and 0.3 nm. All eight combinations reported. Explore: D from +0.93 to +1.31. Expected D > 0 in all eight.
