# Files for asteroid-colours-follow-spin

| File | What it is |
|---|---|
| `measure.py` | Makes the numbers of the page from the csv files here, except those of the separate analysis, of the second ZTF list and of the count without a brightness limit (numpy only, about 10 minutes); `python measure.py quick` prints a rougher version in about a minute |
| `results.json` | Its output |
| `asteroid_results.csv` | One line per asteroid brighter than G 16.5, for both corrections: visits, share of wrong spins that fit as well, size, error and red side. **Most lines are noise**, and about 12 asteroids pass the 1% line by chance |
| `make_figure.py` | Draws the figure |
| `asteroids.csv` | The 1,164 asteroids: DAMIT model number, period, pole, zero point (`jd0`, `phi0`), median G, papers behind the model |
| `gaia_visits_1.csv` to `gaia_visits_6.csv` | 33,362 Gaia visits |
| `ztf_chosen.csv`, `ztf_quiet.csv` | 18,808 ZTF magnitudes of the 25 chosen and the 25 quiet asteroids |
| `colours_from_esa_files/` | The programs that made these tables from the archives |

## Columns
- `t`: time in days, light travel time removed; Julian date minus 2456800 (Gaia) or 2458000 (ZTF).
- `lon`, `lat`: the place on the asteroid halfway between the directions to the Sun and to the observer, degrees, in the frame of the DAMIT model. `phase`: angle Sun, asteroid, observer.
- `colour_main`, `colour_simple`: Gaia colour minus the mean of the asteroid, 0.001 mag, larger = redder. Weighted mean of three flux ratios of the epoch spectra (BP to RP, blue to red half of BP, blue to red half of RP), scaled so that a smooth change of slope gives the same number as in BP-RP.
- `dG`: brightness left after distance and phase angle are removed, 0.001 mag.
- `mag` (ZTF): PSF magnitude reduced to 1 au from the Sun and the observer.

## The two corrections
Gaia's asteroid spectra are not corrected for time, telescope and CCD row (Mahlke et al. 2026). Without a correction the colours scatter by several hundredths of a magnitude. Neither correction uses a spin.
- **main**: a level for each telescope, CCD row and month, curves for the centring error, and a phase angle slope; then boosted trees on instrument columns only, trained on other asteroids.
- **simple**: a regression on about 300 neighbours in time through the same telescope and CCD row, other asteroids only. Written separately, as a check.

## The test
Each asteroid gets one fit: a constant, a north-south term, a phase angle slope, and a wave cos(lat) (Dx cos(lon) + Dy sin(lon)). The size sqrt(Dx^2 + Dy^2) runs from the middle to the top of the wave; from the reddest to the bluest side it is twice as much. Sizes in the csv and json files are middle to top; the table on the page for Sara and Susanna gives side to side. **Wrong spins** use the same visits, pole and errors, with the rotation rate off by up to 0.4 turns a day; rates close to the true one, its half, its double or its reverse are left out. In the control with another asteroid's spin, the rate comes from the asteroid 13 places further down the list ordered by period.

| Gaia, asteroids brighter than G 16.5 | main (1,151) | simple (1,126) | chance |
|---|---|---|---|
| Better than 99% of 2,000 wrong spins | 58 | 44 | 12, 11 |
| Better than 99.9% | 21 | 10 | 1 |
| Same with another asteroid's spin, 99% | 16 | 10 | 12, 11 |
| At half the period, 99% | 12 | 12 | 12, 11 |
| With a brightness term in the fit, 99% | 54 | 38 | 12, 11 |

The limit at G 16.5 was set after a first look had shown that the excess sits in the brighter asteroids. An earlier version of the same count without it gave 90 of 3,409 at 99%, where chance gives 34, and 33 with another asteroid's spin (the fainter asteroids are not attached).

Spread of the waves beyond the noise, along each of the two axes: 2.8 mmag (2.5 to 3.1) with the main and 3.1 (2.8 to 3.5) with the simple correction; the same estimate gives 0.9 and 1.1 with another asteroid's spin. (1 mmag = 0.001 mag.)

