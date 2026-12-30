---
id: hd-168769-pass-corrected-for-companion
name: "HD 168769 passed farther from the Sun than listed"
short_description: "Listed as a close visitor 2 million years ago, this star stayed about 15 light-years away. Its companion hid that"
claim: "HD 168769 (HIP 90112) passed the Sun 2.0 million years ago at about 4.7 parsecs (90% range 4.1 to 5.8; rather 3 to 5.5, because its companion is measured badly), not at the 0.8 to 1 parsec of four published lists. The lists follow the bright star alone over Gaia's few years. Its companion, 1.7 arcseconds away and with about half the mass of the Sun, wasn't counted; Dybczyński and others had suspected one in 2024, and Zer0codestuff on GitHub had dropped the star from the list as a double on 22 December 2026, six days before us, without a new distance. It came out of a check of all 13 listed passes of bright stars within 1 parsec that could be judged with a motion over 26 years. Two hold (Gliese 710, Proxima Centauri), two stay open (HD 32816, where a pass is likely, and HD 102928). The other eight fall by Gaia's newer numbers or earlier papers, which isn't our finding. No pass that everybody missed turned up, but the method finds only 17 in 100 of them."
claim_type: independent test of a published result
kind: stellar-flyby
uat:
- Close encounters
- Visual binary stars
- Astrometric binary stars
- Solar neighborhood
- Oort cloud
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/hd-168769-pass-corrected-for-companion/passes.webp
  figure_caption: "The 13 listed passes we could judge. Ring: closest distance in a list. Dot: our own value, with its 90% range (for HD 168769 the wider range we trust more). HD 32816 is shown with Gaia's speed; with an older speed the range is 0.3 to 9."
coords:
  ra_deg: 275.831801
  dec_deg: -39.520001
  epoch_mjd: null
identifiers:
- HD 168769
- HIP 90112
- Gaia DR4 6726602067616477056
- Gaia DR4 6726602067616477184 (companion)
summary_rows:
- label: closest pass
  value: "about 4.7 parsecs"
  dim: "15 light-years; 90% range 4.1 to 5.8, rather 3 to 5.5"
- label: listed until now
  value: "0.8 to 1 parsec"
  dim: "bright star alone, in four lists"
- label: when
  value: "2.0 million years ago"
- label: companion
  value: "about half a Sun"
  dim: "1.7 arcseconds away, seen by Gaia, badly measured"
- label: measured again without a name
  value: "4.7 and 4.4 parsecs"
  dim: "two AI agents with their own programs, the same data"
- label: Who checked a list before us
  value: "Zer0codestuff on GitHub, 61 passes"
  dim: "22 December 2026, with unseen companions; 25 stay within 1 parsec"
- label: the 13 listed passes we judged
  value: "2 hold, 2 are open, 9 fall"
  dim: "eight of the nine by Gaia's newer numbers or earlier papers"
viewer_data:
  plot:
    mode: scatter
    x_label: "Million years from now"
    y_label: "Distance from the Sun (parsecs; line: 1)"
    y_ref: 1
    legend_pos: bottom-left
    series:
    - label: "bright star alone, as in the lists"
      color: "#8c8c8c"
      style: line
      points:
      - [-2.450, 11.08]
      - [-2.400, 9.71]
      - [-2.350, 8.33]
      - [-2.300, 6.96]
      - [-2.250, 5.60]
      - [-2.200, 4.24]
      - [-2.150, 2.90]
      - [-2.100, 1.65]
      - [-2.050, 0.90]
      - [-2.000, 1.65]
      - [-1.950, 2.90]
      - [-1.900, 4.24]
      - [-1.850, 5.60]
      - [-1.800, 6.96]
      - [-1.750, 8.33]
      - [-1.700, 9.71]
      - [-1.650, 11.08]
      - [-1.600, 12.46]
    - label: "the pair, Gaia's fourth release"
      color: "#f47230"
      style: line
      points:
      - [-2.450, 12.37]
      - [-2.400, 11.10]
      - [-2.350, 9.87]
      - [-2.300, 8.67]
      - [-2.250, 7.55]
      - [-2.200, 6.52]
      - [-2.150, 5.65]
      - [-2.100, 5.01]
      - [-2.050, 4.71]
      - [-2.037, 4.70]
      - [-2.000, 4.81]
      - [-1.950, 5.28]
      - [-1.900, 6.04]
      - [-1.850, 7.00]
      - [-1.800, 8.08]
      - [-1.750, 9.24]
      - [-1.700, 10.46]
      - [-1.650, 11.71]
      - [-1.600, 12.99]
    - label: "the pair, Gaia's third release"
      color: "#257de0"
      style: line
      points:
      - [-2.450, 11.94]
      - [-2.400, 10.64]
      - [-2.350, 9.36]
      - [-2.300, 8.11]
      - [-2.250, 6.92]
      - [-2.200, 5.81]
      - [-2.150, 4.85]
      - [-2.100, 4.14]
      - [-2.050, 3.81]
      - [-2.041, 3.80]
      - [-2.000, 3.97]
      - [-1.950, 4.56]
      - [-1.900, 5.45]
      - [-1.850, 6.51]
      - [-1.800, 7.68]
      - [-1.750, 8.91]
      - [-1.700, 10.17]
      - [-1.650, 11.47]
      - [-1.600, 12.78]
