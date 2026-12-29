---
id: nq-vulpeculae-slow-fading-2024-2025
name: "NQ Vulpeculae: the star of the nova of 1976 slowly faded to about a quarter of its light by November 2025"
short_description: "This old nova was steady until spring 2024, then faded to about a quarter of its light. Is it still faint?"
claim: "NQ Vulpeculae, the star of the nova of 1976, stayed within 95 to 102% of its usual red light in every year from 2018 to 2023. From spring 2024 it slowly faded, to 25% in red and 21% in green light in November 2025. From 30 January to 8 February 2026 it had 38% in red, but on five poor nights only. Then the public alerts we used end, so we can't say how bright it is today. A second count without names finds the same faint spells, to the night. By our own rule the word is 'fainter', not 'less than a quarter': that test was narrowly missed. We found no earlier report. The cause is natural and open: probably less gas flows between the two stars, but dust isn't ruled out. All of it rests on one telescope, ZTF."
claim_type: measurement
kind: old-nova-fading
uat:
- Classical novae
- Cataclysmic variable stars
- Variable stars
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-28'
status: candidate
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 292.31146
  dec_deg: 20.46661
  epoch_mjd: null
identifiers:
- NQ Vul
- NQ Vulpeculae
- Nova Vulpeculae 1976
summary_rows:
- label: 2018 to 2023
  value: "steady: 95 to 102% of its usual red light in every year"
  dim: "usual light: magnitude 17.25 in red, 18.26 in green"
- label: November 2025
  value: "25% in red, 21% in green light"
  dim: "red about 18.7, green about 20.0"
- label: Last seen, 30 January to 8 February 2026
  value: "38% in red"
  dim: "five poor nights; no public alerts after that"
- label: Today
  value: "we can't say"
  dim: "a few new pictures would show it"
- label: Second count without names
  value: "the same faint spells, to the night"
  dim: "from the same data"
- label: Cause
  value: "open: less gas, or dust"
viewer_data:
  plot:
    mode: timeseries
    x_label: "Year (until 2023 one point a year, from 2024 on one point a month)"
    y_label: "Light in percent of the usual"
    legend_pos: bottom-left
    series:
    - label: "Red light"
      color: "#d63a3b"
      style: points
      points:
      - [2018.50, 102]
      - [2019.50, 100]
      - [2020.50, 95]
      - [2021.50, 98]
      - [2022.50, 99]
      - [2023.50, 99]
      - [2024.12, 91]
      - [2024.21, 89]
      - [2024.29, 82]
      - [2024.38, 82]
      - [2024.46, 87]
      - [2024.54, 78]
      - [2024.62, 80]
      - [2024.71, 70]
      - [2024.79, 74]
      - [2024.88, 71]
      - [2024.96, 53]
      - [2025.04, 41]
      - [2025.12, 52]
      - [2025.21, 47]
      - [2025.29, 44]
      - [2025.38, 45]
      - [2025.46, 45]
      - [2025.54, 40]
      - [2025.62, 41]
      - [2025.71, 38]
      - [2025.79, 35]
      - [2025.88, 25]
      - [2025.96, 36]
      - [2026.04, 36]
      - [2026.12, 43]
    - label: "Green light"
      color: "#2a9d4a"
      style: points
      points:
      - [2018.50, 99]
      - [2019.50, 97]
      - [2020.50, 90]
      - [2021.50, 93]
      - [2022.50, 94]
      - [2023.50, 95]
      - [2024.21, 92]
      - [2024.29, 79]
      - [2024.38, 78]
      - [2024.46, 89]
      - [2024.54, 72]
      - [2024.62, 67]
      - [2024.71, 66]
      - [2024.79, 63]
      - [2024.88, 67]
      - [2024.96, 56]
      - [2025.12, 36]
      - [2025.21, 47]
      - [2025.29, 40]
      - [2025.38, 38]
      - [2025.46, 35]
      - [2025.54, 33]
      - [2025.62, 31]
      - [2025.71, 30]
      - [2025.79, 24]
      - [2025.88, 20]
      - [2025.96, 39]
