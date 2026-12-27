---
id: magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas
name: '27 magnetic white dwarfs with a brightness wave of 9.9 minutes to 68 hours; for 20 we found no earlier period'
batch_count: 27
short_description: 27 magnetic white dwarfs that brighten and fade on a steady cycle; for 20 of them we found no earlier period
subtitle: 'shortest: WDJ090632.65+080716.16, 9.92 minutes'
claim: '27 white dwarfs known to be magnetic from their DESI spectra brighten and fade on a steady cycle; the strongest wave of each repeats every 9.92 minutes to 68.4 hours. Each shows the same period in Gaia DR4 (2014-2020) and in ZTF (2018-2025), with a half-range of 0.005 to 0.11 mag (0.5 to 10 per cent), and a second, separately written analysis finds the same period. Of 1,555 mismatched pairs of Gaia and ZTF data one passes the same search. ATLAS, not used to find them, shows the period at 4 sigma or more in 16 of the 27 stars. We found no earlier report of a period for 20 of them. Scholz et al. (2018) had measured 110 ± 3 minutes for J1603+1409, Manser et al. (2023) gave tentative periods for J1738+1441 and J1446+2826, Lawrie (2013) gave a rough one for J0142+1315, and two tables by Bustabad Alonso, put online about eight hours before this entry, hold the periods of J0006+0755, J1532+1535 and J1716+2850. Gaia DR4''s own table of inputs to its automatic classifier lists a matching, unvetted frequency for 17 of them. The listed period is that of the strongest wave, and the full cycle can be longer: the light repeats only after three listed periods in J2314-0642 (12.12 hours) and J0006+0755 (6.66 hours, a value already in a ZTF table by Bustabad Alonso of 2026-12-23), and after two in J1446+2826 (87.8 minutes) and J1133+7906 (69.8 hours). Light curves alone do not show what causes these cycles.'
claim_type: 'measurement: periods of catalogued stars (no prior report found for 20 of the 27 as of 2026-12-26)'
kind: periodic magnetic white dwarfs
uat:
- White dwarf stars
- Magnetic variable stars
- Stellar rotation
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-22'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/figure.webp
  figure_caption: 'Average brightness through each star''s listed period, two periods shown, in hundredths of a magnitude (about 1 per cent each), brighter upwards. Grey: Gaia G; blue: ZTF g; orange: ZTF r. Every star has one starting point for all three curves, so their agreement in step is real. Last row: the four stars whose light repeats only after two or three listed periods, over one full cycle; thin lines mark the listed periods.'
coords:
  ra_deg: 136.636322
  dec_deg: 8.12077433
  epoch_mjd: null
identifiers:
- Gaia DR4 584319855260594560
- Gaia DR4 4596271174644585344
- Gaia DR4 2561184621757144576
- Gaia DR4 4490483248223416576
- Gaia DR4 1281584774741482880
- Gaia DR4 297056259067445888
- Gaia DR4 3630648387747801088
- Gaia DR4 5181496271571251712
- Gaia DR4 1071531668189473408
- Gaia DR4 1191925545731159808
- Gaia DR4 1195463537927048320
- Gaia DR4 2746037712074342784
- Gaia DR4 1371714251131163264
- Gaia DR4 131490496782574976
- Gaia DR4 2631824086313300352
- Gaia DR4 2819049647845223424
- Gaia DR4 4610983121260366336
- Gaia DR4 815134803658484096
- Gaia DR4 4500606653642440448
- Gaia DR4 2587543763765699968
- Gaia DR4 3656469211440196736
- Gaia DR4 89110744507050624
- Gaia DR4 4575337950720459392
- Gaia DR4 1129892512736965888
- Gaia DR4 1486484367214724992
- Gaia DR4 844343428833081344
- Gaia DR4 2737921155893258496
summary_rows:
- label: Sample
  value: 787 magnetic white dwarfs, 70 with one period in both surveys
  dim: 31 left out as already published or posted, 27 listed here, 12 held back
- label: Chance matches
  value: 1 of 1,555 mismatched Gaia and ZTF pairs passes
- label: Third survey (ATLAS)
  value: '16 of 27 at 4 sigma or more'
  dim: tested at the known period only, rules set beforehand