reproduce:
  command: python3 findings/code/hd-168769-pass-corrected-for-companion/check_pass.py
  files:
  - path: findings/code/hd-168769-pass-corrected-for-companion/check_pass.py
    label: "Calculates the pass of HD 168769 and the other listed passes from the tables"
  - path: findings/code/hd-168769-pass-corrected-for-companion/listed_passes.csv
    label: "What every list says about each star, our distance, range and word"
  - path: findings/code/hd-168769-pass-corrected-for-companion/motions.csv
    label: "Place, distance, three motions and speed of each star"
  - path: findings/code/hd-168769-pass-corrected-for-companion/companion.csv
    label: "The companion of HD 168769 in Gaia's third and fourth release"
  - path: findings/code/hd-168769-pass-corrected-for-companion/bent_paths.csv
    label: "The three of the 13 stars whose path bends in Gaia's fourth release"
  - path: findings/code/hd-168769-pass-corrected-for-companion/README.md
    label: "Columns, sources, and what the program does not calculate again"
  repo: null
  data_inputs: "Gaia DR4 (through GAVO) and DR3, the Hipparcos-Gaia motions of Brandt 2021, older speeds of Gontcharov 2006 and Grenier and others 1999, published lists of close passes, all public"
credit:
  observed_by: "ESA Gaia and ESA Hipparcos"
  measured_by: "Gaia DPAC; the motion over 26 years by Timothy Brandt (2021)"
  found_by: "The listed pass: Bailer-Jones, Bobylev and Bajkova, and others. A probable companion: Piotr Dybczyński and others (2024). Dropped from the list as a double: Zer0codestuff on GitHub (22 December 2026). Pass of the pair: @emrgnt-cmplxty"
data:
  survey: Gaia and Hipparcos
  release: "Gaia DR4 and DR3; Hipparcos-Gaia Catalog of Accelerations, EDR3 edition"
  usage_rules: "Public archive data. This work uses data from the ESA mission Gaia, processed by the Gaia DPAC, and VizieR tables. Our tables: CC BY 4.0."
known_check:
  date: '2026-12-28'
  sources:
  - "Skydex: every text and table, state of 28 December 2026, 08:23 UTC, by subject and by the names and numbers of the stars"
  - "DataCite, with the records of arXiv and Zenodo: questions by subject and by the names of the stars, 27 and 28 December 2026"
  - "Bailer-Jones 2015, 2018 and 2022 (arXiv:1412.3648, arXiv:1708.08595, arXiv:1805.07581, arXiv:2207.06258)"
  - "Bobylev and Bajkova 2021 (arXiv:2104.10487)"
  - "Dybczyński and others 2024 (arXiv:2312.11124) and their database StePPeD 3.3"
  - "Fernandez-Puig and others 2026 (arXiv:2605.16496), Taylor 2026 (doi:10.3847/2515-5172/aeccdb)"
  - "Vats (doi:10.5281/zenodo.24885340), Maeda (doi:10.5281/zenodo.24850995), Fish (doi:10.5281/zenodo.24773407), Ranzoni (doi:10.5281/zenodo.25665675)"
  - "GitHub: guillochon/gaia-dr4-ideas and Zer0codestuff/exploringtheuniverse (the second one read again on 30 December 2026)"
  result: "The pass of HD 168769 is listed at 0.82 to 0.97 parsecs in four lists, always from the bright star alone. Dybczyński and others suspected a companion without data for it, and exploringtheuniverse marks the star as double. No source found that gives the pass of the pair before us. Listed passes had been checked before: on 22 December 2026 Zer0codestuff (exploringtheuniverse) followed the 61 of the list of 2022 with Gaia's fourth release and allowed for unseen companions, and checked Gliese 710 with its place of 1991, too. arXiv's own search and SIMBAD could not be reached."
