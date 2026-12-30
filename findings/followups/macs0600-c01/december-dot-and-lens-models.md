---
parent: macs0600-c01
id: december-dot-and-lens-models
title: "The dot of December 2026 stood there before the explosion, and two of three lens models show one image"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-31"
summary: "Skarada's explosion of January 2026 holds in our own measurement. The dot of 3 December is an older one, 0.1 arcseconds beside it. The explosion had faded by 2.7 magnitudes or more, and a hint of it may be left at 3 micrometers. Two of three lens models show one image of it."
evidence:
  - label: "Explosion of January 2026"
    value: "Measured again with our own programs: same place, magnitudes 0.04 to 0.21 fainter than on the page"
  - label: "The dot of 3 December 2026"
    value: "49 ± 3 nJy in F210M. On 29 November 2025, before the explosion, it had 47 ± 5 in the same color"
  - label: "Explosion's place in F210M, December minus November"
    value: "13 ± 7 nJy, so 27.8 magnitudes or fainter after 321 days"
  - label: "Hint of light left at 3.0 micrometers"
    value: "17 ± 4 nJy, nearer to the explosion's place than to the dot's. About 1 in 100 random places looks as bright. Seen afterwards"
  - label: "Lens models"
    value: "One image, 3 to 6 times brighter, in our versions of Furtak and others 2024 and in RELICS glafic v3. Three images in RELICS lenstool v1"
  - label: Data
    value: "Public Webb/NIRCam pictures of GO 4573, 6796 and 6882 (MAST), RELICS lens models (MAST), tables of Furtak and others 2024"
images:
  figure: findings/followups/macs0600-c01/assets/december-dot-and-lens-models/december.webp
  figure_caption: "The same spot four times. Blue circle: the older dot, there before and after. Orange cross: the explosion, bright in January 2026"
reproduce:
  command: python3 findings/followups/macs0600-c01/code/december-dot-and-lens-models/check.py
  data_inputs: "The attached tables are enough. The other programs load public Webb pictures and the public RELICS maps"
  files:
    - path: findings/followups/macs0600-c01/code/december-dot-and-lens-models/README.md
      label: "Files, method, details of the lens models, what can't be counted again from here, sources"
    - path: findings/followups/macs0600-c01/code/december-dot-and-lens-models/check.py
      label: "Counts the numbers of this follow-up again (plain Python)"
    - path: findings/followups/macs0600-c01/code/december-dot-and-lens-models/dot.csv
      label: "Place and light of the dot and the explosion in four pictures, by two programs"
    - path: findings/followups/macs0600-c01/code/december-dot-and-lens-models/leftover.csv
      label: "Light at the explosion's place at 3.0 micrometers and in the colors beside it"
    - path: findings/followups/macs0600-c01/code/december-dot-and-lens-models/brightness.csv
      label: "The explosion in eight colors"
    - path: findings/followups/macs0600-c01/code/december-dot-and-lens-models/lens.csv
      label: "Images and magnification in each lens model"
    - path: findings/followups/macs0600-c01/code/december-dot-and-lens-models/kinds.csv
      label: "66 observed supernovae and an average type Ia against the explosion"
    - path: findings/followups/macs0600-c01/code/december-dot-and-lens-models/dot.py
      label: "Lays the pictures on each other and finds the dot. Before it: cut.py. After it: light.py, leftover.py, december.py"
    - path: findings/followups/macs0600-c01/code/december-dot-and-lens-models/partner.py
      label: "Looks for a second new light where the oldest lens model wants one"
    - path: findings/followups/macs0600-c01/code/december-dot-and-lens-models/again.py
      label: "Searches all images in the lens models. It uses relics.py, rebuilt.py, refit.py, extras.py and many.py"
---

**Lance Skarada's explosion of January 2026 holds.** We measured it again in the public Webb pictures with our own programs. It stands at the same place, in all seven colors of the page, and the place was empty seven weeks before.

We add two things. The dot of 3 December 2026 is an older one beside the explosion. And we took the page's open step, the lens model: all models make the explosion brighter, and two of three show a single image.

## The dot of December

The page itself warned that its December value mixes two filters, F210M and F200W. (A filter lets one color through. These two are neighbors in infrared light.) There is a picture in F210M from before the explosion, taken on 29 November 2025. The place lies close to its edge and is easy to miss. Our own first program skipped it, too.

We laid the pictures on each other and measured both places together. Light is in nanojansky (nJy), a unit for very faint light, with one standard error:

| Picture | Explosion's place, nJy | Older dot, nJy |
|---|---|---|
| January 2024, F200W | 5 ± 2 | 27 ± 2 |
| 29 November 2025, F200W | 3 ± 2 | 19 ± 2 |
| 29 November 2025, F210M | 3 ± 5 | 47 ± 5 |
| 3 December 2026, F210M | 16 ± 3 | 49 ± 3 |

