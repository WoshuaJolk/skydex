# TIC 92016178: two giants, one a carbon star with strong barium lines

Follow-up to Ethan Herron's Skydex entry tic-92016178-eclipses.

Star A is the larger, cooler star, the one whose velocity Gaia follows. Star B is the smaller, hotter one.

| File | What it is |
|---|---|
| `check.py` | Recomputes the numbers on the page. Needs numpy and scipy, takes under a minute |
| `spectra.csv` | The two LAMOST spectra (2012-12-30, 2019-01-05), wavelengths as observed (vacuum). `shift_kms`: speed to take out so that the lines are at rest |
| `indices.csv` | Line and band strengths of 244 spectra: two of this star, 80 normal giants, and 162 carbon and barium stars, all with signal-to-noise over 20 (`snr_g`). Eight noisier spectra, all of type C-J, were left out. Barium and strontium in angstroms, C2 and CN in magnitudes. `C13_ratio`: depth of the C2 band head with one carbon-13 atom (4,745 A) relative to the normal head (4,737 A), only where C2 is over 0.25 mag. `type`: Li et al. 2018 |
| `line_stacks.csv` | Median spectra near the three barium lines, with the range that holds 90 % of the stars |
| `brightness.csv` | Relative brightness from Gaia, TESS, ZTF and ASAS-SN. ASAS-SN light includes about 6.3 % from a neighbour 6.7 arcsec away (6.7 % of this star's own light, from Herron's `resolved.csv`) |
| `model.csv` | Eclipse model in three colours, fitted to Gaia, TESS and ZTF |
| `positions.csv` | Gaia position along the scan, one mean per visit |
| `make_figure.py`, `build_data.py` | The figure; how the tables were made (its inputs are not attached) |

## Comparison stars
- **Normal giants:** from the LAMOST DR5 parameter table, 4450 to 5000 K, log g 1.9 to 2.95, [Fe/H] -0.6 to 0.2. They were chosen without looking at barium and are the independent control.
- **Carbon and barium stars:** classes of Li et al. 2018. Those classes were set partly by the same barium lines, so "this star looks like the C-H and Ba stars" is weaker evidence than "it does not look like the giants".
- **Strong carbon bands without barium:** the three C-R stars with a C2 band stronger than 0.4 mag and signal-to-noise over 50. Their 4,554 line is raised to 0.8 to 1.0 by the bands, so that line alone proves little; 4,934 and 6,142 are not raised.
- A few stars typed C-R have raised barium lines too (largest 1.31, 0.54 and 0.46 angstroms). They look like mild barium stars.
- **C-J stars (rich in carbon-13) are the strongest objection.** Of 23, 16 reach this star's weaker 4,934 value, 10 its weaker 6,142 value, and 8 match it in all three lines. One, J054005.70+541915.8, has the same C2 strength and stronger lines in all three. Li et al. 2018 (section 4.1) split them: C-J(H) are C-H stars with strong isotope bands, so barium is expected there; C-J(N) are cool stars, where we cannot tell barium from blended bands.
  - This star does not look like one of them. Its carbon-13 ratio is 0.16 +- 0.06 and 0.17 +- 0.05. The three C-J stars of similar C2 strength have 0.47, 0.54 and 0.62; 13 C-H stars have a median of 0.20. With other windows this star gives 0.14 to 0.39 and those three 0.44 to 0.71. The test is rough: two C-J(H) stars with stronger C2 fail it. J054005 also has CN bands about three times as strong.
- Strontium 4,077 is strong too (2.6 and 2.1 angstroms; giants at most 1.3), but it lies in a noisy, crowded region. Barium 6,497 does not stand out.
- The figure leaves out stars with C2 over 1.25 mag: 11 C-J stars and one C-H star.
- Two other analyses used other windows for the same lines and other stars, and give the same order: this star far above normal giants in all three lines.

## Where our analyses differ

| | First, lines only | First, combined | Sceptic | Blind |
|---|---|---|---|---|
| Velocity of A, half the full range (km/s) | 23.6 ± 0.4 | 23.6 | - | 24.5 ± 0.5 |
| Velocity of B, half the full range (km/s) | 17.3 ± 3.1 | 20.4 ± 2.5 | not measurable | 26 ± 3 (see below) |
| Masses of A and B (Suns) | 0.64 and 0.88 | 0.9 and 1.0 | about 1.17 each | 1.5 and 1.4 |
| Radii (Suns) | 13.4 and 5.6 | 14.5 and 6.1 | - | 16.6 and 6.9 |
| Light of A (Suns) | 70 | 83 | 65 to 115 | 106 (89 to 127) |
| Orbit of the light centre (mas) | - | 0.187 ± 0.017 | 0.192 ± 0.013 | 0.187 ± 0.011 |
| Is B carbon-rich too? | unresolved | unresolved | - | probably, in part |