- label: Periods
  value: 9.92 minutes to 68.4 hours
  dim: strongest wave; in at least four stars the full cycle is two or three times longer
reproduce:
  command: 'cd findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/ && uv run --with numpy --with pandas --with matplotlib --with pillow python make_figure.py'
  files:
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/README.md
    label: What each file is
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/periods.csv
    label: All 43 stars with positions, periods, amplitudes and every check
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/folds.csv
    label: Folded averages shown in the figure
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/make_figure.py
    label: Makes the figure
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/ATLAS_TEST.md
    label: Rules of the ATLAS test, written before the data arrived
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/k2.csv
    label: K2 brightness of J1339-0713 and J2314-0642
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/check_k2.py
    label: Finds the periods of both stars in K2
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/j2314-0642_epochs.csv
    label: Gaia and ZTF measurements of J2314-0642, barycentric times
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/check_j2314.py
    label: Shows that the period of J2314-0642 is 727.1 minutes
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/longer_cycles_epochs.csv
    label: Gaia and ZTF measurements of the six stars tested by check_longer_cycles.py, barycentric times
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/check_longer_cycles.py
    label: Tests whether the light repeats only after two or three listed periods (seconds)
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/j0803+1229_epochs.csv
    label: Gaia, ZTF and ATLAS measurements of WDJ0803+1229, barycentric times
  - path: findings/code/magnetic-white-dwarf-periods-gaia-dr4-ztf-atlas/check_j0803.py
    label: Finds its 26.647-minute cycle in each colour
  repo: null
  data_inputs: Public survey data, listed under data. Light curves are attached only for K2, the stars with longer cycles and WDJ0803+1229.
credit:
  observed_by: ESA Gaia (DPAC); ZTF; ATLAS; Pan-STARRS1; DESI; NASA K2; NASA TESS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. Three more stars found in the same search were published first by Flanagan (2026) and are not claimed here. The stars were classified as magnetic, with temperatures and masses, by Kilic et al. (2026a, b); the field strengths are from Moss et al. (2026). Period of J1603+1409: Scholz et al. (2018). Period of J2218-0000 and rough periods of J0142+1315 and J1333+0016: K. A. Lawrie (PhD thesis, University of Leicester, 2013). Earlier table values for J0006+0755, J1532+1535, J1716+2850 and J0804+1827: L. Bustabad Alonso (2026, Zenodo 25522074 and 25522086); the full cycle of J0006+0755 is in his table of 2026-12-23 (Zenodo 25558495). Tentative periods of J1738+1441 and J1446+2826: Manser et al. (2023).'
