# Files

Run `check_numbers.py` for the numbers of the entry (under a minute) and `make_figure.py` for the figure. Both read the tables below and share `shares.py`. Not rebuilt from the tables: p = 0.005 for the north and 2e-8 for the south, which need a fitted model of the strip; the numbers under "The hydrogen type matters", which need the full catalogues; and the periods and the counts of pulsating and quiet stars from Vincent et al. (2020), read from tables 3 and 4 of their VizieR catalogue (J/AJ/160/252).

- `strip_stars_1.csv`, `strip_stars_2.csv`: 6,400 white dwarfs of 0.45 to 1.30 solar masses in or near the pulsation range: 10,000-13,600 K, or 10,000-13,200 K by the DESI spectrum
- `comparison_stars_1.csv`, `_2`, `_3`: 7,171 white dwarfs of the two mass groups that are too cool (7,500-9,600 K) or too hot (13,800-20,000 K) to pulsate
- `planted_stars.csv`: control. Real light curves of 4,780 comparison stars, with artificial pulsation added inside a made-up strip that is the same at every mass
- `published_stars.csv`: 33 pulsators measured by Guidry et al. (2021) and 64 stars that Vincent et al. (2020) did not see vary
- `later_check_strip.csv`, `later_check_outside.csv`: a fourth analysis, written later with other data cuts, for the two mass groups in the pulsation range (3,599 stars) and outside it (6,610)
- `field_test.csv`: search for hidden magnetic fields in 292 DESI spectra (see below)
- `method1/`, `method2/`, `method3/`, `later_check/`: the analysis code as it was run. It needs the Gaia files and our folder layout (`DATA/`), so it documents the methods and does not run from here

Columns
- `g`: Gaia G magnitude; `teff`, `mass`, `mass_err`: temperature (K), mass and its error (solar masses) for a hydrogen atmosphere, from Gentile Fusillo et al. (2021)
- `excess1`, `excess2`, `excess3`: strength of the variation in mmag rms after taking off the measurement noise, methods 1 to 3 (1 mmag = 0.001 magnitude, about 0.1%). Negative: the scatter is below the usual noise. Empty: not in the sample of that method
- `score1`, `score2`: how far the scatter is above the noise, in units of its usual spread
- `desi_type`, `desi_teff`, `desi_mass`: type, temperature and mass from the DESI spectrum (Kilic et al. 2026)
- `vincent_teff`, `vincent_mass`: temperature and mass from Gaia's low-resolution spectra (Vincent et al. 2024)
- `north`: 1 north, 0 south of the plane of the Milky Way
- `ztf_excess`, `ztf_score`: the same measurement in green ZTF light curves
- `later_check_*.csv`: `distance` in parsecs (1000 / parallax); `p_hydrogen`: probability of a hydrogen type (Vincent et al. 2024); `pairs`: pairs of looks used; `strength`: most likely extra scatter in mmag rms; `gain`: natural logarithm of how much better that fits than no extra scatter
- `strip_place` (`field_test.csv`): 0 at the cool edge of the strip, 1 at the hot edge; `ln_field`: natural logarithm of how much better the H-alpha core fits with a field of 50-1,000 kG than without (averaged over that range)

# Method

**Variation.** Gaia usually sees a star two or more times within a visit, 107 minutes or a few hours apart. White dwarfs pulsate in minutes, so each look catches a random moment of the pulsation, and the differences between looks measure its strength. A star counts as strongly varying at 12 mmag rms or more.

| | Method 1 | Method 2 | Method 3 |
| --- | --- | --- | --- |
| Scatter | mean square of the differences, largest 10% dropped | median difference, each look used once | mean square, largest one dropped |
| Noise | comparison stars of the same brightness, scaled with Gaia's quoted errors | median of the 150 comparison stars nearest in brightness | smooth curve through the comparison stars |
| Also required | score above 3 | score above 2.5 | nothing |
| Written | first | by a second agent who knew the first result and tried to break it | by a third agent who was not told the result |

The three use the same Gaia measurements, the same catalogue for temperature and mass, the same limit of 12 mmag, the same temperature range and the same two mass groups, so they check the computation and not the data or these choices. Method 2 also took over the light-curve files and the star selection of method 1. The third agent was not told the result, but its plan names "the difference goes away" as the outcome that would end the idea, so it knew that a difference was being tested.

