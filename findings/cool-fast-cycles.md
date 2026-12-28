---
id: cool-fast-cycles
name: '16 cool white dwarfs whose light repeats every 6 to 83 minutes'
short_description: 16 cool white dwarfs brighten and fade every 6 to 83 minutes; Gaia and ZTF, searched separately, agree on all 16
claim: 'Sixteen cool white dwarfs (7,400 to 10,000 K by catalogue estimates) each vary by about 0.7 to 5 per cent either way with one steady period between 5.95 and 54.5 minutes; in two stars alternate cycles differ, so the full cycle is twice as long: 83.4 minutes in J1112+3943 and 15.5 minutes in J0749+7032. Gaia DR4 (2014-2020) and ZTF (2018-2025), searched separately over 2 to 90 minutes, give the same strongest period in all 16. We found no earlier report of a period for 15 of these stars; for J1112+3943 a table by Bustabad Alonso, put online about 16 hours before this entry, already lists the full cycle, sorted as quiet. They are too cool for the known kinds of pulsation, with one or two borderline cases. In J1131+2421 the magnetic lines of the spectrum change in step with the light, which shows that the star rotates; for the others the cause is open.'
claim_type: 'measurement: periods of catalogued stars (as of 2026-12-26 no prior report found for 15 of the 16; J1112+3943 has an earlier table row, see the text)'
kind: periodic cool white dwarfs
uat:
- White dwarf stars
- Stellar rotation
- Magnetic variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-22'
batch_count: 16
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/cool-fast-cycles/figure.webp
  figure_caption: 'Brightness folded on each period, two cycles shown, brighter upwards. Blue: Gaia. Orange: ZTF. Points are averages in eighths of a cycle, lines are one fitted wave. Both surveys use the same clock and the same period, so the match in timing is a test, not a choice. J1112+3943 and J0749+7032 are folded on the listed wave, half their full cycle.'
coords:
  ra_deg: 210.919828
  dec_deg: 33.140667
  epoch_mjd: null
identifiers:
- WDJ140340.75+330826.58
- Gaia DR4 1481704760106729856
- WDJ130534.09+471237.21
- Gaia DR4 1554238511398834688
- WDJ095154.66+054845.10
- Gaia DR4 3850371557331991168
- WDJ074914.29+703232.33
- Gaia DR4 1098303505015560832
- WDJ122205.26+302319.17
- Gaia DR4 4014980817515382016
- WDJ141904.67+110306.27
- Gaia DR4 1225189552042779904
- WDJ034110.53+190800.40
- Gaia DR4 57021123989934464
- WDJ063422.43-133030.80
- Gaia DR4 2951667930026825216
- WDJ102353.87+331940.15
- Gaia DR4 749177746806827264
- WDJ083443.94-040111.21
- Gaia DR4 3071743052273962240
- WDJ113341.37+240221.91
- Gaia DR4 3993055975837259136
- WDJ012500.61+181140.39
- Gaia DR4 2593884960855727872
- WDJ111214.30+394351.26
- Gaia DR4 765337883380031744
- WDJ031449.26+543927.24
- Gaia DR4 447553390590937984
- WDJ044515.83+015103.75
- Gaia DR4 3232556557800474752
- WDJ113136.70+242122.92
- Gaia DR4 3993131253729057408
summary_rows:
- label: Shortest period
  value: 357.1969 s (5.95 min), J1403+3308
- label: Longest cycle
  value: 83.4 min, J1112+3943
- label: Same strongest period in Gaia alone and in ZTF alone
  value: 16 of 16
- label: Found again in a blind test
  value: 16 of 16
  dim: none of 20 decoy stars passed
reproduce:
  command: cd findings/code/cool-fast-cycles/ && uv run --with numpy,pandas python check_cycles.py && uv run --with numpy python check_spin.py && uv run --with numpy,pandas python check_longer_cycles.py
  files:
  - path: findings/code/cool-fast-cycles/check_cycles.py
    label: Size and timing of each wave in Gaia and ZTF (seconds); full search of one star, also with each survey alone (two minutes)
  - path: findings/code/cool-fast-cycles/epochs_1.csv
    label: Measurements of the first eight stars; times corrected to the barycentre (Gaia) or to the Sun (ZTF), at most 5 seconds apart
  - path: findings/code/cool-fast-cycles/epochs_2.csv
    label: Measurements of the other eight
  - path: findings/code/cool-fast-cycles/check_longer_cycles.py
    label: Tests whether the light repeats only after two listed periods (all 16 stars, about a minute)
  - path: findings/code/cool-fast-cycles/check_spin.py
    label: 'J1131+2421: search for the period in the spectra alone, with shifted nights and a control star (under a minute)'
  - path: findings/code/cool-fast-cycles/spectra_J1131+2421.csv
    label: '15 SDSS exposures of J1131+2421, 20 Å bins with errors, vacuum wavelengths, barycentric times'
  - path: findings/code/cool-fast-cycles/spectra_J1133+2402.csv
    label: 'The same 15 exposures for the control star J1133+2402'
