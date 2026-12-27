---
id: kepler-pulsation-clocks-gaia-dr4
name: 'Kepler''s pulsation clocks check Gaia DR4: 180 of 227 orbits have the same period'
short_description: Orbits timed from the beat of pulsating stars match Gaia DR4 for 180 of 227 stars and test its distances
claim: 'Of 227 Kepler stars with both an orbit timed from their pulsations (Murphy et al. 2018) and an astrometric orbit in Gaia DR4, 180 have the same period within 5%. Orbit sizes of stars with light partners (33 to 131 stars, depending on the method) say that raw DR4 parallaxes are too small by 0.055 to 0.071 milliarcseconds, close to Gaia''s own correction of 0.054; periods below 500 days alone give about 0.11, which we cannot explain. Others found a similar overall offset by other methods, among them Deng et al. (2026) and Wentao Li (Skydex). Among Kepler stars with light partners, those in nearly round orbits move about twice as fast across the sky, relative to a circular path around the Galaxy, as those in stretched orbits (medians 38 and 19 km/s), a pattern that Dholakia et al. (2025) had already plotted and described for the same sample.'
claim_type: confirmation
kind: binary stars timed by their pulsations
uat:
- Delta Scuti variable stars
- Astrometric binary stars
- Trigonometric parallax
- Stellar kinematics
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/kepler-pulsation-clocks-gaia-dr4/figure.webp
  figure_caption: 'Left: size of each orbit from Gaia (angle and raw parallax) divided by its size from the Kepler pulsation clock. A fixed addition to every parallax (band) follows the rise towards small parallaxes. Right: speed across the sky, relative to a circular path around the Galaxy, against the eccentricity of the orbit. Black lines are the medians of the filled points; grey points are not in the comparison.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Kepler pulsation-timing binaries of Murphy et al. 2018 (VizieR J/MNRAS/474/4322)
summary_rows:
- label: Same period within 5%
  value: 180 of 227 stars
  dim: 38 more agree only within 5 times the errors, 9 do not agree
- label: Raw DR4 parallax too small by
  value: 0.055 to 0.071 mas
  dim: each method ± 0.005 to 0.008; Gaia's own correction is 0.054
- label: Speed, round against stretched orbits
  value: 38 against 19 km/s (medians)
  dim: 102 and 49 stars with light partners; ratio 2.0 (95% range 1.3 to 3.2)
reproduce:
  command: 'cd findings/code/kepler-pulsation-clocks-gaia-dr4/ && uv run --no-project --with numpy,scipy python check.py'
  files:
  - path: findings/code/kepler-pulsation-clocks-gaia-dr4/README.md
    label: 'What each file is, all values by method, the tests that failed'
  - path: findings/code/kepler-pulsation-clocks-gaia-dr4/check.py
    label: 'Recomputes the periods, the parallax offset and the speeds'
  - path: findings/code/kepler-pulsation-clocks-gaia-dr4/stars.csv
    label: 'The 339 Kepler orbits with Gaia DR4 positions, motions and parallaxes'
  - path: findings/code/kepler-pulsation-clocks-gaia-dr4/gaia_orbits.csv
    label: 'The 230 pairs of a Kepler orbit and a Gaia DR4 orbit'
  - path: findings/code/kepler-pulsation-clocks-gaia-dr4/visit_fits.csv
    label: 'Results of two separate fits to Gaia visit by visit'
  - path: findings/code/kepler-pulsation-clocks-gaia-dr4/dr3_parallax.csv
    label: 'Gaia DR3 parallaxes of 115 of these stars, for comparison'
  - path: findings/code/kepler-pulsation-clocks-gaia-dr4/make_figure.py
    label: 'Draws the figure'
  repo: null
  data_inputs: 'Published tables and Gaia DR4 rows are attached. The visit-by-visit Gaia positions are not attached, only the fits to them.'
