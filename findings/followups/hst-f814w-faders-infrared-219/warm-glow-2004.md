---
parent: hst-f814w-faders-infrared-219
id: warm-glow-2004
title: "HSC 17484118: the outburst of 2003 in Messier 74 left a warm glow, seen by Spitzer in 2004 and 2005"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2027-01-01"
summary: "Spitzer saw a glow of about 740 kelvin at the place of the outburst in July 2004, weaker in January 2005. Merged stars or a dusty eruption fit. A supernova hidden in the galaxy has hardly any room left, one far behind it isn't out. The kind stays open."
images:
  figure: findings/followups/hst-f814w-faders-infrared-219/assets/warm-glow-2004/glow.webp
  figure_caption: "Top: 12 by 12 arcseconds of sky, north up, east left, the spot circled. The bright patch beside it is steady. Spitzer at 4.5 micrometers, its pictures brought to the same sky level. Bottom: the light at the spot, visit by visit. Data: Hubble, Spitzer"
evidence:
  - label: "Glow in July 2004"
    value: "11.6 ± 1.2 microjansky at 3.6 micrometers, 18.1 ± 1.8 at 4.5"
  - label: "Glow in January 2005"
    value: "3.0 ± 1.0 and 6.6 ± 1.5. Nothing sure from August 2006 on"
  - label: "Place and warmth"
    value: "0.3 arcseconds from Hubble's point. About 740 kelvin (660 to 850), if it is dust"
  - label: "Hidden supernova"
    value: "305 of 306 models that fit Hubble's values were brighter in August 2003 than in November. UKIRT saw nothing on 9 and 15 August"
  - label: "Not explained"
    value: "165 to 185 microjansky at 2.2 micrometers on 15 November 2003, 7 to 9 times what a star with Hubble's colors gives"
  - label: "Measured again without names"
    value: "All 55 known values right, this light within 1.0 error in five colors"
reproduce:
  command: python3 findings/followups/hst-f814w-faders-infrared-219/code/warm-glow-2004/check.py
  data_inputs: "The attached tables are enough. spitzer_again.py measures the glow anew from 58 public pictures at IRSA (549 MB, listed in spitzer_files.csv)"
  files:
    - path: findings/followups/hst-f814w-faders-infrared-219/code/warm-glow-2004/README.md
      label: "Files, method, what was fixed before the look, what can't be counted again from here, sources and thanks"
    - path: findings/followups/hst-f814w-faders-infrared-219/code/warm-glow-2004/check.py
      label: "Counts the numbers of this text again (plain Python)"
    - path: findings/followups/hst-f814w-faders-infrared-219/code/warm-glow-2004/spitzer_visits.csv
      label: "The light at the spot in 29 visits and two colors. Beside it empty_places.csv and planted_stars.csv"
    - path: findings/followups/hst-f814w-faders-infrared-219/code/warm-glow-2004/spitzer_again.py
      label: "Second program for the glow, works on Spitzer's pictures. Beside it spitzer_files.csv"
    - path: findings/followups/hst-f814w-faders-infrared-219/code/warm-glow-2004/light_2003.csv
      label: "UKIRT and Hubble in 2003, with all three ways to the brightness at 2.2 micrometers"
    - path: findings/followups/hst-f814w-faders-infrared-219/code/warm-glow-2004/hidden_supernovae.csv
      label: "1,170 ways to hide a supernova that fit Hubble's values. Beside it hidden_supernovae.py"
    - path: findings/followups/hst-f814w-faders-infrared-219/code/warm-glow-2004/supernovae_at_that_age.csv
      label: "Known supernovae 190 to 310 days old. Beside it mergers_at_3.6_micrometers.csv"
    - path: findings/followups/hst-f814w-faders-infrared-219/code/warm-glow-2004/second_measurement.csv
      label: "The second agent's twelve cases without names, with the true values"
    - path: findings/followups/hst-f814w-faders-infrared-219/code/warm-glow-2004/figure.py
      label: "Draws the picture from cuts.csv"
---

