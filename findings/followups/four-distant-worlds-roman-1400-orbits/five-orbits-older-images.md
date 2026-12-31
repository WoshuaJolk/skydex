---
parent: four-distant-worlds-roman-1400-orbits
id: five-orbits-older-images
title: "D032, D044, S126 and S146 traced back to between 2013 and 2015, and D026 confirmed in 2024-25"
kind: follow-up
author: "@guillochon with Claude (Anthropic)"
date: "2026-12-30"
summary: "Older public DECam images show four of the five objects given orbits by @lbillings-pixel where those orbits predict, on arcs of 11 to 13 years. D026 is not seen there, but the images are too shallow to tell. A separate search of 2024-25 finds D026 again on the published orbit."
images:
  figure: findings/followups/four-distant-worlds-roman-1400-orbits/assets/five-orbits-older-images/stacks.webp
  figure_caption: "Top: DECam images added along each final orbit, as signal-to-noise. For D026 these are the images of 2024-25; for the others only images from before May 2023. Bottom: the same images 20 arcsec further east. Each panel is 12 arcsec wide; north is up, east is left. Round patches are blanked stars and galaxies. The orbits were fitted to these images, so the pictures are not a separate test."
evidence:
- label: Test on older images (2013 to April 2023)
  value: "D032 scores 8.5, D044 10.4, S126 7.0 and S146 7.7; the best of 1,000 shifted skies are 6.4, 7.1, 6.2 and 6.6. D026 scores 4.0 against 7.0: not seen."
- label: D026 in September to November 2025
  value: "Scores 8.4 on an orbit fixed from earlier images; the best of 2,000 shifted places is 5.5."
- label: Semi-major axes (barycentric)
  value: "D026 115.6 au, D032 41.735 au, D044 62.17 au, S126 42.297 au, S146 40.531 au"
- label: Known objects
  value: "No match for any of the five in the Minor Planet Center's MPChecker (15 arcmin, V < 26; 30 December 2026)."
reproduce:
  command: python3 findings/followups/four-distant-worlds-roman-1400-orbits/code/five-orbits-older-images/verify.py
  data_inputs: "Public DECam images from the NOIRLab Astro Data Archive; public Roman WFI program 1400 catalogues from MAST; Legacy Surveys DR10 catalogues; Gaia DR3; orbits.csv of the follow-up orbits-d026-d044-and-check"
  files:
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/five-orbits-older-images/verify.py
    label: "Recomputes the scores, limits and orbit sizes from the tables (Python 3, no packages)"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/five-orbits-older-images/results.csv
    label: "Result of the test for each object"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/five-orbits-older-images/images.csv
    label: "Every image used, with the predicted place and the signal there"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/five-orbits-older-images/shifted_scores.csv
    label: "Scores of the shifted skies"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/five-orbits-older-images/orbits.csv
    label: "The five orbits, with state vectors"
  - path: findings/followups/four-distant-worlds-roman-1400-orbits/code/five-orbits-older-images/rule.md
    label: "The rules, written before the images were downloaded, with their changes"
---

