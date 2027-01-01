# Blind TESS moon census rule (frozen 2026-12-31 before scoring any census light curve)
- Light curves: s3phot.py (unchanged), cleaning as test_lc.py (unchanged).
- Per sector: blind.py scans 6 h .. min(150 h, baseline/4), skipping 0.25..4 x spin harmonics (+/-3%); keeps top 5 peaks with jackknife Sjk.
- Replication (rep.py): for sector A peaks with Sjk>=4.0, targeted search in a sector B of the same asteroid from a different season (sector numbers differ by >=10) within +/-1.5% of P_A. Score = min(Sjk_A, Sjk_B).
- DETECTION: score >= 5.0. CANDIDATE (needs more data): 4.0 <= score < 5.0.
- Calibration (cal_rep.py, b_cal.jsonl): control season-pairs 0/304 at >=5 (max 4.83: 4673 at 21.4 h; 805 at 47 h 4.31);
  mismatched control pairs 0/1498 at >=5; known binaries 5/46 pairs (5319, 3669, 1803, 2037) at >=5 at their orbit; 5549 scores 4.5 (candidate tier).
- Every detection is then vetted by hand (pixels, apertures, timing) before any claim.

## Vet step added 31 Dec after the first rotation impostor (post hoc, stated as such)
- (9297) Marchuk passed at 14.67 h, but its fold is a smooth rotation light curve: the catalogue spin (18.09 h) is wrong.
- Shape test vet/shape.py: R = spread of the fold outside the dips / dip depth. Known binaries recovered so far: min R over sectors 0.43-0.87.
  Marchuk 2.8/3.0, Petropolitana 1.4/3.7. A pass with min R >= 1.3 is called a rotation impostor.

## v2 correction, 31 Dec 2026 ~19:30 UTC (written BEFORE any v2 score was computed for controls or census)
An outside review (Kimi) found that esearch.pair_stat returned the LEFT EDGE of the best dip window while
jackknife() and vet/shape.py read it as the CENTRE, so every Sjk and R was evaluated on boxes shifted early by
half a window (0.75-1.2 h). v2 returns the centre; nothing else in the rule changes. Because Sjk now measures
the right boxes, the v1 thresholds no longer carry their calibration, so v2 re-derives them from controls only:
1. Recompute top-5 peak Sjk (centred) for every control and census sector (stored P and window kept; centre = left edge + width/2).
2. Run cal_rep (control season pairs s3d+s3s, 1,500 mismatched control pairs, known binaries s3k) with v2.
3. DETECTION threshold T = the smallest multiple of 0.5, at least 5.0, at which 0 control season pairs AND
   at most 1 mismatched pair reach T. The replication gate (sector-A Sjk) and the CANDIDATE floor become T-1.
4. Shape vet (still post hoc, stated): R recomputed on centred windows; impostor if R >= 2 x the largest R of
   any known binary that passes v2 at T (computed from known binaries only, before looking at unknown passes).
5. Only then score the census with T and report everything, including objects that drop out.
Held-out sectors (held/) are re-scored with v2 too and reported next to the v1 numbers.
Amendment, 31 Dec ~19:25 UTC, still before any v2 census pair score or control threshold was computed
(prompted by the outside review's second pass):
6. Shape vet uses the MAX of R over both sectors of the pair (v1 used the min), threshold as in step 4.
7. Harmonic check: if a passing pair's period is within 2% of 2x or 3x another passing period of the same
   asteroid, the shorter period is reported (pair_stat only requires dips half a period apart, so 2P can pass).

## v2 calibration result (controls only, 31 Dec ~19:40 UTC, before census v2 scoring)
Control season pairs (dev 112 + sealed 192): max 7.86; 0 at >=8.0. Mismatched control pairs: 1 of 1,498 at >=7.5..9.0, 0 at >=9.5.
=> DETECTION threshold T = 8.0; CANDIDATE 7.0-8.0. Known binaries: 9 of 46 pairs at >=8 (v1: 5 of 46 at >=5).
