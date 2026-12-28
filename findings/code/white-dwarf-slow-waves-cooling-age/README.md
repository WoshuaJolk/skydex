# Slow light waves of white dwarfs against cooling age

`uv run --with numpy,pandas,scipy python check.py` works out every number of the page from the tables (one to three minutes, no download).
`uv run --with numpy,pandas,scipy,matplotlib,pillow python make_figure.py out.webp` draws the figure.

A "slow wave" is one steady brightness wave of 72 minutes to 6.7 days (0.15 to 20 cycles a day).

## Stars
White dwarf candidates of Gentile Fusillo et al. (2021) of 0.50 to 0.95 Suns, 4,500 to 30,000 K (their hydrogen values), brighter than G 20, called hydrogen white dwarfs by Vincent et al. (2024; probability 0.5 or more), with a Gaia DR4 light curve. Part 1: mass error up to 0.08 and parallax over 10 times its error, brighter than G 19.5. Part 2: mass error 0.08 to 0.20, or parallax 5 to 10 times its error.
Cooling ages, core temperatures and the start of freezing: tables of Bédard et al. (2020), thick hydrogen layer.

## Three searches
- **a** (north of -28 degrees). Five best peaks in Gaia G; kept if stronger than 98% of peaks in time-scrambled light curves with a similar number of points. Then ZTF, at Gaia's own peaks only: the wave must beat the best of 100 random frequencies by 1.4 times, and of 100 more near its own frequency.
- **b** (north, brighter than G 19). Written without sight of the results of search a; other code, same two surveys, own threshold. It took white dwarf candidates of any type with probability above 0.75; only hydrogen stars that are in our list are counted here.
- **c** (whole sky, Gaia only). Third code: G, BP and RP must share the wave; threshold = the highest value in 61,918 scrambled light curves.

The age limits 0.3, 1.12, 2.5 and 3 billion years were read off part 1 of search a. Test and limits were written down before part 2 was searched. Our first idea, that waves begin when the core begins to freeze, was also written down as a test before the search, and failed.

## Files
- `north_1.csv` to `north_6.csv`, `south_1.csv`, `south_2.csv`: every star searched. `gaia_dr4`; `g`; `teff` (K); `mass`, `mass_err` (Suns); `age` (cooling age, billion years); `core` (core temperature, million K); `frozen` (1 = core has begun to freeze at this mass); `part`; `a`, `b`, `c` (1 = wave found, 0 = none, -1 = not in this search).
- `waves.csv`: the 215 stars with a wave in any search. `wave_hours` = one wave; the star may turn once in one wave or in two. `amp_ztf_pct`, `gaia_*_pct`: middle to top, per cent. `vsx_name`, `vsx_period_d`: the star's own entry in AAVSO VSX (2026-12-27). `in_tess_list`: listed by Oliveira da Rosa et al. (2024). This is not a list of new periods, and a few waves will be chance. Three are known close pairs: EF Eri, CP Tuc and WDJ040452.87+111259.19 (de Wit et al. 2025); their listed ages, all under 1.12 billion years, mean little. WDJ075218.65-143412.20 (0.12 billion years, in no column of the page's table) lies 5 arcseconds from a companion about 100 times brighter that VSX lists as variable, so its wave may belong to that star.
- `desi.csv`: stars of search a with temperature and mass from DESI DR1 spectra (Swan et al. 2026, hydrogen model, types DA...).
- `tess.csv`: catalogue white dwarfs brighter than G 17 older than 0.3 billion years; `wave` = 1 if Oliveira da Rosa et al. (2024) list a period over 72 minutes without a companion mark.
- `freezing.csv`: for each mass, surface temperature and cooling age when the core begins to freeze, and surface temperature at 1.1 billion years.

## Not in the tables
- Chance test of search a: 2,391 candidates were run again through its ZTF steps at random frequencies; 5 passed. So about 5 of the 149 waves may be chance, at any age.
- Chance test of search b: 1,615 candidates among these stars were tested again at the frequency of another candidate; 14 passed (7 at 0.3 to 1.12 billion years, 1 at 1.12 to 2.5).
- Artificial waves planted in the Gaia light curves of part 1 (Gaia step only): at equal brightness they come back equally often in stars whose cores have and have not begun to freeze (1%: 0.53 and 0.58; 2%: 0.93 and 0.93).