**Later check (fourth analysis, 2026-12-27).** A fourth agent, who knew the results, started again from the raw Gaia records with code that shares nothing with methods 1 to 3. Only looks with at least 6 of 9 detectors and no warning flag count, each look is used once, and at least 10 pairs are needed. The strength is the extra Gaussian scatter that makes the differences most likely, with 3% of wild points allowed; the noise is scaled on white dwarfs of 14,500 to 24,000 K. Strong means 12 mmag or more and `gain` above 4.5. The masses, temperatures and hydrogen types are the same as before, so this too checks the computation and the cuts, not the catalogues.

**Sample.** White dwarf probability at least 0.75 in Gentile Fusillo et al. (2021), G < 18.5, at least 12 pairs of looks (method 2: at least 6), and probability of a hydrogen type at least 0.9 from Gaia's low-resolution spectra (Vincent et al. 2024). Methods 1 and 2 also accept stars listed as plain DA in the Montreal White Dwarf Database, leave out stars listed there or by DESI with another type or as magnetic, and ask for a good Gaia position fit (RUWE < 1.4). About 1% of the stars changed their Gaia number between DR3 and DR4; only method 3 includes them.

**Share.** Stars are counted in eight bins of 400 K from 10,000 to 13,200 K. The shares of the eight bins are averaged, so the number of stars per bin does not matter. The range is wider than the strip itself, which is why the average is 18% although more than half of the normal-mass stars near 11,400 K vary strongly. The share among comparison stars of the same mass is then subtracted. Ranges come from redrawing the stars at random, so they hold counting noise and nothing else.

# Numbers behind the entry

- **Later check.** All 0.45 (95% 0.34-0.58), G < 18 0.32 (0.17-0.47), G 18 to 18.5 0.59 (0.41-0.80), DESI type DA 0.47 (0.22-0.75), within 150 parsecs 0.28 (0.14-0.42), within 100 parsecs 0.12 (-0.07-0.36; 9 massive stars), mass error below 0.04 solar masses 0.25 (0.07-0.47), hydrogen probability above 0.5 or above 0.99 instead of 0.9 0.44 and 0.48, 35 or more pairs 0.35, fewer 0.50. Subtraction from the hot side only 0.53, from the cool side only 0.25. With a limit of 8 mmag 0.46, with 20 mmag 0.44.
- **The hydrogen type matters.** Of the catalogue stars with 0.70-0.95 solar masses, G < 18.5 and 10,000-13,200 K, only 45% have a hydrogen probability of 0.9 or more, against 87% at 0.55-0.65: masses worked out for hydrogen come out too high for helium atmospheres. Without the hydrogen cut the ratio would be 0.19, a wrong number.
- **Periods.** In Vincent et al. (2020) the main periods have a median of 521 s at 0.70-0.95 solar masses (9 stars) and 728 s at 0.55-0.65 (22 stars). One Gaia look lasts about 40 s, which weakens a pulsation of 521 s by 1%, of 200 s by 6% and of 100 s by 24%. Shorter periods therefore do not explain the drop.

- **Without the subtraction** the ratios are 0.54, 0.61 and 0.54.
- **What is subtracted matters.** Cool massive stars (7,500-9,600 K) vary strongly in 4.5 to 6.0% of cases, hot ones (13,800-20,000 K) in 0.9 to 1.6%. We did not look into the reason. With both sides together (2.0-2.5%) the ratios are 0.44, 0.50 and 0.44, with the hot side alone 0.49, 0.55 and 0.52, with the cool side alone 0.30, 0.38 and 0.22. At G < 18 the hot side alone gives 0.36, 0.37 and 0.37 (fourth analysis 0.41), the cool side alone 0.08, 0.09 and 0.02 (0.06), so the ratio of 0.27-0.32 for bright stars depends strongly on this choice. Right next to the strip the massive stars are mostly quiet: 2, 6 and 3 of about 209 at 10,000-10,800 K, and 1 of about 90 at 13,200-13,600 K. This favours the smaller subtraction, and so the higher ratios.
- **The limit matters.** Ratios for methods 1, 2 and 3:

| Limit (mmag rms) | Method 1 | Method 2 | Method 3 | Massive stars above it |
| --- | --- | --- | --- | --- |
| 8 | 0.47 | 0.47 | 0.53 | 113 to 154 |
| 10 | 0.49 | 0.48 | 0.45 | 101 to 108 |
| 12 | 0.44 | 0.50 | 0.44 | 83 to 97 |
| 15 | 0.43 | 0.46 | 0.43 | 69 to 80 |
| 20 | 0.34 | 0.39 | 0.41 | 41 to 52 |
| 30 | 0.24 | 0.35 | 0.27 | 14 to 20 |

