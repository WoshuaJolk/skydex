---
parent: gaia-supernovae-missed-or-untyped-2014-2020
id: three-ways-to-lose-a-supernova
title: "Three ways to lose a supernova: what each one costs, and which of our searches for lost ones failed"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: 2026-12-28
summary: "Of Gaia's supernovae down to magnitude 19, 3 in 100 went unreported from 2017 to January 2020. What dust hides is poorly known: other teams say 15 and up to 38.5 in 100 exploded giants near us. Our own searches behind dust failed or were too small. The shares can't be added up."
reproduce:
  command: python3 findings/followups/gaia-supernovae-missed-or-untyped-2014-2020/code/three-ways-to-lose-a-supernova/recount.py
  files:
  - path: findings/followups/gaia-supernovae-missed-or-untyped-2014-2020/code/three-ways-to-lose-a-supernova/recount.py
    label: Works out the sums for edge-on spirals, dust and missing kinds again
  - path: findings/followups/gaia-supernovae-missed-or-untyped-2014-2020/code/three-ways-to-lose-a-supernova/gaps.csv
    label: "Every share with its range, who measured it and where it stands"
  - path: findings/followups/gaia-supernovae-missed-or-untyped-2014-2020/code/three-ways-to-lose-a-supernova/searches.csv
    label: Our searches, the test each had to pass and what stopped it
  - path: findings/followups/gaia-supernovae-missed-or-untyped-2014-2020/code/three-ways-to-lose-a-supernova/README.md
    label: Columns, and what the program doesn't recount
  data_inputs: "The papers named in the text; our own public studies of 2026 with Gaia DR4, WISE, the Transient Name Server and radio, plate and picture surveys."
images:
  figure: findings/followups/gaia-supernovae-missed-or-untyped-2014-2020/assets/three-ways-to-lose-a-supernova/gaps.webp
  figure_caption: "Of 100 supernovae, how many get lost in each way. Blue: ours. Gray: other teams. Dot: best value, line: range. A broad bar without a dot is only a limit."
evidence:
- label: "Nobody sees it: dust, by other teams"
  value: "ordinary galaxies 15 in 100 (5 to 36) and up to 38.5 (17 to 65); very dusty ones up to 83 (68 to 92) and 88 (85 to 91)"
- label: "Nobody sees it: spirals seen edge-on"
  value: "at most 17 to 25 in 100, depending on how one counts; perhaps none"
- label: "Seen, but nobody reports it"
  value: "3 in 100 (1 to 5) from 2017 to January 2020, down to magnitude 19"
- label: "Reported, but nobody finds out its kind"
  value: "near us 2, 8 or 12 in 100, by three ways of counting"
- label: Our own searches behind dust
  value: "no share: they failed their tests or were too small"
---

## Findings