data:
  survey: Gaia DR4; ZTF; ATLAS; Pan-STARRS1; DESI; UKIDSS; VHS; K2; TESS
  release: Gaia DR4 epoch photometry; ZTF public light curves; ATLAS forced photometry on difference images (2015-2025); Pan-STARRS1 DR2; DESI DR1 (through the papers cited); K2 campaigns 12 and 17; TESS full-frame images, sectors 34, 44, 45, 46, 61, 71, 72 and 88
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; light curves read through the SNAD mirror (Malanchev et al. 2023). ATLAS: Tonry et al. 2018, Smith et al. 2020, Heinze et al. 2018, Shingles et al. 2021. Pan-STARRS1: Chambers et al. 2016, Magnier et al. 2016, Flewelling et al. 2016; via MAST at STScI. White dwarf parameters: Kilic et al. 2026 (arXiv:2602.07246, arXiv:2606.25377), Moss et al. 2026 (arXiv:2609.31565). K2: Howell et al. 2014, NASA, via MAST at STScI. TESS: Ricker et al. 2015, NASA, via MAST at STScI. UKIDSS DR11plus and VHS DR5 via the Astro Data Lab, UKIDSS LAS DR9 via VizieR.'
known_check:
  date: '2026-12-26'
  sources:
  - ADS full text for each star (names built from the position, Gaia numbers); arXiv titles on white dwarfs since 2026-12-09; AAVSO VSX by position
  - Gaia DR4 variability tables (short timescale, rotation modulation, eclipsing binary, compact companion, classifier features)
  - Period tables of Jewett et al. 2024, Hernandez et al. 2024, Oliveira da Rosa et al. 2024, Moss et al. 2025 and Lin et al. 2026 (all 147 stars)
  - The 39 period and candidate tables of Flanagan (Zenodo, 2026-12-08 to 2026-12-22), by Gaia number; OpenAlex by star name and Gaia number
  - Skydex (all entries and code files) and four other public repositories of Gaia DR4 searches, by Gaia number and name; Zenodo deposits on white dwarfs since 2026-12-02 (titles)
  - GitHub code search by Gaia number (2026-12-22; only catalogues without periods); ADS full text for the K2 numbers of J1339-0713 and J2314-0642 (no papers)
  - 2026-12-26, all 43 stars and WDJ0803+1229, Skydex (2,627 entries and their code files) by Gaia number, name and position; AAVSO VSX by position; ADS full text by Gaia number, by short name, by the seconds of the SDSS and DESI names, and by WD name; arXiv papers on magnetic white dwarfs since 2026-12-01; main tables of the Zenodo deposits on white dwarfs and Gaia DR4 since 2026-12-22, by Gaia number (a list of 46,337 dip candidates, record 25637048, was not read); GitHub code and Skydex pull requests for the stars added or changed on this day; tables 2.1 to 2.5 and A.1 of Lawrie (2013, PhD thesis, University of Leicester), by position; the period columns of five ZTF tables of white dwarfs by Bustabad Alonso (Zenodo 25522074, 25522086, 25558495, 25595970 and 25626130), by Gaia number; SIMBAD was offline
  result: 'No period found for 20 of the 27. Lawrie (2013, PhD thesis, University of Leicester, hdl.handle.net/2381/28179) gives 9.69 plus or minus 2.68 hours for J0142+1315 (here 16.35), and for two stars outside the 27 the thesis gives 3.493 plus or minus 0.004 hours, J2218-0000 (here 3.485), and 5.37 hours with anything from 3.7 hours to 2.1 days allowed, J1333+0016 (here 16.29 hours); we missed this until 2026-12-26. Two ZTF tables by Bustabad Alonso (Zenodo 25522074 and 25522086, 2026-12-22 10:14 UTC, about eight hours before this entry) list our periods of J0006+0755 and J1532+1535, sorted as false positives, and of J1716+2850, sorted as quiet; we missed this too until 2026-12-26. The second table also holds our period of J0804+1827 (193.87 minutes), a star outside the 27. For J0230+2953, J1435+3650, J1603+1409 and J2314-0642 the two tables give values one or two cycles a day away from ours (for J1435+3650 perhaps twice our period instead); these are not counted as earlier periods. His table of 2026-12-23 10:41 UTC (Zenodo 25558495), later than this entry but earlier than our test for longer cycles, gives 399.466 minutes for J0006+0755, the full cycle. Scholz et al. (2018, RNAAS 2, 27, arXiv:1802.02636) measured 110 plus or minus 3 minutes for J1603+1409 (here 108.580); we missed it until 2026-12-26 because the paper writes the name as SDSS 160357.93+140929.97. Manser et al. (2023, MNRAS 521, 4976, table 3) give tentative periods for two: 8.96 hours for J1738+1441, the same as here (8.961), and 0.75 hours for J1446+2826, where we find 0.7316; the two differ by one cycle a day. We had missed this paper at first. Three more stars of our list had been published by Flanagan (2026, Zenodo 10.5281/zenodo.25340876 and record 25480857) and were taken out: J0622+6935, J0218+1239 and J1841+5249. J0318+0345 was left out because Gaia DR4''s vari_short_timescale table gives its period (167.86 min). DR4''s vari_classifier_feature table, an unvetted input to its classifier, lists a matching frequency for 17 of the 27. Several of the stars are in papers on magnetic white dwarfs that report no period for them. Not checked: SIMBAD on the day (offline; its names were searched on 2026-12-17 for all but J0906+0807 and J0145+0445).'
reported_to: not yet
---

## Plain-language summary
A white dwarf is the hot core left behind by a dead star. A strong magnetic field can make its surface uneven, so that it brightens and fades slightly as it turns. We searched 787 magnetic white dwarfs for such a rhythm and kept a star only if a space telescope (Gaia) and a telescope on the ground (ZTF) agree on it. 27 stars passed. For 20 of them we found no earlier report of a period; a 2018 paper had measured one, a 2023 paper gives tentative ones for two, a 2013 thesis gives a rough one for another, and tables put online hours before this entry hold three more. The quickest wave repeats every 9.9 minutes, the slowest every 68 hours. In at least four stars the full pattern takes two or three waves to repeat.