credit:
  observed_by: ESA Gaia (DPAC); ZTF; DESI; SDSS; LAMOST; ATLAS; Pan-STARRS1
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. All 16 are catalogued as white dwarf candidates by Gentile Fusillo et al. (2021), the source of the temperatures and masses.'
data:
  survey: Gaia DR4; ZTF; DESI; SDSS; LAMOST; ATLAS; Pan-STARRS1
  release: Gaia DR4 epoch photometry; ZTF public light curves (through the SNAD viewer); public DESI and SDSS DR17 spectra (through SPARCL); SDSS DR20 spectra; one LAMOST spectrum (number 470108248); ATLAS forced photometry and Pan-STARRS1 DR2 (test of longer cycles only)
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). ATLAS: Tonry et al. 2018, Smith et al. 2020, Heinze et al. 2018, Shingles et al. 2021. Pan-STARRS1: Chambers et al. 2016, Magnier et al. 2016, Flewelling et al. 2016; via MAST at STScI. DESI DR1. SDSS and SDSS-V (www.sdss.org). LAMOST: Guoshoujing Telescope (the Large Sky Area Multi-Object Fiber Spectroscopic Telescope, LAMOST) is a National Major Scientific Project built by the Chinese Academy of Sciences, funded by the National Development and Reform Commission, and operated by the National Astronomical Observatories, Chinese Academy of Sciences.'
known_check:
  date: '2026-12-26'
  sources:
  - Texts and tables of about 70 papers on magnetic, spinning and short-period white dwarfs, scanned by short name; among them Manser et al. 2023, Oliveira da Rosa et al. 2024, Hernandez et al. 2024, Moss et al. 2025, Lin et al. 2026, Swan et al. 2026, Burdge & Householder 2026
  - ADS full text by name; period tables on Zenodo (Flanagan, Sharma, van Roestel) and Gaia DR3 and DR4 variability tables, by Gaia number or position
  - AAVSO VSX, Skydex (entries and data files), and GitHub code search by Gaia number
  - 'First searched on 2026-12-22. Repeated on 2026-12-26: Skydex and its pull requests, ADS full text, new arXiv papers, Zenodo, GitHub code, AAVSO VSX'
  result: 'No earlier period found for 15 of these 16. For J1112+3943 an earlier table by Bustabad Alonso (Zenodo 25522086, 2026-12-22 10:14 UTC, about 16 hours before this entry) lists 5,001.78 s, our full cycle; we had missed it. Eight more stars of the same kind came out of the search but have public periods and are not claimed: see the text. SIMBAD answered for only a few stars on the day, so its reference lists are mostly unchecked; on 2026-12-26 it was offline. New on 2026-12-26: a second table by Bustabad Alonso, put on Zenodo after this entry, holds the period of nine of these stars and the full cycle of a tenth, see the text.'
reported_to: not yet
---

## Plain-language summary
White dwarfs are burnt-out stellar cores. Most turn once in hours or days. These 16 brighten and fade every 6 to 83 minutes, like clockwork, for over ten years. They are too cool to pulsate the way hotter white dwarfs do. The spectra of one of them show that it spins in step with its light. The others may also be spinning fast with one side darker than the other, but that is not shown yet. White dwarfs can spin that fast after two of them merge, or after a star swallows a close companion.

## Methods
We searched the Gaia DR4 brightness measurements of 359,000 white dwarf candidates for periods of 2 to 72 minutes. The best peaks were tested in ZTF. For this list we took the clear cases with a catalogue temperature below about 10,000 K.

A fast wave can be fitted to a few dozen random points, so three tests guard against that:
- **Each survey alone.** Gaia and ZTF were each searched from 2 to 90 minutes, about 12 million trial periods. In all 16 stars both give the same strongest period; in J1112+3943, ZTF alone hardly prefers it over twice that length, the full cycle.
- **Timing.** At that period, Gaia and ZTF put the peak at the same moment, within 0.07 of a cycle in 14 stars. In J0749+7032 and J0445+0151 it differs by 0.10 ± 0.03 and 0.12 ± 0.03; the surveys use different colours, which may be the reason.
- **Blind test.** A second analysis with its own code got the light curves of these stars and of 20 decoys, unlabelled, with rules written beforehand. It found all 16 at the same period and passed none of the decoys.

