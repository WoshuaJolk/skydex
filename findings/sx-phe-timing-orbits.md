---
id: sx-phe-timing-orbits
name: 'The beat of 40 of 131 short-period pulsating stars runs early and late by one to three minutes'
short_description: The delays repeat every 111 to about 840 days in ZTF; Gaia, not used to find them, shows them clearly in 33 of the 40
claim: 'Timed with ZTF, the beat of 40 of 131 known short-period pulsating stars (SX Phoenicis and delta Scuti type) runs early and late by 64 to 204 seconds, repeating every 111 to about 840 days, as expected if each star circles a companion. Gaia DR4 times, not used to find them, show the same delays for the group, and above 3 sigma in 33 of the 40 stars. 27 of the 40 pass a fixed rule, 15 of them among 88 stars drawn at random after the rule was set. The other 13 fail it only because their periods lie near one year; Gaia shows the delay above 3 sigma in 12 of them. In ZTF J161109.33+554051.9 a second variation, of 3.17 hours, repeats the 179-day delay of the pulsation at about the same size, but the opposite way. The orbits are inferred from timing alone; the public velocities are too few to test them. Finding companions this way is a standard method (Murphy et al. 2018), and Mathur (2026) used ZTF and Gaia together as clocks for 4,560 stars before us.'
claim_type: 'measurement: timing of known pulsating stars'
kind: pulsating stars with a repeating timing delay
uat:
- SX Phoenicis variable stars
- Delta Scuti variable stars
- Binary stars
- Trinary stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/sx-phe-timing-orbits/figure.webp
  figure_caption: 'Top: delay of the two clocks in ZTF J161109.33+554051.9 along the outer orbit (ZTF; a steady drift of each clock is taken out). Bottom left: ZTF J171235.89+304204.9, one of the clearest cases, timed by Gaia (green) and ZTF (blue); the line is one round orbit fitted to both. Bottom right: size of the delay in Gaia against ZTF for all 40 stars.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- ZTF J161109.33+554051.9
- ZTF J150102.79+644123.4
- ZTF J180758.88+333304.3
- MGAB-V1176
- ZTF J145025.55+061836.9
- ZTF J180109.68+414230.6
- ZTF J172345.41+090433.9
- ZTF J170246.58+235140.3
- ZTF J154802.28+301958.7
- ZTF J173131.74+290555.8
- ZTF J135806.95+343651.5
- ZTF J155510.09+452648.7
- ZTF J161010.73+243323.8
- ZTF J172922.04+290610.2
- ZTF J172639.90+264036.8
- ZTF J174337.70+483311.1
- ZTF J124307.62+440236.9
- ZTF J180829.81+353853.4
- ZTF J174143.60+310656.4
- ZTF J181312.84+310043.5
- ZTF J144621.12+325420.3
- ZTF J164833.26+355439.3
- ASASSN-V J154851.47+055255.7
- ZTF J155925.68+721151.7
- ZTF J180525.51+142906.0
- ZTF J181820.03+642114.0
- ZTF J064520.29+385425.5
- ZTF J154403.01+273755.0
- ZTF J175517.62+211547.6
- ZTF J180921.58+272525.5
- ZTF J170108.34+310428.4
- ZTF J115044.31+591724.6
- ZTF J160910.55+462315.1
- V0432 Boo
- ZTF J150113.38+174552.4
- ZTF J182434.21+635007.8
- ZTF J151221.25+565527.1
- ZTF J165212.99+514833.7
- ZTF J171235.89+304204.9
- ZTF J165541.33+371937.4
- Gaia DR4 1429687586549653248
summary_rows:
- label: Stars with a repeating delay
  value: 40 of 131
  dim: 27 by a fixed rule (15 of 88 in the clean random sample), 13 more with periods near one year
- label: Gaia against ZTF
  value: 0.96 ± 0.02 of the size
  dim: independent times, all 40 stars together
- label: ZTF J161109.33+554051.9
  value: 197 ± 6 s and about 210 ± 40 s, opposite
  dim: the pulsation and the 3.17-hour variation, every 178.9 ± 0.2 days
- label: Least mass of the companions, if the delays are orbits
  value: 0.17 to 0.64 Suns, median 0.39
  dim: the other 39 stars, if each pulsating star has 1.0 Sun (assumed)
- label: Speed to look for
  value: 3 to 24 km/s to each side
  dim: 'if the delays are round orbits; brightest star, ZTF J172345.41+090433.9 (G 15.0): 10 km/s'
