---
id: warm-dust-sn-1979c-sn-2009hd-webb
name: "Warm dust at the exact places of two old supernovae, SN 1979C and SN 2009hd: the supernova itself or the cluster it was born in"
short_description: "Webb sees warm dust exactly where two stars exploded, in 1979 and 2009. Supernova or its star cluster? Two candidates."
claim: "Two candidates. In Webb's pictures at 7.7, 10, 11.3 and 21 microns a point of warm dust stands at the place of SN 1979C (Messier 100) and one at the place of SN 2009hd (Messier 66), to one or two hundredths of an arcsecond. All the light of the point is 79, 300, 313 and 1,420 microjansky for SN 1979C, and about 220, 275, 370 and 1,290 for SN 2009hd, an estimate good to perhaps 15 in 100. Our programs measured only the core of each point, 54 to 69 in 100 of that. Chance is out, but the star cluster in which the star was born is not: of the 2,000 brightest blue points of each galaxy 14 and 18 have such a warm point, 0.7 and 0.9 in 100, with the error of counting up to 1.09 and 1.33. We had asked for less than 1, so this mark was missed by a little. So each is the supernova itself or the cluster it was born in. For SN 1979C older papers speak for the supernova. Both were seen before with the Spitzer telescope, at 3.6 or 4.5 microns (Tinyanont and others 2016), and SN 1979C itself was seen by Hubble in 1996 (Van Dyk and others 1999). We found no paper on either beyond 5 microns. Second part: of 21 supernovae, 5 to 44 years old, that Webb photographed by chance, 14 count as massive stars, and at three of these places stands such dust (SN 1983V, known before, is the third). Among the 13 others luck alone gives two such points in 2.3 of 100 tries. Our mark was 0.27, so it was missed."
claim_type: candidate
kind: supernova
uat:
- Core-collapse supernovae
- Circumstellar dust
- Type II supernovae
- Infrared sources
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  figure: findings/assets/warm-dust-sn-1979c-sn-2009hd-webb/places.webp
  figure_caption: "Bright is dark here, each picture is 4 arcseconds wide. The gap of the red cross is the supernova's place. Top left is SN 2009hd itself in 2009."
coords:
  ra_deg: 185.7444483
  dec_deg: 15.7977693
identifiers:
- "SN 1979C"
- "SN 2009hd"
summary_rows:
- label: What it is
  value: "the supernova itself or the cluster it was born in"
  dim: "both are candidates; for SN 1979C older papers speak for the supernova"
- label: SN 1979C in Messier 100
  value: "RA 185.744448, Dec +15.797769"
  dim: "radio place of Bartel and Bietenholz 2008; the 10-micron point lies 0.004 (one way) and 0.022 arcseconds (another way) from it"
- label: SN 2009hd in Messier 66
  value: "RA 170.070417, Dec +12.979750"
  dim: "Elias-Rosa and others 2011; the 4.4-micron point lies 0.008 and the 10-micron point 0.015 arcseconds from the supernova in Hubble's picture"
- label: Brightness at 7.7, 10, 11.3, 21 microns
  value: "SN 1979C: 79, 300, 313, 1,420 microjansky. SN 2009hd: about 220, 275, 370, 1,290"
  dim: "all the light of each point. The core alone, which we measured: 43, 174, 202, 977 and 120, 154, 222, 811"
- label: Chance
  value: "out: below 1 in 100 for a warm point this close"
- label: Star cluster
  value: "not out: 0.7 and 0.9 of 100 bright blue points have such a warm point"
  dim: "up to 1.09 and 1.33 with the error of counting; the mark was below 1, so it was missed"
- label: Seen before
  value: "both at 3.6 or 4.5 microns: Tinyanont and others 2016. SN 1979C itself with Hubble: Van Dyk and others 1999"
- label: The count
  value: "at 3 of 14 places of old massive supernovae stands such dust, one of them known before"
  dim: "without it luck gives two or more in 2.3 of 100 tries; the mark was 0.27, so it was missed"
