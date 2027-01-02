---
id: close-star-pairs-gaia-dr4-speeds-tess
name: "15 close star pairs from Gaia speeds"
batch_count: 15
short_description: "Each star swings to and fro in 0.64 to 9.2 days, pulled by a partner we do not see; TESS sees the star stretched"
subtitle: "lead star: Gaia DR3 5824946904442769664, G = 12.36"
claim: "15 stars are very likely close pairs. Gaia's own dated speeds show each star swinging to and fro with one period between 0.64 and 9.2 days, and TESS brightness, measured separately, has the same period and is darkest when the two stars line up. Two of them also show eclipses. The partner is not seen; it may be a faint ordinary star. For 12 of them we found no earlier report as a close pair in the lists read; nos. 4 and 7 had been named before as candidates, without a period (Jack 2019; Bashi and Tokovinin 2024); no. 6 had already been published as an eclipsing pair (Montes, EMONT catalogue, December 2026)."
claim_type: new candidate
kind: binary-star
uat:
  - Close binary stars
  - Spectroscopic binary stars
  - Ellipsoidal variable stars
moving: false
discoverer: "Danielius Stasiulis (@xndanius)"
discovered_date: "2026-12-31"
viewer: data-plot
coords:
  ra_deg: 229.691738
  dec_deg: -65.446233
  epoch_mjd: 57936.5
identifiers:
  - "Gaia DR3 5824946904442769664"
  - "Gaia DR3 6171357800893623168"
  - "Gaia DR3 5714104793610052992"
  - "Gaia DR3 3478609874069522176"
  - "Gaia DR3 5597895584301822592"
  - "Gaia DR3 1865081134457291520"
  - "Gaia DR3 3177320018494843136"
  - "Gaia DR3 5600910655656483200"
  - "Gaia DR3 5847441159984444672"
  - "Gaia DR3 461443903241329280"
  - "Gaia DR3 529719074198782464"
  - "Gaia DR3 5341205386387230464"
  - "Gaia DR3 5630938489997362688"
  - "Gaia DR3 6397807649472535552"
  - "Gaia DR3 5830892822804847104"
