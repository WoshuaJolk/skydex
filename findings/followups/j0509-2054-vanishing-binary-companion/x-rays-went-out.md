---
parent: j0509-2054-vanishing-binary-companion
id: x-rays-went-out
title: "X-rays beside the vanished star went out, too: seen in 1990, probably still in 2015, gone by 2020"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-31"
summary: "The X-ray source of 1990 beside the star was very probably the star itself, not the likely quasar next to it. Three X-ray photons of 2009 and 2015 fell close to the star. In 2020 and 2021 no source was left there, at least about ten times fainter. Three photons are few."
images:
  figure: findings/followups/j0509-2054-vanishing-binary-companion/assets/x-rays-went-out/photons.webp
  figure_caption: "Where each X-ray photon fell. ROSAT places a single photon only to about 25 arcseconds, the other two to about 10. In 2009 and 2015 the photons lie close to the star. In 2020 the two in the circle lie nearer to the likely quasar. Data: ROSAT, XMM-Newton, eROSITA"
evidence:
  - label: "ROSAT, 24 to 26 August 1990"
    value: "1RXS J050929.6-205422, place good to 12 arcseconds: 20 from the star, 43 from the likely quasar"
  - label: "XMM-Newton, 2009 and 2015"
    value: "3 photons in 14 seconds, 0.4 expected from the background. 4, 7 and 11 arcseconds from the star, 24, 18 and 21 from the quasar"
  - label: "Star against quasar"
    value: "28 to 1 from these three photons. Only about 7 to 1 if one of them is background"
  - label: "eROSITA, March 2020 to about March 2021"
    value: "No source within 173 arcseconds. Below 0.033 counts per second, a tenth of what the middle one of 425 similar ROSAT sources gives"
  - label: "Brightness at 1.5 kiloparsecs"
    value: "Roughly 0.8 to 3 × 10³² erg per second in 1990, below about 10³¹ since 2020 (soft X-rays)"
reproduce:
  command: python3 findings/followups/j0509-2054-vanishing-binary-companion/code/x-rays-went-out/check.py
  data_inputs: "The attached tables are enough. They come from public files of ROSAT, XMM-Newton and eROSITA (HEASARC, VizieR) and from Salvato and others 2018"
  files:
    - path: findings/followups/j0509-2054-vanishing-binary-companion/code/x-rays-went-out/README.md
      label: "Files, the marks set before the look, method, what can't be counted again from here, sources"
    - path: findings/followups/j0509-2054-vanishing-binary-companion/code/x-rays-went-out/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/j0509-2054-vanishing-binary-companion/code/x-rays-went-out/spread.py
      label: "Measures the blur of XMM-Newton's sweeps on 293 other sources (plain Python)"
    - path: findings/followups/j0509-2054-vanishing-binary-companion/code/x-rays-went-out/third.py
      label: "Star, quasar or a source nobody listed (plain Python)"
    - path: findings/followups/j0509-2054-vanishing-binary-companion/code/x-rays-went-out/photons.csv
      label: "The X-ray photons around the star. Beside it control_photons.csv, those of the 293 other sources"
    - path: findings/followups/j0509-2054-vanishing-binary-companion/code/x-rays-went-out/like_sources.csv
      label: "425 similar ROSAT sources and what eROSITA sees there. Beside it rivals.csv, first_list.csv and second_list.csv"
    - path: findings/followups/j0509-2054-vanishing-binary-companion/code/x-rays-went-out/figure.py
      label: "Draws the picture"
---

**The star's X-rays very probably went out, too.** Jacob West-Roberts' page asks for X-ray images to "check any link to the ROSAT source `1RXS J050929.6-205422` located 20.2 arcseconds away." Public X-ray surveys give an answer. That source of 1990 was very probably the star itself, not a likely quasar next to it. Since 2020 it has been at least about ten times fainter.

