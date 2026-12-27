# TIC 219605936: files

| File | What it is |
|---|---|
| `check_cycles.py` | Periods, sizes, timing, the alias test and other tests from the tables here (one to three minutes). `search 25` repeats the blind search with 25 shuffled copies (needs `finufft`, 10 to 40 minutes) |
| `ztf.csv` | ZTF green (g) and red (r), one row per exposure |
| `tess_fast_81_1.csv` ... `tess_fast_82_2.csv` | TESS 20-second light curves of sectors 81 and 82, slow changes removed, corrected for other stars' light. One row per minute: time of the middle frame, then three frames 20 s apart, in 0.1% |
| `tess_slow.csv` | 20-minute means of six TESS sectors, in 0.1%. Sectors 14, 41, 54 and 55 are not corrected for other stars' light, so sizes cannot be compared between sectors. In sector 54 the wave is about four times smaller, and so is the noise (1.8 against 5 to 11), so that light curve is probably scaled differently or holds extra light. This is inferred: the file gives no contamination value |
| `gaia_g.csv` | Gaia DR4 G flux on 103 visits |
| `search.csv` | Highest strength in each bin of one cycle a day, before and after the first cycle is taken out |
| `spectrum.csv` | Gaia DR3 mean spectrum, the white dwarf model and the scaled red dwarf of the best fit |
| `fit_spectrum.py`, `prepare.py` | How the tables were made, and the temperature tests; they need the raw public files named at the top of each script |
| `make_figure.py` | Draws the figure |

All times are barycentric (BJD, TDB) minus 2457000. "Strength" is the drop in chi-square when one sine wave is fitted.

The place at 264.634 a day was one of the five strongest places left in TESS that were tried in ZTF; the other four gave nothing there. The shuffled copies mix single points, so they do not test for slow noise; the 300 random places in the real ZTF data do.

## Alias of the 4.84 h wave, or of the TESS step?
- The second frequency is 53.41 times that of the 4.84 h wave, and its period is 16.32 TESS steps of 20 s. Neither is a whole number.
- A noise-free 4.84 h wave with its first overtone, read at the real times, gives at 326.489 s a half size of 0.06 (ZTF green), 0.27 (ZTF red) and 0.00 (TESS), in 0.1%. Seen are 3.9, 1.8 and 0.8.
- ZTF exposures do not follow a 20 s step, so a faster cycle mirrored by TESS's step would not appear at the same place in ZTF.
- The 4.84 h wave itself has a yearly alias at 4.8416 h, which fits less well (power 120 against 129).

## Numbers not rebuilt by `check_cycles.py`
- Temperature. `fit_spectrum.py` gives a best fit of 11,800 to 12,000 K (log g 7.55 to 7.75) and a range of 10,800 to 15,100 K. A second fit, written separately, gave 11,500 to 16,000 K. The entry quotes 11,000 to 16,000 K.
- Published temperature. The 2021 list of Rebassa-Mansergas et al., read through the copy in D. J. Wilson's public target list, gives 9,250 +- 150 K, log g 7.09 and 0.27 solar masses from broad-band photometry. Our fit held at those values has a chi-square per point of 2.8 (radius free) or 3.1 (radius from log g), against 1.02 and 1.05 at the best fit. At 10,000 K it is 1.7 and 1.9.
- Later papers. The 2025 catalogue of the same authors (A&A 699, A153, table 2) lists the pair without white dwarf values, which it gives only for fits above 10,000 K and 0.35 solar masses. It warns that this kind of fit piles up at too low temperatures when the red dwarf dominates. A network trained on spectra of many kinds of star gives 11,400 K and log g 7.05 from the same Gaia spectrum (Huson et al. 2025, ApJ 984, 58); it is not made for pairs, so this is only a hint.
- Test stars alone. Eleven single white dwarfs of 9,370 to 14,000 K (Gianninas et al. 2011) came back between 850 K too cool and 700 K too hot. Three cooler ones (8,580 to 8,770 K) came back at 9,000 or 9,100 K, the cool end of our models.
- Test stars with a red dwarf (`fit_spectrum.py <folder> mixtures`). The light of a real red dwarf was added at the brightness ratio and noise of this star, and the fit had to use other red dwarfs. Each range covers two red dwarfs and both kinds of fit:

| White dwarf | Known (K) | Came back at (K) |
|---|---|---|
| 1655+215 | 9,370 | 9,600 to 9,900 |
| 2115-560 | 9,880 | 10,500 to 10,600 |
| 1544-377 | 10,610 | 11,600 to 11,700 |
| Ross 808 | 11,440 | 11,900 to 12,300 |
| G29-38 | 12,200 | 12,300 to 12,800 |
| GD 165 | 12,440 | 12,700 to 13,200 |
| R548 | 12,480 | 12,700 to 13,000 |
| G226-29 | 12,740 | 12,800 to 13,400 |
| 2341+322 | 13,130 | 13,000 to 13,100 |
| 0943+441 | 13,310 | 13,000 to 14,000 |
| 0148+467 | 14,000 | 13,700 to 13,800 |

  An earlier version of this test, with a relatively brighter red dwarf and the five stars Ross 808, G29-38, GD 165, R548 and G226-29, erred by -500 to +1,550 K; the entry quotes this wider range. Its script is not attached. So our temperature is more likely too high than too low, by up to about 1,500 K. All but one of these stars (0943+441) have a higher surface gravity than our fit gives for TIC 219605936.
