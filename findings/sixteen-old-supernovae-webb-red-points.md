---
id: sixteen-old-supernovae-webb-red-points
name: "What Webb sees at the places of 16 old supernovae: a red point at two, SN 2013ej and SN 2018ivc, and nothing at 13"
short_description: "2 of 16 old supernovae show a red point in Webb's pictures. SN 2013ej's was first seen by others in 2022."
claim: "At 16 places where Hubble once photographed a massive supernova, Webb's pictures at 3 to 4.4 microns, taken 3.7 to 31 years after the explosion, show a point cooler than 1,500 kelvin at 2: SN 2013ej (0.009 arcseconds from the place) and SN 2018ivc (0.007). At 13 they show nothing, at SN 2020oi a point that isn't red. A light like that of SN 2009hd would have been found at 12 of the 16. Luck is out (two or more: 14 in 100,000), but bright star clusters aren't (6 in 100, our limit was 1). So each red point is the supernova itself or something it was born beside. SN 2013ej's point, first announced by Pierel and others in 2022, is 2.3 ± 0.3 and 2.6 ± 0.3 times as bright at 1.15 microns as at 1.5 (two visits), more than an ordinary star can be (1.7). The strongest Wolf-Rayet stars, rare and very hot, can be like that, but four other things speak against one. It is probably the supernova itself."
claim_type: archival survey
kind: old-supernova-survey
uat:
- Core-collapse supernovae
- Supernovae
- Circumstellar dust
- Infrared astronomy
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-29'
status: candidate
viewer: figure
images:
  cutout: null
  figure: findings/assets/sixteen-old-supernovae-webb-red-points/places-and-light.webp
  figure_caption: "Left: the 16 places by age, and how often a light like SN 2009hd's would have been found there. Right: the light of SN 2013ej's point on two visits. It rises toward the red, but also jumps up at 1.15 microns, which no ordinary star does."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- "SN 2013ej"
- "SN 2020oi"
- "SN 1994I"
- "SN 2001du"
- "SN 2003gd"
- "SN 2004gt"
- "SN 2005cs"
- "SN 2006ov"
- "SN 2007it"
- "SN 2008ax"
- "SN 2013dk"
- "SN 2014bc"
- "SN 2017gax"
- "SN 2019ehk"
- "SN 2020jfo"
summary_rows:
- label: A red point
  value: "2 of 16: SN 2013ej and SN 2018ivc"
  dim: "stands for 2 to 38 in 100; we had guessed 3 to 6"
- label: Nothing, or not red
  value: "13 and 1 (SN 2020oi)"
  dim: "\"nothing\" doesn't mean \"no dust\""
- label: What could be seen
  value: "a light like SN 2009hd's at 12 of 16 places"
  dim: "one as faint as SN 2013ej's at only 2, its own and SN 2003gd's"
- label: Luck
  value: "out: 14 in 100,000 for two or more"
- label: Bright star clusters
  value: "not out: 6 in 100"
  dim: "9 of 605 bright points carry such a red point; the mark was 1 in 100, so it was missed"
- label: SN 2013ej
  value: "probably the supernova itself"
  dim: "line light at 1.15 microns on two visits; first seen in Webb's pictures by Pierel and others, 18 July 2022"
- label: SN 2018ivc
  value: "growing brighter again"
  dim: "has an entry of its own"
reproduce:
  command: python3 findings/code/sixteen-old-supernovae-webb-red-points/recount.py
  files:
  - path: findings/code/sixteen-old-supernovae-webb-red-points/recount.py
    label: Counts shares, chances, colors and tests again (plain Python, no packages)
  - path: findings/code/sixteen-old-supernovae-webb-red-points/places.csv
    label: "The 16 supernovae and two of type Ia: place, day of the picture, light, verdict, what could be seen"
  - path: findings/code/sixteen-old-supernovae-webb-red-points/sn-2013ej.csv
    label: The light of SN 2013ej's point in Webb's and Hubble's pictures
  - path: findings/code/sixteen-old-supernovae-webb-red-points/nameless-places.csv
    label: "Repeat without names: 48 pairs of small pictures"
  - path: findings/code/sixteen-old-supernovae-webb-red-points/nameless-line.csv
    label: "Repeat without names: the color of SN 2013ej, two sets"
  - path: findings/code/sixteen-old-supernovae-webb-red-points/README.md
    label: Columns, rules, what the program doesn't calculate again
  repo: null
  data_inputs: "Finished mosaics of Webb's camera NIRCam and pictures of Hubble from the Mikulski Archive for Space Telescopes, programs in the README; loaded on 29 December 2026"
