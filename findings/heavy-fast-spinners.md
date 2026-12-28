---
id: heavy-fast-spinners
name: 'Five heavy white dwarf candidates whose light repeats every 6 to 34 minutes'
short_description: Five white dwarf candidates of about 1.0 to 1.3 solar masses vary every 6.4, 7.1, 10.7, 19.6 and 33.7 minutes
claim: 'The white dwarf candidates WDJ0724+2102, WDJ0224+7030, WDJ0411+6709 and WDJ1948+2045 each vary with one steady period: 6.3782, 10.7420, 19.5618 and 33.7077 minutes. Gaia DR4 and ZTF, searched separately, give the same strongest period. In a fifth star, WDJ0630-0135, the period (7.1209 minutes) comes from Gaia and ZTF searched together, and ATLAS confirms it. Catalogue estimates put the masses at about 1.0 to 1.3 solar masses. Two public SDSS spectra show that WDJ0724+2102 is a magnetic white dwarf, with about 12 to 14 million gauss averaged over its visible surface. Whether the cause is spin, pulsation or a close companion is not settled for any of the five.'
claim_type: 'measurement: new periods of five catalogued white dwarf candidates (none found published as of 2026-12-22)'
kind: periodic heavy white dwarf candidates
uat:
- White dwarf stars
- Stellar rotation
- Periodic variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-22'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/heavy-fast-spinners/figure.webp
  figure_caption: 'Brightness folded on each period, two cycles shown, brighter upwards. Grey: single measurements. Blue: averages in tenths of a cycle. Line: one fitted wave; its half range is given above each panel in thousandths of a magnitude. Zero is the maximum in Gaia G.'
coords:
  ra_deg: 111.003004
  dec_deg: 21.040328
  epoch_mjd: null
identifiers:
- WDJ072400.75+210225.85
- Gaia DR4 865837300609072640
- WDJ022441.09+703003.99
- Gaia DR4 545236511860516608
- WDJ041145.14+670906.51
- Gaia DR4 490384797328840960
- WDJ194859.63+204512.60
- Gaia DR4 1826576885785685632
- WDJ063039.44-013507.60
- Gaia DR4 3119030715220264832
summary_rows:
- label: WDJ0724+2102
  value: 382.6899 s (6.3782 min)
  dim: about 1.08 ± 0.09 solar masses, 174 pc
- label: WDJ0224+7030
  value: 644.5208 s (10.7420 min)
  dim: about 1.00 ± 0.05 solar masses, 153 pc
- label: WDJ0411+6709
  value: 1173.705 s (19.5618 min)
  dim: about 1.23 ± 0.04 solar masses, 177 pc
- label: WDJ1948+2045
  value: 2022.463 s (33.7077 min)
  dim: about 1.25 ± 0.03 solar masses, 147 pc
- label: WDJ0630-0135
  value: 427.2553 s (7.1209 min)
  dim: about 1.32 ± 0.08 solar masses, 146 pc
reproduce:
  command: 'cd findings/code/heavy-fast-spinners/ && uv run --with numpy,pandas,scipy python check_periods.py epochs.csv && uv run --with numpy python measure_field.py'
  files:
  - path: findings/code/heavy-fast-spinners/epochs.csv
    label: All measurements used, barycentric times
  - path: findings/code/heavy-fast-spinners/check_periods.py
    label: Blind search of Gaia, of ZTF and of both together, then one period for both (several minutes, up to 4 GB of memory)
  - path: findings/code/heavy-fast-spinners/check_atlas.py
    label: ATLAS test at the period and time fixed by Gaia and ZTF (seconds)
  - path: findings/code/heavy-fast-spinners/atlas_J0724+2102.csv
    label: ATLAS measurements of WDJ0724+2102
  - path: findings/code/heavy-fast-spinners/atlas_J0224+7030.csv
    label: ATLAS measurements of WDJ0224+7030
  - path: findings/code/heavy-fast-spinners/atlas_J0411+6709.csv
    label: ATLAS measurements of WDJ0411+6709
  - path: findings/code/heavy-fast-spinners/atlas_J0630-0135.csv
    label: ATLAS measurements of WDJ0630-0135
  - path: findings/code/heavy-fast-spinners/atlas_J1948+2045.csv
    label: ATLAS measurements of WDJ1948+2045
  - path: findings/code/heavy-fast-spinners/measure_field.py
    label: 'Field of WDJ0724+2102 from two SDSS spectra: scan from 1 to 60 million gauss, each night and each line alone, scrambled spectra as control (about ten seconds)'
  - path: findings/code/heavy-fast-spinners/spectrum_J0724+2102.csv
    label: 'SDSS DR20 spectra of WDJ0724+2102 from 2025-01-01 and 2025-01-02, original sampling, 3800 to 9200 A, observed wavelengths in vacuum'
  - path: findings/code/heavy-fast-spinners/hydrogen_lines.csv
    label: 'Hydrogen line positions and strengths from 0 to 60 million gauss, our own calculation (vacuum wavelengths)'
