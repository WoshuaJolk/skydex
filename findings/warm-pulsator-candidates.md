---
id: warm-pulsator-candidates
name: '23 white dwarfs brighten and fade every 3.5 to 9.5 minutes; 22 are near the temperatures where such stars pulsate'
short_description: 23 white dwarfs with a main period of 207 to 570 s, 22 of them near the temperatures where such stars pulsate
claim: '23 catalogued white dwarfs brighten and fade with a main period between 207 and 570 seconds, mostly by 1 to 3 per cent either way. The periods come from Gaia DR4 and ZTF; a blind second analysis found all 23, three of them less securely, and passed none of 25 decoys. 22 have catalogue temperatures close to the range where hydrogen white dwarfs pulsate (about 10,500 to 13,000 K). One, J0021+0831, shows helium lines; published fits give it about 31,500 K (from colours) or 38,200 K (from its spectrum), at or above the hot end of the range where helium white dwarfs pulsate. Six stars show further periods; in the other 17 we see only one. The cause is open. We found no published period for any of the 23. Gaia DR4 already labels 19 of them as variable white dwarfs, without a matching period.'
claim_type: 'measurement: periods of catalogued stars (no prior period found as of 2026-12-22)'
kind: white dwarfs with periods of minutes
uat:
- White dwarf stars
- ZZ Ceti stars
- Pulsating variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-22'
batch_count: 23
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/warm-pulsator-candidates/figure.webp
  figure_caption: 'Brightness folded on each period, two cycles shown, brighter upwards. Blue: Gaia. Orange: ZTF. Points are averages in eighths of a cycle, lines are one fitted wave. Both surveys use the same clock and the same period, so the match in timing is a test, not a choice.'
coords:
  ra_deg: 102.224021
  dec_deg: 34.248754
  epoch_mjd: null
identifiers:
- WDJ064853.82+341455.68
- Gaia DR4 938634973345778176
- WDJ171621.59+180735.15
- Gaia DR4 4548291648303490048
- WDJ191150.67+335737.69
- Gaia DR4 2044248061727568000
- WDJ091351.64+704709.21
- Gaia DR4 1118016859444491264
- WDJ191224.51+190834.68
- Gaia DR4 4516109836316166528
- WDJ204840.50+114456.75
- Gaia DR4 1751891733833168512
- WDJ111530.30+091513.59
- Gaia DR4 3819030665576584960
- WDJ233843.05+504606.04
- Gaia DR4 1944498683231260928
- WDJ043823.60-190923.77
- Gaia DR4 2978272056967884928
- WDJ082727.01+300405.49
- Gaia DR4 708007491681894656
- WDJ090903.55-092755.43
- Gaia DR4 5743417563145617664
- WDJ182826.36+391843.73
- Gaia DR4 2108700333836967168
- WDJ060218.68+154343.00
- Gaia DR4 3348649970487797504
- WDJ032352.47-065931.80
- Gaia DR4 5168828660668909056
- WDJ044322.24-070421.40
- Gaia DR4 3187791629798265472
- WDJ143938.91+285509.48
- Gaia DR4 1280976783467003520
- WDJ111140.68+510524.40
- Gaia DR4 838930567449300480
- WDJ221920.78+232323.84
- Gaia DR4 1878237581349533824
- WDJ092420.27+514953.17
- Gaia DR4 1019217351616945536
- WDJ084147.29+233143.99
- Gaia DR4 666178942625548928
- WDJ041128.82+510208.62
- Gaia DR4 271649642028459392
- WDJ013104.83+022218.60
- Gaia DR4 2558979619911117568
- WDJ002153.32+083141.92
- Gaia DR4 2749312607457587840
summary_rows:
- label: Shortest and longest main period
  value: 207.05 s and 569.64 s
- label: Same strongest period in Gaia alone and in ZTF alone
  value: 22 of 23
  dim: within 0.004 s
- label: Stars with further periods
  value: '6'
  dim: five mainly from ZTF, one from Kepler K2
reproduce:
  command: cd findings/code/warm-pulsator-candidates/ && uv run --with numpy,pandas python check_cycles.py
  files:
  - path: findings/code/warm-pulsator-candidates/check_cycles.py
    label: Size and timing of each wave in Gaia and ZTF (seconds); full search of one star, also with each survey alone (two minutes)
  - path: findings/code/warm-pulsator-candidates/epochs_1.csv
    label: Measurements, part 1 of 4, barycentric times
  - path: findings/code/warm-pulsator-candidates/epochs_2.csv
    label: Measurements, part 2 of 4, barycentric times
  - path: findings/code/warm-pulsator-candidates/epochs_3.csv
    label: Measurements, part 3 of 4, barycentric times
  - path: findings/code/warm-pulsator-candidates/epochs_4.csv
    label: Measurements, part 4 of 4, barycentric times