## Results
- "Strength" says how much better a wave fits than a constant star (twice the gain in log-likelihood, all bands together). "Shuffled" is the highest strength in eight searches of the same measurements in random order, so it shows what noise alone reaches.
- "Size" is from the middle to the top of the wave, in thousandths of a magnitude (about 0.1 per cent each), in Gaia G, ZTF green and ZTF red.
- The error of a period includes half of the difference between Gaia alone and ZTF alone.

| Star | RA, Dec (deg) | G | Period (s) | Size in G, g, r | Strength: here, next best, shuffled | Temperature (K) | Mass | Spectrum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| J1403+3308 | 210.91983, +33.14067 | 19.6 | 357.19686 ± 0.00010 | 24 ± 3, 34 ± 6, 21 ± 5 | 115, 50, 55 | 8,800 ± 900 | 0.87 ± 0.17 | no lines |
| J1305+4712 | 196.39218, +47.21035 | 19.2 | 396.52731 ± 0.00004 | 28 ± 2, 33 ± 5, 19 ± 4 | 171, 59, 60 | 8,200 ± 600 | 0.76 ± 0.13 | no lines |
| J0951+0548 | 147.97740, +5.81248 | 19.1 | 398.04871 ± 0.00003 | 32 ± 3, 27 ± 5, 26 ± 3 | 171, 90, 49 | 7,400 ± 500 | 0.65 ± 0.13 | no lines |
| J0749+7032 | 117.31018, +70.54217 | 19.1 | 463.9533 ± 0.0001 (full cycle 927.907) | 16 ± 2, 28 ± 5, 20 ± 4 | 102, 49, 50 | 7,700 ± 500 | 0.80 ± 0.12 | no lines |
| J1222+3023 | 185.52176, +30.38851 | 19.0 | 581.98380 ± 0.00007 | 48 ± 3, 58 ± 4, 37 ± 5 | 345, 150, 50 | 8,400 ± 600 | 0.80 ± 0.14 | hydrogen, noisy |
| J1419+1103 | 214.76940, +11.05172 | 17.6 | 1066.9962 ± 0.0003 | 13 ± 1, 14 ± 1, 10 ± 1 | 198, 105, 49 | 8,600 ± 200 | 0.79 ± 0.04 | no lines |
| J0341+1908 | 55.29395, +19.13329 | 15.9 | 1402.6574 ± 0.0003 | 8 ± 1, 9 ± 1, 7 ± 1 | 287, 144, 53 | 9,300 ± 100 | 0.39 ± 0.01 | none found |
| J0634-1330 | 98.59331, -13.50861 | 18.9 | 1427.2525 ± 0.0005 | 22 ± 2, 21 ± 5, 18 ± 4 | 122, 47, 50 | 8,800 ± 500 | 0.76 ± 0.11 | none found |
| J1023+3319 | 155.97419, +33.32755 | 17.8 | 1567.4165 ± 0.0004 | 29 ± 2, 36 ± 5, 17 ± 4 | 185, 59, 52 | 8,600 ± 300 | 0.80 ± 0.06 | no lines |
| J0834-0401 | 128.68284, -4.01976 | 18.9 | 1772.0848 ± 0.0007 | 28 ± 2, 33 ± 6, 24 ± 4 | 143, 71, 54 | 9,100 ± 1,000 | 0.91 ± 0.16 | hydrogen |
| J1133+2402 | 173.42203, +24.03933 | 19.2 | 2190.593 ± 0.001 | 30 ± 3, 28 ± 4, 13 ± 5 | 102, 50, 51 | 7,400 ± 700 | 0.50 ± 0.17 | hydrogen |
| J0125+1811 | 21.25235, +18.19465 | 17.2 | 2240.594 ± 0.007 | 14 ± 1, 19 ± 3, 10 ± 3 | 170, 60, 45 | 8,700 ± 200 | 0.83 ± 0.04 | hydrogen |
| J1112+3943 | 168.05954, +39.73079 | 18.7 | 2500.934 ± 0.002 | 23 ± 2, 34 ± 5, 17 ± 4 | 125, 83, 49 | 8,700 ± 500 | 0.79 ± 0.10 | no lines |
| J0314+5439 | 48.70527, +54.65773 | 17.9 | 2663.645 ± 0.002 | 10 ± 1, 7 ± 2, 10 ± 1 | 137, 64, 45 | 9,300 ± 300 | 0.88 ± 0.05 | none found |
| J0445+0151 | 71.31619, +1.85099 | 19.1 | 3111.931 ± 0.004 | 28 ± 3, 37 ± 6, 31 ± 5 | 124, 63, 48 | 7,800 ± 500 | 0.78 ± 0.12 | hydrogen |
| J1131+2421 | 172.90291, +24.35623 | 18.0 | 3270.265 ± 0.002 | 17 ± 2, 16 ± 2, 13 ± 2 | 186, 92, 47 | 10,000 ± 500 | 0.82 ± 0.08 | hydrogen, field of 78 ± 15 MG (Amorim et al. 2023) |