credit:
  observed_by: ESA Gaia (DPAC); ZTF; ATLAS; SDSS; W. M. Keck Observatory (public archive)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. All five are catalogued as white dwarf candidates by Gentile Fusillo et al. (2021), the source of the masses, temperatures and distances.'
data:
  survey: Gaia DR4; ZTF; ATLAS; SDSS; Keck
  release: Gaia DR4 epoch photometry; ZTF public light curves (through the SNAD viewer); ATLAS forced photometry on difference images; two SDSS DR20 spectra (field 100907, MJD 60676 and 60677); Keck LRIS spectra of 2021-09-01 (Keck Observatory Archive, programme C297)
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). ATLAS: Tonry et al. 2018, Smith et al. 2020, Shingles et al. 2021. SDSS and SDSS-V (www.sdss.org). This research has made use of the Keck Observatory Archive (KOA), which is operated by the W. M. Keck Observatory and the NASA Exoplanet Science Institute (NExScI), under contract with the National Aeronautics and Space Administration; principal investigator of the Keck programme: Prince.'
known_check:
  date: '2026-12-22'
  sources:
  - Skydex and four other public repositories of Gaia DR4 searches, by Gaia number and name; GitHub code search
  - ADS full text, arXiv and Zenodo by Gaia number and name; 44 period tables of Flanagan (Zenodo, December 2026), the census of Sharma (Zenodo 25110421) and the 1,349 eclipsing white dwarf binaries of van Roestel (Zenodo 15007293), by Gaia number or position
  - Texts of Burdge & Householder 2026 (arXiv:2612.20959), Xiang & Li 2026 (arXiv:2612.07689), Jewett et al. 2026 (arXiv:2611.08736), Lin et al. 2026 and Steen et al. 2024
  - VizieR copies of AAVSO VSX, Chen et al. 2020, Heinze et al. 2018 and the Gaia DR3 variable tables; spectra in SDSS DR17, DESI DR1 and LAMOST DR4, DR5 and DR7; X-rays in eRASS1 (which covers only WDJ0724+2102 and WDJ0630-0135), 2RXS, 4XMM-DR13, 2SXPS and Chandra CSC 2.1
  result: 'No published period or X-ray source found for any of the five. Public spectra were found for two (checked on 2026-12-23: SDSS DR20 for WDJ0724+2102, Keck archive for WDJ0224+7030). LAMOST also lists a noisy one of WDJ0724+2102, which we could not download. Vincent et al. 2024 give types for four of the five, from the low-resolution Gaia spectra. The few ADS hits are, by their titles, about other objects. Burdge & Householder (13,724 candidates) and Xiang & Li both searched Gaia DR4 for such periods and mention more candidates than they name, so they may have some of these stars. Not checked: SIMBAD (unreachable on 2026-12-22), TESS, and the newer Swift catalogue LSXPS.'
reported_to: not yet
---

## Plain-language summary
Most white dwarfs weigh about 0.6 Suns and turn once in hours or days. These five seem to be much heavier, and their light goes up and down by a few percent every 6 to 34 minutes. Fast spin with one side brighter than the other would do that; so would pulsation or a close companion. Which it is, is not settled for any of the five. Public spectra show that one of them has a strong magnetic field. That speaks for spin there, because such a field can make one side brighter. For the other four this is untested. Three surveys were compared. ATLAS clearly confirms the periods of three stars and agrees with the other two.