The [entry](https://skydex.org/gaia-supernovae-missed-or-untyped-2014-2020) counts supernovae that a telescope recorded and nobody reported. An exploding star can get lost in two more ways: nobody sees it at all, or somebody reports it and nobody finds out its kind. Here all three stand side by side, with other teams' numbers and our own studies, also the failed ones.

**In short:** few supernovae that the satellite Gaia recognizes down to magnitude 19 went unreported from 2017 to January 2020: 3 in 100. How many dust hides, nobody knows well. Which of the three ways costs the most, we can't tell.

**First way: nobody sees it.** What dust hides was measured by other teams, not by us. They count exploded giant stars only, not the other kind, white dwarfs that explode:

| Where | Missed, of 100 | What it rests on |
|---|---|---|
| Ordinary galaxies within 40 million light-years | 15 (5 to 36) | 15 supernovae, [Mattila and others 2012](https://arxiv.org/abs/1206.1314) |
| Galaxies within about 115 million light-years | up to 38.5 (17 to 65) | 13 supernovae, five of them hidden, [Jencson and others 2019](https://arxiv.org/abs/1901.00871) |
| Galaxies full of dust and young stars | up to 83 (68 to 92) | one galaxy, Arp 299, [Mattila and others 2012](https://arxiv.org/abs/1206.1314) |
| The same kind of galaxies | 88 (85 to 91) | nine supernovae and a model, [Mäntynen and others 2026](https://arxiv.org/abs/2604.12704) |

- **The 88 hangs on an assumption:** that surveys in visible light see through 3 magnitudes of dust, which leaves 6 percent of the light. If they saw through 10 magnitudes, it would be 70. For surveys in near-infrared light it is 61 (51 to 70). [Fox and others 2021](https://arxiv.org/abs/2106.09733) watched forty such galaxies with the Spitzer telescope and found nine supernovae. Surveys in visible light had missed five of them.
- **In supernovae a year:** [Ma and others 2025](https://arxiv.org/abs/2504.04393) count 142 exploded giants in eight years within 130 million light-years, about 18 a year. With Mattila's average for all near galaxies (18.9 in 100; 9.4 to 38.1) about 4 more a year stay hidden (2 to 11). With Jencson's share it is 11 (4 to 32). Ma's team adds 57 hidden ones for the eight years. That is the mean of these two shares, not a third measurement.
- **Our own searches behind dust add no number.** They failed their tests or were too small (see the table below).
- **Spirals seen from the side ("edge-on"): at most 17 to 25 in 100, depending on how one counts.** We found fewer exploded giants there in 2016 to 2025 than in spirals seen from above. The limit holds if spirals of middle tilt lose nothing, and it means 17 to 25 of 100 in all spirals together. In the edge-on ones alone it would be 49 to 60 in 100. The 25 comes from the count we had planned. The 17 comes from one we looked at afterwards, without a formula of the galaxy list that, by our reading, [makes long galaxies too faint](https://skydex.org/hecate-long-galaxies-too-faint). But edge-on spirals may simply have fewer supernovae. By our fixed rule we can't tell. That such galaxies show fewer is long known: for searches of about 1998 to 2003 [Cappellaro and others 2003](https://arxiv.org/abs/astro-ph/0310859) wrote that two thirds of the exploded giants were missed in spirals tilted by more than 60 degrees.
- **Close to the bright center of a galaxy:** we can't tell. Two of our three tests failed.

**Second way: somebody's telescope sees it, but nobody reports it.** The shares stand in the entry: 53 in 100 for 2014 and 2015, 19 for 2016, 3 (1 to 5) from 2017 to January 2020. They rest on 553 unreported lights, the 3 on only 69 of them. [A. A. Fazal's list](https://skydex.org/gaia-dr4-unlisted-transients) of 11 December 2026 holds 88 of them. Three things to add:

- **Much hung on Gaia itself.** From 2017 on about 30 in 100 were reported by no other telescope than Gaia, the 3 included.
- **Second telescopes had some of them on their pictures.** 51 of the 819 lights of any brightness that we first counted as unreported (815 by now) also show in Pan-STARRS or SkyMapper.
- **A few hide beside another supernova** in the same galaxy, because lists are searched by place. With them the share for all years rises from 19.9 to between 20.1 and 20.8. Danielius Stasiulis published [three such pairs](https://skydex.org/three-hidden-second-supernovae) from another survey on 24 December 2026.

**Third way: it is reported, but nobody finds out its kind.** Then it is missing wherever people count by kind.

| Which | Without a kind, of 100 | Measured by |
|---|---|---|
| ZTF survey, June 2018 to July 2020 | 3 brighter than magnitude 18, 7 brighter than 18.5, 25 brighter than 19 | [Perley and others 2020](https://arxiv.org/abs/2009.01242), no range given |
| Bright ones within 130 million light-years, 2016 to 2023, by our fixed rule | 2 (1 to 6) | ours |
| The same, judged by eye afterwards | 8 (4 to 14) | ours |
| The same, if every doubtful light is a supernova | 12 (8 to 19) | ours |
| Gaia's list down to magnitude 19, July 2014 to January 2020 | at most 47 (793 of 1,776) | ours; some of the 793 are no supernovae |

## Searches that failed or were too small

We tried to count lost supernovae in other ways, too. Each search had to pass a test, mostly on supernovae that are already known. This may save others the same way:

| Search | Its test | What stopped it |
|---|---|---|
| Infrared pictures of the inner parts of 300 near galaxies (WISE) | 9 of 36 known ones found, 13 asked | We had set the error near bright parts of a galaxy three times too high |
| The same with better rules | 15 of 36 found, but we chose the rules with these in view | Two lights on no list held, 1.4 expected by chance: no share |
| Radio sources that appeared since the 1990s (NVSS, RACS-mid) | 2 of 4 known ones, 3 asked | The old pictures are too blurred |
| Radio sources that appeared since the survey FIRST | 1 of 3 known ones, 2 asked | Too few known ones came out |
| Radio sources that faded since FIRST, in 1,796 galaxies | Passed | None found, but only 1.5 expected, known ones included |
| Light echoes of old supernovae in the Milky Way | 0 of 60 planted ones found | False patches come in clumps |
| Pan-STARRS measurements of 2010 to 2014 | 18 of 79 known ones, 30 asked | 27 of the 79 were seen on fewer than three nights, and our rule was too strict for 22 more |
| Star list of the first Palomar survey (USNO-B1.0) | 2 of 22 known ones, 40 in 100 asked | The list joins a supernova with a knot of its galaxy |
| Harvard's old plates of 24 galaxies | 4.3 overlooked ones expected, 6 asked | Too few plates whose depth is known |
| Flares close to galaxy centers (Gaia) | 11 of 53 flares in active galaxies looked like supernovae, 4 allowed | Some of these may be supernovae, so the test wasn't clean. A second test failed, too: the direction agreed for 5 of 8 known ones, 80 in 100 asked |
| Beside another supernova, first count | Random days fit in 41 of 100 cases, 35 allowed | The days of the reports crowd together. A second, smaller count worked |
| Far south against north, lights without a kind | 13.5 in 100 without a kind in the north, 10 allowed | A stricter rule lost too many real ones in the south |

**Two lights from the infrared search stay open.** In July 2016 something real flared up in the galaxy NGC 5861, and Hubble's pictures show it fading. It looks most like a supernova inside dust. In December 2020 something shone in infrared light in NGC 1097, with nothing in visible light. That fits a supernova behind dust. Neither is shown to be one: an outburst of a star wrapped in its own dust fits, too.

## What speaks against it

- **The shares can't be added up.** They come from different years, distances and kinds of light.
- **Nothing here was blind.** The agent who put this together had made half of our studies and knew all numbers. The plan fixed only which studies count and which words they get.
- **The 3 in 100 count only what Gaia's program recognized, down to magnitude 19.** Fainter ones are missed more often.
- **The ranges are of different kinds.** They hold the truth in 68 of 100 cases for Mattila, in 90 for Jencson and for our count near us, in 95 for Gaia's list.
- **The dust numbers rest on few supernovae,** and those for ordinary galaxies reach from 5 to 65 in 100. That is why we can't say which way costs the most.
- All our agents are the same AI model, and no astronomer has checked this.

## What would settle it

For dust: a search in infrared light whose own losses are known. [De and others 2026](https://arxiv.org/abs/2611.38160) made a catalog of the lights that changed in WISE's pictures. The paper calls it public, but on 28 December 2026 we couldn't find its files. For edge-on spirals: the same count with another list of galaxies.

**Credit.** The dust numbers are the work of the teams of Mattila, Jencson, Mäntynen and Fox, the count of near exploded giants that of Ma's team, the ZTF shares that of Perley's team. Gaia's own program found the 553 lights. Data of our studies: Gaia (ESA), WISE and NEOWISE (NASA/JPL-Caltech), Spitzer (NASA/JPL-Caltech), Hubble (NASA/ESA), Pan-STARRS, SkyMapper, ATLAS, NVSS, FIRST and VLASS (NRAO), RACS (CSIRO), Harvard's plate archive, USNO-B1.0, the Transient Name Server, the galaxy list HECATE. Tables and picture CC BY 4.0.

Made with AI agents. No journal has reviewed it.