## ZTF
The rule was written down before any ZTF point was fetched: take every asteroid, of any brightness, for which fewer than 1 in 1,000 wrong spins fit as well in Gaia and the same side is red in both halves of the mission; the test passes if the mean ZTF wave along Gaia's red side is above 3 sigma. That gave 25 asteroids, chosen with the first version of our Gaia test. In the final count 19 of them are among the 58; three are fainter than G 16.5, and (138) Tolosa, (201) Penelope and (953) Painleva no longer pass. All 25 stay in the ZTF test. The 25 quiet ones were drawn at random from those with nothing in Gaia. ZTF takes g and r at different times, so the light curve must be fitted together with the colour. Three light-curve models:

| Mean ZTF g-r wave along Gaia's red side (0.001 mag, middle to top) | 25 chosen | without Sara and Susanna | 25 quiet |
|---|---|---|---|
| D6: polynomial of degree 6 in the direction, one level per season | 10.6 +- 1.1 | 9.1 +- 1.1 | 0.9 +- 1.2 |
| D4n: degree 4, no levels (the first version) | 9.6 +- 1.1 | 8.0 +- 1.2 | 1.1 +- 1.3 |
| F5: a new Fourier series each season | 9.4 +- 1.4 | 7.8 +- 1.4 | 2.1 +- 1.5 |

Among 300 sets of wrong spins, the 25 chosen never went above 3.6 sigma; the true spins give 9.8, 8.6 and 7.0.

**A second list did not pass.** A second rule, also written first, took 32 weaker cases (1 in 100, G below 16) and asked for 3 sigma again. The program we had then gave 2.7. The three models here give 3.4 +- 1.1, 2.4 +- 1.1 and 0.6 +- 1.3 mmag (3.1, 2.1 and 0.5 sigma) for the 30 or 31 with enough points (these data are not attached). Only the first list counts as confirmed.

## Single asteroids
A separate analysis, with its own programs from the ESA files on, was given eight names without being told what we had found. (542) Susanna: none of 200,000 wrong spins fits better, red side at 18 +- 5 degrees, 41 +- 3 mmag from side to side. (533) Sara: 0.12% fit better, just over its limit of 0.1%, 194 +- 14 degrees, 35 +- 9 mmag. Its first pass used only the best centred visits (16 for Sara); Susanna passed it, Sara did not (0.6% with one colour, 15% with the other). The other names were Sylvania, Edda and four from the quiet list; those four showed nothing there either.

The ZTF result does not hang on one light-curve model. With nine of them (3 to 7 harmonics, degree 5 to 8; `ztf(533, 'chosen', 'F7', 1)` in `measure.py`) the wave along Gaia's red side is 2.9 to 5.3 sigma for Sara, with the red side at 202 to 225 degrees, and 2.0 to 4.6 sigma for Susanna, at 36 to 51 degrees.

Not named as results, because one test or another is weak:
- (519) Sylvania: 0.06% in Gaia and 4.2 to 4.4 sigma in ZTF with the three models, but only 0.9 sigma with seven harmonics. Also on the list of candidate binaries of Liberato et al. 2024 (18.00 h, spin 17.96 h).
- (673) Edda: 0.02% with the main correction, 6% with the simple one; ZTF 2.0 to 3.9 sigma.
- (311) Claudia: none of 20,000 wrong spins in Gaia with both corrections; ZTF 1.4 to 3.5 sigma.
- (1175) Margo: the same in Gaia; ZTF 2.2 to 2.3 sigma.

## Rebuilding the tables
`colours_from_esa_files/` holds the programs as we ran them, with folder names made relative. They are for reading, and need about 6.6 GB of ESA files: `SsoXpEpochSpectrum` (epoch spectra), `SsoObservation` and `sso_source` of Gaia DR4, the DR4 dispersion table of GaiaXPy, the DAMIT export of 2026-10-01, and ZTF alerts of each asteroid from the Fink portal. Distances and drift come from Gaia's orbits (`orbit_drift.py` in the entry gaia-dr4-asteroid-blue-red-magnitudes shows how). On 2026-12-27 we ran them again in an empty folder: step 0 in full, steps 1 and 2 on one of the 60 spectrum files, and steps 7 to 9 in full. They gave the same tables as before. Steps 3 to 6 (the corrections) were not run a second time.

## Credits
Gaia: ESA Gaia mission, processed by the Gaia DPAC, CC BY-NC 3.0 IGO. Spins: DAMIT (Durech et al. 2010), CC BY 4.0, and the papers in `asteroids.csv`. ZTF: Palomar Observatory and the Zwicky Transient Facility project (Bellm et al. 2019, Masci et al. 2019), alerts through the Fink broker (Moller et al. 2021), with positions from IMCCE Miriade.