## Methods
We searched the Gaia DR4 brightness measurements of white dwarfs that vary more than they should. Gaia and ZTF (g and r together) were then each searched for periods from 2 to 72 minutes. For four stars each survey gives the period clearly on its own. For WDJ0630-0135 it does not, so we also searched Gaia, ZTF g and ZTF r together. ATLAS was added last, only to test the periods already found. "Strength" is twice the gain in log-likelihood over a constant star. "Shuffled" is the highest strength in ten searches of the same data in random order.

## Results
| Star | Period (s) | Gaia: strength, next, shuffled | ZTF: strength, next, shuffled |
| --- | --- | --- | --- |
| WDJ0724+2102 | 382.68994 ± 0.00003 | 69, 37, 35 | 117, 89, 44 |
| WDJ0224+7030 | 644.52076 ± 0.00003 | 78, 40, 36 | 552, 338, 41 |
| WDJ0411+6709 | 1173.7053 ± 0.0002 | 98, 67, 39 | 129, 87, 40 |
| WDJ1948+2045 | 2022.4626 ± 0.0005 | 143, 60, 41 | 179, 135, 42 |
| WDJ0630-0135 | 427.25525 ± 0.00005 | 49, 39, 45 | 47, 42, 41 |

In ZTF the next best period is always a copy one or two cycles a day away; Gaia, which is not tied to nights, picks the same one as ZTF's strongest.

**WDJ0630-0135.** Neither ZTF band finds this period on its own: g prefers 200.6 s and r 439.3 s, both at about the level of shuffled data. With all Gaia and ZTF data searched together, 427.255 s reaches 100, the next best period 44, and shuffled data at most 49. That was the weakest case of the five until ATLAS was added.

**ATLAS, a third survey.** Gaia and ZTF fix the period and the time of maximum, so ATLAS has one number to give for each star: the size of the wave at that time.