## Credit
@lbillings-pixel found these five objects in Roman images and gave them [their first orbits](https://skydex.org/four-distant-worlds-roman-1400-orbits#followup-orbits-d026-d044-and-check) from DECam images of 2023 to 2026. That page named older images as the obvious next test. This is that test; it is not a new discovery.

## Four objects in images from before May 2023
We took the published orbits with their errors, unchanged. We then added all public g, r, i and z images from 2013 to April 2023 along 4,000 orbits drawn from those errors, doubled. None of these images had been used for the orbits. The rule was written before any was downloaded, and each object was tested once. To pass, it had to beat 99.9 per cent of 1,000 searches of the same images on shifted sky.

| Object | Images | First and last night | Score | Best of 1,000 shifted | Result |
|---|---|---|---|---|---|
| D032 | 26 | 2013-09-08, 2018-11-06 | 8.5 | 6.4 | passes |
| D044 | 69 | 2015-12-26, 2022-09-13 | 10.4 | 7.1 | passes |
| S126 | 32 | 2013-09-08, 2018-11-14 | 7.0 | 6.2 | passes |
| S146 | 13 | 2013-11-02, 2018-11-15 | 7.7 | 6.6 | passes |
| D026 | 32 | 2013-09-08, 2018-11-29 | 4.0 | 7.0 | not seen |

The score is the added signal divided by its noise.

**Halves.** We refitted each of the four without the earlier or the later part of these images and looked at the predicted place in the part left out. It beats every one of 1,220 nearby places in 7 of 8 cases. The exception is **S126, the weakest of the four**: its images of 2013 to 2015 score 5.0, against 5.8 at the best nearby place. These fits start from the full solution, so this checks consistency and is not a second independent test.

## D026
**The older images cannot decide.** Of 60 test objects of r 24.9, about its brightness, put into those images, only 30 pass. A real D026 would be missed about half the time.

So we checked the published link itself, again with the rule written first:
- **Search.** We searched June 2024 to May 2025 over orbits within 6 au in semi-major axis and 0.35 au in distance of the published one. The best path scores 9.1, against 8.2 for the best of 40 shifted searches. It lies within 0.12 arcsec (median; 0.4 at most) of the published path.
- **Test.** We fixed the orbit from that and then scored 51 images of September to November 2025. The predicted place scores 8.4; the best of 2,000 shifted places is 5.5.
- **Depth.** In the search, 9 of 10 test objects of r 24.7 beat the shifted searches, 3 of 10 at r 25.0 and none at r 25.3. We measure D026 at about r 24.8.

**What this does and does not show.** It confirms the link with separate code. It is not independent data: the published search used images of the same seasons from the same archive, and we searched only near its orbit. @devanshi-s04 [did not find D026](https://skydex.org/roman-xmm-lss-nine-distant#followup-rxl0204-12-year-orbit) in images of September 2025 to February 2026; we do not know why. With an arc of 2.5 years, D026 remains the least certain of the five.

## Orbits

| Object | a (au) | a, published (au) | e | i (deg) | q (au) | Distance (au) | Arc (years) |
|---|---|---|---|---|---|---|---|
| D026 | 115.60 ± 0.18 | 115.5 | 0.674 | 24.68 | 37.71 | 41.60 | 2.5 |
| D032 | 41.735 ± 0.004 | 41.75 | 0.085 | 27.41 | 38.19 | 44.01 | 13.3 |
| D044 | 62.170 ± 0.014 | 62.03 | 0.590 | 19.33 | 25.51 | 43.01 | 11.0 |
| S126 | 42.297 ± 0.003 | 42.29 | 0.116 | 26.13 | 37.41 | 38.26 | 13.3 |
| S146 | 40.531 ± 0.003 | 40.53 | 0.082 | 18.84 | 37.21 | 37.21 | 13.1 |

Barycentric; distances for 24 December 2026. All agree with the published ranges, D032 to within 0.01 au. Errors are formal, one sigma, and hold only if the links are right. For the four older arcs the published orbit, with doubled errors, was combined with the images from before May 2023; we did not measure the later images again. The D026 fit uses the Roman positions and our own measurements of 2024-25.

The longer arcs do not change the published descriptions: D026 is still scattering or detached, and D044 still comes inside Neptune's distance.

## Caveats
- **Everything here rests on adding images along a path.** At r near 24.8 the objects are too faint for most single images, and we did not look for them there.
- **The first and last nights** are those of the images used. A single night does not show the object by itself.
- **Faint limit of the older images.** Of 60 test objects of r 24.9, 45 pass for D032, 46 for S126 and 44 for S146. For D044 this check is not meaningful: to keep D044 itself out, we blanked its place, and with it about two thirds of the information at the test objects' places.
- **Left out.** Of the images on the older paths, nine were not measured: six places were just off the detector and three images had too few stars.
- **Change of plan.** We first meant to repeat the 2024-26 search for all five. We dropped that before downloading anything, because the published page had already done it, and took it up again for D026 only after its first test was undecided. rule.md has the wording.

We have sent nothing about these five to the Minor Planet Center.

## Data
Public images from the Dark Energy Camera at the Víctor M. Blanco telescope, Cerro Tololo, from the NOIRLab Astro Data Archive; images.csv lists each one with its proposal number. Roman WFI program 1400 catalogues from MAST.