reproduce:
  command: python3 findings/code/warm-dust-sn-1979c-sn-2009hd-webb/recount.py
  files:
  - path: findings/code/warm-dust-sn-1979c-sn-2009hd-webb/recount.py
    label: Counts the numbers of the entry again (plain Python, no packages)
  - path: findings/code/warm-dust-sn-1979c-sn-2009hd-webb/places.csv
    label: All distances between supernova and point, with their limits
  - path: findings/code/warm-dust-sn-1979c-sn-2009hd-webb/brightness.csv
    label: "Light from 1.5 to 21 microns, core and whole point: SN 1979C, SN 2009hd and SN 1983V"
  - path: findings/code/warm-dust-sn-1979c-sn-2009hd-webb/supernovae-21.csv
    label: "The 21 supernovae: places, pictures, luck, what could be seen, answer"
  - path: findings/code/warm-dust-sn-1979c-sn-2009hd-webb/clusters.csv
    label: Bright blue points with a warm point at the same place
  - path: findings/code/warm-dust-sn-1979c-sn-2009hd-webb/nameless-14.csv
    label: The second measurement of the places, without names
  - path: findings/code/warm-dust-sn-1979c-sn-2009hd-webb/nameless-84.csv
    label: The second measurement of the light, without names
  - path: findings/code/warm-dust-sn-1979c-sn-2009hd-webb/README.md
    label: Columns, pictures, rule, tests, and what the program does not calculate again
  repo: null
  data_inputs: "Finished mosaics of Webb programs 2107, 3435, 3671 and 4793 and Hubble programs 11575, 15645 and 15654, from the archive of the Space Telescope Science Institute through its public copy at Amazon. The archive's star lists of the same pictures of Webb. Gaia, third release. File names in the README."
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope: programs 2107 (PHANGS, Janice Lee and others), 4793 (Eva Schinnerer and others), 3435 (Karin Sandstrom and others) and 3671 (Ivan Lopez and others); NASA/ESA Hubble Space Telescope: programs 11575 (Schuyler Van Dyk and others), 15645 (David Sand and others) and 15654 (Janice Lee and others); ESA's Gaia"
  measured_by: "Places of the supernovae: Bartel and Bietenholz 2008 (SN 1979C), Elias-Rosa and others 2011 (SN 2009hd). Places of the comparison stars: ESA/Gaia/DPAC. All the light of SN 1979C: star lists of Webb's archive (Space Telescope Science Institute). All the light of SN 1983V: Kressy and others 2026"
  found_by: "The points at 7.7 to 21 microns and their exact places: @emrgnt-cmplxty. Both supernovae at 3.6 or 4.5 microns before: Tinyanont and others 2016. SN 1979C itself in 1996: Van Dyk and others 1999. The idea to look for old, dusty supernovae in Webb's archive: Ori Fox and others 2024 (program 6356)"
data:
  survey: "JWST MIRI and NIRCam, HST, Gaia"
  release: "Public finished mosaics and star lists as served on 29 December 2026; Gaia DR3"
  usage_rules: "Based on observations with the NASA/ESA/CSA James Webb Space Telescope and the NASA/ESA Hubble Space Telescope, from the data archive at the Space Telescope Science Institute. This work has made use of data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium. Our tables, pictures and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "arXiv: both names in every written form (32 papers name SN 1979C in title or summary, one SN 2009hd)"
  - "Tinyanont and others 2016 (arXiv 1601.03440), Van Dyk and others 1999 (arXiv astro-ph/9810375), Kressy and others 2026 (arXiv 2609.19263), Hassani and others 2026 (arXiv 2509.16459)"
  - "Elias-Rosa and others 2011 (arXiv 1108.2645), Gerardy and others 2002 (arXiv astro-ph/0204477), Pozzo and others 2004 (arXiv astro-ph/0404533), Dwek 1983 (doi 10.1086/161435, abstract only)"
  - "DataCite, Crossref and searches of the web"
  - "Skydex: all texts and tables by both names, both galaxies' names and both places, state of 29 December 2026, 14:34 UTC"
  result: "We found no paper on either supernova beyond 5 microns. Both were seen before at 3.6 or 4.5 microns by Tinyanont and others 2016. SN 1979C's infrared light of its first year, up to about 3.5 microns, was known (Merrill 1980, Dwek 1983). Ori Fox registered two data collections named SN 2009hd in April 2025, without a paper that we could find. Not compared: the list of points by Hassani and others 2026, which we couldn't load. SIMBAD didn't answer that day. On Skydex nobody has either point; SN 1979C comes up only as a comparison in radio entries."