summary_rows:
  - label: pairs
    value: "15"
    dim: "from a search of Gaia DR4 speeds; each checked by itself"
  - label: named before as a close pair
    value: "3 of 15"
    dim: "no. 6 already published as an eclipsing pair (Montes 2026); nos. 4 and 7 named as candidates without a period (Jack 2019; Bashi and Tokovinin 2024); for 12 we found no earlier report in the lists read"
  - label: periods
    value: "0.64 to 9.2 days"
    dim: "speeds and light fitted together"
  - label: speed swing (K)
    value: "26 to 73 km/s"
    dim: "659 Gaia speeds in all"
  - label: TESS months measured
    value: "97"
    dim: "2018 to 2026, our own measurement"
  - label: eclipses
    value: "2 of 15"
    dim: "no. 1 (0.54 percent, once a cycle) and no. 6 (2 to 3 and 6 to 7 percent)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/close-star-pairs-gaia-dr4-speeds-tess/chart_no1.csv", "x": "orbit_phase", "y": ["brightness_change_percent"]}
    mode: "scatter"
    x_label: "Orbits since the visible star was farthest away"
    y_label: "Brightness change (percent)"
    series:
      - label: "No. 1, TESS, 8 months on one clock of 2.00640 days"
        style: points
        points:
          [[0.005, -1.366], [0.015, -1.24], [0.025, -0.957], [0.035, -0.735], [0.045, -0.658], [0.055, -0.597], [0.065, -0.539], [0.075, -0.459],
           [0.085, -0.38], [0.095, -0.33], [0.105, -0.249], [0.115, -0.107], [0.125, -0.029], [0.135, 0.087], [0.145, 0.151], [0.155, 0.295],
           [0.165, 0.338], [0.175, 0.425], [0.185, 0.514], [0.195, 0.54], [0.205, 0.601], [0.215, 0.695], [0.225, 0.718], [0.235, 0.782],
           [0.245, 0.745], [0.255, 0.741], [0.265, 0.761], [0.275, 0.76], [0.285, 0.706], [0.295, 0.613], [0.305, 0.603], [0.315, 0.526],
           [0.325, 0.457], [0.335, 0.418], [0.345, 0.324], [0.355, 0.233], [0.365, 0.207], [0.375, 0.067], [0.385, 0.015], [0.395, -0.053],
           [0.405, -0.11], [0.415, -0.174], [0.425, -0.226], [0.435, -0.282], [0.445, -0.303], [0.455, -0.378], [0.465, -0.407], [0.475, -0.512],
           [0.485, -0.531], [0.495, -0.566], [0.505, -0.56], [0.515, -0.516], [0.525, -0.48], [0.535, -0.426], [0.545, -0.403], [0.555, -0.386],
           [0.565, -0.31], [0.575, -0.287], [0.585, -0.255], [0.595, -0.17], [0.605, -0.093], [0.615, -0.072], [0.625, 0.026], [0.635, 0.094],
           [0.645, 0.161], [0.655, 0.229], [0.665, 0.306], [0.675, 0.398], [0.685, 0.419], [0.695, 0.545], [0.705, 0.571], [0.715, 0.637],
           [0.725, 0.655], [0.735, 0.679], [0.745, 0.674], [0.755, 0.698], [0.765, 0.667], [0.775, 0.621], [0.785, 0.619], [0.795, 0.569],
           [0.805, 0.507], [0.815, 0.404], [0.825, 0.323], [0.835, 0.272], [0.845, 0.193], [0.855, 0.069], [0.865, 0.005], [0.875, -0.105],
           [0.885, -0.198], [0.895, -0.251], [0.905, -0.373], [0.915, -0.471], [0.925, -0.486], [0.935, -0.55], [0.945, -0.62], [0.955, -0.665],
           [0.965, -0.779], [0.975, -1.025], [0.985, -1.253], [0.995, -1.363], [1.005, -1.366], [1.015, -1.24], [1.025, -0.957], [1.035, -0.735],
           [1.045, -0.658], [1.055, -0.597], [1.065, -0.539], [1.075, -0.459], [1.085, -0.38], [1.095, -0.33], [1.105, -0.249], [1.115, -0.107],
           [1.125, -0.029], [1.135, 0.087], [1.145, 0.151], [1.155, 0.295], [1.165, 0.338], [1.175, 0.425], [1.185, 0.514], [1.195, 0.54],
           [1.205, 0.601], [1.215, 0.695], [1.225, 0.718], [1.235, 0.782], [1.245, 0.745], [1.255, 0.741], [1.265, 0.761], [1.275, 0.76],
           [1.285, 0.706], [1.295, 0.613], [1.305, 0.603], [1.315, 0.526], [1.325, 0.457], [1.335, 0.418], [1.345, 0.324], [1.355, 0.233],
           [1.365, 0.207], [1.375, 0.067], [1.385, 0.015], [1.395, -0.053], [1.405, -0.11], [1.415, -0.174], [1.425, -0.226], [1.435, -0.282],
           [1.445, -0.303], [1.455, -0.378], [1.465, -0.407], [1.475, -0.512], [1.485, -0.531], [1.495, -0.566], [1.505, -0.56], [1.515, -0.516],
           [1.525, -0.48], [1.535, -0.426], [1.545, -0.403], [1.555, -0.386], [1.565, -0.31], [1.575, -0.287], [1.585, -0.255], [1.595, -0.17],
           [1.605, -0.093], [1.615, -0.072], [1.625, 0.026], [1.635, 0.094], [1.645, 0.161], [1.655, 0.229], [1.665, 0.306], [1.675, 0.398],
           [1.685, 0.419], [1.695, 0.545], [1.705, 0.571], [1.715, 0.637], [1.725, 0.655], [1.735, 0.679], [1.745, 0.674], [1.755, 0.698],
           [1.765, 0.667], [1.775, 0.621], [1.785, 0.619], [1.795, 0.569], [1.805, 0.507], [1.815, 0.404], [1.825, 0.323], [1.835, 0.272],
           [1.845, 0.193], [1.855, 0.069], [1.865, 0.005], [1.875, -0.105], [1.885, -0.198], [1.895, -0.251], [1.905, -0.373], [1.915, -0.471],
           [1.925, -0.486], [1.935, -0.55], [1.945, -0.62], [1.955, -0.665], [1.965, -0.779], [1.975, -1.025], [1.985, -1.253], [1.995, -1.363]]
  export_pill: "Gaia DR3 5824946904442769664"
