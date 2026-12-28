# Round 3: is there a true Sun-like flare rate? Written 2026-12-27 09:15 UTC, before any of the tests below was run

Known when this was written: all round 2 results, and one new look at them: the 16 flares of the main group do not become rarer towards calmer stars (table of flares by variability). That look suggested test C.

Groups as in round 2: Kepler, 5500 to 6000 K, log g above 4.1, variability below 0.3%, unmarked (no Gaia sign of a companion), not fast. Energy 1e34 to 1e35 erg. Main group: 16 flares, 10 stars, 1.5 (0.4 to 3.6) per 1,000 yr.

## Test A. Can unseen small companions make all of them?
1. Kepler M dwarfs (Teff below 3900 K) and K dwarfs (3900 to 5000 K, random sample), log g above 4.3, searched with the round 2 program, same flare rule, same energy scale: flares of 1e34 to 1e35 erg per star per year. All stars, and slow rotators or low-activity stars alone.
2. Old companions directly: M and K dwarfs bound to quiet G stars and seen apart from them by Gaia, in the TESS data already searched. Flares of 1e34 to 1e35 erg that sit on the companion, per companion per year.
3. Companions per G star with the usual statistics for Sun-like stars (Raghavan et al. 2010), and the share of them that Gaia DR4 would leave unmarked at the distances and brightnesses of our stars.
Prediction = sum over companion masses. The same model must also predict the rate of the marked group (observed 10.1, 5.1 to 18.9); if it misses that by more than a factor of 3, the model is not used.
Decision for the main group: predicted middle value at or above 1.5: "unseen companions can make all of them; 1.5 is an upper limit for single stars". Predicted 97.5% value below 0.4: "companions cannot make them". Otherwise "a share of X, undecided".

## Test B. The ten stars one by one, against ordinary stars
For the 10 stars, and for ordinary main-group stars without flares treated the same way (at least 10 for each): Gaia DR4 velocities and positions per visit, public spectra (LAMOST, APOGEE, Keck), infrared excess (2MASS, WISE), place in the colour-brightness diagram, neighbours in deeper images, and the sky position of the flare light itself. A star counts as "companion shown" only when a sign is beyond what 1 in 100 ordinary stars show. Prediction if Test A's companions are the cause: at least 3 of the 10 show one. Position of flare light: offset above 4 sigma after the error is scaled so that flares of active, fast, unmarked stars scatter as expected.

## Test C. Does the flare rate follow the star's own activity?
Flares of a star's own spots must become rarer towards calm stars. Unmarked stars, rate against variability (R_var), power law fitted by likelihood, separately for not-fast and fast stars. If companions make the flares the slope is 0; for own flares it is positive. Reported: slope with 95% range, and the rate at the Sun's typical (0.07%) and highest (0.2%) R_var. Statement "follows the star's activity" needs a slope above 0 at 97.5%; "does not" needs the slope of fast active stars excluded.
Second telescope: TESS stars with Gaia's calcium activity index, same question.

## Test D. Flare length and completeness
1. Flares seen by Kepler in 1-minute data: real lengths, and what the half-hour light curve of the same star at the same moment shows: share of energy kept, share that passes our rule. Compared with the planted flares used in round 2. Test passed if the share passing agrees within 25% in the same range of signal.
2. Light that Kepler's cosmic-ray cleaner took out of real flares: from the pixel files.
The round 2 rate is corrected by the measured ratio, whatever its direction.

## Final number
Rate for unmarked slow rotators with measured periods of 20 d or more, and for all unmarked stars not known as fast, with corrections of D, and next to it the share expected from companions (A). No other headline is made from subsets chosen afterwards; anything found on the way is called "found afterwards".
