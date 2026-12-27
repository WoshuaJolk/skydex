---
id: warm-fast-cycles
name: '11 white dwarf candidates whose light repeats every 4 to 56 minutes'
short_description: 11 white dwarf candidates, each with one steady cycle of 3.8 to 56 minutes that both Gaia and ZTF show
claim: '11 catalogued white dwarf candidates each brighten and fade with one steady cycle between 227 seconds and 56 minutes, by about 1 to 11 per cent either way. Gaia DR4 and ZTF together give one clear period for each, and their peaks agree in time. A blind second analysis found all 11 and passed none of 25 decoys. J2034+2956 has a magnetic field and its spectrum changes with the cycle, which points to spin. For the others the cause is open: spin, a close companion or, for the shorter periods, pulsation. We found no published period for any of them.'
claim_type: 'measurement: periods of catalogued stars (no prior period found as of 2026-12-22)'
kind: periodic white dwarf candidates
uat:
- White dwarf stars
- Stellar rotation
- Periodic variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-22'
batch_count: 11
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/warm-fast-cycles/figure.webp
  figure_caption: 'Brightness folded on each period, two cycles shown, brighter upwards. Blue: Gaia. Orange: ZTF. Points are averages in eighths of a cycle, lines are one fitted wave. Both surveys use the same clock and the same period, so the match in timing is a test, not a choice.'
coords:
  ra_deg: 30.697463
  dec_deg: 17.194518
  epoch_mjd: null
identifiers:
- WDJ020247.41+171140.69
- Gaia DR4 92342862016574720
- WDJ203447.16+295641.30
- Gaia DR4 1860725105602831616
- WDJ205102.09+304153.37
- Gaia DR4 1859471387470360320
- WDJ135243.81+391842.12
- Gaia DR4 1496914506314707328
- WDJ210517.33+305714.14
- Gaia DR4 1852641156818005504
- WDJ021735.59+713241.93
- Gaia DR4 546095196082485888
- WDJ011807.26+401623.06
- Gaia DR4 371879159209908224
- WDJ105942.69+234950.87
- Gaia DR4 3995857767688055808
- WDJ001817.54+440544.74
- Gaia DR4 385337800009198336
- WDJ195948.78+543015.47
- Gaia DR4 2233787511119888000
- WDJ175019.86+072753.47
- Gaia DR4 4475862350619378560
summary_rows:
- label: Shortest and longest cycle
  value: 227.32 s (J0202+1711) and 56.0 min (J1750+0727)
- label: Same strongest period in Gaia alone and in ZTF alone
  value: 9 of 11
- label: Found again in a blind test
  value: 11 of 11
  dim: none of 25 decoy stars passed
reproduce:
  command: cd findings/code/warm-fast-cycles/ && uv run --with numpy,pandas python check_cycles.py
  files:
  - path: findings/code/warm-fast-cycles/check_cycles.py
    label: Size and timing of each wave in Gaia and ZTF (seconds); full search of one star, also with each survey alone (two minutes)
  - path: findings/code/warm-fast-cycles/epochs_1.csv
    label: Measurements, part 1 of 2, barycentric times
  - path: findings/code/warm-fast-cycles/epochs_2.csv
    label: Measurements, part 2 of 2, barycentric times
  - path: findings/code/warm-fast-cycles/check_atlas.py
    label: J2034+2956 in ATLAS
  - path: findings/code/warm-fast-cycles/atlas_J2034+2956.csv
    label: ATLAS measurements of J2034+2956
credit:
  observed_by: ESA Gaia (DPAC); ZTF; ATLAS; SDSS; W. M. Keck Observatory (Keck Observatory Archive)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. All are catalogued as white dwarf candidates by Gentile Fusillo et al. (2021), the source of the temperatures and masses.'
