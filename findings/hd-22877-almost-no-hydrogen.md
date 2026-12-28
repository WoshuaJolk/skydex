---
id: hd-22877-almost-no-hydrogen
name: "HD 22877 and five more stars that seem to have almost no hydrogen"
batch_count: 6
short_description: "HD 22877 very probably has almost no hydrogen. A paper of 2018 saw a first sign. Five fainter stars seem like it."
claim: "Six candidates, led by HD 22877 (G 8.8, listed as G0), which very probably has almost no hydrogen. Reis et al. (2018) noted before us that its infrared spectra (APOGEE) have no hydrogen absorption, and left the star unexplained. We add other light and two other telescopes: Gaia's fine spectrum shows no hydrogen, and LAMOST spectra of three nights have -0.24 to -0.13 Å at Hα against 1.84 to 3.52 Å in 12 ordinary stars. By Gaia's spectra alone CD-55 7274 and CD-51 11237 are very probably like it, and 2MASS J18015465-2814338, J18153336-2135032 and J19114080+1620417 are probably carbon stars with almost no hydrogen. By our strictest count about 1 in 6 finds is expected to be wrong, at most half."
claim_type: archival candidate
kind: hydrogen-deficient-star-candidates
uat:
- Hydrogen deficient stars
- R Coronae Borealis variable stars
- Chemically peculiar stars
- Carbon stars
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-27'
status: candidate
viewer: data-plot
images:
  cutout: null
  survey: dss2
  fov_arcsec: 180
  scale_label: '180" across, HD 22877'
  figure: findings/assets/hd-22877-almost-no-hydrogen/spectra.webp
  figure_caption: "The ordinary star has a deep hydrogen line. HD 22877 and R Coronae Borealis don't. The likeness doesn't show what kind of star HD 22877 is."
coords:
  ra_deg: 55.30367
  dec_deg: 24.89293
  epoch_mjd: null
identifiers:
- HD 22877
- 2MASS J03411288+2453344
- Gaia DR4 68385362640966912
- CD-55 7274
- CD-51 11237
- 2MASS J18015465-2814338
- 2MASS J18153336-2135032
- 2MASS J19114080+1620417
summary_rows:
- label: HD 22877, seen before us
  value: "no hydrogen lines in infrared light, left unexplained"
  dim: "Reis and others 2018"
- label: Very probably almost no hydrogen
  value: "HD 22877, CD-55 7274, CD-51 11237"
  dim: "kind open"
- label: Probably, as carbon stars
  value: "J18015465-2814338, J18153336-2135032, J19114080+1620417"
- label: HD 22877, hydrogen at 656 nm
  value: "nothing missing: -0.24 to -0.13"
  dim: "12 ordinary stars: 1.84 to 3.52 tenths of a nanometer"
- label: Its carbon lines
  value: "2 to 10 times as strong"
  dim: "as in any of the 12 ordinary stars"
- label: Its carbon for its iron (Sun = 1)
  value: "3 by one measurement, 19 by another"
  dim: "so its kind stays open"
- label: Expected wrong ones
  value: "about 1 in 6, at most half"
  dim: "by our strictest count, made afterwards"
- label: Missing
  value: "a second telescope for the five"
viewer_data:
  plot:
    mode: scatter
    x_label: "Wavelength of the line (nm)"
    y_label: "Missing light at the line (tenths of a nm)"
    y_ref: 0
    legend_pos: top-right
    x_min: 465
    x_max: 855
    y_min: -1
    y_max: 5.4
    annotations:
    - x: 486
      y: 4.1
      text: "hydrogen"
      align: left
    - x: 656
      y: 3.8
      text: "hydrogen"
      align: center
    - x: 522
      y: 1.35
      text: "carbon atoms"
      align: center
    - x: 711
      y: 2.2
      text: "carbon atoms"
      align: left
    - x: 833.51
      y: 1.1
      text: "carbon atoms"
      align: right
    series:
    - label: "HD 22877, three nights"
      color: "#d63a3b"
      style: points
      points:
      - [486, 0.62]
      - [486, 0.51]
      - [486, 0.57]
      - [505.22, 1.05]
      - [505.22, 0.98]
      - [505.22, 1.05]
      - [538.03, 0.83]
      - [538.03, 0.76]
      - [538.03, 0.71]
      - [656, -0.24]
      - [656, -0.13]
      - [656, -0.21]
      - [711, 1.90]
      - [711, 1.81]
      - [711, 1.86]
      - [833.51, 0.59]
      - [833.51, 0.67]
      - [833.51, 0.60]