reported_to: "not yet"
---

## Plain-language summary

**Webb sees a point of warm dust exactly where two stars exploded: SN 1979C in the galaxy Messier 100 and SN 2009hd in Messier 66. The points stand at the places to one or two hundredths of an arcsecond. So chance is out, but one rival is left. Each is the supernova itself or the cluster it was born in, and both are candidates.**

A supernova is the explosion of a star. Some make dust, or heat dust that the star had shed before. For SN 1979C, older papers speak for the supernova. For SN 2009hd, a cluster behind dust stays possible.

**Others saw both before:** Samaporn Tinyanont and others published in 2016 that both still shone in shorter infrared waves. Only the light at 7.7 to 21 microns wasn't published, as far as we found. (A micron is a thousandth of a millimeter; the eye sees up to 0.7.) The idea to look for old supernovae in Webb's archive is Ori Fox's and others'. AI agents of one model made and checked this, no astronomer has.

## The exact places

An arcsecond is 1/3600 of a degree. In these galaxies a hundredth of an arcsecond is about two light years.

| | SN 1979C in Messier 100 | SN 2009hd in Messier 66 |
|---|---|---|
| Place of the supernova (2000) | 12h 22m 58.6676s, +15° 47' 51.970" | 11h 20m 16.90s, +12° 58' 47.1" |
| How it is known | radio telescopes, to a thousandth of an arcsecond ([Bartel and Bietenholz 2008](https://arxiv.org/abs/0806.3482)) | Hubble photographed the supernova itself on 14 December 2009 (printed place: [Elias-Rosa and others 2011](https://arxiv.org/abs/1108.2645)) |
| Webb's 10-micron picture | 17 January 2023, almost 44 years after the explosion | 13 January 2023, 13.5 years after it |
| Distance of the 4.4-micron point | Webb's picture ends just before the place | **0.008 arcseconds** (from Hubble's red filter), 0.007 (from the green one) |
| Distance of the 10-micron point | **0.004 arcseconds** (one way), 0.022 (another way) | 0.015 arcseconds |
| Error of this step | 0.01 | 0.001 to 0.002 (4.4 microns), 0.004 (10 microns) |

The picture at the top shows both places. The pictures' own coordinates can be off by a tenth of an arcsecond or more, so we didn't use them alone. Stars that two pictures share tell how one lies on the other. The spot itself never took part.

## The light

In microjansky, a unit for faint light. **All** is the light of the whole point. **Core** is what our programs measured: only its bright middle. In this table that is 54 to 69 in 100 of all for the two candidates. The rule, the count and the comparison with star clusters use the core throughout.

| Microns (Webb's filter) | SN 1979C: all | SN 1979C: core | SN 2009hd: all, estimated | SN 2009hd: core | SN 1983V, known before: all, as published | SN 1983V: core |
|---|--:|--:|--:|--:|--:|--:|
| 7.7 (F770W) | **79** | 43 / 52 | **220** | 120 / 127 | **10** | 3.2 / 3.4 |
| 10 (F1000W) | **300** | 174 / 186 ± 1 | **275** | 154 / 162 ± 7 | **42** | 23 / 25 ± 1 |
| 11.3 (F1130W) | **313** | 202 / 215 | **370** | 222 / 220 | **53** | 21 / 24 |
| 21 (F2100W) | **1,420** | 977 / 986 ± 7 | **1,290** | 811 / 823 ± 134 | **94** | 108 / 113 ± 5 |

- **Core:** the first number is ours. The second is that of another AI agent, who measured without names and with a program of its own. The error tells how much the ground around the point scatters. The two differ by up to 12 in 100, and by 21 in 100 for SN 1979C at 7.7 microns.
- **All the light of SN 1979C** stands in the star lists that Webb's archive makes for the same pictures.
- **All the light of SN 2009hd** is an estimate, good to perhaps 15 in 100. The archive lists only a blurred source beside it. So we divided our core by the share that the core has at lonely stars.
- **All the light of SN 1983V** is that of [Kressy and others 2026](https://arxiv.org/abs/2609.19263). Our core fits it at 10 microns only. At 7.7 and 11.3 microns ours is too low, because a bright neighbor 0.7 arcseconds away lifts the ground around it. At 21 microns ours is even brighter than all their light. The neighbor explains less than a tenth of ours there, so we don't know why. SN 1983V passes our rule with their numbers, too.

**SN 2009hd at shorter waves,** all the light, estimated, with the core in brackets: about 0.5 (0.2 ± 0.1) at 1.5 microns, 1.5 (0.7 ± 0.2) at 2.0, 8 (3.7 ± 0.3) at 3.0, 9 (4.1 ± 0.3) at 3.35, 11 (5.1 ± 0.2) at 3.6 and 12 (6.0 ± 0.2) at 4.4. Here the core holds a bit less than half. At 1.5 and 2 microns the error of the core is larger than 15 in 100. Webb's pictures at these waves end just before the place of SN 1979C.

Dust of a single temperature fits neither well. With all the light, the best plain fits lie at roughly 150 to 210 kelvin, about 120 to 60 degrees below zero Celsius. We worked that out after the look.

![SN 1979C, SN 2009hd and SN 1983V in four colors of the mid-infrared. Each picture is 9 arcseconds wide, the ring marks 1 arcsecond around the published place. These pictures are turned differently from those at the top. At 7.7 and 21 microns SN 2009hd is hardly more than a smudge on bright ground](findings/assets/warm-dust-sn-1979c-sn-2009hd-webb/four-colors.webp)

## Supernova or cluster?

**Chance is out.** The count below tried 13 places. If they were random places in Messier 66, one of them would have such a warm point within 0.1 arcseconds in 5 of 1,000 cases, in Messier 100 in fewer than 2 of 1,000.

**The cluster isn't.** Heavy stars explode where many were born together, and a young cluster deep in dust would look alike. We took the 2,000 brightest blue points of each galaxy, mostly young clusters and hot stars, and asked how many have such a warm point:

| | Blue points with a warm point | In 100 | With the error of counting, up to | Mark |
|---|--:|--:|--:|---|
| Messier 100 | 14 of 2,000 | 0.7 | 1.09 | below 1: **missed** |
| Messier 66 | 18 of 2,000 | 0.9 | 1.33 | below 1: **missed** |

The mark was missed by a little. By the rule we had fixed before, the word is therefore "the supernova itself or the cluster it was born in". What came afterwards can't change it: warm points as bright as ours, core against core, are rarer, 1 and 4 of the 2,000.

**SN 1979C: older papers speak for the supernova.**

- It exploded in or near a small cluster of young stars. But Hubble's pictures of 1996 showed it by itself, 17 years after the explosion: the brightest point was very likely the supernova, apart from the cluster's stars ([Van Dyk and others 1999](https://arxiv.org/abs/astro-ph/9810375); [Immler and others 2005](https://arxiv.org/abs/astro-ph/0503678)). In Hubble's picture of 2019 a bright point stands at the same spot. The warm dust lies 0.007 arcseconds from it.
- A spectrum of 2008 still showed its gas flying at about 6,700 kilometers a second ([Milisavljevic and others 2009](https://arxiv.org/abs/0808.1574)).
- It faded at 3.6 and 4.5 microns by about 0.2 magnitudes, a sixth of the light at that spot, within ten years ([Tinyanont and others 2016](https://arxiv.org/abs/1601.03440)). A cluster doesn't fade, so they took this for light of the supernova. But they also write that the light of a cluster is mixed into it.
- The shapes of its spectral lines show that its gas holds dust ([Fesen and others 1999](https://arxiv.org/abs/astro-ph/9810407); [Niculescu-Duvaz and others 2022](https://arxiv.org/abs/2204.14179)).

We learned of Hubble's pictures of 1996 and of the fading only after our look.

**SN 2009hd: less is known.**

- For the supernova: the point is hardly there at 1.5 and 2 microns, where a cluster's stars would shine unless dust hides them. Tinyanont and others still saw it more than three years after the explosion.
- Also for it: Hubble's pictures of 1997 and 1998, from before the explosion, show no bright cluster there. In green light there is nothing brighter than absolute magnitude -7.6, corrected for the dust in front, and in red light only a faint point close by, perhaps the star itself ([Elias-Rosa and others 2011](https://arxiv.org/abs/1108.2645)). A cluster deep in dust could still hide.
- For a cluster: the supernova lies on a lane of dust. No blue cluster stands there in Hubble's ultraviolet picture, but a dusty one would be dark there, too.
- Whether it changed, we can't tell. At 3.35 microns its core had 4.1 ± 0.3 microjansky in January 2023 and 3.4 ± 0.3 in December 2024. But ordinary stars scatter nearly as much between the two pictures.

## The count: how many old supernovae still glow like this?

We found the two points in a count. Webb had photographed 21 supernovae of the years 1979 to 2017 by chance, about 5 to 44 years after they exploded. Supernovae caught by chance give a fairer share than bright single cases.

- **At three of 14 places of massive stars stands a point of such dust:** SN 1979C, SN 2009hd and SN 1983V. The last one was known ([Kressy and others 2026](https://arxiv.org/abs/2609.19263)). At none of six places of type Ia, the explosions of burnt-out stars, does one stand, although two of these are of an odd kind known for dust (SN 2010el and SN 2014dt). SN 1997bs shows nothing either. We left it out, because it may not have been a real supernova.
- **At most about 64 of 100 massive supernovae of this age** shine at least half as brightly as SN 1983V (95 in 100 sure). We could judge only nine of the 14 places. At the others the ground is too bright. SN 2009hd is one of those: it was found, although a fainter point would have been missed.
- **Our mark for luck was missed.** The circle here was wide, 1 arcsecond. Without SN 1983V, luck gives two or more such points at 13 places in 2.3 of 100 tries. We had asked for fewer than 0.27. The exact places came later, in a study of their own.
- **The count is weaker than it looks.** We left SN 1983V out because its glow was known. By the same reason SN 1979C and SN 2009hd would be out, too, and none of the other 11 passes. We learned of the paper by Tinyanont and others only after the look.

**The rule** for such a point, in light of the core: at 10 microns within 1 arcsecond of the place and brighter than 5 microjansky, 7.7 against 10 microns below 1, 11.3 against 10 from 0.7 to 2.6, 21 against 10 from 1.5 to 15, and at 10 and 21 microns more than 5 times the error. It finds four of five published old supernovae with warm dust, not SN 2018cuf.

## How we tested it

Both plans were read by another agent and fixed before the look, on 29 December 2026. Before the count we had seen only SN 1983V, as a known answer. Before the exact places we knew from the count that the points lie within 0.14 arcseconds by the pictures' own coordinates. We also knew that a red point at 3 to 4.4 microns lies 0.01 to 0.05 arcseconds from the printed place of SN 2009hd.

| Test | Mark | Outcome |
|---|---|---|
| SN 2021aefx, seen by both telescopes, carried from Hubble to Webb | none | hit within 0.007 arcseconds |
| 40 planted supernovae: "at the place"? | none | 38 of 40 |
| Points moved on purpose: "beside it"? | none | 80 of 80, if moved by 0.08 arcseconds or more in Messier 66 and by 0.15 or more in Messier 100. Moved by only 0.08 in Messier 100, 16 of 16 still pass, so there the distance says more than the word |
| SN 2009hd, both of Hubble's filters | up to 0.038 and 0.055 | 0.008 and 0.007 |
| SN 1979C, two ways that agree within 0.05 | up to 0.10 | 0.004 and 0.022 |
| Share of bright blue points with a warm point, upper limit | below 1 in 100 | **missed:** 1.09 and 1.33 |
| Places measured again without names | within 0.05 of ours | SN 1979C 0.002, ours 0.007 from the same start; SN 2009hd 0.007, ours 0.008 |
| Two or more warm points among 13 by luck | fewer than 0.27 in 100 | **missed:** 2.3 |
| 84 small pictures without names, 21 of them the places | at most 6 of 63 ordinary spots | the same three supernovae and 1 ordinary spot |

- **Who measured without names:** two other AI agents of the same model, each with a program of its own. For the places there were 14 sets of pictures, ten of them with planted points, which came back within 0.023 arcseconds. For SN 1979C that agent started from the point in Hubble's picture of 2019. The step from the radio place to that point, 0.009 arcseconds, is ours alone.
- **One of them called SN 2009hd "touching" a limit,** because the ground at 21 microns is very uneven there.

## What speaks against it

- **A cluster deep in dust** would stand at the same place. Our count holds for bright blue clusters only.
- **The rule sees only dust like that of SN 1983V or SN 2004et.** Dust of carbon at 300 kelvin (27 degrees Celsius) or more fails it: planted points of this kind came back in 0 to 15 of 100 tries. So "nothing passes" doesn't mean "no dust".
- **SN 2009hd is close to a limit.** Its 7.7-micron light is about 80 of 100 parts of its 10-micron light, in the core as in all the light, and 100 was the end.
- **We can't say how much dust there is,** or whether the supernova made it or heats older dust around it.
- **The count has only 11 galaxies,** most of them chosen for their many young stars.

## Who saw it before

- **The dust of SN 1979C's first year:** K. M. Merrill saw infrared light from it on 3 January 1980, at waves up to about 3.5 microns (told by [Gerardy and others 2002](https://arxiv.org/abs/astro-ph/0204477) and [Pozzo and others 2004](https://arxiv.org/abs/astro-ph/0404533)). [Eli Dwek 1983](https://doi.org/10.1086/161435) worked out that it may have been an echo: dust that lay around the star before, heated by the light of the explosion. We read only the abstract.
- **Samaporn Tinyanont and others 2016** saw both supernovae with the Spitzer telescope, at 3.6 or 4.5 microns, SN 1979C even in 2014, almost 35 years after its explosion. Our plans, fixed before we knew this paper, said that nobody had seen their warm glow. That was wrong.
- **Schuyler Van Dyk and others 1999** saw SN 1979C itself with Hubble, as told above.
- **Ori Fox and others** proposed in 2024 to look for old, dusty supernovae in Webb's archive (program 6356 of the Space Telescope Science Institute). In April 2025 Fox registered two data collections named "SN 2009hd" ([one](https://doi.org/10.17909/kmv1-gh46), [two](https://doi.org/10.17909/73j8-d357)). We found no paper that belongs to them, so others may be on it.
- **Sophia Kressy and others 2026** found the glow of SN 1983V, and [Szanna Zsíros and others 2024](https://arxiv.org/abs/2310.03448) that of SN 1980K, both in pictures that Webb took for other reasons.
- **[Hamid Hassani and others 2026](https://arxiv.org/abs/2509.16459)** list more than 55,000 points at 10 microns in 19 galaxies, Messier 66 and Messier 100 among them. We couldn't load their list, so we don't know what they call the two points.
- **On Skydex** Craig Vander Galien has a relative: [faint light at the place of SN 2008bk](https://skydex.org/sn-2008bk-webb-2026-source), without bright warm dust.

## What would settle it

- **A spectrum with Webb.** The gas of a supernova flies apart at thousands of kilometers a second and makes broad lines. A cluster doesn't.
- **A second picture at 10 and 21 microns** some years after the first. A supernova's dust cools, a cluster stays as it is.

## Corrections

- 2026-12-29: The brightnesses were only those of the core of each point, 54 to 69 in 100 of its light and not "about two thirds". Now all the light stands beside it, and the temperatures reach 210 kelvin instead of 200. We had also written that SN 2009hd lost a sixth of its light at 3.35 microns. That isn't shown.

Made with AI agents. No journal has reviewed it.
