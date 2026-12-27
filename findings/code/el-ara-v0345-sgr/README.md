# EL Ara and V0345 Sgr: files

Run in this order. Each script says at the top how to run it.

| File | What it is |
|---|---|
| `measure.py` | A: period in seven time windows. B: one count of cycles through plates, ASAS-3 and Gaia. C: prediction of the even plate years. D: NEOWISE. Output kept in `measure_output.txt`, `periods.csv`, `models.csv` |
| `asassn_test.py` | The same models against ASAS-SN 2014 to 2026, and the change of period since 2001. Output kept in `asassn_test_output.txt`, `periods_asassn.csv` |
| `blind_test.py` | The models of `measure.py` (data ending in 2019) against ATLAS 2015 to 2026, and one fit of all data since 2001. Output kept in `blind_test_output.txt`, `periods_atlas.csv` |
| `predicted_dates.csv` | Dates of maximum written down on 2026-12-24, before the ATLAS data arrived |
| `plate_check.py`, `plate_check.csv`, `fake_test.csv` | 44 Miras whose old catalogue period is more than 10% off today's: period on the plates by window. Artificial light curves on the plate nights of 40 other Miras: change put in and change found |
| `make_figure.py` | The figure |
| `plates.csv` | Harvard plates (DASCH DR7), nightly. `seen` = 1: DASCH's calibrated blue magnitude; 0: star not found, `mag` is then DASCH's limit for the plate |
| `asassn.csv` | ASAS-SN nightly medians, V (2014 to 2018) and g (2017 to 2026) |
| `asas3.csv`, `gaia.csv`, `atlas.csv`, `neowise.csv` | Nightly or per-visit medians: ASAS-3 V, Gaia DR4 G, ATLAS difference-image flux (microjansky), NEOWISE W1 and W2 |

The magnitudes are those of the surveys. The periods are ours. DL Pav and QX Ara are steady Miras used as controls. They were not picked blindly: both come from the list in `plate_check.csv`.

**Cuts.** Plates: no red or yellow plates (series dsr, dsy), no plate dated worse than 2 days, no rejection flag, local scatter under 0.7 mag, not fainter than the plate limit + 0.3. A night counts as "not seen" only if no plate of that night has a magnitude. ASAS-3: grades A to C, fields shifted to a common median. ATLAS: err = 0, flux error 0 to 3,000 microjansky, 5-sigma limit fainter than 16. ASAS-SN: quality flag 0, error up to 0.1 mag, median per night, camera and band, then per night and band. EL Ara, DL Pav and QX Ara are in the Sky Patrol V3 star list (release 85548276addd484b); V0345 Sgr is not, so its position was measured with the site's forced photometry (aperture 1.5 pixels, 2026-12-26), which does not name the band: cameras bf and bh, last used in 2018, were taken as V.

**The ASAS-SN test (2026-12-26)**
- The rules at the top of `asassn_test.py` were written before these light curves were downloaded. ASAS-SN's own catalogue periods (287.2 and 253 d) were known.
- V0345 Sgr: the steady change passes (median miss 8 d, 0.03 cycle); a constant 253.3 d misses by 68 d.
- EL Ara: the steady change passes here (7 d, 0.02 cycle, against 16 d for a constant 288.8 d), but its misses grow to +29 d by 2026 while those of the constant period go the other way (-14 d). Together with the ATLAS test below, and with no significant change since 2001 (rule 3), we call it undecided.
- The change with a bend: EL Ara 36 d (0.12 cycle), V0345 Sgr 28 d (0.11 cycle). Undecided by the rules, and worse than the steady change.
- Controls: DL Pav stays within 8 d of its constant-period dates. QX Ara slips by up to 50 d, because its period has been 227 d lately instead of 231 d. Ordinary wander can do that.

**The ATLAS test**
- The rules and `predicted_dates.csv` were written before the ATLAS light curves were looked at. The models were then fitted again, to the same kind of data and without ATLAS. `blind_test.py` scores both sets of dates. The verdict on the steady change is the same with either.
- Rules: pass = ATLAS period within 3% of Gaia's, median miss under 0.10 cycle and smaller than that of a constant period. Fail = median miss over 0.15 cycle. Between: undecided.
- V0345 Sgr: the steady change passes with both sets of dates. The change with a bend does not: median miss 0.11 cycle with the later fit (undecided), 0.16 with the first dates (fail).
- EL Ara: undecided for the steady change, because the constant period does slightly better. The change with a bend fails (0.16 and 0.19 cycle), although it fits the old data best. Over the whole ATLAS light curve the constant period also fits a little better (misfit 120 against 133 for the steady change), but that is 288.8 d against about 284 d over 4.7 years, no more than an ordinary Mira can wander.
- Two of EL Ara's four maxima (2025-01-03, 2026-08-04) and two of V0345 Sgr's eight (2023-12-11, 2026-01-22) fall in gaps in the data. Their dates come only from the rest of the curve. Without them EL Ara is a tie (10 d for both), and V0345 Sgr keeps its result (16 d against 45 d).
- ATLAS saturates near magnitude 12.5. Gaia saw EL Ara between G 9.6 and 12.1 and V0345 Sgr between 9.8 and 13.0 (brighter than 12.5 on three visits in four), and ATLAS's orange filter sees these red stars brighter still. The ATLAS brightness is therefore not to be trusted at any phase; the rhythm is still there. With the bright end cut off, or with only the order of brightness used, the periods hold: 289 to 290 d and 258.5 to 259.3 d.

**Good to know**
- Gaia's own table (DR4, long-period variables) gives 286.5 +- 0.8 d (EL Ara) and 255.6 +- 1.0 d (V0345 Sgr). The entry's table and figure show our fits to the same light curves, 286.2 +- 2.8 and 254.8 +- 2.3 d.
- An independent analysis of the same archives, made without sight of these results, gave EL Ara 335 d (1889-1912), 328 (1912-30), 322 (1930-53), 305 (1970-89), 290 and 286.5 d; V0345 Sgr 230 d (1889-1912), 234 (1912-30), 238 (1930-55), 248 (1970-89), 253 and 256 d. It tests the method, not the data.
- A second program, written for the check before posting, gave every period of the table to within 1.2 d from the raw files.
- Neighbours brighter than G 15.5 within 1 arcmin (Gaia DR3): EL Ara, one of G 12.6 at 44 arcsec; V0345 Sgr, G 14.7 at 46 and G 13.8 at 57 arcsec.
- EL Ara in 1914-1929 and 1970-1988: about half the period fits almost as well (165 and 152 d, worse by 11 and 13), because few plates show the star. In the other windows it does not.
- `plate_check.csv` was made with an earlier version of the window fit: one harmonic, stricter quality cuts, periods searched from 25% below to 30% above the modern one. It shows whether today's period fits, not which other period might. A window is empty when it has fewer than 11 nights or no clear best period. That is why EL Ara's first window is empty there (9 nights under those cuts) while `measure.py` has 21 nights. The 44 include EL Ara, V0345 Sgr, DL Pav and QX Ara and were not chosen at random. `old_catalogue` is the period of the older GCVS editions.
- `fake_test.csv` was made with that same earlier fit. Its script is not attached, because it needs the plates of 40 stars. They are public at DASCH.