reproduce:
  command: python3 findings/code/nq-vulpeculae-slow-fading-2024-2025/recount.py
  files:
  - path: findings/code/nq-vulpeculae-slow-fading-2024-2025/recount.py
    label: Works out the table, the yearly values and the faint spells again
  - path: findings/code/nq-vulpeculae-slow-fading-2024-2025/nights.csv
    label: "Light night by night: NQ Vulpeculae and the two test stars"
  - path: findings/code/nq-vulpeculae-slow-fading-2024-2025/yearly.csv
    label: Year by year from the telescope's star list, with a steady star beside it
  - path: findings/code/nq-vulpeculae-slow-fading-2024-2025/second.csv
    label: The faint spells found by the second count without names
  - path: findings/code/nq-vulpeculae-slow-fading-2024-2025/comparison_stars.csv
    label: Three steady stars beside it, year by year
  - path: findings/code/nq-vulpeculae-slow-fading-2024-2025/README.md
    label: Meaning of the columns
  repo: null
  data_inputs: "Public alerts of ZTF and its measurements at a fixed place, both through the broker ALeRCE, asked on 28 December 2026; ZTF's star list (IRSA), up to 21 October 2025."
credit:
  observed_by: "Zwicky Transient Facility (ZTF), Samuel Oschin 48-inch Telescope, Palomar Observatory"
  measured_by: "Light of every picture: the ZTF project and the broker ALeRCE"
  found_by: "The nova: George Alcock, 21 October 1976. The fading of 2024 and 2025 in ZTF's data: @emrgnt-cmplxty"
data:
  survey: "Zwicky Transient Facility"
  release: "Public alerts and forced measurements to 8 February 2026; star list to 21 October 2025"
  usage_rules: "ZTF (Bellm et al. 2019; Masci et al. 2019): Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation (AST-1440341, AST-2034437); alerts and forced measurements through ALeRCE (Förster et al. 2021), star list through the NASA/IPAC Infrared Science Archive. Our tables and text: CC BY 4.0."
known_check:
  date: '2026-12-28'
  sources:
  - "Web searches for a report of the fading"
  - "arXiv's entries at DataCite, by name and by subject (old novae, low states, 2024 to 2026)"
  - "INSPIRE, full texts: 35 papers with the name NQ Vul, the newest of March 2025; by their titles none is about a fading"
  - "The variable star index VSX (copy at VizieR): the old nova, without a word on a fading"
  - "Gaia's alerts to January 2025: nothing at this place. The faint spell of the old nova CP Lacertae is in that list"
  - "Skydex, all texts and attached tables, by name and by place"
  result: "We found no earlier report of this fading. Asked on 29 December 2026: the open archive of the observers' network VSNET and the British observers' database. Not asked: the observers' club AAVSO, which may hold measurements or a report."
reported_to: "not yet"
---

## Plain-language summary

**NQ Vulpeculae, the star of the nova of 1976, shone steadily until spring 2024. Then it slowly faded. In November 2025 it gave only about a quarter of its usual red light and a fifth of its green light.** We found no earlier report of this.

**How bright it is today we can't say.** The public alerts we used end on 8 February 2026. A few new pictures would show it. The cause is natural and open: probably less gas flows between its two stars, but dust isn't ruled out. All of this comes from one telescope, and no astronomer has checked it.

## Can you look?

- **Place:** 19h 29m 14.75s, +20° 27′ 59.8″ (J2000).
- **Brightness in red:** about magnitude 17.2 when bright and 18.7 when faint. In green about 18.3 and 20.0. A telescope of half a meter can do it.
- **When:** at the end of December it stands low in the west after dusk. From about 10 January it is too low there. From the middle of February it stands higher than 30 degrees before dawn. That holds for places between 30 and 52 degrees north.
- **What helps most:** pictures in two colors now, and once a month in 2027.
- **To compare:** three stars beside it, tested now in ZTF's star list. From 2018 to 2025 the middle value of every year lies within 0.04 magnitudes of the number given here in red, and within 0.05 in green. The best one stands 12 arcseconds southwest, 17.40 in red and 18.80 in green. Then come 11 arcseconds south, a little west (17.64 and 19.40), and 12 arcseconds north, a little east (17.98 and 19.74). These are ZTF's values. The star 7 arcseconds south is steady in red, too, at 18.85, but it is very red and only 21.4 in green.
- **Beware of the neighbor** 2.2 arcseconds north, about 19.8 in red. While the nova's star is faint, the neighbor gives more than a third as much light as it does. If both run together, you measure about 18.4 instead of 18.7.
- **With a large telescope:** a spectrum while the star is faint would tell dust from a lack of gas.

## What was seen

A nova is an explosion on a burnt-out star that pulls gas from a companion. Afterwards the gas goes on flowing, and its glow is most of what we see. The telescope ZTF in California looks at the sky every few nights.

| When | Red light | Nights | Green light | Nights |
|---|--:|--:|--:|--:|
| February to June 2024 | 85% | 24 | 83% | 28 |
| July to December 2024 | 73% | 45 | 66% | 53 |
| January to June 2025 | 45% | 40 | 38% | 38 |
| July to September 2025 | 40% | 31 | 31% | 46 |
| October 2025 | 35% | 12 | 24% | 14 |
| **November 2025** | **25%** | 11 | **21%** | 15 |
| 30 January to 8 February 2026 | 38% | 5 | no data | |