data:
  survey: Gaia DR4; ZTF; ATLAS; SDSS
  release: Gaia DR4 epoch photometry; ZTF public light curves (through the SNAD viewer); ATLAS forced photometry (difference images) for J2034+2956; two SDSS spectra (J1059+2349 through SPARCL, J1750+0727 from DR20); raw Keck spectra of five stars (Keck Observatory Archive), first look only
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). ATLAS: Tonry et al. 2018, Smith et al. 2020, Shingles et al. 2021. SDSS. This research has made use of the Keck Observatory Archive (KOA), which is operated by the W. M. Keck Observatory and the NASA Exoplanet Science Institute (NExScI), under contract with the National Aeronautics and Space Administration; principal investigators of the Keck programmes: Prince and Caiazzo.'
known_check:
  date: '2026-12-22'
  sources:
  - Texts and tables of about 110 papers on pulsating, magnetic, spinning and short-period white dwarfs, scanned by short name, position, Gaia number and TESS number
  - Period and variability tables on VizieR and Zenodo by position; Gaia DR3 and DR4 variability tables
  - AAVSO VSX, ADS full text by name, Skydex, and GitHub code search by Gaia number
  result: 'No period found for these 11. Gaia DR4 already labels four of them as variable white dwarfs and J0217+7132 as a cataclysmic variable (a white dwarf drawing gas from a companion), without a matching period. Three more stars came out of the search but have public periods and are not claimed: see the text. Not checked: SIMBAD, which did not answer, and theses.'
reported_to: not yet
---

## Plain-language summary
White dwarfs are burnt-out stellar cores. Most turn once in hours or days. These 11 brighten and fade every 4 to 56 minutes, and have kept time for over ten years. One of them very probably spins that fast. For the others the cause is open: they may spin with one side darker than the other, or have a close companion, and some of the faster ones may ring like bells instead.

## Methods
We searched the Gaia DR4 brightness measurements of 359,000 white dwarf candidates for periods of 2 to 72 minutes and tested the best peaks in ZTF. A fast wave can be fitted to a few dozen random points, so three tests guard against that:
- **Each survey alone.** Gaia and ZTF were each searched from 2 to 90 minutes, about 12 million trial periods. In 9 of 11 both give the same strongest period. In J0202+1711 and J1750+0727 Gaia alone finds it, while ZTF alone prefers another by a little.
- **Timing.** Gaia and ZTF put the peak at the same moment, within 0.07 of a cycle in all 11.
- **Blind test.** A second analysis with its own code got the light curves of these stars and of 25 decoys, unlabelled, with rules written beforehand. The decoys were stars whose Gaia period had failed in ZTF. It found our period in all 11 stars and passed no decoy. For J1352+3918 one of its strict rules was not met, so it is less secure.

## Results
- "Strength" says how much better a wave fits than a constant star (twice the gain in log-likelihood, all bands together). "Shuffled" is the highest strength in eight searches of the same measurements in random order, so it shows what noise alone reaches.
- "Size" is from the middle to the top of the wave, in thousandths of a magnitude (about 0.1 per cent each), in Gaia G, ZTF green and ZTF red.
- The error of a period includes half of the difference between Gaia alone and ZTF alone.

| Star | RA, Dec (deg) | G | Period (s) | Size in G, g, r | Strength: here, next best, shuffled | Temperature (K) | Mass |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J0202+1711 | 30.69746, +17.19452 | 19.1 | 227.31525 ± 0.00001 | 34 ± 4, 28 ± 6, 20 ± 5 | 97, 60, 55 | 19,900 ± 5,500 | 1.07 ± 0.18 |
| J2034+2956 | 308.69643, +29.94487 | 18.1 | 428.57397 ± 0.00003 | 9 ± 1, 15 ± 1, 10 ± 1 | 210, 139, 50 | 15,100 ± 900 | 1.16 ± 0.03 |
| J2051+3041 | 312.75872, +30.69812 | 19.7 | 647.4099 ± 0.0001 | 42 ± 3, 33 ± 5, 35 ± 5 | 235, 96, 59 | 18,400 ± 4,500 | 1.18 ± 0.13 |
| J1352+3918 | 208.18254, +39.31173 | 20.4 | 736.4318 ± 0.0001 | 69 ± 6, 76 ± 9, 80 ± 11 | 220, 103, 58 | 12,400 ± 3,500 | 1.04 ± 0.36 |
| J2105+3057 | 316.32226, +30.95385 | 19.9 | 922.9281 ± 0.0002 | 36 ± 3, 33 ± 5, 30 ± 6 | 187, 83, 55 | not fitted | not fitted |
| J0217+7132 | 34.39809, +71.54501 | 20.1 | 1029.0315 ± 0.0003 | 33 ± 4, 47 ± 8, 40 ± 7 | 113, 54, 63 | not fitted | not fitted |
| J0118+4016 | 19.53022, +40.27307 | 19.3 | 1703.1171 ± 0.0008 | 29 ± 3, 35 ± 4, 26 ± 5 | 203, 89, 52 | 16,600 ± 3,800 | 0.89 ± 0.23 |
| J1059+2349 | 164.92772, +23.83084 | 19.3 | 2072.3102 ± 0.0008 | 60 ± 4, 47 ± 5, 42 ± 8 | 191, 63, 66 | 24,700 ± 8,200 | 0.75 ± 0.32 |
| J0018+4405 | 4.57314, +44.09572 | 19.6 | 2120.7969 ± 0.0009 | 21 ± 3, 28 ± 3, 22 ± 3 | 164, 104, 52 | 11,700 ± 1,600 | 0.74 ± 0.22 |
| J1959+5430 | 299.95333, +54.50439 | 20.2 | 2684.589 ± 0.002 | 54 ± 6, 89 ± 7, 24 ± 7 | 233, 129, 52 | 11,100 ± 2,800 | 1.00 ± 0.31 |
| J1750+0727 | 267.58284, +7.46474 | 19.4 | 3360.452 ± 0.002 | 109 ± 4, 109 ± 22, 74 ± 16 | 226, 84, 57 | 15,800 ± 3,100 | 0.95 ± 0.16 |