- **Only stars with a DESI spectrum of type DA**, catalogue temperatures and masses: 20 of 159 massive against 118 of 621 normal stars, ratio 0.62 (95% 0.34-0.97) with method 1, 0.56 (0.27-0.91) with method 2, 0.61 (0.31-0.95) with method 3. This agrees with the full sample, but alone it is only about 2 sigma from no difference.
- **DESI's own temperatures and masses** (fits to the spectra): 0.56 and 0.59. These masses are about 0.04 solar masses higher (median), and 116 of the 268 stars that DESI puts at 0.70-0.95 have a catalogue mass below 0.65, so this test compares partly different stars. By DESI mass the share is 18-19% at 0.65-0.70, still 17-19% at 0.70-0.75 (21 or 23 of 148 stars) and 9% at 0.75-0.80 (5 of 59). In the catalogue it falls already at 0.70, to 11-12%.
- **Temperatures and masses of Vincent et al. (2024):** 0.43, 0.49 and 0.42. They also rest on Gaia data, so they are not independent.
- **Above 0.95 solar masses** 15, 16 and 15 of about 150 stars vary strongly, on average 10 to 11% before subtraction. At 0.70-0.95 it is 10 to 12%. So we see no further fall, but the numbers are small.
- **ZTF:** 0.49 +- 0.14, for stars brighter than G = 17.85, 135 of them massive.
- **Planted control:** done with method 1, with periods of 150 to 1,100 seconds at both masses, including the blur from Gaia's 40 seconds of measuring. It tests whether equal pulsation is missed, not whether the periods differ.
- **Extra variance.** Averaged over the same range, the extra variance of massive stars is 0.36 to 0.49 times that of normal ones (three methods, single stars limited to 20 or 40 mmag). This needs no limit of 12 mmag, but it does not tell weaker from rarer pulsation either.
- **Weaker or rarer.** Bright stars fit better with weaker pulsation, the stars at G 18-18.5 with fewer pulsators. We draw no conclusion.
- **Mass errors.** The median error of the massive stars is 0.026 solar masses at G < 17.5 and 0.06 to 0.08 at G > 18. Adding an error of 0.054 to the stars with G < 17.5 raises their ratio (method 3, not corrected) from 0.35 to 0.58.
- **Shape with mass (catalogue masses).** A steady fall from 0.55 to 0.95 solar masses does not fit. Between 0.65 and 0.80 a sudden drop and a fall spread over 0.1 fit about equally well in one of our analyses, and another prefers a narrow transition near 0.66 to 0.69. Below 0.55 the share is lower too, partly because the strip of light stars reaches below 10,000 K.
- **Magnetic stars that DESI shows.** In the stars of method 3, DESI types 9 of 166 massive stars as magnetic (8 of 63 at G < 18). If the stars without a DESI spectrum hold as many and none of them pulsates, the ratio among non-magnetic stars is higher by 4% (G < 18.5) or 12% (G < 18) of its value.
- **Weaker magnetic fields: not decided.** A field of about 50 kG may be enough to stop pulsation, and low-resolution spectra miss fields below about 100 kG in massive stars (Jewett et al. 2025 and papers cited there). We fitted the H-alpha cores of 292 DESI spectra with and without a field of 50 to 1,000 kG. Single spectra are too noisy: a planted 200 kG was found in 13% of them. So we compared groups, a step added after we had seen that. Share of stars with a hidden field, with 68% ranges: 0.09 (0.04-0.18) of 120 normal-mass stars and 0.23 (0.15-0.32) of 144 massive ones. Inside the strip: 0.35 (0.20-0.54) of 31 quiet massive stars, or 0.18 (0.09-0.43) of the 23 among them below 0.95 solar masses, and 0.00 (95% limit 0.58) of 18 varying ones. Weak fields may therefore explain part of the drop, or none of it.
- **Order of work.** The drop showed in a rough table before any test was written. The tests, written before the clean measurement, asked for p < 0.001 in the northern half and p < 0.01 in the southern half, which was kept closed until then. The north gave 0.005 and the south 2e-8, with a fitted model of the strip (G < 18, limit 10 mmag). The limit of 12 mmag and the depth of G 18.5 were chosen afterwards.

# Earlier work

