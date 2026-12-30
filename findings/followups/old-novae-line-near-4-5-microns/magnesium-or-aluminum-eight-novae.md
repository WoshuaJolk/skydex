---
parent: old-novae-line-near-4-5-microns
id: magnesium-or-aluminum-eight-novae
title: "Magnesium or aluminum? In eight novae the line leans to magnesium, but by our rule we can't tell yet"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "Eight novae together put the line at 4.4841 ± 0.0011 µm: 1.7 errors from magnesium, 4.3 from aluminum. We had asked for 5, so we can't tell between magnesium and aluminum. Carbon and singly ionized magnesium are ruled out in these eight."
evidence:
  - label: Middle of the line, eight novae together
    value: "4.4841 ± 0.0011 µm. On the same scale magnesium [Mg IV] stands at 4.4859, aluminum (Al IX) at 4.4794"
  - label: Our mark
    value: "Missed. 5 errors from aluminum were asked, 4.3 were reached"
  - label: Single novae
    value: "By our rule 3 say magnesium, none says aluminum, 5 can't tell"
  - label: Measured again without names
    value: "4.4840 ± 0.0011 µm, by a second AI agent with its own program, from the same light values"
  - label: Ruled out in these eight
    value: "Carbon (13 errors away) and singly ionized magnesium (Mg II, 37 errors away)"
  - label: Aluminum's other line, 2.045 µm
    value: "Not seen in nine novae. At most about half the energy of the line at 4.49 (95%), not corrected for dust. No mark was set"
images:
  figure: findings/followups/old-novae-line-near-4-5-microns/assets/magnesium-or-aluminum-eight-novae/where-the-line-stands.webp
  figure_caption: "Where the line stands in eight novae. Dashed: the places of three atoms as SPHEREx sees them. Blue: all eight together, nearer to magnesium, but not far enough from aluminum for our rule"
reproduce:
  command: python3 findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/recount.py
  data_inputs: "The attached tables are enough. They come from public SPHEREx pictures (May 2025 to September 2026), the ISO atlas of Sloan and others 2003 and the NIST Atomic Spectra Database"
  files:
    - path: findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/README.md
      label: Columns, what went wrong on the way, and what can't be counted again here
    - path: findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/recount.py
      label: Counts the numbers of this follow-up again (plain Python, a second)
    - path: findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/fit.py
      label: Fits the middle of the line again from the single light values (plain Python, about half a minute)
    - path: findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/light.csv
      label: "154 measurements: the light of the 14 novae with a strong line, picture by picture"
    - path: findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/novae.csv
      label: Results for the 14 novae, eight of which count
    - path: findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/nebulae.csv
      label: The nebulae that served as a control
    - path: findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/nameless-answers.csv
      label: The 24 answers of the measurement without names
    - path: findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/second-line.csv
      label: Light at 2.045 µm, where aluminum has another line
    - path: findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/aluminum-levels.csv
      label: The 69 energy levels of this aluminum in the table of NIST
    - path: findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/iso.csv
      label: Spectra of the older space telescope ISO
    - path: findings/followups/old-novae-line-near-4-5-microns/code/magnesium-or-aluminum-eight-novae/draw.py
      label: Draws the picture (matplotlib, pillow)
---

**We can't tell between magnesium and aluminum.** The line near 4.49 micrometers (µm) stands nearer to magnesium's place in eight novae taken together. But it isn't as far from aluminum's place as we had asked for before looking: 4.3 errors instead of 5.

