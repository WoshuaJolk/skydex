# How common are heavy dark companions around ordinary small stars?
Written 2026-12-29 before any sample star was selected or downloaded for this study.
Known beforehand: hunts h5-h7 and h11 covered parts of this sample (their passing stars are in faint/CRITERIA.md), so the numerator is not blind.
The rules, the sample edges and the injection plan are fixed here before the full count, the efficiency or the published stars in the sample are known.

Parent: gaiadr4.gaia_source, G 13-16, parallax 1-15 mas, G+5log10(plx/100) between 5 and 8.5 (no extinction correction, same for every step). Estimate from 1% of the table: 9.4 million stars.
Candidates: parent + ruwe>1.4, ipd_frac_multi_peak<=2, ipd_gof_harmonic_amplitude<0.3, astrometric_excess_noise>0.3*parallax. ALL of them, published orbits included. About 6,800.
Tests: s12 (rchi2<3, dBIC>20, margin>1.05), P>1 yr, 2-sigma P range above 1 yr, scan test, splits and jackknife all > 1.05 (the hunt's fast.py, unchanged).
  P 0.9-1.1 yr excluded. No Gaia neighbour within 2". Pair rule: margin >= 1.15 with M1 x 0.75, 0.85, 1, 1.15 (computed from the 3-sigma mass function; same for simulated stars).
Classes of passing star: HEAVY = best-fit dark mass >= 1.4 and 3-sigma floor >= 1.0 Msun. WD = everything else that passes.
Efficiency: orbits added to the REAL epoch data of random parent stars with ruwe < 1.4 (real noise, real cadence), dark companion, isotropic, P log-uniform 1.1-10 yr, e uniform 0-0.95.
  Masses: NS 1.4-2.5, BH 2.5-20 (log-uniform), WD 0.5-1.3 (uniform). ruwe and excess noise of a simulated star are computed from its single-star fit after calibrating both on real stars.
  Loss from the two ipd cuts and from neighbours = the fraction of parent stars failing them.
Result: rate = N(HEAVY) / (parent count x efficiency), Poisson 95% interval, minus the leak of WD companions into HEAVY measured with the WD injections and the WD rate.
  Quoted for NS-like and BH-like efficiency, for uniform e and for e < 0.5 and > 0.5 separately. If N(HEAVY) = 0, an upper limit.
Eccentricity question: are passing stars more eccentric than recovered injections drawn from uniform e? KS test, HEAVY and WD separately, two-sided, alpha 0.025 each. Best-fit e in both.
Reported whatever comes out, including "too few to tell". Later changes go below with reasons.
Limits: photometric host masses; HEAVY includes unconfirmed candidates, so the rate is an upper-side estimate unless follow-up confirms them; two white dwarfs count as one dark companion.

Amendment 1 (2026-12-29 00:36 UTC, before any epoch data of candidates): parent count comes from random_index 0-19,999,999 of 2,000,033,276 rows: 94,109 stars, i.e. 9.411 million +- 0.3%. The exact count kept timing out and would change nothing. ipd-cut and quiet fractions come from the 2,947-star random parent sample.

Amendment 2 (2026-12-29 04:10 UTC, AFTER the first count: 7,966 candidates, 6 passes, 0 HEAVY). Two errors found by checking published neutron-star candidates against the sample:
(a) DR4 leaves ruwe and excess noise blank for 280 of 2,947 random parents; 153 of those have a published two-body orbit. "ruwe>1.4" therefore silently excluded solved binaries, against the
    protocol ("published orbits included"). The first count of zero is NOT a result. Added: parents with blank ruwe, the same ipd cuts, and a two-body row (any table, astrometric type) with P 1-12 yr and
    mass function (semi_major_axis/parallax)^3/P^2 > 0.35 (a 1.4 Msun companion gives >= 0.48 for every host here). They go through the same blind fits and tests; the catalogue orbit is only used to choose them.
    This addition is complete for HEAVY only, so the WD class and its eccentricity test cannot be done with it. Not covered: blank stars with no row (39 of 280; 2 of the 21 measurable ones pass the wobble cuts).
(b) our reduced chi is per transit (~9 CCDs), so simulated ruwe was ~3x too high. Corrected: ruwe_sim = sqrt(1 + (u^2-1)/10.4), k from 7,892 real candidates (predicted/true 0.76-1.23, 90%). Applied to finished injections as an extra cut.
Injections stop at ~300 per class instead of 1,000 (2-3 min each); the statistical error on the efficiency is then ~3 points, far below the Poisson error of the count.

Amendment 3 (2026-12-29 05:15 UTC, after seeing 18 HEAVY stars from the first 73 of 137 finished solved binaries, and 2 published papers; BEFORE the other 64 finish).
Already published: the rate (arXiv:2610.00454, DR3, 27 stars, P 100-1600 d, about 1 in 50,000 solar-type stars) and the high eccentricities (same paper; GAMS, arXiv:2612.15890). Neither is claimed as new here.
Open, by that paper's own statement: the period distribution beyond ~1600 d. That becomes the main question:
  Q: for HEAVY companions, does the number per unit period keep falling as P^alpha beyond 1600 d (4.38 yr)?
  Method: observed HEAVY stars with fitted P 1.1-10 yr; expected counts from injected NS (1.4-2.5) recovered by the full pipeline, reweighted from log-uniform to P^alpha, and to the paper's eccentricity model (Beta, mean 0.54, kappa 4.8).
    Fit alpha over 1.1-10 yr by unbinned/binned likelihood on fitted period. Compare the observed fraction with fitted P > 4.38 yr to the fraction expected for alpha = -0.75 (their value), and for a broken law with slope beta above 4.38 yr.
  A claim needs: 95% interval of alpha (or beta) excluding -0.75; the same sign with e < 0.7 only, with uniform e, with the mass cut moved to 1.3 and 1.5, with G < 15, d < 500 pc, and with the 18 already-seen stars removed.
  If it fails any of these it is reported as inconclusive. More NS injections will be run first (target ~600) because efficiency at 7-10 yr is the weak point (24% from few stars).
Main risk: solved binaries enter only if DR4 published an orbit with P < 12 yr; heavy companions with P 5-10 yr that DR4 left without any row are missed, which would make the true long-period number larger, not smaller.

Result so far (2026-12-29, 303 NS injections; 400 more running): 28 HEAVY, P 1.1-10 yr. Rate 5.7 per million (3.8-8.2) if NS-like. alpha = 1.00 (0.25 to 1.80); 17 stars beyond 4.38 yr against 8.6 expected for alpha = -0.75 (p = 0.0009).
But without the 73 stars seen first (10 left) alpha = 0.0 (-1.15 to 1.25), which includes -0.75, so the rule of Amendment 3 is NOT met: INCONCLUSIVE.
Also noted: the 7,966 unsolved candidates gave 0 HEAVY; all 28 come from stars with a DR4 orbit.

Amendment 4: independent sample (written before any star of it was selected). Same as the solved-binary branch (G 13-16, parallax 1-15 mas, two-body row with P 1-12 yr, mass function > 0.35, same tests, HEAVY class),
  but G+5log10(plx/100) from 4 up to 5 (hosts ~0.98-1.2 Msun): no star in common. Blank or numeric ruwe both allowed. New random parents in that range, 300 NS injections of their own.
  ONE test: observed number with fitted P > 4.38 yr against the number expected for alpha = -0.75 with the paper's eccentricities, one-sided binomial. Confirmed if p < 0.025 AND the 95% interval of alpha excludes -0.75. Otherwise not confirmed.
  Known beforehand: some published DR3 candidates (P < 4 yr) are in this range; no DR4 period in it has been looked at.

Update (2026-12-29 06:25 UTC): first sample with 699 NS injections: 17 beyond 4.38 yr vs 8.1 expected, alpha 1.00 (0.25 to 1.85). Without the first 73 stars: alpha 0.05 (-1.10 to 1.30). Still INCONCLUSIVE under Amendment 3.
Amendment 4b (before any star of sample B was seen): the random_index query for B parents cannot run (AIP down, ESA times out). Parents are instead ALL matching stars in 400 random HEALPix level-10 cells (seed 4), which gives every star equal probability.

## Result of Amendment 4 (2026-12-29, script committed as 91a25c7 before the periods were looked at)
NOT CONFIRMED. 15 HEAVY in sample B; 5 beyond 4.38 yr against 5.4 expected for alpha = -0.75 (p = 0.68). alpha = -0.65 (-1.55 to 0.25), in line with the published -0.75.
Limit: efficiency from 300 injections on 74 quiet host stars (94 recovered). No claim about an excess of long-period companions is made from sample A.