In all four the dot stands 0.10 to 0.12 arcseconds northwest of the explosion. It was there two years before, and seven weeks before it was as bright as in December. The page's four single exposures do show it. It is only older.

Why did it look new? It is about twice as bright in F210M as in F200W. Subtracting F200W leaves that extra light, and it looks like a fading explosion.

December minus November, both in F210M, leaves 13 ± 7 nJy at the explosion's place. The page's 27.41 magnitudes would be 39 nJy, almost four errors more. Two errors above our value are 27.8 magnitudes, so the explosion was that faint or fainter. (Magnitudes grow as things get fainter, and 2.5 of them mean ten times less light.) Against January's value in F200W it had faded by 2.7 or more in 321 days. The page has 2.34 ± 0.19.

**The weak point:** only one of November's four F210M exposures covers the place, with the dot about five pixels from the edge. The dot looks like a star there, carries no warning mark, and the exposures before and after are empty at the same pixels. The two F200W pictures show it without this exposure.

**Something fainter may be left.** On 3 December Webb also looked at 3.0 micrometers (F300M). There we find 17 ± 4 nJy, about 28.3 magnitudes, at the explosion's place when we fit it together with the dot. A single point of light, placed freely, falls 0.04 arcseconds from the explosion and 0.08 from the dot. In November 2025 nothing stood there at 2.8 and 3.6 micrometers. But no F300M picture from before covers the place, about 1 in 100 random places looks as bright, and we looked closely only after the rest was known. So it's a hint. If it is real, the explosion was still visible, as the page says, only fainter.

## One image or several?

A galaxy cluster bends light. It can show one explosion several times, months or years apart. We sent the place through each model and searched for all its images, for redshifts from 2.4 to 3.1. (Redshift stands for distance. This range is Skarada's estimate for the home galaxy.)

| Lens model | Images | Times brighter |
|---|---|---|
| Furtak and others 2024, rebuilt from their printed tables | 1 | 3.0 to 3.2 |
| The same, fitted again to their 52 images with known distance | 1 | 4.0 to 4.5 |
| The same, with 31 small cluster galaxies added | 1 | 2.8 to 3.9 |
| RELICS, glafic v3 | 1 | 5.0 to 5.9 |
| RELICS, lenstool v1 | 3 | 15 to 30 |

The first three rows are versions of one model, so it is two models against one. The one with three images is the oldest, from 2017, and rests on six groups of images. It wants a partner nearly as bright 3 to 6 arcseconds to the west, one to seven weeks later, and a faint third one centuries earlier. The pictures of 16 January show no such partner: at most 18 nJy, where the explosion has 225 in the same small circle. One that came weeks later could have been missed.

In our fits a second image would appear only if the explosion lay 13 to 16 arcseconds nearer to the main galaxy. In the figures of two new studies from the Webb program VENUS, with 173 and 209 images, the line along which close pairs appear passes 14 to 17 arcseconds from the explosion, even for the most distant galaxies. (We read that off by eye.) So a close partner is unlikely. Against an image farther away we have only the models in the table. Where they show one image, it stays one for every redshift from 1.5 to 10.

The page compares 48.1 arcseconds with an Einstein radius of 49.7, within which a lens makes several images. In Furtak and others that number stands for the whole cluster. For the southern and western part, where the explosion lies, they give 33.6 ± 3.4.

## Kind and brightness stay open

If the lens makes it 3 to 6 times brighter, the explosion had -17.4 to -19.0 magnitudes in blue light on 16 January. Whether that was its brightest day, we don't know. On their brightest day the types Ib and Ic (massive stars that had lost their hydrogen) have -17.5 and -17.7 on average, and type Ia (a burnt-out star) has -19.3, with a wide spread. So brightness doesn't tell the kind.

Within Skarada's redshifts its colors fit 9 to 13 of 37 known supernovae from stars that had lost their hydrogen, and none or one of 29 with hydrogen. At any redshift 8 of those 29 fit, too. An average type Ia isn't ruled out either. "Fits" means no more than that.

A small one: we find the bright knot of the home galaxy southeast of the explosion, not southwest. The page's distance of 0.54 arcseconds is right.

## What would settle it

A spectrum of the home galaxy would give its true distance. All our numbers for lens, brightness and kind hang on the estimate. Webb plans 56 hours of spectra in this cluster for 7 to 18 February 2027 (GO 6796, the program that caught the explosion). We don't know whether the home galaxy is among the targets. New pictures in F210M and F300M would show whether the last light goes away.

Earlier work: the explosion is Lance Skarada's find. The lens models come from Lukas Furtak and others (2024), from RELICS, and from the VENUS studies of Joseph Allingham and others and Masamune Oguri and others (both November 2026). Sources are in the README.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