| Star | Wave in ATLAS (% of the star's light) | Sigma | Highest of 2,000 random periods and phases |
| --- | --- | --- | --- |
| WDJ0224+7030 | 1.6 ± 0.2 | 7.3 | 4.0 |
| WDJ0630-0135 | 1.8 ± 0.3 | 6.3 | 3.5 |
| WDJ1948+2045 | 0.9 ± 0.2 | 5.1 | 3.7 |
| WDJ0411+6709 | 1.3 ± 0.3 | 4.4 | 4.5 |
| WDJ0724+2102 | 1.1 ± 0.3 | 3.7 | 3.9 |

ATLAS confirms the first three clearly. For the last two it agrees, but a random period does about as well once in 2,000 tries. A second test of three of them, with separately written code and its own cuts and not given these results, finds WDJ0224+7030 at 6.7, WDJ0630-0135 at 4.9 and WDJ0724+2102 at 4.0 sigma.

| Star | RA, Dec (deg) | G | Half range in Gaia G, ZTF g, ZTF r (0.001 mag) | Mass, temperature (hydrogen) | Mass, temperature (helium) |
| --- | --- | --- | --- | --- | --- |
| WDJ0724+2102 | 111.003004, +21.040328 | 18.7 | 31, 33, 19 (each ± 3) | 1.08 ± 0.09, 15,800 ± 2,400 K | 1.03 ± 0.13, 14,500 ± 2,200 K |
| WDJ0224+7030 | 36.171964, +70.500999 | 18.3 | 16, 41, 15 (each ± 2) | 1.00 ± 0.05, 15,100 ± 1,000 K | 0.93 ± 0.06, 14,000 ± 900 K |
| WDJ0411+6709 | 62.938234, +67.151699 | 18.6 | 17 ± 2, 28 ± 3, 16 ± 3 | 1.23 ± 0.04, 24,400 ± 1,900 K | 1.25 ± 0.03, 27,600 ± 6,600 K |
| WDJ1948+2045 | 297.248605, +20.753498 | 18.2 | 20 ± 1, 18 ± 2, 25 ± 3 | 1.25 ± 0.03, 25,800 ± 1,800 K | 1.31 ± 0.04, 31,700 ± 3,000 K |
| WDJ0630-0135 | 97.664287, -1.585529 | 18.7 | 19 ± 2, 22 ± 4, 17 ± 4 | 1.32 ± 0.08, 26,300 ± 5,300 K | not given |

After the wave is removed, no second period clearly stands out from shuffled data in either survey. In ZTF g the size of the wave stays the same within the errors from 2018 to 2025. Alternate cycles show no clear difference in any of the five.

## Discussion
A spinning star keeps one steady period. A pulsating star usually shows several, and their sizes change, but some show only one. So temperature matters:
- **WDJ0724+2102.** Two public SDSS DR20 spectra, of 1 and 2 January 2025, show the red hydrogen line (H-alpha) split into three by a magnetic field (`measure_field.py`). The field is about 12 to 14 million gauss averaged over the visible surface, and roughly 15 to 30 million gauss at the pole, depending on the unknown tilt. The automatic SDSS label for both spectra is also a magnetic white dwarf. The strongest field we know of in a white dwarf reported to pulsate is about 1.2 million gauss (SDSS J1426+5752, Dufour et al. 2008), so rotation is much the likelier cause of the cycle. It is not proven: each exposure lasted more than two cycles, so these spectra cannot show whether the lines change with the light.
- **WDJ0224+7030.** White dwarfs with hydrogen atmospheres pulsate between about 10,500 and 13,000 K, with periods like this. The catalogue temperature is two error bars higher, so this is less likely here. The Keck archive has a public spectrum of 1 September 2021, taken in a programme on variable compact stars found by ZTF, so the observers probably knew that this star varies. We found no publication. In our rough reduction the spectrum does not show normal hydrogen lines, and we have not identified what it does show.
- **WDJ0411+6709 and WDJ1948+2045.** Both are far too hot for a pulsating hydrogen atmosphere. White dwarfs with helium atmospheres pulsate between about 22,000 and 32,000 K, which covers both if they are of that type. Their periods, 20 and 34 minutes, would be long for it.
- **WDJ0630-0135.** Also too hot for a pulsating hydrogen atmosphere. With a helium atmosphere it could pulsate, and 7 minutes would be an ordinary period for that.

Limits:
- Apart from Gaia's own low-resolution spectra, we found no public spectra of WDJ0411+6709, WDJ1948+2045 and WDJ0630-0135. From the Gaia spectra an automatic study had already given types for four of the five stars (Vincent et al. 2024, arXiv:2308.05572): helium for WDJ0224+7030 and WDJ0724+2102, and carbon, marked uncertain, for WDJ0411+6709 and WDJ1948+2045. For WDJ0724+2102 the SDSS spectra show hydrogen instead. All masses and temperatures come from Gaia colours and distances. They assume a single star with a hydrogen or a helium atmosphere and no strong magnetic field, so they are uncertain for WDJ0724+2102 and WDJ0224+7030.
- If two opposite sides look alike, the true rotation is twice as long.
- ZTF r alone does not find the period of WDJ0724+2102 (it prefers a one-day copy) or of WDJ0411+6709.
- In WDJ0224+7030 the wave is almost three times larger in g than in r, and peaks 0.09 of a cycle later. ATLAS shows the same: 10 sigma in its bluer filter (cyan), 1 sigma in orange. Gaia's wide band shows it no larger than r does. We cannot explain that yet.
- A close pair of stars is not excluded.

## Corrections
- 2026-12-23: The entry said that there are no spectra. That was wrong for two of the five stars: SDSS DR20 has two of WDJ0724+2102 and the Keck archive has one of WDJ0224+7030. WDJ0724+2102 is magnetic, which makes pulsation unlikely there; the entry had called it the star where pulsation was most likely. The periods are unchanged.
- 2026-12-27: The claim and the summary no longer name fast rotation as the likeliest cause; the cause is left open, and the text discusses it star by star. The measurements are unchanged.