- **J2034+2956** is the best measured. It is 110 parsecs away and, if it has an ordinary hydrogen atmosphere, has 1.16 ± 0.03 solar masses. Such a heavy, fast star is what a merger of two white dwarfs could leave behind. ATLAS, a third survey not used to find the period, shows the wave at the predicted period and time (4.0 sigma; only 1 of 4,000 random periods and times did as well).
- **J1959+5430** varies nearly four times more in green than in red. The others change by similar amounts in both.
- **Spectra.** J1059+2349 has an SDSS spectrum with hydrogen lines, which fits a temperature of about 27,000 K. J1750+0727 has a short one (SDSS DR20, August 2022) with no clear hydrogen or helium lines, but a broad dip near 4,480 angstroms and a weaker one near 4,200. A very strong magnetic field moves a star's lines away from their usual colours and can cause dips like these. Other causes are possible, and a better spectrum is needed. The Keck archive holds public raw spectra of five more: J0118+4016, J1352+3918, J1959+5430, J2034+2956 and J2051+3041. They were taken in 2021 and 2022 in programmes on variable compact stars found by ZTF and on possible remnants of white dwarf mergers, so other teams were studying these stars before us. We found no publication by them on these five. We have since reduced those of J2034+2956 ([new entry](https://skydex.org/wdj2034p2956)): its hydrogen lines are split by a magnetic field of about 4 million gauss and change with the 428.6-second cycle. For the other four we have only taken a rough first look: three show dips that are not at the usual places of hydrogen lines, and J1352+3918 shows no clear lines. For J0018+4405, J0202+1711, J0217+7132 and J2105+3057 we found none. From Gaia's own very coarse spectra, Vincent et al. (2024, arXiv:2308.05572) had given types to two stars: hydrogen for J2034+2956 and, marked uncertain, helium for J1750+0727.

**Not claimed.** J1843+1850 and J1318+3947 (Lin et al. 2026) and J0758+3544 (Xiang & Li 2026) came out of the same search but have public periods.

## Discussion
Limits:
- Light curves alone do not separate spin from a close pair. If two opposite sides look alike, the true cycle is twice as long.
- Pulsation is not excluded for the stars with periods below about 20 minutes. J2034+2956 is the least likely case, at 15,100 ± 900 K. J2105+3057 and J0217+7132 have no catalogue temperature, and Gaia DR4 labels J0217+7132 a cataclysmic variable.
- The masses and temperatures are estimates from colours and distance, many with large errors. They assume single, non-magnetic stars with hydrogen atmospheres. In the spectra we have seen, J1750+0727, J0118+4016, J1352+3918, J1959+5430 and J2051+3041 do not show the normal hydrogen lines, and J2034+2956 is magnetic, so the values for these six may be wrong. They would also be wrong for close pairs.
- Spectra taken through one cycle would show a magnetic field or a companion.

## Corrections
- 2026-12-27: Title and claim now say white dwarf candidates and state only the measured periods; the cause is left open for all but J2034+2956. The measurements are unchanged.
- 2026-12-26: The entry said that J2034+2956 does not show the normal hydrogen lines. It does show them, split by a magnetic field and changing with the 428.6-second cycle, which makes spin very probable for this star: see [wdj2034p2956](https://skydex.org/wdj2034p2956). The periods are unchanged.
- 2026-12-23: The entry said that we found public spectra only for J1059+2349. SDSS DR20 also has one of J1750+0727, and the Keck archive has raw spectra of five more; we had not looked there. The periods are unchanged.