## Introduction
How fast a magnetic white dwarf turns is a clue to where its field came from: two stars that merged, or one that aged alone. Periods are known for only a small part of the magnetic white dwarfs in the DESI survey (Kilic et al. 2026a, b; Moss et al. 2026).

## Methods
- **Search.** A sine wave was fitted at 2.9 million trial periods, from 4 minutes to 6.7 days, to Gaia G and separately to ZTF g and r. A star passes if both surveys prefer the same period (combined score above 24, each above 7). 70 stars pass. None of 786 mismatched pairs (Gaia data of one star, ZTF data of another) does, and one of 769 such pairs among ordinary white dwarfs, just above the limit. Of 770 ordinary white dwarfs searched in the same way, 7 pass.
- **Second analysis.** Separately written code, not given our periods, was run on the raw light curves of 92 unlabelled stars. It found the same period for 31 of our 43 candidates with no period known to us then, for 5 of 6 stars with published periods, and for none of 43 that had failed our search. A star is listed only if it passed. Four of the 31 are left out because their periods are already public: J0318+0345 in Gaia DR4, and three more published by Flanagan (2026), whose values for the strongest wave are confirmed here: J0622+6935 (8.527 minutes, seen in Gaia, ZTF and ATLAS; he also reports circular polarisation of up to 5 per cent in public Keck spectra), J1841+5249 (40.333 minutes; he notes that its cycles seem to alternate, and they do: Gaia and ZTF each show that the light repeats only after 80.666 minutes) and J0218+1239 (206.333 minutes).
- **Phase.** The search compares only periods, but in all 27 stars Gaia and ZTF also put the peak at the same point, within 0.07 of a cycle.
- **Third survey.** ATLAS was tested at the known period only, by rules written before the data arrived. At deliberately wrong periods, 13 of 2,880 fits reach 4 sigma.
- **Aliases.** Each period beats its neighbours one cycle per day or per year away by a wide margin (chi-square difference 32 or more).

## Results
T in kelvin, mass in solar masses, field in million gauss (Moss et al. 2026; read from their figures; "-" = not fitted). The ± is about half the width of the range of periods that fit nearly as well as the best one (chi-square within 9), and never given below 0.0001. The exact limits, the spectral types and the size of the wave in each band are in the attached table. The last column is the strength of the ATLAS signal in sigma.