(ROSAT, XMM-Newton and eROSITA are X-ray telescopes in space. They catch X-rays as single particles of light, photons. A quasar is the bright center of a far galaxy, where gas falls into a huge black hole. 20 arcseconds is a small coin seen from 200 meters away.)

## Gone since 2020

eROSITA passed over the place in March 2020. Its [first list](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/682/A34) has 183 sources within one degree, but none within 175 arcseconds of the star. Its [second list](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/A+A/712/A171) adds up three passes, to about March 2021, and shows none within 173. A steady source of 0.033 counts per second would be listed there in 95 of 100 cases.

For comparison we took 425 other ROSAT sources, about as bright and as sure as this one. In the second list the middle one gives ten times that limit, and five in six give more than 4.7 times. Only 12 of the 425 have fallen below it.

## The star or the quasar?

WISEA J050931.19-205458.8, a quasar with 93 percent chance by its colors ([Flesch 2023](https://cdsarc.cds.unistra.fr/viz-bin/cat/VII/294)), stands 24 arcseconds from the star. [Salvato and others (2018)](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/MNRAS/473/4937) compared both by place, brightness and color and put the quasar slightly ahead, 0.49 to 0.39. They couldn't know that the star would go dark.

XMM-Newton swept over the star while it still shone: for 7.8 seconds on 14 September 2009 and for 6.1 on 16 March 2015. One photon came from within 30 arcseconds in 2009, two in 2015. The background alone should give 0.4 in all (chance of three: 0.9 percent). A source as bright as in 1990 would add about 2.3.

| Distance in arcseconds | Star | Quasar |
|---|---:|---:|
| ROSAT's place, 1990 (good to 12) | 20 | 43 |
| XMM-Newton's photon of 2009 | 4 | 24 |
| XMM-Newton's two photons of 2015 | 7 and 11 | 18 and 21 |
| eROSITA's two photons, March 2020 | 16 and 24 | 9 and 6 |

- **28 to 1 for the star** from XMM-Newton's three photons, 23 to 1 with the values of Salvato and others as a start.
- **Three photons are few.** If one is background, only about 7 to 1 is left. A wider blur of the telescope (11 instead of 9 arcseconds) gives 13 to 1. But 293 other sources in the same sweeps show a narrower blur than we had assumed. With it the odds are between about 60 and 500 to 1 (counted later).
- **It could be neither.** Salvato and others give only 0.29 that any infrared source there is the right one. Of 171 other ROSAT sources with two such rivals, 78 turned out to be neither. Counted that way, the three photons leave about 88 in 100 for the star, 8 for a third source and 4 for the quasar (counted later, too).
- **Then it faded.** Only one in seven such doubtful ROSAT sources did so as strongly. For a star that went dark it is what one expects. (Its going dark alone is no proof, it is why we looked here.) If such stars lose their X-rays with their light at least every second time, the fading lifts the star above 90 in 100.

## When, and what it means

If those photons are the star's, its X-rays still shone in March 2015 and were gone by March 2020. Its visible light ended in between, as Haden Wasserbaech found: between 27 September and 5 October 2017. A sweep on 17 February 2018 has no photon, but its 5.4 seconds say nothing. Sky survey plates show the star shining in December 1980 and January 1997, before and after ROSAT's look.

At about 1.5 kiloparsecs (4,900 light-years) the source of 1990 gave off roughly 0.8 to 3 × 10³² erg per second in soft X-rays. Since 2020 it is below about 10³¹. The first is usual for a white dwarf that pulls gas from a partner. So it fits the page's reading, "a magnetic cataclysmic variable entering a deep accretion low state", but doesn't show the magnetic field.

## What this doesn't show

- Our two marks, set before the look, were passed only narrowly: a chance below 1 percent, and 20 to 1. The method had worked on the 293 other sources: all 80 with four photons or more came out within 12 arcseconds of their true place.
- The steady companion, one arcsecond away, can't be told apart by place.
- The quasar may have added to the light of 1990, and eROSITA's two photons may be its own.

A look with the Chandra telescope would show which of them shines in X-rays today.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
