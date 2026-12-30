# Rules for the pulsar check
Written Dec 30, 2026, before any event file of either target was opened. Changes go in the log at the end, with the reason and what had been seen by then.

**Known beforehand:** the claimed values, given in the task (432 Hz: spin 431.70097 Hz, orbit 5655.35 s, a sin i 0.0741 light-seconds; 329 Hz: 329.0634 Hz, 9958.8 s, 0.2078 light-seconds), the file names, sizes and observing times. Hendrik's pages and code have not been opened. The search below does not use the claimed values.

## Data
- Claimed observations. 432 Hz: 95085-03-01-00, -01-01, -01-02, -02-00, -02-01. 329 Hz: 93064-01-01-00 to -06.
- **Never-claimed data on the 329 Hz source:** 93064-01-01-07, -08 and -10, from the next day. Opened last, as a prediction test.
- Science event files only, read by our own decoder from each file's own bit description. PCA absolute channels 5-37 (about 2-16 keV) for every main result. A "dwell" is a stretch without a gap above 100 s.
- X-ray bursts (1-s rate above mean + 8 sigma and 1.5 x the dwell median) are cut from 5 s before to 200 s after the start. Bursts are looked at separately.
- Arrival times go to the solar system barycenter: spacecraft position from the RXTE orbit file, Earth position from ERFA (good to microseconds), Sun's light bending included. Positions: SAX J1753.5-2349 at 17 53 31.896, -23 49 14.86 (Chandra, ATel 2540); SAX J1747.0-2853 at 17 47 02.60, -28 52 58.9 (Chandra).

## Blind search (step A)
- 50 to 2000 Hz. Each dwell is cut in 128-s pieces; each piece gives a Leahy power (noise mean 2) per frequency.
- Powers are summed along every smooth frequency track in the dwell: straight, curved and S-shaped drifts, with frequency derivative up to 6e-5 Hz/s. This assumes no orbital period.
- For each dwell and each 0.5-Hz window (step 0.25 Hz) the best track is turned into -log10 of its chance probability; the values of all dwells are added: W.
- **Trials** are counted by the data: about 7,800 windows are searched alike. An extreme-value curve is fitted to all windows except the best one, its neighbors and its harmonics.
- **Pass mark:** chance below 0.001 for the whole 50-2000 Hz search of that source.

## Orbit and spin (step B)
- Only at the window that step A picks. If step A picks nothing, step B is run once at the claimed window and labeled as a targeted test.
- Circular orbit, one spin frequency. Statistic: Leahy power of each dwell, coherent within the dwell, added over dwells. Chance level for D dwells: chi-square with 2D degrees of freedom.
- Orbital periods from 2,000 to 100,000 s, every phase, projected size from zero up to what 6e-5 Hz/s allows. Every other orbital period that comes within 25 of the best summed power is listed.
- **Prediction:** orbit and spin fitted on dwells 1, 3, 5, ... and used unchanged on dwells 2, 4, 6, ..., then the reverse. The prediction may move only inside the error box of the fit. The same box is placed at 1,000 unrelated frequencies on the same data; the chance of the real value comes from those.

## Controls, before the targets
- **Known pulsars, same code, blind:** (1) SAX J1808.4-3658, 1998, 401 Hz, 2.01-hour orbit, close to the claimed orbits; also with events thinned at random to a summed power near 700. (2) SWIFT J1749.4-2807, April 2010, 518 Hz, 8.82-hour orbit: same program, faintness and data mode as the 432 Hz source.
  Must be found by step A, with spin within 1e-4 Hz, orbital period within 0.5% and projected size within 2% of the published values.
- **No pulse expected:** XTE J1747-274 (93064-02), same program and mode as the 329 Hz source; and the targets' own events above 30 keV. Step A must stay below the pass mark.
- **Unrelated frequencies:** the other windows in every search.
- If a known pulsar is missed, the targets are not judged until the code is fixed.

## Is it RXTE itself?
1. **Size limit:** RXTE's own orbit is about 0.023 light-seconds in radius. An error in the spacecraft correction can fake at most that (missing) or twice that (reversed sign). Computed for the actual pointings.
2. **Free spacecraft term:** refit with the spacecraft correction multiplied by a free number k. A pulse from the sky gives k = 1; an on-board signal gives k = 0.
3. **Period:** RXTE's orbital period is measured from its orbit files. The fit is repeated with the orbit locked to it, and with no orbit at all.
4. **Plants at the real event times:** (a) a steady on-board signal, (b) a sky pulse without orbit, (c) sky pulses with several other orbits. Does the fit ever return the claimed orbit from (a) or (b)? How often is the true period of (c) recovered, given that every dwell falls on the same part of RXTE's orbit?
5. **Same frequency elsewhere:** other sources in the same mode and period, in spacecraft time and in barycentered time.
6. **Detectors and energies:** the pulse must appear at the same spin, orbit and phase in separate detectors and in 2-6 and 6-16 keV, and fade above 30 keV if it comes from the source.