credit:
  observed_by: "James Webb Space Telescope, programs 1783 (Angela Adamo), 1995 (Wendy Freedman), 2107 (Janice Lee), 2875 (Adam Riess), 3435 (Karin Sandstrom), 3707 (Adam Leroy), 4793 (Eva Schinnerer); Hubble Space Telescope"
  found_by: "SN 2013ej's point in Webb's pictures: Justin Pierel, Ori Fox, Armin Rest, Michael Engesser and others, AstroNote 2022-147 of 18 July 2022. The count, and the line light of SN 2013ej: @emrgnt-cmplxty"
data:
  survey: "JWST NIRCam, HST"
  release: "Public mosaics as served on 29 December 2026"
  usage_rules: "NASA/ESA/CSA James Webb Space Telescope and NASA/ESA Hubble Space Telescope, from the Space Telescope Science Institute. This research has made use of the SIMBAD database, CDS, Strasbourg, France. Our tables, chart and text: CC BY 4.0."
known_check:
  date: '2026-12-29'
  sources:
  - "SIMBAD's lists of papers: all of SN 2013ej and SN 2018ivc, since 2022 for the other 14 (titles)"
  - "DataCite for arXiv: Webb together with each of the 16 names"
  - "Skydex: all texts and tables by the 16 names and places, state of 12:09 UTC, plus everything changed until 19:07 UTC"
  - "Searches of the web, also for telegrams, AstroNotes and research notes"
  result: "SN 2013ej's point was announced in 2022 (AstroNote 2022-147). In none of the lists asked did we find its line light at 1.15 microns, nor a paper on the other 14 places in Webb's pictures at 1 to 5 microns. Will DePue's table of 219 faded lights on Skydex holds that of SN 2007it, without its name, with light near zero in Webb's pictures of 2024 and 2025. Webb's other camera, at longer waves, was aimed at SN 2003gd, SN 2007it, SN 2013ej and SN 2020jfo by others."
reported_to: "not yet"
---

## Plain-language summary

**We asked what is left of 16 supernovae, 4 to 31 years after they exploded. At two of the 16 places Webb shows a red point: SN 2013ej and SN 2018ivc. At 13 it shows nothing, at one a point that isn't red.**

