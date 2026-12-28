# Which Gaia DR4 orbits are real? Test rules, fixed 2026-12-27 before any new velocity was matched to an orbit

Follow-up of Skydex entry gaia-dr4-substellar-orbits-velocity-test (183 companions below 80 Jupiter masses confirmed, 236 orbits refuted).

## What was already seen
- The velocity test result of 6,585 substellar orbits, and how the real share varies with period, brightness, size over error, eccentricity,
  inclination and scan-angle amplitude for periods of 1,000 to 3,000 days in that set. So features chosen here are not blind for that set.
- Nothing has been seen for orbits with heavier companions (m2_lower >= 0.0764 Msun), for the dark-companion list, or for APOGEE on those.

## Data
- Orbits: every row of gaiadr4.nss_two_body_orbit of type Orbital, OrbitalAlternative, OrbitalPoorlyConstrained. Velocities were not used in them.
  AstroSpectroSB1 orbits did use velocities: positive control only.
- Velocities: Gaia single visits (RvsEpochParametersSingle), valid ones, at least 8 after clipping. APOGEE visits (SDSS DR20), at least 3.

## Test
velocity = zero point + A x curve predicted by the orbit, A free, averaged over the orbit's covariance (errors stretched to reduced chi-square 1).
The predicted curve assumes the light centre is the star. For a companion that shines, or a blend, the true A is 1 or larger, never smaller. So:
- MOVES: A/sigma > 5 and A + 2 sigma > 1.
- STILL (orbit refuted): A < 0.5 and more than 4 sigma below 1.
- Testable: sigma(A) < 0.25. Everything else: undecided, and reported as such.
- Chance rate: the same velocities with 3 orbits borrowed from other stars, scaled to the same predicted speed.
- Positive control: AstroSpectroSB1 orbits (must be almost all MOVES).
STILL means the published orbit is wrong. It does not mean the star is single.

## Question 1: share of real orbits in the whole catalogue
Real share by period, solution type, brightness and companion mass, from MOVES and STILL among testable orbits.

## Question 2: warning signs that need no velocities
Only astrometric and photometric catalogue columns may be used (nss_two_body_orbit, nss_masses, spurious_signal, gaia_source image and photometry columns).
Any column made from Gaia spectra is banned, and so are the predicted speed and the number of velocity visits.
- Split by source_id hash: 70% training, 30% kept aside. All orbits with m2_lower < 0.0764 Msun are left out of training: they are the transfer test.
- Models: (a) each column alone, (b) a simple rule of at most four cuts chosen on training data, (c) logistic regression, (d) gradient boosting.
- Baselines to beat: significance alone, period alone, Gaia's gof alone, Gaia's own flags.
- Success: on the kept-aside stars AND on the substellar set, area under the curve of at least 0.85, and at least 0.03 above the best baseline.
  Calibration: in ten bins, predicted and measured real shares agree within 0.05 on average.
- Extrapolation test: stars too faint for a Gaia velocity verdict but with an APOGEE verdict. They enter nowhere before the model is frozen.
- If the model fails on the substellar set or on the faint set, that is the result, and no reliability list is published for that set.

## Question 3: dark companions (white dwarf, neutron star, black hole candidates)
List: GAMS catalogue (Shahaf et al. 2026), main-sequence companion and close pair both excluded (p_tr < 0.1, NSS 4.1 cuts, no flag M), and Gaia's own black hole table.
- Confirmed on orbit: A within 2 sigma of 1, A/sigma > 4, lnB > 8 against no motion, still so with any one visit left out, and no line widening in step with the orbit.
- Refuted: STILL as above. Shining companion: A more than 3 sigma above 1.
- Count of false confirmations from the borrowed orbits is reported next to the total.
- Every named case is searched in the literature before being called new.

## Reporting
Nulls and failed criteria are reported. Any change after this point is listed under "Changes".

## Changes
(Times corrected at 10:25 UTC to those of the files written at each step; some had been estimates.)
- 2026-12-27 09:43 UTC, after a trial on 30 of 2,160 velocity files (9,869 testable orbits), before the full run finished: real orbits peak at
  A = 0.96, falling to 0.88 for stars fainter than G = 13, because Gaia's velocities of faint stars are pulled towards their mean and because the
  light of a companion is not equally strong in the G band and in the spectrograph. The frozen rule for MOVES (A + 2 sigma > 1) therefore rejects many
  orbits that are plainly followed, such as A = 0.85 +- 0.04. New main rule: MOVES = A/sigma > 5 and A > 0.5. STILL is unchanged. The result with
  the frozen rule is reported as well.