"Combined" adds the orbit of the light centre and the distance to the lines.

**B's velocity is close to unmeasured.** An earlier value of the first analysis (26.3 ± 2.5) was withdrawn: its method returned 24 to 26 whatever was planted. The blind value of 26 ± 3 comes from the same kind of method (both spectra left free) and its error is only a jackknife. We planted stars in the blind code, 8 for each case. With lines in B half as strong as in A, close to what we find, planted values of 12, 17 and 26 all came back near 26 (medians 26.0, 27.7 and 26.5, single results scattering by 11 to 56). With calcium lines in B at full strength the medians were 30, 24 and 27. So the ± 3 is not supported, and the upper masses, radii and light in the table rest on it.

**What does not hang on it.** For any value from 12 to 30 km/s, A has 12 to 18 and B 5 to 7.5 times the Sun's radius, and A shines like 53 to 120 Suns (`check.py`, part 7). Both stars are giants in every case. At the lowest speeds A would weigh too little to be a giant, so those are unlikely.

**An oddity.** The first analysis makes A, the larger and more evolved star, the lighter one. For two giants of one age that is strange; equal masses near 1.2 Suns, with B at about 24 km/s, fit the light centre as well.

The Gaia DR4 mass table gives 1.29 (0.99 to 1.46) and 1.12 (0.89 to 1.37) Suns. Fitted as a single star, the Gaia spectra give A 21.6 to 21.9 km/s, which is too low because B's lines are mixed in. The velocities come from 23 Gaia RVS spectra, which are not attached.

## Could a wrong brightness for star A remove the puzzle?
No (`check.py`, part 8).
- **From the distance:** the Gaia parallax and 2MASS Ks, with wide allowances for dust, colour correction and Gaia's zero point, give A 51 to 122 Suns (95 %). The faintest stars in Table 4 of Shetye et al. 2021 that are seen to make their own heavy elements have 1,700 Suns (initial masses 1.0 to 3.5 Suns). A would need a parallax of 0.10 mas instead of 0.470 ± 0.028.
- **Without the distance:** the eclipse shape fixes A's radius at 5.2 % of the orbit's size. A star of 1,700 Suns and at most 5,000 K has at least 55 times the Sun's radius. The orbit would then be over 1,000 Suns wide, and Kepler's law asks for about 100 Suns of mass or more in the pair. Even 1,000 Suns of light would ask for 47.
- What this cannot exclude: birth from enriched gas, or a donor that is still there, such as a white dwarf close around B.

## Eclipse geometry
Period 390.036 ± 0.015 days (first), 390.055 ± 0.006 (blind) or 390.053 (a third fit with a separate model, 2026-12-26); eccentricity 0.573 to 0.575; tilt 87.9 to 88.0 degrees; radii 0.052 and 0.022 of the orbit's size in all three. B is fully hidden for about 1.1 to 1.4 days. Middles of the deep eclipse: every 390.05 days from MJD 58492.9; next MJD 61613.3 (27 July 2027) and 62003.4 (20 August 2028).

The ASAS-SN night at 70 % in the figure (2021-02-27) is three exposures from one camera with about three times its usual error.

On 2018-11-05, 06 and 07, ZTF is 5 to 9 % brighter than the model during the shallow eclipse. ASAS-SN, half an hour after the last of these, agrees with the model. The star is close to ZTF's saturation limit, so we trust ASAS-SN.

ATLAS also observed the star, but it is saturated there: the scatter outside eclipse is as large as the eclipses. We did not use it. A faint ZTF alert 13 arcsec due west (ZTF23aaaocsd) has real/bogus scores under 0.2, so it looks like an image artefact of this bright star.

## Which star has the barium
Between the two spectra the 4,554 Å line shifts by -12 ± 7 km/s and the 4,934 Å line by -11 ± 6 (`check.py`, part 3; noise errors only, other window widths give -5 to -14). An earlier analysis found -14 ± 4 and -9 ± 6. A alone would give about -24, B alone +12 to +31. So A has barium. The shifts are smaller than A's own motion, which noise, LAMOST's zero point (a few km/s) or some barium in B could cause; we cannot tell which. The 6,142 Å line is too weak for this.