- H-alpha. After the two fitted parts are taken out of `spectrum.csv`, 0.6 angstrom of emission is left between 644 and 668 nm. Windows of that width elsewhere between 560 and 780 nm scatter by 2.7 angstrom and reach 7, so only emission above about 10 angstrom is excluded. The MDW Sky Survey (Aftab et al. 2026) gives the star an H-alpha magnitude of 15.20. That is 0.28 mag fainter than the line through 890 stars within 15 arcmin in a plot of H-alpha minus r against r minus i (scatter 0.12 mag), the opposite of an excess.
- Separate search. A second program, written without seeing the first, found the same three periods. Its joint search gave the 326 s cycle a strength of 53, against 37 for the highest of 25 shuffled copies.
- Third program, written on 2026-12-26 from the raw files, with another way of taking out slow changes: 289.98390 +- 0.00001 s and 326.48920 +- 0.00003 s. The joint strength of the second cycle is 66, against 43 for the highest of 200 shuffled copies. ZTF alone gives 54, above the highest of its 200 shuffled copies (43), but 47 at the one-day alias; TESS has 13.8 at the second cycle (0.08% of random frequencies reach that) and 0.0 at the alias. The second cycle keeps its phase over eight ZTF seasons (chi-square 8.5 for 8). Seven stars within 46 arcsec, tested in ZTF in the same way, reach at most 5 at the first cycle and 11 at the second; TIC 219605936 has 75 (green) and 81 (red) at the first, 28 and 19 at the second.
- Neighbour stars taken out. In red the seven neighbours share a faint variation at the second frequency (0.09% +- 0.03%, possibly chance), about 0.4 of a cycle away from this star's. With the median of the neighbours taken out of every exposure, the second cycle in red rises from strength 18 to 39, its half size is 0.24% +- 0.04%, and its phase (0.076 +- 0.026) agrees with green (0.047 +- 0.027; only two neighbours there, strength 37 before and 34 after). A blind search of ZTF alone then gives 61 at the second cycle and 54 at its one-day alias, against 36 for the highest of 12 shuffled copies. A second version with another zero point and matching gives 38 in red; green and red then differ by 1.2 to 1.7 sigma, and green weakens from 43 to 28 when the two neighbours are taken out in full. The scripts of these tests are not attached.
- Pulsation range. Gianninas et al. (2015) give straight-line edges in temperature and log g. At 9,250 K and log g 7.09 the cool edge is at 9,450 K. At 11,800 K and log g 7.55 the hot edge is at 11,770 K; at 12,000 K and log g 7.75 it is at 12,100 K.
- X-ray. ROSAT 2RXS and the ROSAT faint list have no source at the star. The XMM-Newton slew catalogue has none either, but we did not check that a slew crossed this place. No pointed ROSAT, XMM-Newton, Chandra or Swift observation lies within 15 arcmin, so those catalogues say nothing here. eRASS1 has no source within 0.7 degrees, because the public half of that survey ends at galactic longitude 180 degrees and the star is at 62. No upper limit was measured from images.
- Radio. NVSS has no source within 45 arcsec (96 within 0.7 degrees). The first VLASS catalogue (Gordon et al. 2021) has none within 10 arcsec; the nearest of 130 within 40 arcmin is 178 arcsec away. AR Scorpii (8.4 mJy in NVSS, 5.4 mJy in VLASS, 117 pc away) would give about 23 and 15 mJy at 70 pc.
- Gaia DR4 red spectra (RVS, 846 to 870 nm; read from ESA DataLink). Gaia shifts the mean spectrum of a faint star by one velocity (Sartoretti et al. 2026, arXiv 2612.05093). For this star that value is -867 km/s and flagged invalid, so the wavelengths of the published mean spectrum are about 2.5 nm too long. We checked this: a stack of the 50 single-visit spectra matches it only when shifted by that value (correlation 0.91, against 0.00 without a shift). We therefore used our own stack without a shift (signal-to-noise about 5 per point, orbit not corrected for). Within 1 nm of the three calcium lines at 850.0, 854.4 and 866.5 nm (vacuum) the light above the surroundings is 1.6, 1.8 and -0.6 angstrom, each +- 0.5 from noise. The same measurement elsewhere in the spectrum scatters by 1.4 angstrom, so there is no calcium emission above about 5 angstrom in lines narrower than about 700 km/s. Broader lines, as from a disc, are not tested.
- Velocities. The Gaia DR4 table has 50 visits, 38 of them with a value (-946 to +886 km/s), all flagged invalid. We compared the 50 single-visit spectra with those of five M4 to M5 dwarfs for an orbit of 4.844 h. The best match is no better than chance: 2 of 60 trials with random phases did as well.
- Gaia DR4 variability tables. The automatic sorting gives "solar-like" a probability of 0.71. The automatic frequency is 2.305 a day, not one of the periods here.