reproduce:
  files:
    - path: findings/code/close-star-pairs-gaia-dr4-speeds-tess/chart_no1.csv
      label: The numbers in the chart
    - path: findings/code/close-star-pairs-gaia-dr4-speeds-tess/catalog.csv
      label: "All 15 pairs: places, periods, swings, light waves"
    - path: findings/code/close-star-pairs-gaia-dr4-speeds-tess/speeds.csv
      label: "The 659 Gaia speeds behind them, with phases"
credits:
  measured_by: "Danielius Stasiulis with Claude (Anthropic)"
  found_by: "Danielius Stasiulis with Claude (Anthropic); the speeds are from Gaia DR4, the images from NASA TESS"
data:
  survey: "Gaia; TESS"
  release: "Gaia DR4 epoch speeds and brightness; TESS full-frame images"
  usage_rules: "Public data"
known_check:
  date: "2027-01-02"
  sources:
    - "All VizieR tables by position for each star (South African mirror, 5 arcseconds, 2026-12-31; every filled table read again on 2027-01-02)"
    - "VSX by position, 2027-01-02; SIMBAD by position (South African mirror), 2026-12-31, and by Gaia number, 2027-01-02"
    - "Gaia DR4 and DR3 orbit, eclipse and period tables, OpenOrbit (El-Badry et al. 2026), SB9, whole ASAS-SN variable list, IJspeert et al. 2024, Prsa et al. 2022, Czavalinga et al. 2023, Kostov et al. 2025, Green et al. 2023, GALAH, APOGEE and LAMOST double-star lists"
    - "Skydex by number and place"
    - "ATLAS catalog of candidate variable stars (Heinze et al. 2018, table 4), all 15 stars by place, looked up again on 2027-01-02"
    - "RAVE DR6 classes and GALAH DR4 flags for double stars, 2027-01-02"
    - "Gaia DR4 orbit, multiple-star and variability tables, read for all 15 on 2027-01-02"
    - "Whole tables kept on our side, all 15 stars by number and place, 2027-01-02: EMONT (Montes 2026), TARS (Boyle et al. 2026), TESS eclipsing binaries (Villanova), SIMBAD variable and double stars, PLATO field star classes, VSX, ATLAS, ZTF, ASAS-SN, OGLE, IJspeert et al. 2024, Kostov et al. 2025, LAMOST and APOGEE double-star lists"
  result: "For 12 of the 15 we found no earlier report as a close pair in the lists read. No. 6 had already been published as an eclipsing pair with a period of 3.2329 days (Montes 2026, EMONT catalogue, https://doi.org/10.5281/zenodo.24886983). Two had been named before as candidates, without a period: no. 4 as a double star (Jack 2019) and no. 7 as a triple with a close inner pair (Bashi and Tokovinin 2024). For the other 14 we found no period published as the orbit of a pair. Light periods of some of them had been published before, among them those of nos. 2 and 4 in the ATLAS catalog (Heinze et al. 2018) and those of nos. 4, 9, 10 and 11 in TARS (Boyle et al. 2026); these and other earlier hints are named below. Not checked: SIMBAD by position in the repeat of 2 January 2027, because it did not answer (last done on 31 December 2026). Not read: NASA ADS full texts, single papers that have no table at VizieR, and some Zenodo files, among them records 25467586 and 25305275, the SCoPe classes and the single months of TARS (its table 4); also arXiv 2612.47172, some LAMOST lists, and two tables that give no positions (Birko et al. 2019, table 7; Kounkel et al. 2021, table 3)."
