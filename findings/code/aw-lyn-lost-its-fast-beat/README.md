# AW Lyn: files

Swing = full height of the main sine of a beat. All fits hold both beats, their overtones and (with enough points) their sum and difference waves.

| File | What it is |
|---|---|
| `verify.py` | Checks the quoted numbers against the tables (standard library, instant) |
| `measure.py`, `beats.py` | Fit both beats season by season from the light curves here; write `seasons.csv` (numpy, under a minute) |
| `seasons.csv` | Result: period and swing of both beats per survey and season; `wrong_median`, `wrong_99`: the same fit with the fast beat at up to 100 wrong frequencies |
| `details.py`, `details.csv` | AW Lyn: spring 2021; when it reached its later one-beat curve; later seasons with ten overtones; green data alone; the step in ATLAS from 18 December 2026 and what ATLAS could miss that autumn; free search of the TESS data. Also Gaia DR4 3086232798760817024 in ATLAS, autumn 2025 and early 2026 apart |
| `plants.py`, `plants.csv` | A weak fast beat added to AW Lyn's later seasons: is it found? |
| `aw_lyn_*.csv` | AW Lyn: ZTF, ATLAS (difference flux), TESS (own aperture photometry, half-hour means, sectors 20, 47, 60), Gaia DR4 G, Catalina V |
| `gaia4072_*.csv`, `css_j2112_*.csv`, `gaia3086_*.csv` | The other three stars |
| `make_figure.py` | Draws the figure |

Times: ZTF (SNAD copy) and ATLAS are modified Julian dates at the Sun, Gaia and TESS at the barycentre, Catalina as observed.
ZTF green and red data are fitted together: red swings are multiplied by 1.45 to join green. Gaia DR4 4072585576067484288 has almost only red data before its change. ATLAS cyan is divided by the ratio of the spreads in cyan and orange. ATLAS swings are fluxes in microjansky, not magnitudes.
While a star has two beats, `wrong_99` is high, because the real fast beat stays in the data as noise; it is a fair noise level only after the loss.

Overtones: `measure.py` uses six for the slow beat. AW Lyn's single beat has a sharp peak, and what six leave over looks like a weak fast beat (0.030 mag in 2022/23). With ten, in `details.csv` (`strict`), it goes away. ZTF green data alone give 0.05-0.07 mag after the change, near their noise.

TESS after the change: a free search from 0.6 to 12 cycles per day finds nothing above 2% of the slow beat in the table here, except next to multiples of the slow beat itself, where slow changes of its size and of the telescope show up. Wider apertures leave noise waves of up to about 3.5% in January 2023, at periods that change with the aperture.

The seasonal numbers of AW Lyn, Gaia DR4 4072585576067484288 and CSS J211253.2+071036 were measured a second time from the archive files with a separately written program; they agree to within about two of their errors. For Gaia DR4 3086232798760817024 that program finds the same beat leading in ATLAS until 2022, in 2024/25 and in 2025/26. Autumn 2025 alone does not decide which beat leads (`split` in `details.csv`); from January 2026 it is the fast one.

References for other changing stars: Kaluzny et al. 1998, MNRAS 296, 347, and Goranskij, Clement & Thompson 2010, in Variable Stars, the Galactic halo and Galaxy Formation (V79 in M3; we read the dates in Soszynski et al. 2014b); Soszynski et al. 2014a, Acta Astronomica 64, 1, arXiv:1403.6476 (OGLE-BLG-RRLYR-12245); Soszynski et al. 2014b, Acta Astronomica 64, 177, arXiv:1410.1542 (OGLE-BLG-RRLYR-07226 and 13442);
Drake et al. 2014, ApJS 213, 9, arXiv:1405.4290 (six Catalina stars; Soszynski et al. 2014b doubt at least one); Poleski 2014, PASP 126, 509, arXiv:1309.1168 (OGLE-LMC-RRLYR-13308); Kains et al. 2015, A&A 582, A119, arXiv:1509.00006 (M68, with earlier cases); Khruslov et al. 2017, Acta Astronomica 67, 317, arXiv:1605.01577 (USNO-B1.0 1171-0309158); Khruslov 2026, Peremennye Zvezdy 46, 2 (V5845 Sgr); Carrell et al. 2024, ApJ 973, 157, arXiv:2411.09739 (V338 Boo).
Earlier records of the stars here: Kinman et al. 2012, MNRAS 422, 2116, Table 5; Cseresnjes, Alard & Guibert 2000, A&A 357, 871 (field SAG, plates of 1996); Zhang et al. 2025, ApJS 281, 38, Table 1. Cseresnjes 2001, A&A 375, 909, searched the same plates for two-beat stars and does not list Gaia DR4 4072585576067484288.
