# Held-out test, written before any of these sectors was downloaded (31 Dec 2026)

None of the sectors below has been photometered. `ls ../lc` before this commit holds only
10400 s39/s59/s96, 2736 s43/s81, 2419 s34/s71. These sectors were found by re-running the coverage
step with V<18 instead of V<16.5, so they are fainter than anything the census used.

Pipeline: unchanged census code (s3phot.py -> blind.prep -> rep.targeted, frozen commit 43873d7).
Score: targeted jackknife score Sjk in a +/-1.5% window around the stated period.
Pass bar for each sector: Sjk >= 4 (the census's replication threshold). Its false-alarm rate on
other asteroids' light curves at the same periods is measured in fa.json (run in parallel, on
data already in hand, not on these sectors).
A sector the cleaning step calls noisy/thin, or shorter than 4 orbits, counts as UNTESTABLE, not a fail.

## A. (2736) Ops, sector 42 (2021, V~16.9): timing test
Ephemeris from sector 43 alone: deeper dip T0 = BTJD 2493.0877 +/- 0.11 h, P = 18.787 +/- 0.005 h.
Predicted deeper-dip times in s42 (BTJD), 1-sigma 0.23-0.32 h:
2445.337 2446.120 2446.903 2447.686 2448.469 2449.251 2450.034 2450.817 2451.600 2452.383 2453.165
2453.948 2454.731 2455.514 2456.296 2457.079 2457.862 2458.645 2459.428 2460.210 2460.993 2461.776
2462.559 2463.342 2464.124 2464.907 2465.690 2466.473 2467.256 2468.038 2468.821 2469.604 2470.387
2471.170 2471.952 2472.735  (secondary dips half a period later)
PASS = Sjk >= 4 AND, folded at 18.787 h, the deeper dip falls within 1.0 h of the predicted phase
(either dip within 1.0 h if the two depths differ by less than their errors).

## B. (2736) Ops, sector 62 (2023, V~16.6): period test. PASS = Sjk >= 4 at 18.787 h +/- 1.5%.
## C. (10400) Hakkaisan, sector 22 (2020, V~17.0): period test. PASS = Sjk >= 4 at 29.67 h +/- 1.5%.
## D. (10400) Hakkaisan, sector 92 (2025, V~17.6): period test, expected UNTESTABLE (too faint).
## E. (2419) Moldavia (candidate tier), sectors 70 and 91: period test at 20.56 h +/- 1.5%.

All results get reported, pass or fail. No re-tuning of the pipeline after seeing them.