credit:
  observed_by: ESA Gaia (DPAC); ZTF; DESI; SDSS; Kepler K2; W. M. Keck Observatory (Keck Observatory Archive)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. All are catalogued as white dwarf candidates by Gentile Fusillo et al. (2021), the source of the temperatures, except that of J0021+0831 (Kilic et al. 2026).'
data:
  survey: Gaia DR4; ZTF; DESI; SDSS; Kepler K2
  release: Gaia DR4 epoch photometry; ZTF public light curves (through the SNAD viewer); public DESI DR1 and SDSS spectra (through SPARCL) and SDSS DR20 spectra; raw Keck spectra of J2338+5046 (Keck Observatory Archive); K2 campaign 18 short-cadence data
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). DESI DR1. SDSS. K2: NASA, via MAST at STScI. This research has made use of the Keck Observatory Archive (KOA), which is operated by the W. M. Keck Observatory and the NASA Exoplanet Science Institute (NExScI), under contract with the National Aeronautics and Space Administration; principal investigator of the Keck programmes: Prince.'
known_check:
  date: '2026-12-22'
  sources:
  - Texts and tables of about 110 papers on pulsating, magnetic, spinning and short-period white dwarfs, scanned by short name, position, Gaia number and TESS number
  - Period and variability tables on VizieR and Zenodo by position; Gaia DR3 and DR4 variability tables
  - AAVSO VSX, ADS full text by name, Skydex, and GitHub code search by Gaia number
  result: 'No period found for these 23. Gaia DR4 already labels 19 of them as variable white dwarfs, without a matching period, and J0841+2331 is marked variable in GALEX (Atlee et al. 2007). Two more stars of the same kind came out of the search but have public periods and are not claimed: see the text. Not checked: SIMBAD, which did not answer, and theses.'
reported_to: not yet
---

## Plain-language summary
White dwarfs are burnt-out stellar cores. In a narrow range of temperature they ring like bells, and their light flickers every few minutes. All 23 have the right periods, and 22 of them have about the right temperature; one may be too hot. For most of them we see only one period, and a spot on a fast-spinning star could give that too. Such ringing lets astronomers study the inside of a star.

## Methods
We searched the Gaia DR4 brightness measurements of 359,000 white dwarf candidates for periods of 2 to 72 minutes and tested the best peaks in ZTF. A fast wave can be fitted to a few dozen random points, so three tests guard against that:
- **Each survey alone.** Gaia and ZTF were each searched from 2 to 90 minutes, about 12 million trial periods. In 22 of 23 both give the same strongest period, within 0.004 seconds. In J1111+5105 Gaia alone finds it, while ZTF alone prefers another.
- **Timing.** The peaks in Gaia and ZTF fall within 0.12 of a cycle of each other in 22 stars. In four of these (J1911+3357, J2048+1144, J0438-1909, J0443-0704) the small difference is larger than its error. On average Gaia peaks about 7 seconds later than ZTF; we do not know why, and it does not affect the periods.
- **Blind test.** A second analysis with its own code got the light curves of these stars and of 25 decoys, unlabelled, with rules written beforehand. The decoys were stars whose Gaia period had failed in ZTF. It found our period in all 23 stars and passed no decoy. For J0913+7047, J0131+0222 and J2048+1144 one or two of its strict rules were not met, so these three are less secure.

## Results
- "Strength" says how much better a wave fits than a constant star (twice the gain in log-likelihood, all bands together). "Shuffled" is the highest strength in eight searches of the same measurements in random order, so it shows what noise alone reaches.
- "Size" is from the middle to the top of the wave, in thousandths of a magnitude (about 0.1 per cent each), in Gaia G, ZTF green and ZTF red.
- The error of a period includes half of the difference between Gaia alone and ZTF alone.