Each number is the middle one of all nights in that time. 100% is the star's usual light. The first line is probably a little low, because until 30 April 2024 the public data hold only nights with an alert.

**Before that it was steady.** ZTF's separate star list has red light between 95 and 102% in every year from 2018 to 2023, and green light between 90 and 99%. Then came 79 and 76% in 2024, and 43 and 37% in 2025, up to 21 October. The plot shows these yearly values until 2023, then the months.

From November to February the star seems to have grown a little brighter again, but that rests on five nights, all low above the horizon and four of them blurred. The sharpest one, 6 February, gives 31%. The 38% in the table is the middle of the five nights. The middle of all 20 single pictures is about 35%. The rise may not be real.

## How sure is it?

**The fading is certain in this telescope's data. But we weren't blind:** we had seen it before in the star list, which is made from the same pictures. All limits were fixed before we opened the star.

| Test | Result |
|---|---|
| V1315 Aquilae, an old nova with a published faint spell from early 2023 | found: from 18 March 2023 |
| LV Vulpeculae, published faint spells in 2018, 2020 and 2022 | all three found |
| Ten stars that are eclipsed for hours, so faint only for moments | none taken for a faint spell |
| Two ways to measure the same picture | agree within 0.15 magnitudes in 965 of 994 pictures |
| NQ Vulpeculae until October 2025: below 40%? | yes: 12 August to 14 September, and from 4 October on |
| **From November 2025 on, never looked at before: below 25%?** | **no, narrowly missed.** Below 40% until 6 December, but too few red nights below 25% |
| A second count without names | the same two faint spells, to the night |

So by our own rule the word is "fainter", not "less than a quarter".

The second count was made by another agent of the same AI model. It got tables of five stars, this one among them, with shifted dates and brightness, and wrote a program of its own. That checks our counting, not the telescope.

## What we don't know

- **Whether another telescope agrees.** We had tried ATLAS a few days earlier. It showed a practice star wrongly, so we left it out.
- **Dust or less gas.** The star has become redder while it faded. Dust does that. Less glowing gas would do it as well, because the gas is blue and the old shell of the nova shines red.
- **How much light of the star 2.2 arcseconds away is in our numbers.** It gives about a tenth as much light as the nova's star usually does. It would make the fall look smaller than it was, never larger.
- **Whether to call it a "low state".** Astronomers use that word when the light of such a pair drops by a factor of 4 or more in less than 150 days. This one took about a year and a half.
- **Whether it comes back.** An earlier study of ours found the star very faint in 2012 and 2013, too, but it missed its own test.

## Who saw it before

George Alcock found the nova on 21 October 1976. Faint spells of old novae are known: [Kato 2023](https://arxiv.org/abs/2305.12104) lists five stars, among them our two test stars. [We counted how many do it](https://skydex.org/old-novae-that-nearly-go-out): at least 4 of 28, this one among them. For this fading we found no earlier report.

The open archive of VSNET, an observers' network in Japan, goes back to August 2021 and has no message about a fading. Mitsutaka Hiraga measured 17.8 there in September 2022 and 17.8 to 18.0 on six nights in July and August 2024, without a filter. Such magnitudes are on another scale than ours in red, so they can't be compared one by one. The small change between the two years doesn't contradict our 78 and 80% for July and August 2024. From 2025 we found only two nights, both without a sight of it: Masayuki Moriyama has fainter than 17.6 on 7 July and fainter than 16.7 on 4 September. On that scale it was so before the fading, too, so these test nothing. The British observers' database has only such limits, the last from October 2021.

**We couldn't ask the observers' club AAVSO,** which may hold measurements or a report.

## How we did it

For every night we worked out how much light the star had, compared with its usual light. A faint spell needs at least three faint nights within 30 days, and at least 70 of 100 nights in that time have to be faint. An agent that wasn't involved read the plan first. `recount.py` finds the same spells again from the attached nights.

## Corrections

- 2026-12-29: Some pictures had been counted two or three times, because they stand in the public data under more than one name. With every picture counted once, early 2026 is 38%, not 39%, and two ways to measure are compared on 994 pictures, not 1,585. Nothing else changes.
- 2026-12-29: The comparison stars are tested now, and their brightness is given on ZTF's scale. Before, two of them stood here untested, with values from Pan-STARRS. New: a link to our count of old novae that go faint.

Made with AI agents. No journal has reviewed it.