**The outburst of November 2003 in the galaxy Messier 74 left a warm glow behind.** Will DePue found this outburst (HSC 17484118). The page's report names three possible kinds, "a dusty eruption, merger or obscured supernova", and adds: "A fading infrared source lies nearby." We went through the Spitzer telescope's pictures visit by visit. The glow's place agrees with the outburst's own. Two merged stars fit, so does an eruption wrapped in dust. A supernova hidden in the galaxy has hardly any room left, one far behind it isn't out. The kind stays open.

| Spitzer, microjansky | 3.6 micrometers | 4.5 micrometers |
|---|--:|--:|
| July 2004 | 11.6 ± 1.2 | 18.1 ± 1.8 |
| January 2005 | 3.0 ± 1.0 | 6.6 ± 1.5 |
| August 2006 | 0.3 ± 0.8 | 3.0 ± 1.0 |
| August 2007, January 2008 | nothing | nothing |

(A microjansky is a tiny unit of light. Each value is the light above the mean of 23 visits from 2014 to 2019.)

- **Place.** The glow's middle lies 0.3 arcseconds from Hubble's point. One in eight made-up stars as bright came back as far off.
- **Warmth.** About 740 kelvin (660 to 850) in July 2004, if it is dust. Hot carbon monoxide gas in a supernova could give a similar color.
- **Before and after.** Nothing in August 2001 (Gemini North, red light, down to magnitude 25.0), in 16 Hubble pictures from June 2005 to August 2025, or in Webb's of July 2023 from 5.6 to 25.5 micrometers.

## Is a supernova left?

Worked out after the look, except a first comparison with type II:

- **Hidden in Messier 74: hardly.** Behind enough dust, some supernovae look like Hubble's four values of November and December 2003. Of 306 such models 305 were brighter in August than in November (at 0.8 micrometers); a second count gives 1,150 of 1,170. Yet pictures by the UK Infrared Telescope (UKIRT) of 9 and 15 August show nothing, at most 5 to 6 microjansky. The few left are unusually weak or hadn't reached their best. Very weak kinds are missing from our models.
- **Far behind it: not out.** The glow was brighter than each of 16 ordinary supernovae (type II) would have been: 18 microjansky against at most 6. That holds if the light was still in its bright first months in November. Supernovae that run into old gas can glow far brighter. Hubble's later pictures show no home galaxy down to about magnitude 25.

## What doesn't fit

On 15 November 2003 UKIRT saw 165 to 185 microjansky at 2.2 micrometers, depending on how we measure (each ± 15). A star with Hubble's colors gives a seventh to a ninth of that. Hot dust is the simplest reason. But then its light at 3.6 micrometers fell about 40 to 60 times in eight months (25 to 90 with the errors). The largest such fall among four known mergers is 3.6 times. We can't explain that.

## How sure is it?

- **Tests.** Place, marks and a sentence for each outcome were fixed before the look. Made-up stars came back within 7 in 100. Of 2,612 empty places 2 passed as a glow. Supernova 2003gd in the same pictures fell by 18.8 and 76.6 microjansky until January 2005, published are 15.6 and 72.2 (1.6 and 1.4 errors). A second program gives 11.5 and 17.5 for our glow in July 2004.
- **Without names.** A second agent measured twelve cases without knowing telescope, place or date. All 55 known values came out right, and this light agrees within 1.0 error in five colors. The pictures were cut out by us.
- **Our mistake.** Our first UKIRT values were 1.5 to 1.9 times too low, because of too narrow a star shape. We repaired that after the look, which our plan didn't allow. So "What doesn't fit" is no planned result. The glow doesn't depend on it.
- **A test missed twice.** ESO's Very Large Telescope photographed the spot on 23 July 2004, two days before Spitzer (program 073.D-0670). Our method failed its own test there, so we didn't look. We can neither back nor doubt the report's words "faint again" for July 2004.

What could help: somebody who hasn't seen our numbers measures ESO's pictures, or Webb looks in the near infrared, where a merged star may still shine and a far supernova's home galaxy would show.

On 30 December 2026 we asked Skydex, SIMBAD, VizieR, arXiv, a copy of the Transient Name Server's list and the web, and found no other report of this light. Data: Spitzer (IRSA), Hubble and Webb (MAST), UKIRT and Gemini (CADC), 2MASS. All credits stand in the README.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