- Orbits that are testable by the instrument's errors alone but not after stretching the errors are counted separately, because a real pair with a wrong
  period lands there.
- 2026-12-27 09:59 UTC, found on training stars only (folds 3 to 9): the amplitude rule is unfair to orbits whose size or tilt is poorly known. A star that
  stands still is caught (A near 0 whatever the scale), but a real companion with an uncertain predicted speed gets a wide A and stays undecided. Of
  stars with precise velocities (instrument error on A below 0.1), 3% are undecided when the tilt is known to 1 degree and 55% at 7 to 10 degrees. A model trained on decided
  orbits would learn "large tilt error = false" partly from this. Its first inner score (area 0.983) is therefore not trusted and not reported as a result.
  New main verdict for Questions 1 and 2: the odds between two hypotheses, each averaged over 128 draws from the orbit's covariance:
  REAL: A ~ 0.8 N(0.96, 0.10) + 0.2 N(1.25, 0.35);  FALSE: A ~ N(0, 0.25); either sign. REAL if ln odds > 4.6 (100 to 1), FALSE if < -4.6.
  Errors stretched to the best draw's reduced chi-square. Testable is now decided before looking at the outcome: error on A from Gaia's stated
  velocity errors and the catalogue orbit alone below 0.12. All testable orbits are counted, undecided ones shown separately, and scores are given twice more,
  with all undecided orbits taken as real and as false. Same controls (borrowed orbits, AstroSpectroSB1). Rules of success unchanged.
- 2026-12-27 10:00 UTC: the odds rule above was tried on 30 of 2,160 files (training stars) and left 27% of even the precise orbits undecided, because half of an
  uncertain orbit's draws always predict a larger speed. It is replaced, before any full run, by the in-step rule, which is now the main verdict:
  among 128 draws take the one that fits best with a free amplitude; u = measured speed amplitude, e = its error (stretched), K10 = 10th percentile of the
  predicted amplitudes, rho = share of the excess velocity scatter that follows the orbit.
  REAL: chi-square gain above 30, rho > 0.7, u > 0.5 K10.   FALSE: u < 0.5 K10 and (K10 - u)/e > 4.   Otherwise undecided.
  Trial controls: velocity-based AstroSpectroSB1 orbits 99.6% REAL and 0.06% FALSE; borrowed orbits 2.8% REAL. Undecided 5% for precise orbits.
  Main sample: instrument error on A below 0.06; wider sample: below 0.12.
- 2026-12-27 10:06 UTC: models frozen before the kept-aside stars, the substellar
  set or the APOGEE verdicts were scored.
- 2026-12-27 10:07 UTC: scored once. Kept aside: area 0.966 (best baseline period 0.812), calibration 0.013: passes. Below 80 Jupiter masses: 0.973 (best baseline 0.854),
  calibration 0.094 (passes on ranking, fails on calibration: probabilities between 0.2 and 0.9 are too optimistic). APOGEE-only stars: 0.803 against 0.748 for
  significance: fails the 0.85 limit. These APOGEE verdicts still used the first amplitude rule. After seeing this the APOGEE verdicts were remade with
  the in-step rule used for Gaia (same thresholds, 400 draws); both results are reported.
- 2026-12-27 10:08 UTC: APOGEE-only stars with the in-step rule: area 0.741 +- 0.014 (significance 0.709). The model fails the preset limit there, so no reliability
  list is published for stars without a Gaia velocity verdict. APOGEE calls 3.6% of the orbits that Gaia's velocities confirm "false", mostly from 3 to 5 visits, so
  part of the loss is noise in the APOGEE verdicts. Of the orbits Gaia's velocities refute, APOGEE refutes 203 of 282 and sees 47 moving in step (about 25 by chance).
- 2026-12-27 10:09 UTC: LEAK FOUND after scoring. The most used column, lowmass_candidate_hrd_proba of nss_masses, is empty exactly when Gaia combined the orbit with one of its
  own velocity orbits (combination_method ORBITAL_SB1_M1 and similar), so it carries velocity information, which this plan bans. All scores above that
  used it are void. All nss_masses columns (both probabilities and m1) are removed from the models, nothing else is changed, and everything is scored again.
  The kept-aside stars are therefore scored twice; the second model can only be weaker by construction.
- 2026-12-27 10:10 UTC: scores without the leaking columns: kept aside 0.948 +- 0.002 (best baseline 0.812), calibration 0.020: passes.
  Below 80 Jupiter masses 0.958 +- 0.006 (0.854), calibration 0.089: ranking passes, calibration fails. APOGEE-only 0.745 +- 0.013 (0.709): fails.
