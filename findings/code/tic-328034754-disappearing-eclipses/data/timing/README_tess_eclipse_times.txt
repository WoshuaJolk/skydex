TIC 328034754 (Gaia DR3/DR4 2197919242798692736): TESS eclipse mid-times
Prepared by Sean League, Dec 8 2026.

Data: TESS FFI cutouts (TESScut), sectors 56, 57, 76, 83, 84, with photometry on TIC 328034754.
Blending with the 14" neighbour TIC 328034764 was corrected
(neighbour flux = 0.143 of the bright star's, range 0.135-0.157).
Time system: BJD_TDB (TESS BTJD + 2457000).

Two independent mid-time methods for each eclipse:
 1. Template fit (bjd_tdb_mid). Our fitted eclipse-model shape for that sector is shifted in time,
    with depth and a local baseline trend fitted at the same time. The error is from delta-chi2 = 1,
    with the photometric errors inflated for correlated noise.
 2. Kwee-van Woerden (bjd_tdb_mid_kvw). This uses the light curve's symmetry and needs no model.
    Its formal errors are smaller and likely underestimated.

Columns:
  n, tess_sector, family (A/B), cycle (E for that family's ephemeris)
  bjd_tdb_mid, err_min, o_minus_c_min             template method
  bjd_tdb_mid_kvw, err_kvw_min, o_minus_c_kvw_min  Kwee-van Woerden
  aperture_spread_min   max minus min template mid-time across 5 photometry variants
                        (apertures r=1.0, 1.5, 3.0 px, PRF-weighted sum, r=1.5 with a narrower window)
  in_eclipse_coverage   fraction of expected cadences within +/-6 h of mid-eclipse

Linear ephemerides (BJD_TDB), fitted to these times; O-C is in minutes against them:
  Family A: T0 = 2459826.13671, P = 9.710199 d
  Family B: T0 = 2459830.60031, P = 9.711649 d

Notes:
  - The scatter about these ephemerides is about 21 min RMS, far larger than the formal errors.
  - Row 26 (family B, cycle 80, BJD_TDB 2460607.5916, 2024 Oct 24 about 02:12 UTC) is +85 min late
    by both methods (+85.4 template, +85.1 KvW), in every photometry variant (spread 2.7 min),
    with full coverage. Its cause is not yet explained.
  - TESS sectors 16/17 (2019) show no eclipses.
