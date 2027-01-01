# Uniform ATLAS/ZTF check of every census pass (written 31 Dec 2026 ~21:00 UTC, before any of these asteroids is fetched or scored)

Why: outside review (Kimi round 2) noted that only Hakkaisan and Ops got the object-specific follow-up. This applies one fixed
survey-photometry test to every DET (score >= 8) asteroid in score_v2.txt: 16 with no catalogued moon (R < 1.4, incl. Hakkaisan, Ops, Moldavia),
9 known binaries (sensitivity), and 12 shape-vet impostors (R >= 1.4). The test is fixed below; nothing in it changes after results are seen.

Data: MPC observations (OBS80) from ATLAS (T05, T08, W68, M22, R17) and ZTF (I41), bands o,c,r,g, 2014 onward (same as ground/prep_obs.py).
Geometry: JPL Horizons daily r, delta, phase angle (geocentric), linearly interpolated. Time: UTC->TDB, minus light time.
Residuals: reduced mag m - 5 log10(r delta), linear phase-angle fit per station/band/apparition (>= 8 points), 3 passes of 3.5-sigma clipping
(same as ground/fold_obs.py).

Statistic E(P): fraction of residual variance explained by a fit with terms at P and P/2 (cos, sin each) plus a constant.
Observed: Emax = max E(P) over P in P_T*(1 +/- 0.015), P_T = the census pair period; frequency step 0.2 / baseline.
Null: 300 windows of the same relative width, centres log-uniform in [0.5, 2] P_T (fixed seed 0), rejecting centres within 4.5% of
P_T*{1/2, 1, 2} or of catalogue spin*{1/2, 1, 2}. p = (1 + #null >= Emax) / 301.
PASS: p <= 0.01. Reported also: best ground P and its offset from P_T; flag SPIN-NEAR if catalogue spin*{1/2,1,2} lies within 3% of P_T
(a pass there could be rotation, not a moon).
Expected false passes among the 28 non-known asteroids if none has a signal: about 0.3.
A pass means the survey photometry repeats at the TESS period. It does not by itself prove a moon.

## Result of the survey check (scored 31 Dec ~21:10 UTC)
Passes: 11 of 16 unexplained, 9 of 9 known binaries, 5 of 12 shape-vet impostors. So the survey check confirms that a TESS period is a real,
long-lived signal, but it does NOT separate moons from rotation-type signals. Table: results.txt.

## Second uniform test, written before running (31 Dec ~21:20 UTC): fast spin under the slow period
A small binary shows a fast primary spin (typically 2-4.5 h) as well as the slow orbital period; a slowly rotating single body does not.
For every asteroid that passed the survey check (25), in every census sector light curve on disk (lc/<num>_s*.npz):
load, clean, trim and detrend as blind.prep (no spin removal); find the deeper/other dip phases at P_T with esearch.pair_stat;
mask +/-0.08 in phase around both dips; run esearch.spin_fit free over 1.5-60 h on the rest.
FAST if at least two sectors give spins in 2.0-4.5 h that agree within 1% (or one is within 1% of twice/half the other).
Expected: known binaries FAST, impostors not.

## Result of the second test (31 Dec ~21:30 UTC), spin_results.json
FAST: Hakkaisan, Ops, Moldavia (unexplained); Mayall, Vrchlicky, Pogson (known); no impostor (0 of 5).
Sensitivity is low as written (3 of 9 known binaries): spin_fit often returns twice the spin (5.1-5.6 h, outside 2.0-4.5 h).
Not changed after the fact. Survey pass + FAST selects exactly 3 of 16 unexplained passes: Hakkaisan, Ops, and Moldavia (a prior suspected binary).
Caveat: this test was written after the spins of Hakkaisan and Ops were known, so it is uniform but not blind to them.

## Correction (1 Jan 2027, after outside review round 3)
The clock times written inline above (~21:00, ~21:20, ~21:30 UTC) were estimates and are wrong; the git commit times are the record:
rule 8bd95a1 20:54:28, survey result + second-test rule c0494ca 21:11:46, second-test result 0274961 21:12:54 UTC.
Review also showed the second test's filter order (band cut before the half/double check) drives its clean split; with harmonics
handled symmetrically it passes 7/9 known and 3/5 impostors. The test is therefore descriptive only.