credit:
  observed_by: NASA Kepler; ESA Gaia (DPAC)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The Kepler orbits are by Murphy et al. (2018), who also estimated from statistics that 21 ± 6% of the partners are white dwarfs (periods of 100 to 1,500 days, mass ratios above 0.1). Dholakia et al. (2025, MNRAS 536, 2313) plotted the speeds of this sample, noted that most of the fast stars have round orbits, and proposed the use of Gaia DR4. Fabo Feng (GitHub, phillippro/Gaia-DR4) selected 237 pulsating stars, mostly from this sample, for a test with DR4, in a list dated 14 November 2026. Comparison with Gaia DR4 by Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: Kepler; Gaia DR4
  release: 'Murphy et al. 2018 orbit tables; Gaia DR4 two-body orbits, source table and epoch astrometry; Gaia DR3 source table with the correction of Lindegren et al. 2021; stellar masses of Berger et al. 2020'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Kepler: NASA Science Mission Directorate. Murphy et al. 2018 (MNRAS 474, 4322) and Berger et al. 2020 (AJ 159, 280), read through VizieR, CDS, Strasbourg.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries and follow-ups by star and topic (copy of 2026-12-27), and pull requests by topic
  - ADS full text, papers citing Murphy et al. (2018) and Dholakia et al. (2025), and arXiv through ADS
  - Zenodo records that mention Gaia DR4 (up to 2026-12-26)
  - GitHub code and repositories by topic
  result: 'We found no star-by-star comparison of the Murphy et al. (2018) orbits with Gaia DR4, and no DR4 parallax offset measured from pulsation timing. Fabo Feng (GitHub, phillippro/Gaia-DR4) listed targets from this sample for such a test, without DR4 data. Both results have close relatives. Speeds: Dholakia et al. (2025, arXiv:2410.19729) for the same stars, as a plot and in words, and W. C. W. Fung (Skydex, gaia-dr4-mass-transfer-conservation-bifurcation-bss-wd) from Gaia alone. Offset: Deng et al. (2026, arXiv:2612.30241) from standard candles, Wentao Li (Skydex, gaia-dr4-giant-orbital-parallaxes) from 8,101 giant binaries, and Joshua Wolk (Skydex, gaia-dr4-bright-zp-shoes-cepheid-h0) from quasars, wide pairs and clusters; for DR3, Groenewegen (2023) and El-Badry et al. (2026) from binary orbits. Jacob West-Roberts (Skydex) compared pulsation timing with a DR4 orbit for one star, HD 201172. Lammers & Winn (2026, arXiv:2612.37695) timed pulsating hosts of Gaia planet candidates. SIMBAD was offline; all stars are published binaries.'
reported_to: not yet
---

## Plain-language summary
Some stars pulse so steadily that they work as clocks. If such a star circles a partner, its beat arrives early and late by turns, and Kepler used this to measure orbits. Gaia sees the same stars wobble on the sky. The two mostly agree. Together they show that Gaia's raw parallaxes, the tiny yearly shifts that give distances, are slightly too small, so raw distances come out too large: by about 6% for such a star 3,000 light-years away. Gaia's own team found nearly the same.

## Methods
We matched the 339 orbits timed by Murphy et al. (2018) with Gaia DR4. The clock gives the size of an orbit along our line of sight, in light-seconds. Gaia gives its tilt and its size as an angle. Together they give a distance. For this we used only partners below 0.6 Suns, which add little light.

Speeds are across the sky, relative to a circular path around the Galaxy. They use the whole Kepler sample, with or without a Gaia orbit: one pulsating star, periods of 150 to 1,500 days. "Light partner" here means a minimum mass (orbit seen edge-on) below 0.65 Suns.

A separate AI agent repeated both measurements with its own code and agrees (README).

## Results
- **Same orbits.** 180 of 227 stars have the same period within 5%. Another 38 differ by more, but by less than 5 times the errors; 9 disagree (by 6 to 31%).
- **Parallaxes.** The raw values are too small by 0.055 to 0.071 milliarcseconds, depending on method and cuts (each ± 0.005 to 0.008). Gaia's own, still tentative, correction (Lindegren et al. 2026, doi:10.1051/0004-6361/202661211) is 0.054 for these stars.
- **Speeds.** With light partners, the medians are 38 km/s for round orbits (eccentricity below 0.25) and 19 km/s for stretched ones (above 0.3). All stretched orbits together: 14 km/s. Round orbits with heavier partners: 18 km/s (17 stars).

**Ruled out**

| Explanation | Why |
| --- | --- |
| Chance matches | orbits dealt out at random agree within 5% in 3.8% of pairs, the real ones in 79% |
| Unlike groups | matched in distance and stellar mass, still about twice as fast |
| Fast stars already published | without the three in our groups the ratio stays 2.0 |
| A pattern picked after looking | test against all stretched orbits, fixed before we looked at 50 further stars: 35 against 11 to 13 km/s |

## Limits
- **Not shown: white dwarf partners.** Murphy et al. and Dholakia et al. proposed that such stars are old and gained gas from a partner that is now a white dwarf. Both mass tests we fixed in advance failed (README).
- **Offset not settled.** It falls from 0.071 to 0.055 as only the best-measured orbits are kept. Periods below 500 days give 0.10 to 0.12, longer ones 0.055 to 0.065. Sizes scatter 4 to 5% more than their errors. Parallaxes from Gaia's previous release (DR3), after their published correction, are larger than the raw DR4 values by only 0.037 to 0.045. We confirm Gaia's correction only to about 0.02 milliarcseconds.
- Stellar masses come from models of single stars, which fail if a star has gained gas.

## Discussion
Dholakia et al. (2025) proposed Gaia DR4 for these stars, Murphy (2025, arXiv:2411.06683) expected many joint orbits from pulsation timing and Gaia DR4, and Fabo Feng (GitHub) had listed targets. Neither result is new in kind. The speeds follow Dholakia et al. (2025) and Fung (Skydex); the offset agrees with standard candles (Deng et al. 2026) and giant binaries (Wentao Li, Skydex).

## Corrections
- 2026-12-27: The claim now names others who found a similar parallax offset; the page named them only further down. The measurements are unchanged.