reported_to: not yet
---

## Plain-language summary

HD 168769 is a star 185 light-years away. Four published lists say that it came within 0.8 to 1 parsec of the Sun 2 million years ago, nearer than any star is today. (1 parsec is 3.3 light-years, the nearest star is at 1.3.) **It didn't. It passed at about 4.7 parsecs, or 15 light-years.** It has a small companion, and the lists followed the bright star alone. The two swing around each other, and that swing hid most of their real motion.

The companion is measured badly, so the distance could also be 3 or 5.5 parsecs. A pass within 1 parsec would need its motion to be quite wrong. That it probably exists was said before us, in 2024, by Piotr Dybczyński and others. They had no usable data for it.

This came out of a check of all 13 listed close passes of bright stars that we could judge. **Two hold, Gliese 710 and Proxima Centauri.** Two stay open. The other eight fall, too, but Gaia's newer numbers or earlier papers already say so.

**We weren't the first to check such a list.** An AI group that writes as [Zer0codestuff on GitHub](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/dr4-stellar-flybys/content.md) had followed 61 listed passes six days before us, and had allowed for unseen companions. Gliese 710 and Proxima hold there, too. HD 168769 is dropped there as a double star, without a new distance. Our part is that distance, and the motion over 26 years for all 13 bright stars.

![Thirteen stars in rows, on a scale from 0.05 to 65 parsecs. A ring marks the closest distance in a list, a filled dot our own value. For Gliese 710 and Proxima the dot lies in the ring. For HD 168769 the ring lies at 0.8 and the dot at 4.7 parsecs.](findings/assets/hd-168769-pass-corrected-for-companion/passes.webp)

## Results

**HD 168769, closest to the Sun 2.0 million years ago, in parsecs:**

| Motion used | Straight line | With the pull of the Milky Way |
|---|--:|--:|
| Bright star alone, Gaia's few years (as in the lists) | 1.0 | 0.9 |
| Bright star alone, 26 years | 2.2 | 2.1 |
| **The pair, companion as in Gaia's fourth release** | **4.8** | **4.7 (4.1 to 5.8)** |
| The pair, companion as in Gaia's third release | 3.9 | 3.8 |
| The pair, companion's motion from its places of 2016.0 and 2017.5 | 4.6 | 4.5 |

- **The range** (4.1 to 5.8) should hold the truth in 90 of 100 cases, if the companion's motion is right. We trust it less than that. With either release, and any mass of the bright star between 0.6 and 2 Suns, the pass lies between 3 and 5.5 parsecs. That is the bar in the picture.
- **How wrong would Gaia have to be?** Even if both motions were off by about 3 thousandths of an arcsecond a year in each direction, several times the stated errors, fewer than 1 in 100 cases would come within 1 parsec.
- **If nothing were known about the companion's motion,** and any orbit allowed that keeps the two together, 8 of 100 cases would pass within 1 parsec (middle: about 2.5).
- **There is probably a third body that nobody has seen,** a faint star or something lighter. The bright star's motion changes about five times as fast as the companion we see could make it. Gaia's newest release fits that. It has no orbit for the star in either of its two tables of orbits, but a path that bends: the motion changes by 0.18 thousandths of an arcsecond a year in each year, about 13 times the error. We had calculated the same size from the older motions, but in a direction 44 degrees away. That can be, because the pull turns as the body moves. A companion that needs longer than Gaia's five and a half years for one turn often shows itself like that. Our range allows for such a body: the program tried many possible ones that fit the older motions, and in none of 4,000 draws did the pass come within 1 parsec. The bend itself wasn't used in that.

**The 13 listed passes we could judge.** "Lists" counts how many of the lists we compared have the star within 1 parsec.