- **Full cycle twice as long:** in J1112+3943 and J0749+7032 alternate cycles differ, so the full cycles are 5,001.87 s (83.4 minutes) and 927.907 s (15.5 minutes). For J0749+7032 the double cycle improves the fit by 37 in chi-square, more than any of 10,000 random periods. Gaia alone shows it; in ZTF alone 7 of 1,000 random periods do as well; ATLAS, ZTF i and Pan-STARRS are too weak to decide. J0125+1811 may be the same (4,481.19 s), but only Gaia shows it clearly, and ZTF i and Pan-STARRS do not support it; J0634-1330 is a borderline case. Eleven of the other 12 stars have no such extra wave above half the size of the main one; for J1403+3308 the data are too weak to tell (`check_longer_cycles.py`).
- **Tables with the same periods:** a ZTF table of 42,231 white dwarfs by Luis Bustabad Alonso ([25522086](https://doi.org/10.5281/zenodo.25522086)), put on Zenodo about 16 hours before this entry, already held the full cycle of J1112+3943. It gives 5,001.78 s as the strongest period between 58 minutes and 10 days, the same as ours within the steps of that search (about 0.5 s), and sorts the star as quiet. Hours after this entry appeared, he put a ZTF period search of 48,487 white dwarfs on Zenodo ([25558495](https://doi.org/10.5281/zenodo.25558495)). It lists our period for nine of these stars and the full cycle for J1112+3943 (5,001.86 s), but sorts all ten as quiet or as false alarms.
- **Spectra:** seven stars show no lines and five show hydrogen lines without clear splitting. J1131+2421 is a known magnetic white dwarf. For three stars we found no spectrum in SDSS, DESI or LAMOST. Kilic et al. (2026, arXiv:2606.25377) had already published types for seven of the 16. From Gaia's own low-resolution spectra, Vincent et al. (2024, arXiv:2308.05572) had given hydrogen types to J0125+1811, J0445+0151 and the three stars for which we found no other spectrum. SDSS spectra give about 9,200 K for J1133+2402, hotter than the catalogue value.
- **J1131+2421 rotates:** in 15 public SDSS exposures from five nights in 2021 (DR20, field 15294) its magnetic lines change in step with the 54.5-minute light cycle. The best period in the spectra alone is 3,270.3 s, the period of the light (`check_spin.py`). A one-day alias at 3,150.7 s fits worse, but only by a little if one of the nights is left out. J1133+2402, taken in the same exposures, shows nothing at that period.

**Not claimed.** Eight more cool stars came out of the same search, but periods for them are public: J1616+5410, J0752+4724 and J1446+2826 (Manser et al. 2023), J2223+2319 and J1852+1833 (Moss et al. 2025; the second at its true period in Burdge & Householder 2026), and J1620+1256, J0002+0935 and J1003+3543 (Lin et al. 2026).

## Discussion
We know of about ten published white dwarfs this cool that repeat within 30 minutes. Most are magnetic, and magnetic spots are the usual explanation. Only one of our 16 has a measured field.

Limits:
- Light curves alone do not prove rotation; of these 16, only J1131+2421 has spectra that show it. If two opposite sides look alike, the true rotation is twice as long.
- By temperature, J1131+2421 (10,000 ± 500 K) lies nearest to the pulsating white dwarfs, but its spectra show rotation. J0341+1908, the next nearest, also has a low catalogue mass, 0.39, which may mean that it is a close pair; Gaia lists a 5.8-day orbit for it.
- Temperatures and masses are estimates from colours and distance. They assume hydrogen atmospheres and single stars.
- Burdge & Householder (2026, arXiv:2612.20959) count 132 white dwarf candidates with periods below 30 minutes in the same Gaia data without listing them all. Some of ours may be among them.
- Spectra taken through one cycle would show whether the others are magnetic.

## Corrections
- 2026-12-27: Short description, claim and summary now state the measured periods and no longer call fast rotation the likeliest cause: it is shown for J1131+2421 only, and the cause is open for the other 15. The measurements are unchanged.
- 2026-12-26: The full cycle of J0749+7032 is 927.907 s, twice the listed wave. The entry had called this only a weaker sign. Added two tables by Luis Bustabad Alonso with the same periods; the first is older than this entry and already held the full cycle of J1112+3943, which we had missed. The attached ZTF times were labelled barycentric but are corrected to the Sun (at most 5 seconds different; no result changes).
- 2026-12-23: The entry gave "none found" for the spectra of J1133+2402, J0445+0151 and J0125+1811. Public spectra exist: SDSS DR20 for the first two and LAMOST for the third, all with hydrogen lines. Added the test on SDSS exposures that shows the rotation of J1131+2421.