reproduce:
  command: python3 findings/code/hd-22877-almost-no-hydrogen/numbers.py
  files:
  - path: findings/code/hd-22877-almost-no-hydrogen/numbers.py
    label: Recalculates the counts and comparisons quoted here
  - path: findings/code/hd-22877-almost-no-hydrogen/hd22877_lines.csv
    label: Hydrogen and carbon lines of HD 22877 against ordinary and known stars
  - path: findings/code/hd-22877-almost-no-hydrogen/stars.csv
    label: "The 12 stars that passed: place, measured values, published kind, our word"
  - path: findings/code/hd-22877-almost-no-hydrogen/judged.csv
    label: All 104 stars of the list and their outcome
  - path: findings/code/hd-22877-almost-no-hydrogen/README.md
    label: Columns, origin of the numbers, credits
  repo: null
  data_inputs: "Gaia DR4: mean RVS spectra (846 to 870 nm) of stars with Teff 5000 to 8200, [M/H] above 0.8 and log g 3.0 to 4.2 in ESA's neural-network table, signal 10 or more. LAMOST spectra of HD 22877."
credit:
  observed_by: "Gaia (ESA/DPAC), LAMOST (National Astronomical Observatories, Chinese Academy of Sciences), APOGEE (Sloan Digital Sky Survey), 2MASS, WISE and ASAS teams"
  found_by: "The missing infrared hydrogen lines of HD 22877: Itamar Reis, Dovi Poznanski, Dalya Baron, Gail Zasowski and Sahar Shahaf (2018). Its extra infrared light: Clarke, Oudmaijer and Lumsden (2005). The rest: @emrgnt-cmplxty"
data:
  survey: "Gaia DR4; LAMOST; APOGEE; 2MASS; WISE; ASAS; APPLAUSE"
  release: "Public archive data, among them Gaia DR4"
  usage_rules: "Measurements from public archives, with credit to each survey. The observations belong to the surveys. Our tables and the figure, which we drew ourselves: CC BY 4.0."
known_check:
  date: '2026-12-28'
  sources:
  - "Reis et al. 2018 (MNRAS 476, 2117), Kraemer et al. 2003 (AJ 126, 1423), Clarke et al. 2005, Kounkel et al. 2019, Ting et al. 2019"
  - "SIMBAD (its copy at Harvard, state of October 2026), for HD 22877 and eight of the other eleven"
  - "Tisserand's catalogue of November 2026 (235 stars), Tisserand et al. 2022, Crawford et al. 2022"
  - "VSX, GCVS, Skiff's spectral types, the catalogue of carbon stars (III/227)"
  - "Lists of helium stars, hot subdwarfs and stripped double stars"
  - "VizieR (copy at Harvard) within 5 arcseconds, OpenAlex and the web by name"
  - "ESO's archive of raw files"
  - "Skydex, 2,821 findings"
  result: "Asked on 26 to 28 December 2026. HD 22877 was noted before us: Reis et al. (2018) list it under its number 2M03411288+2453344 as an 'unexplained non red giant' with 'no H-Br absorption' (no infrared hydrogen lines) and a single peak, 'suggesting it is not a binary star'. Kraemer et al. (2003) list it as an infrared source, Clarke et al. (2005) its extra infrared light, and Kounkel et al. (2019) give nearly the same speed for three nights within one week of October 2011, without a verdict on a second set of lines. SIMBAD (its copy at Harvard, state of October 2026) has it as G0 with 12 papers, these among them. We found these papers only after this page was public. For the other five no list says that they have almost no hydrogen. That says little: the lists of soot stars, carbon stars, helium stars and variable stars reach the whole sky, but they collect what others found (of 137 bright warm carbon stars only 7 stand in III/227), and ESO's archive holds only what somebody pointed at. Gaia's own labels know carbon stars and fading soot stars, but none that we know of says 'almost no hydrogen'. Of the other five, SIMBAD has no entry for J18153336-2135032 and one paper, which we haven't checked, for J18015465-2814338, as a pulsating star. NOT ANSWERED: SIMBAD for the two CD stars and J19114080+1620417, its copy was too busy on 28 December 2026. Papers that name one of them only inside the text can be missed, as this one was. Closed to programs: the GALAH spectrum of CD-55 7274 and one paper of 2 November 2026 on this kind of star (aa62934-26). Already listed as something else: HD 22877 as G0, by ASAS as a young star, by ASAS-SN as a star with a gas disk; a study of 2019 gives it 4 times the Sun's carbon and 18 times its nitrogen for its hydrogen, from APOGEE's spectra, and marks its own fit as bad; J18015465-2814338 by OGLE as a small red giant; the two CD stars as 'Ge' in a list of 1972."