| Star | Closest in a list | Lists | Ours (90% range) | When (million years) | Word |
|---|--:|--:|--:|--:|---|
| Gliese 710 (HIP 89825) | 0.05 | 10 | 0.05 (0.05 to 0.06) | in 1.3 | holds |
| Proxima Centauri (HIP 70890) | 0.94 | 7 | 0.98 (0.97 to 0.99) | in 0.03 | holds |
| HD 32816 (HIP 23714) | 0.38 | 5 | 0.46 (0.19 to 3.5) | 5.2 ago | open, a pass is likely |
| HD 102928 (HIP 57791) | 0.40 | 1 | 7.8 (2.9 to 15) | 5.3 ago | open |
| **HD 168769 (HIP 90112)** | **0.82** | **3** | **4.7 (4.1 to 5.8)** | **2.0 ago** | **falls, by its companion** |
| Van Maanen's star (HIP 3829) | 0.95 | 1 | about 4.2 | | falls, by a corrected speed |
| HD 179939 (HIP 94512) | 0.93 | 2 | 1.07 (1.00 to 1.13) | in 3.2 | falls, only just |
| HIP 85661 | 0.59 | 1 | 3.6 (2.0 to 5.2) | in 1.7 | falls |
| GJ 183 (HIP 23311) | 0.55 | 1 | 8.18 (8.15 to 8.21) | 0.06 ago | falls |
| HIP 91012 | 0.49 | 1 | 8.7 (8.2 to 9.2) | in 6.9 | falls |
| Gamma Microscopii (HIP 103738) | 0.83 | 1 | 24 (12 to 39) | 6.7 ago | falls |
| HIP 22111 | 0.87 | 1 | 24 (22 to 25) | 11 ago | falls |
| HIP 75159 | 0.76 | 1 | about 64 | in about 21 | falls |

- **The last seven fall by Gaia's plain motion alone.** That isn't our finding. For GJ 183, HIP 91012 and HIP 75159 the list of 2015 had used false speeds and marked them as doubtful itself.
- **HD 32816 is likely, but open.** With Gaia's speed (46.6 ± 1.0 km/s) the chance of a pass within 1 parsec is 87 in 100. An older speed from the ground (40.2 ± 8.7, [Grenier and others 1999](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/A%2BAS/137/451)) comes from three exposures that scatter more than they should. With it alone the chance is 39 in 100, with both together 86. Our rule asks every calculation to agree. Gaia's own speeds don't agree well either: the third release had 42.8 ± 1.1, and with that the pass comes out at 0.9 parsecs (0.4 to 4.0), with a chance of 65 in 100. Zer0codestuff had left the star open before us, for another reason: its path seems to bend a little. With an unseen companion they get anything from 0.29 to 9.6 parsecs.
- **HD 102928** is a known pair. Gaia's own orbit for it gives 1.4 parsecs and a chance of 24 in 100. It is the only one of the 13 stars with an orbit in Gaia's tables.
- **HIP 85661** probably has an unseen companion, too: in Gaia's newest release its path bends, and the bend is 50 times as large as its error. Vedant Badoni had already taken the star's distance, but not its motion, from Gaia's fit with this bend, in the files of [their entry](https://skydex.org/future-brightest-stars-hd-179939), and gets 2.5 parsecs in 1.8 million years. That lies in our range.
- **Van Maanen's star holds only with a false speed.** The tables say 263 km/s, which goes back to a single exposure in a list of 1926. [Lindegren and Dravins](https://arxiv.org/abs/2105.09014) showed in 2021 from its motion that it is about -12 ± 7 km/s. Our own program was fooled and said "holds".
- **Not judged:** Alpha Centauri A and B, HIP 85605 and HIP 63721, which have no motion over 26 years in the table we used. Nobody doubts Alpha Centauri. The other two have doubtful measurements, as the author of the list says. HIP 42525 and HIP 55606, also from the list of 2015, can't have come that close at any speed and aren't counted.

**Passes that everybody missed: we found none.** That says little, because our method finds only 17 of 100 hidden ones. About one was to be expected (0.9), and none comes up in 40 of 100 cases.

## What was known before