reproduce:
  command: 'cd findings/code/sx-phe-timing-orbits/ && uv run --with numpy,scipy python check_gaia.py && uv run --with numpy,scipy python two_clocks.py 20'
  files:
  - path: findings/code/sx-phe-timing-orbits/README.md
    label: 'What each file is, how the stars were chosen, controls'
  - path: findings/code/sx-phe-timing-orbits/orbits.csv
    label: 'The 40 stars: beat, delay period, delay, least companion mass'
  - path: findings/code/sx-phe-timing-orbits/sample.csv
    label: 'All 131 timed stars'
  - path: findings/code/sx-phe-timing-orbits/apply_rule.py
    label: 'The fixed rule'
  - path: findings/code/sx-phe-timing-orbits/timing.py
    label: 'The timing method'
  - path: findings/code/sx-phe-timing-orbits/check_gaia.py
    label: 'Delays in Gaia at the ZTF periods, and Gaia alone'
  - path: findings/code/sx-phe-timing-orbits/gaia_visits.csv
    label: 'Gaia DR4 brightness, visit by visit'
  - path: findings/code/sx-phe-timing-orbits/gaia_check.csv
    label: 'Result of that check'
  - path: findings/code/sx-phe-timing-orbits/two_clocks.py
    label: 'The pulsating star and the close binary timed together'
  - path: findings/code/sx-phe-timing-orbits/two_clocks.txt
    label: 'Full output with 300 random draws'
  - path: findings/code/sx-phe-timing-orbits/j1611_ztf.csv
    label: 'ZTF light curve of ZTF J161109.33+554051.9'
  - path: findings/code/sx-phe-timing-orbits/j1712_ztf.csv
    label: 'ZTF light curve of ZTF J171235.89+304204.9'
  - path: findings/code/sx-phe-timing-orbits/second_beats.py
    label: 'Is the second rhythm late by the same number of seconds?'
  - path: findings/code/sx-phe-timing-orbits/second_beats.csv
    label: 'Result for 23 stars'
  - path: findings/code/sx-phe-timing-orbits/check_velocities.py
    label: 'Test of the orbits with DESI velocities (undecided)'
  - path: findings/code/sx-phe-timing-orbits/desi_velocities.csv
    label: '26 DESI velocities of four of the stars'
  - path: findings/code/sx-phe-timing-orbits/get_ztf.py
    label: 'Fetches the ZTF light curve of any other star'
  - path: findings/code/sx-phe-timing-orbits/make_figure.py
    label: 'Draws the figure'
  repo: null
  data_inputs: ZTF light curves (two attached, the others through get_ztf.py), Gaia DR4 epoch photometry and DESI DR1 velocities (both attached).
credit:
  observed_by: Zwicky Transient Facility; ESA Gaia (DPAC); SDSS and DESI (spectra)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The stars were already known variables in VSX; 38 of the 40 are in Chen et al. 2020 (ZTF). Finding companions from the timing of pulsations is a standard method (Kepler: Murphy et al. 2018; TESS: Dholakia et al. 2025). Preston & Landolt (1998, 1999) found from velocities that the SX Phoenicis star CS 22966-043 circles a companion (period first given as about 430, then as 319 days), and that its pulsation times have to be corrected for the light travel across that orbit. Fauvaud et al. (2010) found the 144-day orbit of the SX Phoenicis star BL Cam from timing alone, and Szewczuk et al. (2026) confirmed it with ZTF (companion of at least 0.46 Suns). Mathur (2026; Skydex entry gaia-earlier-light-curves-more-long-timing-orbits) used Gaia DR4 and ZTF together as clocks for 4,560 eclipsing, ellipsoidal and pulsating stars. Jia et al. (2024) had already listed second rhythms for five of the 40.'
data:
  survey: ZTF; Gaia DR4; AAVSO VSX; SDSS; DESI
  release: ZTF public light curves 2018 to 2025 through the SNAD mirror; Gaia DR4 epoch photometry 2014 to 2020; VSX of 2026-10-18; SDSS DR20 spectra 2002 to 2025; DESI DR1 stellar catalogue v1.0 (velocities 2021 to 2022)
  usage_rules: 'Public data. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; NASA/IPAC Infrared Science Archive; light curves served by the SNAD ZTF viewer (Malanchev et al. 2023). Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). VSX: AAVSO, Watson et al. 2006. SDSS Data Release 20 (www.sdss.org). DESI Data Release 1 (CC BY 4.0; DESI Collaboration et al. 2026; stellar catalogue: Koposov et al. 2025): this research used data obtained with the Dark Energy Spectroscopic Instrument (DESI), managed by the Lawrence Berkeley National Laboratory; full text in the README. SIMBAD and VizieR, CDS, Strasbourg.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex entries, follow-ups and their code files by Gaia number, name, position and topic, and all pull requests by name and topic (2026-12-26)
  - 'ADS full text for all 40 stars by name, short name and Gaia number, with a known star as control, and by topic (2026-12-26)'
  - arXiv abstracts, Zenodo by topic and star, with the triple-star tables of Roberts and Boubée (24 to 26 December 2026), GitHub code search for all 40 Gaia numbers (2026-12-26)
  - 'Gaia DR4 tables of orbits, accelerations and eclipsing binaries, by Gaia number (2026-12-26)'
  - 'VSX and the ZTF catalogue of Chen et al. (2020) for all 40 stars, through VizieR at Harvard (2026-12-26)'
  - 'SIMBAD within 10 arcsec of all 40 stars, with the papers it lists (2026-12-24; SIMBAD was offline on 2026-12-26)'
  result: 'No timing orbit found for any of the 40 stars, and no earlier ZTF timing survey of this class. ADS finds no paper that names any of them, which is weak evidence, because names inside tables are often missed. SIMBAD lists 39 of the 40; V0432 Boo is a long-known SX Phoenicis star (NH 35) of the globular cluster NGC 5466, and the cluster papers give no orbit for it. SIMBAD, VSX and Chen et al. list ZTF J161109.33+554051.9 only as a pulsating star. Gaia DR4 has no orbit for any of the 40. Mathur (2026, Zenodo 25104052) searched 4,560 stars for longer orbits with ZTF and Gaia; his star list is not public, so an overlap is possible.'