---

## Plain-language summary
Gaia measured the speed of each of these stars again and again for years. Each star comes towards us and goes away from us in a steady rhythm, as a star does when a close partner pulls it around. The partner is not seen. NASA's TESS shows the brightness changing in step: the pull stretches the star, so it looks a little fainter twice per orbit, when the two stars line up. In two of the pairs one star also passes in front of the other. In no. 6 the deeper eclipse comes when the partner is behind, so there the partner gives some light of its own.

## The pairs
| No. | Gaia DR3 | G | Period, days | Speed swing K, km/s | Light wave, half size, percent | TESS months with the wave | Named before as a close pair |
|---|---|---|---|---|---|---|---|
| 1 | 5824946904442769664 | 12.36 | 2.00640 | 46.7 ± 4.7 | 0.72 | 8 of 8 | not found in the lists read |
| 2 | 6171357800893623168 | 12.70 | 9.21070 | 53.8 ± 6.3 | 2.78 | 4 of 4 | not found in the lists read |
| 3 | 5714104793610052992 | 11.28 | 3.16585 | 68.2 ± 5.8 | 0.14 | 6 of 6 | not found in the lists read |
| 4 | 3478609874069522176 | 11.81 | 0.64269 | 55.1 ± 8.7 | 1.14 | 5 of 5 | candidate, no period: Jack 2019 |
| 5 | 5597895584301822592 | 12.08 | 6.97602 | 62.3 ± 8.6 | 0.16 | 6 of 7 | not found in the lists read |
| 6 | 1865081134457291520 | 11.91 | 3.23519 | 49.8 ± 7.0 | 0.77 | 3 of 3 | already published: eclipsing pair, 3.2329 days, Montes, December 2026 |
| 7 | 3177320018494843136 | 11.61 | 5.58888 | 57.6 ± 4.9 | 0.07 | 5 of 6 | candidate, no period: Bashi and Tokovinin 2024 |
| 8 | 5600910655656483200 | 13.23 | 3.99555 | 67.4 ± 11.0 | 0.64 | 8 of 8 | not found in the lists read |
| 9 | 5847441159984444672 | 11.19 | 1.54238 | 43.8 ± 3.3 | 0.10 | 9 of 9 | not found in the lists read |
| 10 | 461443903241329280 | 11.61 | 0.73133 | 34.1 ± 2.5 | 0.27 | 5 of 5 | not found in the lists read |
| 11 | 529719074198782464 | 13.06 | 1.00584 | 63.1 ± 8.5 | 0.47 | 5 of 5 | not found in the lists read |
| 12 | 5341205386387230464 | 12.99 | 2.09745 | 72.7 ± 13.5 | 0.37 | 9 of 9 | not found in the lists read |
| 13 | 5630938489997362688 | 11.01 | 1.89128 | 39.1 ± 3.2 | 1.00 | 6 of 6 | not found in the lists read |
| 14 | 6397807649472535552 | 12.28 | 3.45527 | 38.9 ± 7.7 | 1.36 | 11 of 11 | not found in the lists read |
| 15 | 5830892822804847104 | 12.35 | 1.50344 | 26.0 ± 5.7 | 0.14 | 5 of 5 | not found in the lists read |

## Evidence
- **Speeds.** For every star the listed period was the best one between 0.25 and 300 days. In 1,000 shuffles of the speeds of each star none did as well. The first and the second half of the years give the same period and swing.
- **Light, measured apart.** The TESS light alone gives the same period as the speeds alone, and it is darkest at the line-up moments that the speeds foretell. A pulsating star would show one wave per cycle, brightest near its fastest approach.
- **The right star.** TESS pixels are large, so we looked for neighbors. For each star either Gaia, which sees sharper, shows the same wave in the star itself, or no neighbor within 25 arcseconds changes or shines enough to do it.
- **How sure.** We tested 30 pairs this way. Left out here: five that failed a test, three that others had already reported, one star that others see as pulsating, and six whose search for earlier reports is not finished. One or two of the 15 could still have another cause.