| Star | Gaia DR4 | G | T | Mass | Field | Period (min) | ATLAS |
|---|---|---|---|---|---|---|---|
| J0906+0807 | 584319855260594560 | 18.8 | 16,716 | 1.20 | 3 | 9.9200 ± 0.0001 | 2.8 (expected 4.6) |
| J1746+2845 | 4596271174644585344 | 19.3 | 23,292 | 1.13 | 77 | 14.5585 ± 0.0001 | 2.7 (expected 3.3) |
| J0145+0445 | 2561184621757144576 | 20.0 | 14,950 | 0.92 | 140 | 23.9670 ± 0.0001 | 6.2 |
| J1723+0836 | 4490483248223416576 | 17.4 | 14,286 | 1.08 | 43 | 38.5003 ± 0.0001 | 2.8 (expected 3.8) |
| J1446+2826 | 1281584774741482880 | 18.2 | 8,594 | 0.87 | - | 43.8948 ± 0.0001 (full cycle 87.790) | 12.5 |
| J0125+2847 | 297056259067445888 | 19.4 | 10,727 | 0.99 | 133 | 50.3482 ± 0.0001 | 12.4 |
| J1339-0713 | 3630648387747801088 | 16.3 | 12,321 | 0.97 | 40 | 75.9971 ± 0.0002 | 2.6 (expected 5.6) |
| J0309-0619 | 5181496271571251712 | 19.3 | 23,667 | 1.28 | 118 | 89.4481 ± 0.0004 | 3.6 (expected 4.2) |
| J0959+7058 | 1071531668189473408 | 19.9 | 15,437 | 1.05 | 127 | 97.7850 ± 0.0004 | 2.5 (expected 3.2) |
| J1603+1409 | 1191925545731159808 | 18.3 | 9,463 | 0.90 | 53 | 108.5802 ± 0.0004 | 7.6 |
| J1532+1535 | 1195463537927048320 | 17.3 | 23,640 | 0.87 | 75 | 111.3320 ± 0.0004 | 7.9 |
| J0006+0755 | 2746037712074342784 | 17.9 | 8,712 | 0.75 | 11 | 133.1557 ± 0.0005 (full cycle 399.467) | 5.4 |
| J1552+3419 | 1371714251131163264 | 18.3 | 7,943 | 0.77 | 56 | 138.1776 ± 0.0003 | 7.3 |
| J0230+2953 | 131490496782574976 | 18.8 | 8,618 | 0.90 | 10 | 161.234 ± 0.001 | 4.02 |
| J2314-0642 | 2631824086313300352 | 18.7 | 8,437 | 0.68 | 12 | 242.373 ± 0.003 (true period 727.11) | 2.9 (expected 6.1) |
| J2311+1808 | 2819049647845223424 | 18.2 | 68,904 | 1.30 | 85 | 261.408 ± 0.001 | 13.6 |
| J1754+3846 | 4610983121260366336 | 17.6 | 6,447 | 0.69 | 8 | 283.385 ± 0.002 | 6.9 |
| J0935+4429 | 815134803658484096 | 18.1 | 23,947 | 1.15 | 134 | 404.469 ± 0.007 | 2.8 (expected 4.2) |
| J1738+1441 | 4500606653642440448 | 18.7 | 8,568 | 0.80 | - | 537.644 ± 0.009 | 4.9 |
| J0142+1315 | 2587543763765699968 | 17.9 | 14,364 | 0.72 | 4 | 981.12 ± 0.03 | 7.0 |
| J1437+0309 | 3656469211440196736 | 17.6 | 7,405 | 0.75 | - | 1358.14 ± 0.04 | 11.4 |
| J0233+2143 | 89110744507050624 | 18.6 | 21,118 | 1.07 | 15 | 1677.50 ± 0.09 | 5.4 |
| J1716+2850 | 4575337950720459392 | 18.8 | 10,889 | 0.90 | 149 | 1688.1 ± 0.1 | 4.05 |
| J1133+7906 | 1129892512736965888 | 17.7 | 7,157 | 0.59 | 1 | 2093.16 ± 0.10 (full cycle 4,186.4) | 6.3 |
| J1435+3650 | 1486484367214724992 | 18.0 | 6,952 | 0.67 | 9 | 2153.9 ± 0.2 | 3.3 (expected 6.2) |
| J1124+5642 | 844343428833081344 | 18.9 | 7,967 | 0.80 | - | 3673.8 ± 0.6 | 2.4 (expected 3.8) |
| J2227+1753 | 2737921155893258496 | 16.7 | 6,744 | 0.58 | 1 | 4103.7 ± 0.2 | 8.9 |

**Four periods with a history.** Scholz et al. (2018) watched J1603+1409 on four nights in 2015 and 2017 and found 110 ± 3 minutes; ours, 108.580, agrees. In one of their two three-colour nights blue light ran 0.2 of a cycle out of step with red; averaged over 2018 to 2025, ZTF g and r are in step (0.03 ± 0.03). Manser et al. (2023) found hydrogen emission in J1446+2826, list J1738+1441 as a possible case, and gave tentative periods for both. For J1738+1441 theirs, 8.96 hours, is confirmed. For J1446+2826 they give 0.75 hours. Our 0.7316 hours lies one cycle a day away from that. ZTF alone cannot choose between the two; Gaia, which is not tied to nights, clearly prefers ours (gain 189 against 11). They also measured the field of J1446+2826: 7.3 million gauss. Lawrie (2013, PhD thesis, University of Leicester) saw J0142+1315 vary in 30 measurements from October 2009, and gave 9.69 ± 2.68 hours. Our 981.12 minutes (16.35 hours) lies about one cycle a day away from that; Gaia and ZTF together clearly prefer ours to its one-day neighbours (chi-square difference above 130).