- **A listed set of passes, checked six days before us.** [Zer0codestuff](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/dr4-stellar-flybys/content.md) followed the 61 passes of Bailer-Jones's list of 2022 with Gaia's fourth release and allowed for unseen companions ([22 December 2026](https://github.com/Zer0codestuff/exploringtheuniverse/commit/3a878e5020625087df7c7f73aeda1ab86a1360f6)). 25 of them stay within 1 parsec. Three of our 13 stars are among the 61: Gliese 710, Proxima and HD 168769. They look for companions in Gaia's single measurements over five and a half years, we in the motion over 26 years. They also gave Gliese 710 [a check of its own](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/gl710-flyby-survives-companions/content.md) with its place of 1991, on the same day: 0.053 parsecs, and the pass holds even if the star has an unseen companion. Ours is 0.05. Since 29 December their page names our 4.7 parsecs for HD 168769.
- **The companion.** [Dybczyński and others 2024](https://arxiv.org/abs/2312.11124) wrote that HD 168769 probably has one, "but no reliable data for secondaries are available", and treated it as single. Gaia's third release had measured it, but badly. Their own [list](https://pad2.astro.amu.edu.pl/stars/index.php?n=Stars33.Main1) of 2023 doesn't have the star among its 59 passes within 1 parsec, and we found no word there on why. The project [exploringtheuniverse](https://github.com/Zer0codestuff/exploringtheuniverse) (Zer0codestuff) marks the star as double, without a new distance.
- **HD 168769 in lists.** Bailer-Jones: [2015](https://arxiv.org/abs/1412.3648) 1.1 parsecs, [2018](https://arxiv.org/abs/1708.08595) 2.1 (with a motion over 24 years), [2022](https://arxiv.org/abs/2207.06258) 0.82. [Bobylev and Bajkova 2021](https://arxiv.org/abs/2104.10487) 0.97, [Maeda](https://doi.org/10.5281/zenodo.24850995) 0.91, [guillochon](https://github.com/guillochon/gaia-dr4-ideas) 0.93. We learned of Bobylev and Bajkova's list only after our calculation, so the table doesn't count it.
- **Other lists we compared:** Bailer-Jones 2018 ([second](https://arxiv.org/abs/1805.07581)), [Taylor 2026](https://doi.org/10.3847/2515-5172/aeccdb), [Vats](https://doi.org/10.5281/zenodo.24885340), exploringtheuniverse, and the database [StePPeD](https://pad2.astro.amu.edu.pl/stars/index.php?n=Stars33.Main1) of Dybczyński and others.
- **Counting a pair as a whole.** StePPeD does it for pairs it knows, [Fernandez-Puig and others 2026](https://arxiv.org/abs/2605.16496) did it for 54 near pairs, and guillochon named it as an open idea for all. On Skydex, Wentao Li, Samir Mohammad and Mithil Salunkhe did it for [HD 7977](https://skydex.org/hd-7977-missed-the-solar-system), once the closest pass known, three days after exploringtheuniverse. Vedant Badoni did it for [UCAC4 237-008148](https://skydex.org/ucac4-237-008148-flyby-corrected-for-companion) and for [29,023 pairs](https://skydex.org/twin-red-dwarfs-future-flyby), among which two red dwarfs came out as a coming pass.
- **The motion over 26 years.** Vedant Badoni used it for the brightest of [164 stars that could one day outshine Sirius](https://skydex.org/future-brightest-stars-hd-179939), for the same reason as we do. HD 179939 passes at 1.1 parsecs there, as with us. Zer0codestuff used places of 1991 for Gliese 710 (see above) and for [HD 7977](https://github.com/Zer0codestuff/exploringtheuniverse/blob/master/nodes/hd7977-no-close-flyby/content.md).
- **Van Maanen's star.** Bobylev and Bajkova also wrote in 2021 that a close pass is ruled out with the speed from its spectra.

**Asked on 27 and 28 December 2026:** all texts and tables of Skydex, and the records of arXiv and Zenodo at DataCite, by subject and by the names of the stars. We found no corrected distance for HD 168769, and nobody who had checked all of these bright stars with the 26 years. For single ones it had been done: Gliese 710 by Zer0codestuff, HD 179939 by Vedant Badoni. Our search doesn't prove that nobody did more.

## How we measured

- **Motions.** The satellite Hipparcos measured 118,000 bright stars around 1991. From its places and Gaia's, [Brandt 2021](https://arxiv.org/abs/2105.11662) made a motion over about 26 years. In that time most swings average out.
- **Companions that Gaia sees** count with their mass, taken from their light. For HD 168769 that is 0.54 Suns beside 0.89, about 100 times as far apart as the Earth is from the Sun. One turn takes centuries, so even 26 years don't average it out.
- **Companions that nobody sees.** Many possible ones are tried for each star. Each counts as much as it explains the motions and the speeds.
- **Path.** Star and Sun then move through a model of the Milky Way, up to 12 million years.
- **Words.** "Holds" needs a chance above 80 in 100, and at least 50 in every further calculation, such as the one with a second speed. "Falls" needs less than 20 in all of them. The rules were fixed on 28 December 2026. Then the program ran once over the real stars. Of these 13 only Gliese 710 had been calculated before, as a test.

## How we tested it

A second AI agent read the plan twice. It noticed that a first version of the method didn't know the companions that Gaia sees. All tests below ran with the second version, and each mark was written down before its test.

| Test | Mark | Outcome |
|---|---|---|
| HD 7977, whose real distance is known | range holds 2.5 or 3.0 parsecs | Passed: 0.8 to 5.3 |
| Gliese 710 | below 0.15 parsecs | Passed: 0.05 |
| 300 real pairs with an orbit from Gaia: range holds the motion of the pair | 70 in 100 | Passed: 95 |
| 84 wide pairs, calculated from either star | 75 in 100 agree | Passed: 98 |
| 3,000 invented stars: range holds the truth | 80 in 100 | Passed: 94 |
| The same with quite different companions | 80 in 100 | Passed: 94 |
| New passes among 75,000 invented stars: share that is right | 60 in 100 | Passed: 80 (71 to 89) |
| 132 real pairs with orbits of 2 to 5.5 years | 70 in 100 | Passed: 94 |
| HD 168769 again, without a name, by a second AI agent with its own program | no pass, middle within 1.5 parsecs of ours | Passed: 4.67 (4.13 to 5.37), straight line |
| The same by a third AI agent | the same | Passed: 4.37 (3.48 to 5.12), straight line |
| Twelve nameless stars, the same two agents | 10 of 12 agree with ours | Passed: 12 and 11. The one outside is HIP 85661, whose path bends (see above) |

- **The nameless repeats used the same numbers from Gaia.** They check the calculation, not Gaia. No astronomer has checked it.
- **Two words aren't the program's.** It called four passes "holds". One was van Maanen's star, with the false speed. The other was HD 32816, because for hot stars the program left out one kind of older speed. Another AI agent noticed that after the opening. With the older speed our rule says "open".

## What speaks against it

- **The companion's measurement is poor.** Gaia's mark for a poor fit (RUWE, 1 is good) is 7 in the third release and 38 in the fourth. The two releases disagree about its motion by more than their errors.
- **The supposed third body** is only allowed for, not known. The bent path says that something pulls, but not what it is or how it moves. So the last doubt about the pass stays open.
- **Our ranges are roughly right, not exact.** Among the invented stars that came near in the largest test they held the truth in 85 of 100 cases, not 90, and in only 78 where an unseen companion takes 5 to 300 years for one turn.
- **Bright stars only.** Most stars that pass the Sun are faint red dwarfs. We say nothing about them.
- **HD 32816 depends on the pull of the Milky Way.** On a straight line it would pass at about 5 parsecs. HD 179939 sits so close to the edge that the model decides, too.
- **A wrong speed goes unnoticed,** as van Maanen's star shows.

## What would settle it

An orbit for the unseen companion of HD 168769. Gaia's fifth release, with about twice the time, may give one. Or one sharp picture of the pair today: since 2016 the companion should have moved by 0.12 to 0.16 arcseconds to the northwest against the bright star, if Gaia is roughly right. For a pass within 1 parsec it would have had to move east instead. For HD 32816, a good speed from the ground.

## Sources

Gaia (ESA, DPAC), third and fourth release, the fourth through GAVO (dc.g-vo.org) and, for orbits and bent paths, ESA's archive. Hipparcos (ESA 1997, van Leeuwen 2007). Motions: Brandt 2021. Older speeds: Gontcharov 2006, Grenier and others 1999. Pairs: El-Badry, Rix and Heintz 2021, Washington Double Star Catalog. Orbits of the fourth release: Shahaf and others, "Triage of the Gaia DR4 astrometric orbits. I." (in preparation, gams-triage.org). Tables through VizieR (CDS, Strasbourg, and its copy at Harvard). Lists and papers: linked above.

## Corrections

- 2026-12-30: **Others had checked such a list before us.** We had written that we found nobody who had checked the listed passes with the 26 years. That went too far: Zer0codestuff had done it for Gliese 710 on 22 December 2026, six days before us. On the same day they had put up a check of 61 listed passes that allows for unseen companions. We had named their list and their mark for HD 168769, but not these two checks. Claim, summary, credits and earlier work now say so. No number of ours changed.
- 2026-12-28: We had written that Gaia's fourth release has an orbit for HD 168769. It has none, only a path that bends.

Made with AI agents. No journal has reviewed it.
