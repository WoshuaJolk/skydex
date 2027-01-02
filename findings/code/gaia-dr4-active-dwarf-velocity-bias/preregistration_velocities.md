# Part B: do Gaia DR4 velocity errors hold for active and young cool dwarfs?
Written after the traceback run (null; its one surviving candidate had a 2.8 km/s quoted error but 235 km/s epoch scatter) and before any Gaia-APOGEE comparison.
DR4 errors are calibrated on APOGEE DR17 for the survey as a whole (arXiv 2612.06191). Kounkel et al. 2022 found DR3 velocities of young stars unreliable. Not tested for DR4, as far as we found.

- **Samples.** The ACTIVE, CONTROL and YOUNG samples of Part A, unchanged (quoted RV error <= 3 km/s), groups kept.
- **Truth.** APOGEE DR17 `apogeeStar`, same Gaia source id, nvisits >= 2, vscatter <= 1 km/s (removes binaries APOGEE can see), snr >= 20, no BAD_PIXELS/VERY_BRIGHT_NEIGHBOR/LOW_SNR starflag. Best-S/N row per star.
- **Measure.** z = (RV_Gaia - RV_APOGEE - c) / sqrt(err_Gaia^2 + err_APOGEE^2 + 0.1^2); c = median difference of CONTROL. Error inflation f = 1.4826 x MAD(z). Outliers: |z| > 5 and |dRV| > 10 km/s.
- **Matching.** Each ACTIVE or YOUNG star is compared with its 5 nearest CONTROL stars in (G/0.3 mag, Teff/150 K), within distance 1.
- **Split.** Explore on stars with even floor(source_id / 2^35); confirm on odd. Only the confirm half is quoted as the test. Claim if the ratio f(ACTIVE)/f(matched CONTROL) has a bootstrap 99% lower bound > 1 in the confirm half. Same for the outlier fraction difference.
- **Null control.** CONTROL split at random into two: ratio must be consistent with 1. Also shuffle activity labels inside matched sets.
- **Other explanation to test.** Binaries: repeat with vscatter <= 0.3 and nvisits >= 3, and RUWE < 1.1.
- **Practical output.** Which DR4 column removes the bad velocities (rv_chisq_pvalue, rv_mad, rv_expected_sig_to_noise), tuned on the explore half, tested on the confirm half.

## Addendum: velocity offset (written after the explore half, before opening the confirm half or the cluster test)
Explore half: error inflation is small (ratio 1.22, 1.0 with strict binary cuts), contrary to expectation. Not predicted in advance: a blueshift of Gaia against APOGEE, -0.93 +- 0.18 km/s (ACTIVE) and -1.64 +- 0.34 (YOUNG) relative to matched inactive stars, growing with activity.
- **Confirm-half prediction (primary).** ACTIVE shift < 0 with its bootstrap 99% interval below 0. Supporting: YOUNG shift < 0; Spearman(dRV, activity) < 0 at p < 0.01; control-control shift within 3 sigma of 0.
- **Cluster test (`code/cltest.py`, whole sample, not looked at).** Members of Hunt & Reffert clusters (d <= 600 pc, N >= 50, CST >= 5, any age): within 15 pc of the centre and 2 km/s of its tangential motion, RV not used. Residual = RV minus the cluster space motion projected on the star. Statistic: median residual of active minus inactive members of the same cluster, pooled, bootstrap over clusters. Prediction: Gaia < 0 at 99%. If APOGEE shows no such offset for the same kind of split, the bias is Gaia's. If both or only APOGEE show it, say so.

## Results so far and deviation (after the confirm half)
Confirm half: ACTIVE -0.91 +- 0.13 km/s, YOUNG -1.68 +- 0.30, Spearman p = 5e-5, control -0.01 +- 0.07: prediction met.
Cluster test v1 uninformative (3 clusters, 10 active stars; Gaia +0.65 +- 1.51) because CONTROL covers only a small random part of the sky. v2 (`code/cltest2.py`) downloads every cool dwarf near the 40 clusters with the most RV members (d <= 600 pc, N >= 100), same quality cuts, active >= 0.05 and inactive < 0.03 unchanged, and adds: each active star compared with inactive members within 400 K. Same prediction and statistic.
Cluster test v2: Gaia 0.02 +- 0.64 km/s (14 clusters, 66 active stars), too imprecise to confirm or exclude the shift; APOGEE has 2 clusters only. It does not say which survey is off.

## Third survey (written before downloading any GALAH velocity)
GALAH DR4 (`rv_comp_1`; flag_sp = 0, flag_red = 0, e_rv_comp_1 < 1 km/s), same samples, matching and statistic, all stars. Prediction if Gaia is off: Gaia - GALAH shift of ACTIVE < 0 at 99%. If APOGEE is off: Gaia - GALAH consistent with 0 and excludes -0.9. Otherwise: undetermined. Where stars are in both, GALAH - APOGEE is reported.
Third survey result: Gaia - GALAH shift of ACTIVE -0.72 +- 0.13: prediction "Gaia is off" met. GALAH - APOGEE for 102 shared active stars -0.05 +- 0.07.

## Reverse-causation check (written before running)
Gaia's activity index is measured after aligning the spectrum with Gaia's own velocity, so a wrong velocity could fake activity. Test: choose active dwarfs by GALAH H-alpha only (res_h_alpha in the top 3% of dwarfs of the same Teff within 200 K; inactive = 20th-60th percentile), no Gaia activity used. Prediction if real: (Gaia - GALAH) shift < 0 at 99%, for DR3 velocities in the GALAH table and for DR4 velocities fetched for the same stars.
H-alpha check, first run: prediction NOT met (+0.10 +- 0.03, DR4). Diagnosis: the selection had the wrong sign. res_h_alpha is LOW for active stars (line filled in); Gaia-active stars sit at its 1st percentile, and only 1.3% of the "top 3%" have activityindex >= 0.05.
Corrected run (after seeing DR3 bottom-3% = -0.23 +- 0.06, so not blind for DR3; DR4 not yet seen): bottom 3%, 1% and 0.5% of res_h_alpha, DR4. Same prediction. Also the subset with Gaia activityindex < 0.05, which Gaia itself does not call active.