**In tables hours before this entry.** Two ZTF tables of white dwarfs by Bustabad Alonso (Zenodo [25522074](https://doi.org/10.5281/zenodo.25522074) and [25522086](https://doi.org/10.5281/zenodo.25522086)) went online on 2026-12-22, about eight hours before this entry. They list the same strongest period for J0006+0755 (133.156 minutes) and J1532+1535 (111.332 minutes), sorted as false positives, and for J1716+2850 (1.171 days, the same as ours within the steps of that search), sorted as quiet. The second table also holds our period of J0804+1827 (193.87 minutes), a star further down that we do not count. For J0230+2953, J1435+3650, J1603+1409 and J2314-0642 they give values one or two cycles a day away from ours (for J1435+3650 perhaps twice our period instead); we do not count these as earlier periods.

**Found again since.** Three later ZTF tables by the same author hold the listed period of 11 of the 27 stars: J0906+0807, J1532+1535, J1603+1409, J1738+1441 and J1754+3846 (Zenodo [25558495](https://doi.org/10.5281/zenodo.25558495), 2026-12-23), J0233+2143, J1133+7906 and J2227+1753 ([25595970](https://doi.org/10.5281/zenodo.25595970), 2026-12-24), and J0959+7058, J1746+2845 and J2311+1808 ([25626130](https://doi.org/10.5281/zenodo.25626130), 2026-12-25). They count J0233+2143, J2227+1753 and J2311+1808 as detections and sort the others as false positives or quiet. The table of 2026-12-23 also gives 399.466 minutes for J0006+0755, the full cycle described below, sorted as a false positive; it was online before we tested this star for longer cycles.

By the rule set beforehand, ATLAS reaches 4 sigma in 16 of the 27 stars. We later removed outlying points; then 17 reach it (J0230+2953 and J1716+2850 only just), and the table gives these values. Of the other 10, ATLAS is too shallow for J1746+2845, J1723+0836, J0959+7058 and J1124+5642 and borderline for J0309-0619 and J0935+4429. J1339-0713, J2314-0642, J1435+3650 and J0906+0807 show only half to 60 per cent of the strength we expected; J1435+3650 and J0906+0807 are the least certain stars in the list (for the other two see K2, below).

**K2 data for two stars.** The K2 mission watched J1339-0713 for 67 days in 2018 and J2314-0642 for 79 days in 2016 and 2017, without breaks at night. Leaving out the spacecraft's 5.9-hour thruster cycle, the strongest period in each is the listed one: 75.9987 ± 0.0023 and 242.369 ± 0.006 minutes.

For **J2314-0642** the listed period is only a third of the true one. K2 also shows waves of 727, 364, 182 and 145 minutes, which are 1, 1/2, 1/4 and 1/5 of 727.11 ± 0.01 minutes (12.12 hours). Gaia and ZTF show the 727- and 182-minute waves too; none of 1,000 random periods does as well as either. So the pattern on this star repeats every 12.12 hours and has three uneven bumps. K2 shows no such longer cycle in J1339-0713.

**Longer cycles in Gaia and ZTF.** All 27 stars were tested for extra waves at one half and one third of the listed frequency, against random periods (`check_longer_cycles.py` for the stars in this table). ATLAS and ZTF i were kept out and used as a check; the last column is the size of the extra waves there, as a share of the one predicted.

| Star | Full cycle | Gain in chi-square (0.1% of random periods reach) | Size in ATLAS and ZTF i |
|---|---|---|---|
| J0006+0755 | 3 waves, 399.467 ± 0.002 min | 147 (29) | 0.60 ± 0.12 |
| J2314-0642 | 3 waves, 727.12 ± 0.01 min | 61 (27) | 0.78 ± 0.23 |
| J1446+2826 | 2 waves, 87.790 min | 47 (18) | 1.15 ± 0.20 |
| J1133+7906 | 2 waves, 4,186.4 ± 0.2 min | 72 (18) | 0.77 ± 0.25 |
| J1754+3846 | perhaps 2 waves, 566.77 min | 39 (23) | 0.14 ± 0.34 |

The double cycles are less secure than the triple ones: for J1446+2826, ZTF alone shows it only weakly (2 of 1,000 random periods do as well), and when alternate waves are compared directly between Gaia and ZTF, shuffled waves agree as well in 5 per cent of trials (1 per cent for J1133+7906). J1124+5642 and J0906+0807 show only hints of a double cycle. Of the other 20 stars, 12 show no extra wave above about half the main one; in the other 8 we could have missed one.

**A star this search misses.** WDJ0803+1229 (Gaia DR4 653051877600013312, G 17.4) is one of the 787, but Gaia's wide G band shows no wave. ZTF does: 26.6474 ± 0.0001 minutes, with blue and red half a cycle out of step (12.3 ± 1.5 thousandths of a magnitude in g, 6.2 ± 1.1 in r). ATLAS, not used to find it, shows the same wave in orange light (9.2 ± 1.6), in step with ZTF r. Eight TESS sectors do not show it clearly, although the large wave in ZTF i (29.5 ± 5.7) suggested that they would. We found no earlier report of this period; Lawrie (2013) looked for one in 15 measurements from March 2010 and found nothing significant. Külebi et al. (2009), Hardy et al. (2023) and Moss et al. (2026) measured its field: 34 to 41 million gauss. Ludan (2026, Skydex `white-dwarfs-opposite-colours`) lists other stars with colours out of step.

The sparser Pan-STARRS data show the period in 8 of the 27 stars.

**Seen in a third survey, but not counted.** Five more stars passed our search but not the second analysis: J2217+2720 (6.8239 minutes, Pan-STARRS), J0804+1827, J2218-0000, J0013+2401 and J1333+0016 (all ATLAS). Two of these were known to vary. For J2218-0000 (also in Gentile Fusillo et al. 2016) Lawrie (2013) had measured 3.493 ± 0.004 hours, close to our 3.485 (209.110 minutes); for J1333+0016 the thesis gives 5.37 hours but allows anything from 3.7 hours to 2.1 days, and ours is 16.29 hours. Their values are in the attached table.

**Held back.** J0717+3547, J0722+6226, J0257+0308, J2208-0154, J1310+6746, J0847+1206 and J1458+2035 passed only our search.

## Discussion
The cycle is most likely rotation, but light curves alone do not prove it. Of the 26 stars whose published period we knew when we made this list, four came out at half that value, because two bright spots give two peaks per turn, and one came out at neither. J1446+2826 and J1133+7906 are such half values here, and others may be too. A close companion could also give such a cycle: 2QZ J1302+0149, found in the same search and posted separately, is probably a binary. Infrared brightness, which we have for 8 of the stars, shows no sign of a companion; for J1603+1409, Scholz et al. (2018) rule out one hotter than about 1,000 K. One hint in favour of spots: Moss et al. (2026) could fit the spectrum of J0906+0807 only with a patchy magnetic surface. J0125+2847 deserves the most care: it has one of the largest amplitudes, and Gaia's automatic classifier calls it a cataclysmic variable (score 0.75). Spectra taken through one cycle would settle both questions.

## Corrections
- 2026-12-27: Title and short description now say that we found no earlier period for 20 of the 27 stars. Title and claim now give 9.9 minutes to 68 hours as the range of the strongest waves; a full cycle can be longer. The claim no longer calls the rotation of a spotted star the most likely cause, and names the test with mismatched pairs. The measurements are unchanged.
- 2026-12-26: The entry had said that we knew no earlier period for J1603+1409. That was wrong: Scholz et al. (2018) had measured it. We had also missed the thesis of Lawrie (2013), which gives a rough period for J0142+1315 and a good one for J2218-0000, a star the entry had called variable without a known period; and two tables by Bustabad Alonso, about eight hours older than this entry, that hold the periods of J0006+0755, J1532+1535 and J1716+2850. In the K2 paragraph, the waves that Gaia and ZTF confirm are now named correctly: 727 and 182 minutes. The ± in the table was described wrongly and is now explained. New: a test of all 27 stars for longer cycles (J0006+0755 repeats after three listed periods, a value already in a table by Bustabad Alonso of 2026-12-23; J1446+2826 and J1133+7906 after two, J1754+3846 perhaps after two), the last row of the figure, and WDJ0803+1229.
- 2026-12-22: Added K2 data for J2314-0642. Its period is 727.11 minutes, three times the listed value; the entry had said that true periods can be twice the listed ones. The star was also among the least certain in the list, and no longer is.
- 2026-12-22: The entry had said that no earlier period was known for any of the 27 stars. Manser et al. (2023) had given tentative ones for J1738+1441 (confirmed here) and J1446+2826 (ours differs by one cycle a day). We had missed that; both are now credited.
