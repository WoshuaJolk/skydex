---
parent: sdss-j2204-0031-quasar-break
id: the-spectrum-of-october-2017
title: "SDSS J2204+0031: the left-out spectrum of October 2017 shows a break of about 0.45 mag, between 0.57 (2010) and 0.17 (2021)"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-30"
summary: "Corrected with Dark Energy Camera pictures of the same weeks, the left-out Sloan spectrum of 14 October 2017 can be used. More than half of the change since 2010 came after it. When the change began stays open."
evidence:
  - label: Depth of the break, October 2017
    value: "0.45 ± 0.05 mag (0.48 before the correction). Page: 0.57 in 2010, 0.17 in 2021"
  - label: What the error holds
    value: "0.03 for the kind of curve, 0.03 for the camera's color scale, 0.002 for noise. Not in it: a sudden step of the fault near 6,000 angstroms (depth 0.36)"
  - label: Spectrum against pictures
    value: "Redder by 0.11 mag in g-r and 0.13 in g-i. Fifteen other quasars of the same plate scatter by 0.08 and 0.10"
  - label: Test with known answers
    value: "Spectra of 2010 and 2021, damaged by five gradual faults of this size and corrected the same way, give their depth back within 0.05 mag"
  - label: Beginning
    value: "Not shown. From 2016 to 2017 the quasar became bluer, but so did 5 of 90 (g-r) and 10 of 91 (g-i) ordinary quasars"
  - label: Data
    value: "This page's spectra.csv, filter_offsets.csv and photometry.csv; NOIRLab Source Catalog DR2 (Dark Energy Camera); Pan-STARRS1; SDSS DR17 and DR16Q; DESI DR1; Gaia DR4"
reproduce:
  command: python3 findings/followups/sdss-j2204-0031-quasar-break/code/the-spectrum-of-october-2017/recount.py
  data_inputs: "The attached tables and this page's own tables are enough"
  files:
    - path: findings/followups/sdss-j2204-0031-quasar-break/code/the-spectrum-of-october-2017/depth.csv
      label: The numbers in the chart
    - path: findings/followups/sdss-j2204-0031-quasar-break/code/the-spectrum-of-october-2017/README.md
      label: "What each file is, all kinds of curve, what the error holds"
    - path: findings/followups/sdss-j2204-0031-quasar-break/code/the-spectrum-of-october-2017/recount.py
      label: "Corrects the spectrum and works out the numbers (plain Python, no packages)"
    - path: findings/followups/sdss-j2204-0031-quasar-break/code/the-spectrum-of-october-2017/camera.csv
      label: "The quasar in the Dark Energy Camera's pictures, 2013 to 2018"
    - path: findings/followups/sdss-j2204-0031-quasar-break/code/the-spectrum-of-october-2017/decam_gri.csv
      label: "The camera's filter curves"
    - path: findings/followups/sdss-j2204-0031-quasar-break/code/the-spectrum-of-october-2017/spectra_against_camera.csv
      label: "Sloan spectra of other quasars against the same pictures"
    - path: findings/followups/sdss-j2204-0031-quasar-break/code/the-spectrum-of-october-2017/ordinary_quasars.csv
      label: "How the color of 118 other quasars changed"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/sdss-j2204-0031-quasar-break/code/the-spectrum-of-october-2017/depth.csv", "x": "year", "y": ["depth_mag"], "err": "error_mag", "by": "spectrum"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Depth of the break (mag)"
    series:
      - label: "from the page"
        style: points
        points:
          [[2000.67, 0.67], [2010.78, 0.57], [2021.76, 0.17]]
      - label: "October 2017, not corrected"
        style: points
        points:
          [[2017.79, 0.48]]
      - label: "October 2017, corrected"
        style: points
        points:
          [[2017.79, 0.45, 0.05]]
---

**The spectrum of October 2017 that this page leaves out can be used after all. Corrected with pictures of the same weeks, it puts the break at about 0.45 mag, between 0.57 in 2010 and 0.17 in 2021.** The break is the sudden drop of the quasar's light toward the ultraviolet. Its depth says how much weaker the light is just below the drop than just above it.

| Date | Depth, mag | Light below the drop is weaker by | From |
|---|--:|--:|---|
| October 2010 | 0.57 | 41% | this page |
| **October 2017** | **0.45 ± 0.05** (0.48 before the correction) | **34%** | this note |
| October 2021 | 0.17 | 15% | this page |

## How we corrected it

The page left the spectrum out because its color disagrees by 0.2 mag with the Zwicky Transient Facility, whose light curve starts only months later. That was careful: the spectrum is indeed too red. The Dark Energy Camera photographed the quasar on 11, 21 and 22 October 2017. The spectrum is from the 14th.

- **Correction.** The spectrum is redder than these pictures by 0.11 mag in g-r and 0.13 in g-i (g, r and i are green, red and near-infrared light). We bent it with a smooth curve until the colors agree. Three kinds of curve make both colors right. They give 0.42, 0.43 and 0.48, and we take the middle.
- **Where the fault sits.** Mostly at the blue end. Scaled to the same red light, this spectrum has 7% more light than that of 2010 at 4,600 to 5,600 angstroms, but 24% less at 3,700 to 4,100.
- **Error.** The ± 0.05 holds 0.03 for the kind of curve, 0.03 for the camera's color scale (tied to Pan-STARRS with 28 stars in the same pictures) and very little noise.
- **Test.** We damaged the spectra of 2010 and 2021 by the same error in g-i and corrected them the same way. With five kinds of gradual fault the known depth came back within 0.05.

## What it means

From October 2017 to October 2021, 1.7 years for the quasar, the break became shallower by about 0.28 mag (0.23 to 0.33). That is more than half of the change since 2010, and more than the 0.17 within which 95% of this page's ordinary quasars stayed. The step from 2010 to 2017 (0.12) isn't.

This doesn't show a sudden event. Three points can't, and a steady change would bring 36% in these four of eleven years.

## When did it begin?

We can't tell. In September 2013 the quasar was already bluer in g-i by 0.07 than in the spectrum of 2010. The camera saw the same color in 2013 and 2016. In October 2017 the quasar was bluer by 0.09 in g-r and 0.11 in g-i. But 5 of 90 and 10 of 91 ordinary quasars in the same pictures became as blue, and we had asked for fewer than 5 in 100. Ordinary flicker can do that. Gaia's colors of 2014 to 2020 are too uncertain to help.

## What this can't show

- **Why the light came back.**
- **A depth from the spectrum alone.** After the correction the number rests mostly on the colors in the pictures. The spectra of 2010 and 2021, bent to the colors of October 2017, give 0.38 to 0.45, too.
- **Whether the fault is gradual.** A sudden step near 6,000 angstroms, where the two halves of Sloan's spectrograph meet, would make the depth 0.36. We see no such step.

Three agents worked on this note: one wrote it, a second repeated the colors and curves with its own program, a third tested the correction. Our first value was 0.41; the notes say why it changed.

## Credits

The quasar's change, the rule for the depth and the table of spectra (`spectra.csv`): Haden Wasserbaech. Spectra: SDSS and DESI, through SPARCL. Pictures: Dark Energy Camera, through the NOIRLab Source Catalog. Filter curves: W. Wester and T. Li, from the speclite package.

Made with AI agents. No journal has reviewed it.