| Star | RA, Dec (deg) | G | Main period (s) | Size in G, g, r | Strength: here, next best, shuffled | Temperature (K) | Other periods |
| --- | --- | --- | --- | --- | --- | --- | --- |
| J0648+3414 | 102.22402, +34.24875 | 17.9 | 207.05001 ± 0.00001 | 12 ± 2, 12 ± 2, 8 ± 2 | 84, 49, 50 | 12,000 ± 600 | none seen |
| J1716+1807 | 259.08993, +18.12644 | 19.5 | 247.31034 ± 0.00002 | 22 ± 2, 32 ± 4, 27 ± 4 | 156, 78, 58 | 11,100 ± 1,500 | none seen |
| J1911+3357 | 287.96136, +33.96055 | 17.7 | 254.33913 ± 0.00003 | 12 ± 1, 16 ± 1, 12 ± 1 | 407, 278, 54 | 12,100 ± 300 | none seen |
| J0913+7047 | 138.46544, +70.78585 | 17.8 | 256.7178 ± 0.0002 | 2 ± 2, 9 ± 1, 8 ± 1 | 131, 90, 49 | 11,800 ± 400 | none seen |
| J1912+1908 | 288.10219, +19.14304 | 18.7 | 259.10305 ± 0.00002 | 21 ± 2, 20 ± 2, 16 ± 2 | 187, 96, 48 | 11,000 ± 400 | none seen |
| J2048+1144 | 312.16876, +11.74914 | 18.2 | 261.03378 ± 0.00006 | 18 ± 2, 28 ± 4, 17 ± 5 | 112, 51, 51 | 11,400 ± 400 | none seen |
| J1115+0915 | 168.87594, +9.25377 | 18.1 | 263.72423 ± 0.00002 | 26 ± 3, 23 ± 3, 22 ± 3 | 184, 97, 53 | 11,600 ± 700 | none seen |
| J2338+5046 | 354.67988, +50.76826 | 18.0 | 276.43974 ± 0.00002 | 20 ± 2, 25 ± 2, 17 ± 2 | 381, 197, 46 | 12,500 ± 600 | none seen |
| J0438-1909 | 69.59836, -19.15710 | 17.9 | 279.73764 ± 0.00002 | 21 ± 2, 20 ± 3, 17 ± 3 | 151, 76, 46 | 11,500 ± 600 | none seen |
| J0827+3004 | 126.86257, +30.06812 | 18.7 | 285.80367 ± 0.00001 | 31 ± 3, 34 ± 3, 29 ± 3 | 262, 132, 49 | 11,500 ± 1,100 | none seen |
| J0909-0927 | 137.26456, -9.46550 | 18.0 | 291.53154 ± 0.00004 | 26 ± 2, 31 ± 4, 31 ± 3 | 208, 133, 55 | 12,400 ± 800 | 260.888 s |
| J1828+3918 | 277.10991, +39.31204 | 18.6 | 303.21658 ± 0.00001 | 22 ± 2, 24 ± 2, 21 ± 2 | 390, 238, 52 | 12,400 ± 1,100 | 279.490 s |
| J0602+1543 | 90.57785, +15.72832 | 17.7 | 312.73127 ± 0.00003 | 22 ± 2, 30 ± 2, 22 ± 1 | 707, 443, 53 | 11,800 ± 700 | none seen |
| J0323-0659 | 50.96876, -6.99191 | 18.3 | 314.50264 ± 0.00001 | 33 ± 3, 33 ± 3, 27 ± 3 | 331, 238, 50 | 11,400 ± 1,000 | 286.169 s |
| J0443-0704 | 70.84307, -7.07309 | 17.3 | 317.48087 ± 0.00002 | 12 ± 1, 15 ± 2, 12 ± 1 | 235, 148, 50 | 11,600 ± 300 | none seen |
| J1439+2855 | 219.91184, +28.91952 | 18.2 | 326.86538 ± 0.00004 | 16 ± 2, 19 ± 2, 17 ± 2 | 188, 98, 49 | 11,300 ± 400 | none seen |
| J1111+5105 | 167.91903, +51.08998 | 19.6 | 328.98987 ± 0.00003 | 23 ± 3, 28 ± 6, 23 ± 7 | 84, 49, 54 | 9,700 ± 1,200 | none seen |
| J2219+2323 | 334.83678, +23.38938 | 19.2 | 341.12503 ± 0.00002 | 30 ± 3, 33 ± 3, 28 ± 3 | 303, 191, 48 | 11,500 ± 1,100 | none seen |
| J0924+5149 | 141.08415, +51.83122 | 19.2 | 343.89890 ± 0.00003 | 25 ± 3, 28 ± 3, 18 ± 3 | 158, 64, 52 | 12,200 ± 1,800 | none seen |
| J0841+2331 | 130.44717, +23.52855 | 18.7 | 363.0407 ± 0.0009 | 31 ± 3, 20 ± 3, 16 ± 4 | 138, 63, 60 | 11,400 ± 1,000 | 196.145, 314.470 s and more (K2) |
| J0411+5102 | 62.87058, +51.03584 | 17.1 | 414.69486 ± 0.00007 | 16 ± 2, 20 ± 1, 13 ± 1 | 373, 210, 49 | 12,000 ± 300 | 387.243 and 284.236 s |
| J0131+0222 | 22.77001, +2.37137 | 18.0 | 462.141 ± 0.002 | 32 ± 4, 19 ± 3, 36 ± 7 | 126, 107, 50 | 11,100 ± 500 | 313.168 s |
| J0021+0831 | 5.47222, +8.52829 | 19.0 | 569.63909 ± 0.00007 | 28 ± 3, 17 ± 3, 21 ± 4 | 109, 48, 51 | 31,500 ± 900 (Kilic et al. 2026) | none seen; helium lines |