- Gaia Collaboration, Eyer et al. 2019, A&A 623, A110 (arXiv:1804.09382): share of variable stars by colour and brightness from Gaia DR2; about half of the stars vary at the usual place of these pulsators. White dwarfs are not split by mass
- Mukadam et al. 2006, ApJ 640, 956 (arXiv:astro-ph/0507425): strength rises from the hot edge and falls before the cool edge; four massive pulsators (log g 8.61 to 8.81, about 1.0 to 1.1 solar masses by comparison with stars in Jewett et al. 2025, so above the range measured here) are weak "as a result of their high gravity"
- Castanheira et al. 2010, MNRAS 405, 2561 (arXiv:1007.0524): weak pulsation in three stars listed as not varying; results consistent with a strip in which every star pulsates; massive stars expected to pulsate more weakly
- Castanheira et al. 2013, MNRAS 430, 50: five new massive pulsators and the first study of those above 0.8 solar masses as a group. They found short and long periods, and both low and high amplitudes. We read only its abstract and papers that cite it
- Vincent et al. 2020, AJ 160, 252 (arXiv:2010.02376): 90 candidates within 100 parsecs; 11 new massive pulsators (above 0.75 solar masses) seem to follow the same trend of strength with period as the others: no sign of weaker pulsation, but few stars, all counted because they were seen to pulsate; no conclusion on whether every star in the strip pulsates. At 0.70-0.95 solar masses their tables hold 9 pulsating or possibly pulsating stars and 11 quiet ones inside their strip, at 0.55-0.65 22 and 18: 45% against 55%, no clear drop. Weak pulsation is not the reason: of their stars that we measured, 11 or 12 of 30 to 34 at 0.55-0.65 and 4 to 6 of 12 to 14 at 0.70-0.95 vary strongly in Gaia. But they left out the pulsators known before, few of them massive. All our stars within 100 parsecs in the ranges that their list covers (fourth analysis; declination above -19.5 degrees; 10,416-11,804 K at normal mass, 10,613-12,472 K for massive stars) do show the drop: 51 of 128 vary strongly at 0.55-0.65, 6 of 64 at 0.70-0.95; of those not on their list of candidates 38 of 89 and 2 of 44
- Guidry et al. 2021, ApJ 912, 125 (arXiv:2012.00035): new pulsators picked by their scatter in Gaia and ZTF
- Jewett et al. 2024 (arXiv:2407.04827): white dwarfs above 0.9 solar masses within 100 parsecs, with 8 known pulsators and 14 stars not seen to vary
- Steen et al. 2024 (arXiv:2404.02201) and Jestin et al. 2026 (arXiv:2509.15133): variable white dwarfs in Gaia DR3, picked for variability; no count by mass
- Jewett et al. 2025 (arXiv:2510.09802): 16 of 31 white dwarfs above about 0.9 solar masses pulsate; the quiet ones may be weakly magnetic or pulsate too weakly to be seen. They expect about 96% of stars of usual mass to pulsate, because few of those are magnetic

# DESI

This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI). DESI construction and operations is managed by the Lawrence Berkeley National Laboratory. This material is based upon work supported by the U.S. Department of Energy, Office of Science, Office of High-Energy Physics, under Contract No. DE–AC02–05CH11231, and by the National Energy Research Scientific Computing Center, a DOE Office of Science User Facility under the same contract. Additional support for DESI was provided by the U.S. National Science Foundation (NSF), Division of Astronomical Sciences under Contract No. AST-0950945 to the NSF’s National Optical-Infrared Astronomy Research Laboratory; the Science and Technology Facilities Council of the United Kingdom; the Gordon and Betty Moore Foundation; the Heising-Simons Foundation; the French Alternative Energies and Atomic Energy Commission (CEA); the National Council of Humanities, Science and Technology of Mexico (CONAHCYT); the Ministry of Science and Innovation of Spain (MICINN), and by the DESI Member Institutions: www.desi.lbl.gov/collaborating-institutions. The DESI collaboration is honored to be permitted to conduct scientific research on I’oligam Du’ag (Kitt Peak), a mountain with particular significance to the Tohono O’odham Nation. Any opinions, findings, and conclusions or recommendations expressed in this material are those of the author(s) and do not necessarily reflect the views of the U.S. National Science Foundation, the U.S. Department of Energy, or any of the listed funding agencies.

DESI data are licensed under CC BY 4.0. We used the types, temperatures and masses published by Kilic et al. 2026 (arXiv:2602.07246 and arXiv:2606.25377), and for the magnetic test 292 spectra of Data Release 1 (DESI Collaboration et al. 2026, AJ 171, 285), read through SPARCL at NOIRLab.