## What is not ours, and what others saw before
- Of the 15, 12 have no earlier report as a close pair in the lists we read, two (nos. 4 and 7) were named before as candidates, without a period, and one (no. 6) was already published. Not checked: the full texts in NASA ADS, SIMBAD by position on 2 January 2027, when it did not answer (last done on 31 December 2026), and the lists named as not read at the end of this section.
- No. 6 was listed as an eclipsing pair before our page: Montes, EMONT catalogue, December 2026 (https://doi.org/10.5281/zenodo.24886983), entry EMONT V97794, with a period of 3.232933 days. Ours is 3.23519 days. The two periods come from different measurements: that one from eclipses in TESS light, ours from Gaia's speeds. The credit for the pair and its eclipses belongs to Montes. The eclipse depths there are 0.086 and 0.02 magnitudes; ours, measured again, are close to them (see Corrections).
- The speeds were measured by Gaia and the images by NASA TESS. We add the orbits from the speeds, the match of speeds and light, and the checks. Light periods of some of these stars had been published before, as named below.
- No. 2: ATLAS (Heinze et al. 2018) published a light period of 9.1996 days for it before us, within 0.13 percent of our orbit. It puts the star in its catch-all class of irregular variables and does not call it a pair. The NGTS survey (Briegal et al. 2022) lists a light rhythm of 4.588 days, half of our orbit, as the turning of a star.
- No. 4: ATLAS published a light period of 1.2854 days for it before us, twice our orbit; the strongest wave in its fit repeats every 0.6427 days, the same as our orbit, and a weaker one comes twice per orbit, as in the TESS light. It puts the star in the same catch-all class and does not call it a pair. Jack (2019) named it as a candidate double star before us, one of about 35,000, because its speeds from the RAVE survey differ from Gaia's; no period was given. The automatic class of both RAVE spectra (data release 6) is also "binary", and Maan et al. (2025) list it as an active single star or an interacting pair. It is also a known X-ray source (Chandra and eROSITA), as many fast close pairs are, and Gaia DR4 lists it as a flaring star.
- Nos. 4, 9, 10 and 11: TARS, a catalog of turning stars from TESS (Boyle, Bouma and Mann 2026, https://arxiv.org/abs/2603.05586), published light periods for them before us: 0.6443, 1.562, 0.7312 and 1.0009 days, within 1.3 percent of our orbits. It lists them as turning stars and does not mark them as possible pairs. It gives nearly the same period to a neighbor 5.2 arcseconds from no. 4, and marks that star as a possible pair.
- X-ray sources have been matched by others with nos. 9, 13 and 14 (eROSITA) and no. 6 (Swift).
- Nos. 5 and 6: listed by ATLAS as candidate variables of class "dubious", with trial periods that do not fit our orbits. The other 11 stars have no entry in this ATLAS table (all 15 looked up on 2 January 2027).
- Green et al. 2023 searched nos. 4, 6, 8, 9, 10, 11, 13 and 14 for the same kind of light wave and their best period agrees with ours within 1 percent, but they did not choose them as candidates.
- No. 1 has a neighbor 2.0 arcseconds away with the same distance and motion, already in a list of wide pairs (Hwang et al. 2022). So the system very likely has three stars.
- No. 7: Gaia published in 2022 a much wider orbit of 665.5 days for this star. Our speeds show both: with that orbit added they fit clearly better (none of 4,000 shuffles does as well). So it is very likely a close pair with a third star far out. Bashi and Tokovinin (2024) named it before us as a candidate for just such a system, with a close inner pair, because its speeds change more than the wide orbit allows; they could not give the inner period. RAVE has one spectrum of it, and its automatic class there is between "normal" and "binary". The wide orbit is Gaia's and the earlier sign of an inner pair is theirs; we add the period of 5.59 days.
- Nos. 11 and 14: Gaia DR4 lists a much wider orbit for each, of about 1,892 and 293.5 days, from their motion on the sky. So each may be a close pair with a third star farther out. The wide orbits are Gaia's. They should move the speeds by only about 3 and 5 km/s, too little for the speeds to show, and taking them into account leaves our short periods as they are.
- Gaia DR4's automatic classes, without periods: nos. 4, 10, 13 and 14 are called solar-like variables, which have spots. For no. 8 one of its two programs gives 55 percent to a star stretched by a partner, but Gaia assigns no class.
- Kostov et al. 2025 list nos. 1 and 6 among their targets not yet examined.
- No. 12: the automatic classes of Gaia DR3 (2022) call it a pulsating star, without a period. Its light is darkest at both line-ups of the orbit, which a pulsation would not follow.
- For nos. 5, 7 and 15 the best light period of Green et al. 2023 is about half of ours; they did not choose them as candidates either.
- Not read: Zenodo records 25467586 and 25305275, arXiv 2612.47172, the single months of TARS (its table 4), the SCoPe classes, some LAMOST lists, and two tables that give no positions (Birko et al. 2019, table 7; Kounkel et al. 2021, table 3).

## Limitations
- We give no masses and no sizes. The unseen partner may be a faint ordinary star in every pair.
- The speeds scatter around each orbit more than Gaia's listed errors say. The errors of K given here include that scatter.
- The light wave can include spots or heating next to the stretching. The wave size in the table is only the part that comes twice per orbit, as stretching makes. In nos. 4, 5, 6, 9, 11, 12 and 14 a wave that comes once per orbit was larger than that part in some TESS months, and it changes from month to month, most likely because of spots. In no. 4 it was 1.1 to 3.5 percent, while the twice-per-orbit part stayed between 1.0 and 1.2 percent.

## Our own scores
Depth of checking 6 of 10. Strength of evidence 9 of 10 for nos. 1, 2, 3, 4, 5, 6, 8, 10, 12 and 13, and 8 of 10 for the others. These are our own AI estimates.

## Corrections
- 2027-01-02: The page said that ATLAS lists nos. 2 and 4 as irregular variables, but not that its catalog of 2018 already gives light periods for them that fit our orbits. These periods are now named and credited to Heinze et al. 2018. The line on what we add no longer claims the periods as such. Under Limitations we now say that some of these stars also show a changing wave once per orbit. Our measurements and scores have not changed.
- 2027-01-02, second correction: We read every credit again. Added: no. 4 had been named as a candidate double star by Jack (2019), and no. 7 as a candidate triple with a close inner pair by Bashi and Tokovinin (2024), both without a period. Both entries were already in the answers we had saved before publishing, and we missed them. Also added: Gaia DR4 lists wider orbits for nos. 11 and 14; no. 6 has an X-ray source matched by others; and Gaia DR4's automatic classes. Removed: the page said that nos. 5 and 13 are in the list of Mowlavi et al. 2021. That was our mistake: the two entries in that list are other, fainter stars about 2 arcseconds away, not our stars. Our measurements and scores have not changed.
- 2027-01-02, third correction: No. 6 is not ours to report. Montes had already listed it as an eclipsing pair in the EMONT catalogue (December 2026). We had held that table since at least 30 December 2026, before this page went out, and had not read it for these stars. The page wrongly said that we found no earlier report for no. 6. It stays on the page, marked as already published, and the count is now 12 with no earlier report in the lists read, 2 named before as candidates and 1 already published. We then read every whole table we keep that gives star numbers or positions, for all 15 stars. That added one more credit, the light periods of nos. 4, 9, 10 and 11 in TARS, and no other published pair. What we did not read is now listed by name. Also corrected: the eclipses of no. 6. We had given them as 1.3 and 1.6 percent deep. They are 2 to 3 percent when the visible star is farthest and 6 to 7 percent when it is nearest, in all three TESS months. Our program had thrown out the deepest points as if they were errors; the EMONT depths showed us the mistake. We measured the other 14 stars again without that step: no other eclipse had been missed, and the depth for no. 1 stays. The periods, speeds and scores have not changed.