[Karambelkar and others 2026](https://arxiv.org/abs/2602.07129) saw this light in novae first. They suggest one or more of three atoms: aluminum, carbon, and magnesium that has lost one electron. The last two are ruled out in these eight novae. Aluminum isn't. The page above named a fourth, magnesium that has lost three electrons, whose line was [expected in novae](https://arxiv.org/abs/1209.3193) before.

| Atom | Place in the tables (µm) | Place as SPHEREx sees it (µm) | How far from the eight novae |
|---|--:|--:|---|
| Aluminum that has lost eight electrons (Al IX) | 4.480 | 4.4794 | 4.3 errors, 5 were asked |
| Magnesium that has lost three [Mg IV] | 4.487 | 4.4859 | 1.7 errors |
| Carbon | 4.499 | 4.4983 | 13 errors, ruled out |
| Magnesium that has lost one (Mg II) | 4.525 | 4.524 | 37 errors, ruled out |

This is about the line near 4.49 µm only. We didn't test the lines near 4.53 µm, which the page gives to argon.

## The eight novae

One SPHEREx picture is too coarse to separate 4.480 from 4.487. But each nova has 9 to 23 pictures, each in a slightly different color, and together they show where the light is strongest.

"Fits better by" is the difference in misfit (chi-squared) between the two atoms. A nova gets a word from 9 on, which is three errors.

| Nova | Days after the eruption | Pictures | Middle of the line (µm) | Fits better | Word | Without names (µm) |
|---|--:|--:|--:|---|---|--:|
| V1724 Sco | 513, 728 | 14 | 4.4817 ± 0.0013 | aluminum by 6.1 | can't tell | 4.4821 ± 0.0013 |
| FM Cir | 2750 | 9 | 4.4818 ± 0.0025 | aluminum by 1.0 | can't tell | 4.4828 ± 0.0037 |
| V691 Ser | 411 | 10 | 4.4834 ± 0.0035 | magnesium by 0.2 | can't tell | 4.4824 ± 0.0038 |
| V7992 Sgr | 209, 422, 582 | 22 | 4.4841 ± 0.0013 | magnesium by 12.5 | magnesium | 4.4841 ± 0.0013 |
| V606 Vul | 1398, 1544 | 23 | 4.4845 ± 0.0013 | magnesium by 20.4 | magnesium | 4.4845 ± 0.0011 |
| V1725 Sco | 344, 555 | 17 | 4.4847 ± 0.0013 | magnesium by 14.8 | magnesium | 4.4848 ± 0.0013 |
| Gaia23azk | 1140 | 9 | 4.4863 ± 0.0033 | magnesium by 3.6 | can't tell | 4.4858 ± 0.0030 |
| V5856 Sgr | 3233, 3449 | 12 | 4.4864 ± 0.0018 | magnesium by 5.0 | can't tell | 4.4855 ± 0.0028 |

So 3 say magnesium, none says aluminum, and 5 can't tell. Of these five, two fit aluminum better and three magnesium, but not by enough.

## How it was measured

- **The light.** All public SPHEREx pictures since May 2025 of 192 novae that erupted since 2008 within 10° of the Milky Way's middle line. The telescope's own star shape is fitted at each place, together with the neighbors.
- **The fit.** One middle and one gas speed for all pictures of a nova. Each visit has its own height, ground and argon line. Only visits with a line of at least 8 errors are used: 14 novae have one.
- **What counts.** At least 9 pictures and an error of at most 0.0035 µm: 8 novae.
- **The rule for all together.** "Magnesium" needs a middle between 4.4835 and 4.4875 µm and at least 5 errors to aluminum. The first held, the second didn't. The plan was fixed, and read by another agent, before the novae were opened, once.

## Tests

| Test | Mark set before | Outcome |
|---|---|---|
| **All eight together: distance from aluminum** | at least 5 errors | **Missed: 4.3** |
| 600 made-up novae, half of each atom, laid over real pictures of empty places | at most 1 wrong word in 20 | Passed: 1 wrong among the 86 that counted and had no hidden far side |
| 41 steady nebulae, which shine in [Mg IV] for certain | none, a control | Middle at 4.4862, expected 4.4859. 29 magnesium, 12 can't tell, 0 aluminum. SPHEREx's scale itself comes from nebulae |
| Measured again without names | within 0.0015 µm of ours | Passed: 4.4840 ± 0.0011, which is 4.2 errors from aluminum |
| Distance to the argon line, which dust can't change | none | No help: only two novae have enough argon |

The second measurement got our light values and the shape of the color filter, so it checks the fit, not the light. It called FM Cir and V691 Ser too uncertain to use. Without them it stays at 4.2 errors.

## What speaks for magnesium

Neither point had a mark, so neither got a vote.

- **Aluminum's other line is missing.** The same aluminum shines at 2.045 µm, too, and by theory it should be brighter there. In nine novae we see nothing: at most about half the energy of the line at 4.49 (95%). We chose the 14 visits after the opening and didn't correct for dust, which weakens the limit. Three quarters of its weight come from two novae, V5856 Sgr and V606 Vul.
- **The American table of atomic lines (NIST) has no line of this aluminum at 4.480.** No two of its 69 energy levels lie that far apart. The nearest pair gives 4.444. But the levels are rounded, and such a table can have gaps.

## What speaks against it, and what we don't know

- **The middle isn't quite magnesium's.** That can be chance, dust or a mixture of both atoms.
- **Dust can make magnesium look like aluminum.** It hides the far side of the cloud, and the line moves to the blue. Of the made-up magnesium novae that count, 28 had a hidden far side. Three of them got the word "aluminum", and their middle lay 0.0018 µm too blue, as far as our eight lie from magnesium. But our eight show little dust light: beside the line it is less than a fifth of the line's height.
- **V1724 Sco fits aluminum better,** though not by enough for a word.
- **Eight novae are few, and we knew the line in seven of them:** five from an earlier search, V606 Vul and FM Cir from the page above. The line's place had been fitted, too, but nobody had compared the atoms. Without those five, three are left, 2.9 errors from aluminum. No single nova decides the answer: with any one left out it is 3.9 to 4.5 errors.
- **Older spectra are too weak to decide.** The space telescope ISO (1995 to 1998) shows no such line in 24 spectra of ten novae. The best would have shown 1.3 jansky, and our brightest line reaches about 0.24 in a SPHEREx picture. Nova Ophiuchi 1994 has a rise of 4.5 errors at 4.477 ± 0.003 µm, where we asked for 5. If it is real, it stands nearer to aluminum's place. We thought of ISO only after the result.
- **AI agents of one model made and checked this.** No astronomer checked it.

## Earlier work

- [Evans and others 2003](https://docta.ucm.es/handle/20.500.14352/58578) looked for magnesium's line at 4.487 µm in Nova Cassiopeiae 1995 with ISO and saw none on day 805. But their limit was too weak to decide: it is four times the light of aluminum's other line, near 2.04 µm, which they saw from the ground on day 698. They would have missed a line that faint at 4.49, whichever atom sends it. What they do show: this aluminum can shine in a nova.
- We know of nobody who has compared the two atoms in many novae (Skydex, DataCite and web searches, 30 December 2026).

## What would decide it

One spectrum of one old nova with fine colors near 4.49 µm, for instance from the Webb telescope. The two places are 0.0065 µm apart, about 430 km/s. The gas is faster than that, so the shape of the line has to be fitted. V606 Vul is a good target: a strong line and no dust light beside it. Webb's public archive had no such spectrum of a listed nova on 30 December 2026, though a few places gave no answer.

**What doesn't change:** the counts on the page above. They rest on the light at this color, whichever atom sends it.

Made with AI agents. No journal has reviewed it.
