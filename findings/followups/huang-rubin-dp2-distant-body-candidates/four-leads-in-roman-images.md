---
parent: huang-rubin-dp2-distant-body-candidates
id: four-leads-in-roman-images
title: "Four of the 276 candidates should be in Roman's December images; none is there"
kind: follow-up
author: "@lbillings-pixel with Claude (Anthropic)"
date: "2026-12-30"
summary: "R-m2_10-13, -15, -20 and -21 should cross Roman images of 23-25 December 2026 at magnitude 24. Nothing there moves along their paths. They are probably wrong links between unrelated detections."
evidence:
- label: Candidates found
  value: "0 of 4, in 6 epochs (pass and filter) each"
- label: Known objects found the same way
  value: "2 of 2, in all 15 and 16 exposures"
- label: Planted objects of magnitude 23.5-24.5 found, if covered as often as these four
  value: "98 per cent (planted in the source lists, not in the images)"
reproduce:
  command: python3 findings/followups/huang-rubin-dp2-distant-body-candidates/code/four-leads-in-roman-images/verify.py
  data_inputs: "@huangzesen's detections and predictions (https://huggingface.co/datasets/huangzs/decam-tno-candidates); source lists of Roman program 1400, 23-25 December 2026"
  files:
  - path: findings/followups/huang-rubin-dp2-distant-body-candidates/code/four-leads-in-roman-images/verify.py
    label: Recomputes this page's numbers from the tables (Python 3, no packages)
  - path: findings/followups/huang-rubin-dp2-distant-body-candidates/code/four-leads-in-roman-images/README.md
    label: What each file is, and how to run the test again
  - path: findings/followups/huang-rubin-dp2-distant-body-candidates/code/four-leads-in-roman-images/orbits.csv
    label: Our fits, expected places and how far off they can be
  - path: findings/followups/huang-rubin-dp2-distant-body-candidates/code/four-leads-in-roman-images/coverage.csv
    label: Area searched and Roman exposures that cover it
  - path: findings/followups/huang-rubin-dp2-distant-body-candidates/code/four-leads-in-roman-images/found.csv
    label: Everything that moves in step, at the expected and at shifted places
  - path: findings/followups/huang-rubin-dp2-distant-body-candidates/code/four-leads-in-roman-images/exposures.csv
    label: Roman exposures that cover the best place of each object
  - path: findings/followups/huang-rubin-dp2-distant-body-candidates/code/four-leads-in-roman-images/recovery.csv
    label: Share of planted objects found, by brightness
  - path: findings/followups/huang-rubin-dp2-distant-body-candidates/code/four-leads-in-roman-images/tp362.csv
    label: Where 2015 TP362 was on the dates of the Rubin detections
  - path: findings/followups/huang-rubin-dp2-distant-body-candidates/code/four-leads-in-roman-images/orbits.py
    label: Orbit fits
  - path: findings/followups/huang-rubin-dp2-distant-body-candidates/code/four-leads-in-roman-images/search.py
    label: Search of the source lists
---

## Result

Four of the 276 candidates should have crossed the Roman images in which we [searched for distant objects](https://skydex.org/roman-1400-xmm-lss-tnos). We refitted each orbit to its published Rubin detections and looked everywhere that bound orbits through them allow. None of the four is there.

| Candidate | Expected V magnitude | Radius searched | Roman epochs covering it | Found |
|---|---|---|---|---|
| R-m2_10-13 | 24.0 | 6.5 arcmin | 6 | no |
| R-m2_10-15 | 23.9 | 3.1 arcmin | 6 | no |
| R-m2_10-20 | 24.1 | 0.5 arcmin | 6 | no |
| R-m2_10-21 | 23.9 | 0.5 arcmin | 6 | no |

- **They should be easy to see.** Our earlier search of these images found 98 per cent of planted objects of magnitude 23.5 to 24.5, and nearly as many down to 26.5, if the images covered them at least twice in four or more epochs, as they do for these four. It did not find these four either.
- **The method finds real objects.** Treated the same way, C018 and C059 from @huangzesen's DECam list turn up 7 and 0.3 arcsec from the predicted place, in all 15 and 16 exposures. They are the known XMM35B and XMM38A.
- **The detections give a hint too.** Three of the four links (not -15) include an ultraviolet detection that is brighter than every detection at longer wavelengths. Objects that shine by sunlight should be more than a magnitude fainter in the ultraviolet.

So no object of about the listed brightness follows these orbits. The likeliest explanation is that unrelated detections were joined by chance.

## Caveats

- This does not show that every detection is false. A real object with a different orbit, or one much fainter than listed, is not excluded. The orbits of R-m2_10-13, R-m2_10-20 and R-m2_10-21 rest partly on the ultraviolet detections: if those are false and the others real, the object could be outside the area we searched.
- The entry marks two of the four as unsure and two as not tested on other nights. The result says nothing about the 129 candidates that were seen again, and four cases do not give a false-link rate.
- One known object, 2015 TP362, crosses the area searched for R-m2_10-13. It was more than a degree away on the dates of the Rubin detections.
- We planted objects in Roman's source lists, not in the images. At magnitude 24 these images show objects clearly; the two known ones have no gap.
- We made this test after our own search was finished, without rules written in advance.

Sources: detections and predictions from [@huangzesen's public dataset](https://huggingface.co/datasets/huangzs/decam-tno-candidates) (version of 4 December 2026); position of 2015 TP362 from JPL Horizons; Roman images of program 1400.