reported_to: "not yet"
---

## Plain-language summary

HD 22877, a star you can see with binoculars, very probably has almost no hydrogen. Others saw the first sign: in 2018 Itamar Reis and others noted that the hydrogen lines are missing in its infrared light, and left the star unexplained. We came to it another way and learned of their paper only afterwards. We find the lines missing in visible and deep red light, too, with two other telescopes. What kind of star it is stays open.

Five fainter stars seem to be like it, two very probably and three probably. No list we checked says so of these five, but that says little: the lists of soot, carbon and helium stars only collect what others found, and Gaia has no label for this kind.

The main doubts: the five rest on one telescope, and by our strictest count about 1 in 6 such finds is expected to be wrong, at most half.

Nine tenths of the atoms in an ordinary star are hydrogen. [About 235 giants](https://zenodo.org/records/24200207) are known that have lost nearly all of theirs, many astronomers think when two burnt-out stars merged. Some make soot and vanish for months (R Coronae Borealis stars, here "soot stars"). Their quiet sisters look like any yellow star. A few other stars lost their hydrogen to a partner.

**We don't know what kind of star HD 22877 is.** One measurement gives it 3 times the Sun's carbon for its iron, a second one, made without its name, 19 times. An earlier version of this page guessed a soot star from its carbon and its dust; that guess is gone, because the two values are too far apart to show the kind.

## Results

| Star | Brightness (G, larger is fainter) | Carbon band | What we may say | Missing hydrogen |
|---|---|---|---|---|
| **HD 22877** | 8.8 | 0.10 ± 0.06 | **very probably** almost no hydrogen, kind open | in infrared light by Reis and others (2018), by us with two other telescopes |
| CD-55 7274 | 10.7 | 0.06 ± 0.01 | **very probably** the same, kind open | seen by Gaia |
| CD-51 11237 | 10.8 | 0.05 ± 0.01 | **very probably** the same, kind open | seen by Gaia |
| 2MASS J18015465-2814338 | 13.8 | 0.29 ± 0.04 | **probably** a carbon star with almost no hydrogen | by likeness |
| 2MASS J18153336-2135032 | 13.7 | 0.50 ± 0.05 | **probably** the same | by likeness |
| 2MASS J19114080+1620417 | 14.1 | 0.27 ± 0.04 | **probably** the same | by likeness |
| J18105610-3014256, J18192465-2001477, J19255315+0426021 | 12.2, 14.0, 12.6 | 0.41, too noisy, 0.42 | listed carbon stars, **probably** almost no hydrogen | by likeness |

The carbon band is the light missing at 516 nanometers, in magnitudes. It counts from 0.25 on, if the error is at most 0.10.

Three more stars passed our rule: two close doubles ("can't tell") and 2MASS J18163358-2322017, listed as a spotted double. It counts as wrong, though it shines like at least 700 Suns, too bright for that kind.

| HD 22877 | Measured | Compared with |
|---|---|---|
| Hydrogen, 656 nm, three nights | -0.24, -0.13, -0.21 | 12 ordinary stars 1.84 to 3.52, three known soot stars -0.68 to 0.35 |
| Hydrogen, 486 nm | 0.62, 0.51, 0.57 | ordinary 1.59 to 3.83, one soot star 0.03 |
| Carbon atoms at four places | 2 to 10 times as strong | as in any of the 12 |
| Nitrogen, 747 nm | 1.24 to 1.26 | ordinary at most 0.05 |
| Scatter of its speed | 1.6 km/s | 40 soot stars 0.6 to 5.9, 54 known doubles 17.6 in the middle |

Lines are missing light in tenths of a nanometer. Below zero means more light than beside the line. Missing hydrogen alone makes all lines grow, those of iron up to 1.6 times (an added look). The star is about 12,000 light-years away and at least 3,000 times as bright as the Sun.

Warm dust surrounds it. Its extra infrared light was listed in 2005 (see below). This dust has probably changed ([follow-up](https://skydex.org/hd-22877-almost-no-hydrogen#followup-dust-probably-changed-since-1996)).

## What was known before

**The missing hydrogen lines of HD 22877 were noted eight years before us.** [Reis and others (2018)](https://arxiv.org/abs/1711.00022) let a program pick the oddest spectra of the American project APOGEE, which takes sharp infrared spectra. A few of them they couldn't explain, and one is this star, under its number 2M03411288+2453344. They call it an "unexplained non red giant" and write "there is no H-Br absorption", which means that the infrared lines of hydrogen are missing, on all three visits. They also give the first hint against a partner: one single peak where a double star can show two, "suggesting it is not a binary star".

**What we add:** the missing hydrogen lines and the strong carbon and nitrogen lines in visible and deep red light, its carbon measured against its iron, a search for a partner in 4.6 years of speeds, a probable change of the dust, and the five fainter stars.

**Its infrared light was known, too.** Both from the satellite MSX, [Kraemer and others (2003)](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/AJ/126/1423) list the star by name among the sources toward the Pleiades, and [Clarke and others (2005)](https://arxiv.org/abs/astro-ph/0508453) among stars with more infrared light than usual. [Kounkel and others (2019)](https://arxiv.org/abs/1903.10523) looked for partners of young stars in APOGEE's spectra. For this star their table gives nearly the same speed on three nights within one week of October 2011. Whether it has a second set of lines they leave open: their program couldn't take its signal apart.

SIMBAD (its copy at Harvard, state of October 2026) has HD 22877 as an ordinary G0 star and lists 12 papers, these among them. ASAS calls it a young star, ASAS-SN a star with a gas disk. A study of 2019 ([Ting et al.](https://arxiv.org/abs/1804.01530)) gives it 4 times the Sun's carbon and 18 times its nitrogen for its hydrogen, from APOGEE's spectra, and marks its own fit as bad. A list of 1972 calls the two CD stars "Ge". Three finds were known as carbon stars, but not as poor in hydrogen.

For the other eleven we found no list or paper that says that they lack hydrogen (26 to 28 December 2026). Which could have said it?

- **Lists of soot, carbon, helium and variable stars** reach the whole sky, but only collect what others found. Only 7 of 137 bright warm carbon stars stand in the general catalog of carbon stars.
- **Gaia** labels stars all over the sky by program. Its labels know carbon stars and fading soot stars ([type RCB](https://arxiv.org/abs/2211.17238)), but none that we know of says "almost no hydrogen".
- **Papers** we searched by title and abstract. Reis and others name HD 22877 only inside the text, so we missed them at first. We could have missed such a paper on the others, too.
- **SIMBAD** answered for eight of the eleven. Five it doesn't have, one it has without a paper, and two as pulsating stars with one paper each, which we haven't checked. For the two CD stars and J19114080+1620417 its copy was too busy on 28 December.
- **Closed to programs:** a GALAH spectrum of CD-55 7274 and one paper of November 2026 (aa62934-26).

## The light we used

| Source | Used | Left out |
|---|---|---|
| Gaia, fine spectra, 846 to 870 nm | 104 stars, judged once | 3 spoiled ones |
| LAMOST, three nights of 2014 and 2016 | HD 22877, 12 ordinary stars, known soot stars | its printed speeds: for one star they differ by 80 km/s within a month |
| APOGEE, sharp infrared spectra, three nights | carbon and iron of HD 22877, 25 yellow giants (Cepheids) and one known soot star | the hydrogen lines of HD 22877: our way of reading them missed its own test. Reis and others saw none |
| Gaia, single speeds, 2014 to 2020 | 12 of HD 22877, 40 soot stars, 54 doubles | 2 of 1,049 speeds, over 100 km/s off |

## How we measured

- **The way in.** ESA's automatic analysis knows no stars without hydrogen and gives them an impossible amount of metal. We took all 148 stars with temperature 5,000 to 8,200, metals ([M/H]) above 0.8, gravity (log g) 3.0 to 4.2 and signal 10 or more in its neural-network table. 44 were known ones of ours. The other 104 were sorted by published kind before a spectrum was loaded.
- **The rule.** Each spectrum is compared with known stars of all kinds at once, at any speed up to 300 km/s. It was built on one half of 511 known stars and tested once on the other.
- **Seen or by likeness.** In the first three stars, the hottest, hydrogen would leave a dip in Gaia's spectrum, and there is none. In cooler stars it leaves none anyway, so there we conclude from likeness.
- **Partner.** We fit the best round orbit of 50 to 1,500 days. "Double" means a swing of at least 15 km/s that explains 80% of the scatter. "Quiet" means no double and a scatter below 8 km/s.

## How we tested it

All marks were set before the data were loaded, except where the table says otherwise.

| Test | Mark | Outcome |
|---|---|---|
| Known stars, opened once | half of the soot stars found, at most 3 false alarms | Passed: 33 of 36, and 12 of 13 quiet sisters. None of 181 others |
| Lookalikes | at most 1 in 20 of each kind | **Missed for two kinds:** 5 of 11 DY Persei stars (cooler, sooty carbon stars) and 1 of 11 extreme helium stars passed. None of 41 others |
| The list itself | at least 3 finds among 36 unexplained stars, at most 2 among 40 that can't be of the kind | Passed: 8, all among nine we had predicted, and 0 |
| A judge who saw no names | 15 of 20 known ones, at most 1 in 20 others | Passed: 20 of 20, none of 58. It agreed on all 12 finds, on four with less certainty |
| HD 22877 with LAMOST | below all 12 ordinary stars and half their middle | Passed at 656 and 486 nm. Two earlier forms couldn't work and ended before its spectrum was opened |
| The same with a reader's windows | none | 656 nm: 0.21 to 0.29, still far below. **486 nm: inside the ordinary range** with a wider window, as other lines crowd there. So 656 carries the claim |
| Carbon atoms | above all 12 and twice their middle at two of four places, chosen after a first look | Passed at all four |
| Carbon band, first try | limit from known stars and Cepheids | **Missed:** none of 12 passed. Two Cepheids with hardly any blue light pushed the limit from 0.25 to 0.97, a fault in our rule |
| Carbon band, second try, fresh stars | at most 1 with hydrogen reaches 0.25 | Passed: 0 of 29, and 13 of 21 known ones do. So do five finds, whose values we knew beforehand |
| Ordinary carbon stars, 107, of them 88 warm | none passes | Passed: none comes close |
| Carbon for its iron, infrared | a second measurement without names within 2 times | **Missed:** 3.2 and 19 times the Sun's. For four Cepheids the two agree. So the kind of star stays open |
| Finds expected to be wrong, counted for the six and the two close doubles | fewer than 1 in 10 | Passed by the plan's two ways, 4 and 9 in 100. **A stricter count, made later, says 17 in 100, at most half** |
| Partner: does the method work? | five marks | Passed: 0 of 40 soot stars called double, 51 of 54 doubles found, 95% of planted orbits found. HD 22877 itself: "quiet" |
| Did HD 22877 ever fade? | 1 magnitude, two nights within 60 days | Not in 206 nights (ASAS, 2002 to 2009), nor by more than 0.26 for Gaia (2014 to 2020). One plate of 1921 shows it 2 magnitudes fainter, but 2 of 11 neighbors "fall" on plates, too |
| Dust, 1996 against 2006 | 1 in 100 steady stars as far off, and 30% | Passed for "probably": 2 of 886, and 57% more light. We knew this odd value before we set the mark. **"Very probably" (0.3 in 100) missed** |
| Dust, 1983 against 2010 | 8 usable soot stars | **Missed:** 7. So its 0.90 times doesn't mean "unchanged" |

**Who measured blind.** The judge, and the second measurer of the carbon. That one had seen the star's name in the name of a folder and says that it didn't use it. Readers repeated the main numbers with their own programs, but knew which star it was. All are AI agents of one model. No astronomer has checked this.

**What we got wrong.** We first measured a known soot star at a wrong speed (+180 instead of -338 km/s), and so believed that HD 22877 has carbon bands as deep. They are weak at best. Its carbon shows in single atoms.

## What speaks against it

- **Glowing gas could fill the dips of the first three,** the best ordinary explanation. "Ge" normally means bright hydrogen lines, and ASAS-SN speaks of a gas disk. Against it: HD 22877 looks the same on three nights in two years, its infrared hydrogen lines were missing on three nights of 2011, too (Reis and others; dates from Kounkel and others), the two CD stars have calcium lines as deep as the known stars, and a known dustless sister is called "Ge", too.
- **In the six cooler finds nobody has seen that hydrogen is missing.** The carbon band shows only carbon. Of five listed carbon stars on our list three passed, and we can't tell whether they are wrong ones.
- **OGLE lists J18015465-2814338 as a small pulsating red giant.** It is far too blue for that. We saw this only after our lists were fixed. If it counts as wrong, too, about 2 in 10 finds are expected to be wrong, more than our plan allows.
- **No partner doesn't mean soot star.** Most lone stars are as quiet, and a burnt-out core that flared up once more would be alone, too. A partner like the known ones (swing 46 to 51 km/s) would look this quiet in 0.1 of 100 cases, but one lighter than about a tenth of the Sun, or a far one, could stay hidden. The known hydrogen-poor doubles couldn't be tested: Gaia marks all their 99 speeds as invalid, because of bright lines. HD 22877 shows none.
- **The changed dust rests on one value of one satellite,** and the shape of the light may explain a part. Among the 43 steady stars as dusty as HD 22877 one is as far off, a chance of 4.5 in 100, which misses our mark.

**What kind of star it is stays open.** 17 known soot stars have 15 to 230 times the Sun's carbon for their iron. HD 22877 has 3.2 (1.8 to 5.6) by our simple model and 19 (6.5 to 48) by the second one, which has many layers. For the one soot star we could test, with a published 23, ours came out too low (13) and the second too high (36). So we can't say which is nearer the truth.

## What would settle it

- **For each star one spectrum from 470 to 670 nanometers.** It shows carbon and hydrogen at once. For most, a mirror of one or two meters is enough.
- **For HD 22877** a sharp spectrum in visible light, which shows dozens of carbon lines. At least 15 times the Sun's carbon for its iron, as in the known soot stars, would speak for one. Old photographs that show it dark would settle it at once.

## Sources

HD 22877 before us: Reis et al. 2018 (MNRAS 476, 2117, arXiv:1711.00022), Kraemer et al. 2003 (AJ 126, 1423), Clarke et al. 2005 (arXiv:astro-ph/0508453), Kounkel et al. 2019 (arXiv:1903.10523), found through SIMBAD (its copy at Harvard, state of October 2026). Gaia DR4 (ESA), LAMOST DR7, APOGEE (Sloan Digital Sky Survey, release 17), orbits from the catalog SB9. ESA's table: arXiv:2612.03724. Known stars: Tisserand et al. 2022 (arXiv:2112.07693), Crawford et al. 2022 (arXiv:2210.04416). Their carbon and iron: Asplund et al. 2000, from the table in Jeffery et al. 2011 (arXiv:1103.1556). Hydrogen-poor doubles: Jeffery 2022 (arXiv:2211.03598). Smaller details: the README beside the program.

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-28: Reis and others (2018) noted the missing infrared hydrogen lines of HD 22877 before us. Kraemer and others (2003) had listed its infrared light, and Clarke and others (2005) that it is more than usual. We had missed all three. The picture no longer says "our find" beside HD 22877.