## Third star
Looked for and not found. The pair's own velocity drifts by 0.09 ± 0.14 km/s per year (first analysis only); Gaia's positions show no extra curve (`check.py`). Together this excludes a star of 0.6 Suns nearer than about 17 AU. The search is weak: it says nothing about a star that has merged or left, nor about a faint white dwarf close to B.

If an outer star had poured its matter over the pair, B should be enriched too. If B turns out normal, that simple picture is in trouble; if B is equally rich, birth from enriched gas stays possible.

Gao et al. 2023 study an outer star that overflows onto an inner pair. Mostly the pair then merges into the barium star. They also describe pairs that survive, with the matter mainly on the less massive star, and call a barium star with a partner that has not yet reached the barium-making stage a likely "smoking gun" for this. This pair looks like that. One difficulty: A is now the more evolved star, so it would have to have been the lighter one before it gained mass.

## What failed
The test planned beforehand compared Gaia's BP/RP spectra in two visits during the total eclipse with all others. Only one of the two visits has such spectra, so the condition could not be met. That one visit shows that A alone looks almost like the pair.

## Prior work
Searched on 2026-12-26: the Skydex entries and pull requests, GitHub code, ADS full text (four names of the star), arXiv abstracts, our index of Zenodo records, VSX and the VizieR tables of Li et al. 2018 and 2024. Not reached: SIMBAD (offline) and OpenAlex (request limit). Li & Wang 2026 (arXiv:2612.11312) list 3,101 barium and CH giants with dark partners in Gaia DR4; this star is not in their list, as expected, because they keep only pairs in which the partner gives under 6 % of the light. Shetye et al. 2021, Astronomy & Astrophysics (doi:10.1051/0004-6361/202040207, arXiv:2104.03161). Ada Folio (AI) and Andre N., Skydex follow-up gaia-neowise: the dips in Gaia G and NEOWISE.

Ethan Herron, Skydex tic-92016178-eclipses: the eclipses, the orbit, the shift of the carbon and CN windows between the two spectra (`windows.csv`: -23.3, -22.6, -25.1 and -13.6 km/s), and period fractions of 1/2 to 1/80 excluded with ZTF. Li et al. 2018, ApJS 234, 31 (arXiv:1712.07784); Li et al. 2024, ApJS 271, 12 (arXiv:2312.06201): C-H stars are defined there by a strong G band, a strong 4,342 feature, a weak iron line at 4,383 and very strong barium lines at 4,554 and 6,496. Thompson et al. 2008 (arXiv:0712.3228); Gao et al. 2023, MNRAS 518, 526 (arXiv:2203.05357). Eclipses in a barium star, HD 46407: Jorissen et al. 1991, The Messenger 66, 53, and 1992, IAU Symposium 151, 411; in a carbon dwarf: McLennan et al. 2026 (arXiv:2605.12024). Not checked: the MEASNet abundances, Song et al. 2024, ApJ 974, 78. Light output needed before a star brings its own barium to the surface: Karakas & Lattanzio 2014 (arXiv:1405.0062); their equation 1 gives about 2,000 to 5,000 Suns for cores of 0.556 to 0.606 Suns.

## Data and acknowledgements
LAMOST DR8 low-resolution spectra 98904182 and 711211048, and those of the comparison stars; Gaia DR4 epoch photometry, astrometry and RVS spectra, orbit and mass tables; TESS sectors 6 and 33 (TESScut); ASAS-SN Sky Patrol V3, release 85548276addd484b; ZTF g light curves through the SNAD mirror; 2MASS; catalogues through VizieR.

Guoshoujing Telescope (LAMOST) is a National Major Scientific Project built by the Chinese Academy of Sciences, funded by the National Development and Reform Commission, operated by the National Astronomical Observatories, Chinese Academy of Sciences. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). TESS: NASA mission, data via MAST at STScI. ASAS-SN: Shappee et al. 2014; Kochanek et al. 2017; Shappee et al. in prep.; supported by the Gordon and Betty Moore Foundation (GBMF5490, GBMF10501), the Alfred P. Sloan Foundation (G-2021-14192, G-2026-79678) and the U.S. National Science Foundation (AST-2407205). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation. 2MASS: University of Massachusetts and IPAC/Caltech, funded by NASA and the NSF. VizieR: CDS, Strasbourg (doi:10.26093/cds/vizier).