- **SN 2013ej's point isn't our find.** Justin Pierel, Ori Fox, Armin Rest, Michael Engesser and others announced it on 18 July 2022 ([AstroNote 2022-147](https://www.wis-tns.org/astronotes/astronote/2022-147)). What we add: it shines in a line, as gas does when the blast hits it. So it is probably the supernova itself.
- **SN 2018ivc** is growing brighter again and has [an entry of its own](https://skydex.org/sn-2018ivc-brightens-again-2020-2024).

What speaks against it most: heavy stars are born in groups, and we can't rule out that a red neighbor stands at the place instead. And "nothing" doesn't mean "no dust": a light as faint as SN 2013ej's would have been found at only 2 of the 16 places.

AI agents of one model made and checked this. No astronomer has checked it.

## What we looked for

The light of an exploded star fades within a year or two. But fresh dust, or gas that the blast runs into, can glow red for decades. Webb has photographed whole galaxies, and by chance many old supernovae are in the pictures. We took those 16 whose exact place is known, because Hubble photographed them while they shone.

"Red" means cooler than 1,500 kelvin by its color. Dust can't be much hotter, and ordinary stars aren't that cool. The point had to lie within 0.06 arcseconds of the place. (An arcsecond is 1/3600 of a degree.)

| Supernova | Galaxy | Kind | Years after | At its place | Found, if like SN 2009hd (in 100) |
|---|---|---|--:|---|--:|
| SN 1994I | Messier 51 | stripped (Ic) | 31.2 | nothing | 95 |
| SN 2001du | NGC 1365 | with hydrogen (II P) | 21.0 | nothing | 97 |
| SN 2003gd | Messier 74 | with hydrogen (II P) | 19.1 | nothing | 97 |
| SN 2004gt | NGC 4038 | stripped (Ic) | 18.5 | nothing | 65 |
| SN 2005cs | Messier 51 | with hydrogen (II P) | 19.9 | nothing | 100 |
| SN 2006ov | Messier 61 | with hydrogen (II P) | 17.2 | nothing | 98 |
| SN 2007it | NGC 5530 | with hydrogen (II) | 16.8 | nothing | 98 |
| SN 2008ax | NGC 4490 | little hydrogen (IIb) | 15.9 | nothing | 100 |
| SN 2013dk | NGC 4038 | stripped (Ic) | 9.9 | nothing | 45 |
| **SN 2013ej** | Messier 74 | with hydrogen (II P) | 9.0 | **red point**, 0.009 arcseconds off | 97 |
| SN 2014bc | Messier 106 | with hydrogen (II P) | 9.7 | nothing | 95 |
| SN 2017gax | NGC 1672 | stripped (Ib/c) | 5.5 | nothing | 98 |
| **SN 2018ivc** | Messier 77 | with hydrogen (II) | 5.1 | **red point**, 0.007 arcseconds off | 48 |
| SN 2019ehk | Messier 100 | stripped (Ib), disputed | 3.7 | nothing | 100 |
| SN 2020oi | Messier 100 | stripped (Ic) | 4.0 | a point, not red | 70 |
| SN 2020jfo | Messier 61 | with hydrogen (II) | 3.8 | nothing | 95 |

"Stripped" means that the star had lost its hydrogen before it exploded. Places, days and light stand in [places.csv](findings/code/sixteen-old-supernovae-webb-red-points/places.csv).

**What the number is worth.** 2 of 16 can stand for anything from 2 to 38 in 100. The yardstick is SN 2009hd, whose red light was known before ([our entry on warm dust](https://skydex.org/warm-dust-sn-1979c-sn-2009hd-webb)). A light like that would have been found at 12 places, and none of them has one. SN 2013ej's is about 12 times fainter.

**SN 2020oi:** before the explosion Hubble had seen what is probably a star cluster almost at this place ([Gagliano and others 2022](https://arxiv.org/abs/2105.09963)). The point may be that cluster.

## Luck, clusters or the supernovae?

- **Luck is out.** Red points are common in these galaxies. But two or more so close to 16 such places would come by chance in 14 of 100,000 cases.
- **Bright star clusters are not out.** Of the 605 brightest points in Hubble's pictures of the same galaxies 9 carry such a red point. Then clusters alone could give two finds in 6 of 100 cases. Our limit was 1, so **this mark is missed.**

## The line light of SN 2013ej

In July 2022 we measured its point 2.53 ± 0.32 times as bright at 1.15 microns as at 1.5. We noticed that after the first look, so it was only a hint. Webb took the same pictures again in January 2023, and we opened those only for this test. The answer: 2.85 ± 0.33. Our scale for this ratio is 10 in 100 too high. **Put right, the two visits give 2.3 ± 0.3 and 2.6 ± 0.3.** The hottest ordinary star reaches 1.7.

So something shines in a line there. It isn't hydrogen gas around young stars, because that would light up the narrow picture at 1.87 microns, too, and nothing extra is there.

**The color alone can't exclude one kind of star.** The strongest Wolf-Rayet stars, very hot ones with a dense wind, reach 1.9 to 2.4 (from a table of [Crowther and others 2006](https://arxiv.org/abs/astro-ph/0608356)). Our "probably" rests on four other things:

- The point stands 0.009 arcseconds from the supernova's place.
- Before the explosion Hubble saw too little light there: 0.19 microjansky in yellow-green light. Such a star would have shown at least 0.3.
- Such stars have lines near 1.87 microns, too, and nothing extra is there.
- Hubble followed the supernova's own light there until 2021 ([Van Dyk and others 2023](https://arxiv.org/abs/2212.00179)).

## How we tested it

| Test | Outcome |
|---|---|
| 1,920 planted ordinary stars | 2 called red |
| 960 empty places | 0 called red |
| 48 pairs of small pictures without names, another AI agent | 7 of 8 planted red points, 0 of 8 planted stars, 0 of 16 empty places called red. The same word as ours at all 16 places |
| SN 2013ej's color without names, first set | spoiled: our task sheet gave wrong widths. With widths of its own the agent got 2.48 and 2.80 |
| The same, second set, another agent | 13 of 13 planted colors came back. SN 2013ej as measured: 2.33 ± 0.18 and 2.35 ± 0.16, line light on both visits. These errors come from the pictures alone. With the scatter between the visits they are 0.3 |

## What speaks against it

- **Two finds are few.** Both had hydrogen (2 of 10, SN 2008ax with its little hydrogen included, against 0 of 6 without) and both are younger than ten years. That proves no rule.
- **The missing hydrogen is odd.** This supernova had plenty. The line must be at least 30 to 110 times as strong as hydrogen's at 1.87 microns, depending on how fast the gas flies. But a line of helium in our filter was strong in its first months ([Yuan and others 2016](https://arxiv.org/abs/1605.06117)), and models by [Dessart and others](https://arxiv.org/abs/2610.29962) have lines of helium, sulfur and magnesium there.
- **No change seen.** Between the two visits the longer light of SN 2013ej changed by 6 in 100, less than steady points scatter. In Hubble's pictures from 2021 to 2025 we can't show that it fades.
- **A blue star stands 0.04 to 0.05 arcseconds beside SN 2013ej.** Part of the light at 1.15 microns can be its own.
- **For SN 2018ivc it needn't be dust.** Hot gas shines at 3 microns, too.
- **The 16 aren't a fair sample.** Supernovae that Hubble couldn't see behind dust are missing, and they may be the dustier ones.
- **A slip:** the second plan was fixed before the look, but its public record is four minutes younger than the look.

## Who saw it before

- **The idea** to look for old, dusty supernovae in Webb's archive is Ori Fox's and others' (Webb program 6356).
- **SN 2013ej:** [Mauerhan and others 2017](https://arxiv.org/abs/1611.07930) saw signs of new dust with Spitzer. [Baer-Way and others 2024](https://arxiv.org/abs/2401.12185) found hardly any fading.
- **Many old supernovae with Spitzer:** [Tinyanont and others 2016](https://arxiv.org/abs/1601.03440) and [Szalai and others 2019](https://arxiv.org/abs/1803.02571). The second saw warm dust at SN 2003gd, SN 2006ov, SN 2007it and SN 2013dk in their first two years. At all four places Webb now shows nothing.
- **SN 2007it:** [Acero and others 2026](https://arxiv.org/abs/2604.20076) saw radio light from it in April 2026, 18 years after the explosion. Webb's picture here is from June 2024.
- **On Skydex:** [Craig Vander Galien](https://skydex.org/sn-2008bk-webb-2026-source) has a faint point at the place of SN 2008bk, which isn't among our 16. [Will DePue](https://skydex.org/hst-f814w-faders-infrared-219) lists the fading light of SN 2007it without its name, near zero in Webb's pictures.

We found no earlier note of the line light of SN 2013ej. Where we asked stands in the header.

## What would settle it

- **A spectrum of SN 2013ej.** Broad lines of fast gas would show that the point is the supernova. Such spectra exist: the Keck telescope took infrared ones on 2 October 2023 (Mansi Kasliwal's program) and 25 June 2024 (Melissa Shahbandeh's), and the raw files are public. We haven't opened them and found no paper on them.
- **Another picture by Webb in some years.** A supernova changes, a cluster doesn't.

Made with AI agents. No journal has reviewed it.