**Independent support**
- **J0841+2331 (EPIC 212171731):** 363.04 s is also the strongest cycle in 51 days of one-minute Kepler K2 data, at 38 times the noise. K2 shows several more periods.
- **Second periods.** J0323-0659, J0909-0927, J0411+5102, J1828+3918 and J0131+0222 show further periods, mainly in ZTF; Gaia sees them weakly or, in J0411+5102, not at all. Several periods at once are typical of pulsation.
- **Spectra:** 13 of the 22 cooler stars have public SDSS or DESI spectra, all with broad hydrogen lines. In all 13 the lines are consistent with the range where such stars pulsate, but three are less clear. For J1912+1908 and J1716+1807 a hotter solution fits equally well. J0131+0222 fits the range only when the light of a neighbour is allowed for; without that, its lines suggest about 18,000 K. J2338+5046 also shows broad hydrogen lines, in our rough reduction of raw Keck spectra. From Gaia's own very coarse spectra, Vincent et al. (2024, arXiv:2308.05572) had already classed 20 of the 22 as hydrogen white dwarfs, at 10,500 to 13,600 K. J0021+0831 has three spectra, with helium lines.
- **Neighbour.** A star of magnitude 16.2 lies 3.1 arcseconds from J0131+0222 and adds some light to its spectra, and perhaps to its ZTF measurements.

**Not quite steady.** In J0913+7047, J0131+0222 and J0841+2331 Gaia alone and ZTF alone prefer periods that differ by 0.0004, 0.0034 and 0.0018 seconds. The likely reason is two or more waves very close in period, which these data cannot separate. At the listed period of J0913+7047 Gaia therefore shows almost no wave.

**Not claimed.** J0321+1410 (Romero et al. 2024) and J1748+3237 (Skydex entry `ztf-dr24-hats-30m-compact-stars-survey`, 22 December 2026) came out of the same search but have public periods.

## Discussion
Limits:
- For most stars we see one period only. Fast spin with a spot could look the same.
- The temperatures of the 22 cooler stars are estimates from colours and distance, with errors of 300 to 1,800 K. J1111+5105, at 9,700 ± 1,200 K, seems to lie below the usual range. Its DESI spectrum puts it inside, at about 11,300 K (our fit) to 11,600 K (Kilic et al. 2026, arXiv:2606.25377); their fit to its colours gives 12,900 ± 400 K.
- For J0021+0831 we list the published fit to its colours and distance (Kilic et al. 2026, arXiv:2602.07246). The same paper gets about 38,200 K from its spectrum, well above the range where helium white dwarfs are known to pulsate, so pulsation is less sure for this star.
- An hour or two of fast photometry would confirm each star and show its other periods.

## Corrections
- 2026-12-23: The entry said that nine of the 22 cooler stars have public spectra. With SDSS DR20, where we had not looked, it is 13. The temperature of J0021+0831 (26,600 ± 7,000 K) came from a hydrogen model and is replaced by a published one for helium. Added the DESI temperature of J1111+5105 and the neighbour of J0131+0222. The periods are unchanged.
- 2026-12-27: Title, claim and kind now state the measured periods and no longer call the stars probable pulsators; the cause is left open. The claim adds the blind test and that Gaia DR4 already labels 19 as variable. The periods are unchanged.