reported_to: not yet
---

## Plain-language summary
Some stars swell and shrink about once an hour, almost as steadily as a clock. If one circles a companion, its beat arrives late when the star is farther away and early when it is nearer. We see such delays, of one to three minutes, in 40 of 131 stars. In one of them a second rhythm in the light runs early when the star's beat runs late. It may come from a close pair of stars that the pulsating star circles, but that is not proven.

## Methods
We timed 131 known variables (beats of 49 to 72 minutes) in ZTF. The first 43 suggested a rule, fixed before 100 more were drawn at random; 88 of these could be timed. 12 of the 43 and 15 of the 88 pass. Another 13 fail only because their period is near one year; Gaia confirms them as a group.

## Results
- **Gaia agrees.** At the ZTF periods, Gaia's own times show 0.96 ± 0.02 of the ZTF delay. Gaia alone finds the same period in 27 of the 40; chance would give about 2.
- **Second rhythms agree.** In 23 stars a second pulsation can be timed. On average it is late by the same number of seconds (0.99 ± 0.03).
- **A possible triple.** The light of ZTF J161109.33+554051.9 also varies every 3.17 hours, more in red light than in green, unlike the pulsation. We read this as a close binary with two nearly equal dips per 6.33-hour orbit. The pulsation shifts by 197 ± 6 seconds every 178.9 ± 0.2 days, this second signal by about 210 ± 40 seconds the opposite way. If both shifts come from one orbit, the pulsating star has 1.0 ± 0.2 times the mass of the whole binary.
- **The others.** Companions of a 1.0-Sun star (assumed) would have at least 0.17 to 0.64 Suns, as white dwarfs or faint normal stars have.

**Ruled out or disfavoured**

| Explanation | Why |
| --- | --- |
| Noise | the same search in the scatter left after the fit, shifted in time, finds 0 of 131 |
| Two close rhythms beating | would also change the size of the wave: all 40 show less than a third of that change |
| A yearly error in ZTF | in the 13 stars near one year Gaia gives 0.98 ± 0.04 of the delay |
| A wandering or self-changing beat | not fully excluded. Only 3 of 243 planted wandering clocks pass, all above 700 days; in 15 stars a second rhythm shifts alike (above 3 sigma). But a star that slowly changes as a whole could shift all its rhythms alike; velocities would settle this |

## Limits
- The orbits are inferred from timing alone. Public SDSS and DESI velocities are too few to test them: in 26 DESI values of four stars the orbital part is 2.0 ± 0.5 times the predicted size, and random phases fit as well in 27% of tries.
- Gaia shows the delay above 3 sigma in 33 of the 40. Six of the other seven have a second rhythm that shifts alike; MGAB-V1176 has neither. ZTF J165541.33+371937.4 (836 days) is the least certain.
- Gaia's delays are out of step with ZTF by more than the errors allow (chi-square 72 for 40): errors too small, or orbits not quite round.
- The binary's opposite shift rests on ZTF alone and was tested only after its light was noticed.

## Discussion
Companions on such orbits are expected. Velocities showed one for the SX Phoenicis star CS 22966-043 (319 days), whose pulsation times need a light-travel correction of a few minutes (Preston & Landolt 1998, 1999), and for four of five candidate metal-poor field blue stragglers, closely related stars (302 to 840 days; Carney et al. 2005; see also Preston & Sneden 2000). Velocities averaged over a whole beat, at the two dates of largest speed, would test each orbit.

## Corrections
- 2026-12-27: The title and short description now state only the measured delays; the claim names companions as the expected cause, inferred from timing alone. A close binary around which one of the stars may circle is now named in the text only. The claim now says how many stars passed the rule and names earlier work. The measurements are unchanged.