## Verdicts, separately for the pulse and for the orbit
- **Pulse confirmed:** step A passes, or, if step A does not pick it, the targeted test has chance below 1e-6 after counting every trial; and both predictions have chance below 1e-4; and two separate detector groups each show it (chance below 1e-3 at fixed values); and tests 1, 2, 4, 5 do not point to the instrument.
- **Orbit confirmed:** the pulse is confirmed, no other orbital period lies within 25 in summed power, and k = 1 within 3 errors with k = 0 excluded.
- **Not confirmed:** the claimed pulse is absent (chance above 0.001 at the claimed values) and at least 90% of planted pulses of the claimed strength are recovered.
- **Instrument or spacecraft effect:** present, but k = 0 fits as well or better, or the same signal shows in other sources, or it sits in one detector only.
- **Can't tell:** anything else.
- **Whose pulse:** RXTE does not image; its field is about 1 degree. Verdicts are about the field, and neighbors are listed.

## Afterwards
Only after these numbers are saved: Hendrik's pages and code, then literature, telegrams, GitHub and Skydex.

## Change log
- Dec 30, 12:54 PM ET, only controls opened: the burst cut fired on ordinary flicker (61 "bursts" in SAX J1808.4-3658, none real). Now a burst needs a 5-second average above 1.5 x the median of the surrounding 200 s and 8 sigma. The cut around it is unchanged.
- Dec 30, 12:56 PM ET, only controls opened: SWIFT J1749.4-2807 was found at twice its spin frequency, where the drift limit of step B (6e-5 Hz/s) cuts off its known orbit and the fit returns a wrong one. When a signal has a half-frequency partner, step B is fitted at the half frequency, or at the double with twice the drift limit.
- Dec 30, 1:01 PM ET: **controls passed** (tables/stepA_*.json, orbit_*.json). SWIFT J1749.4-2807 and SAX J1808.4-3658 (5 dwells over 4 days, 5% of its events) found blind with the right orbit. XTE J1747-274 stays below the pass mark in both bands. The targets are opened now, with the rules above.
- Dec 30, 1:04 PM ET: blind searches done, no orbit fitted yet. Both sources pass: best window 431.5 Hz (score 56.9, pass mark 47.3) and 329.0 Hz (253.1, pass mark 99.0). Rules unchanged.
- Dec 30, 1:13 PM ET, after seeing the fits and the first prediction runs of the 432 Hz source: fitting the three strong dwells predicts the two weak ones (power 88 for 2 dwells, chance 10^-17). The reverse, from the two weak dwells (tables/predict_t432_first.json), **failed**: 28 for 3 dwells, chance 0.03.
  The fit had missed its own best solution: it stopped at power 82.5, while the all-data orbit gives 88.1 on those two dwells. The reverse test is repeated with 300 starting periods in place of 32; every solution within 25 still counts as a trial. **Chosen after seeing the data.**
  Added as extra tests, also after seeing the blind search: the power at exactly twice the spin frequency with the orbit fixed from the spin frequency alone; and leaving out one dwell at a time.
- Dec 30, 1:29 PM ET: with 300 starting periods the reverse test on the 432 Hz source **still fails** (23 for 3 dwells, chance 0.2) and the fit still stops below 88.1, so the starting points are too few for two weak dwells. **By the rule as first written, the 432 Hz source misses one of its two prediction tests.** Third try, also chosen after the fact: six orbital-phase sectors, 150 starting periods each. If that finds the 88.1 solution, all solutions within 25 count as trials.
  Leaving out one dwell at a time works for all five dwells.
- Dec 30, 1:39 PM ET: the denser search finds the right orbit from the two weak dwells alone (5655.3 s, power 91.7) and predicts the three strong ones (power 435, chance 10^-50). First and second tries stay in tables/ (predict_t432_first.json, predict_t432_even.json).
- Test 2 (free spacecraft term) was redone with a full orbit search at each value of k, because the quick version got stuck in side peaks for the 432 Hz source (checks_t432.json, k_profile). Use spacecraft_factor_t432.jsonl.
- Planted signals: 16 of the planned set were run. The two with a 2,500-s orbit drift faster than the search limit and were missed, as they should be.
- Added after our numbers were frozen (1:53 PM ET): sky position test, burst oscillations, share of the orbit observed.
- After our numbers were frozen: Hendrik's page says that a full search finds the 329 Hz pulse on every observed day from 6 to 15 October 2007. So observations -07, -08 and -10 were new to our fit, but not "never claimed" as written above.
