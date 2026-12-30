---
parent: j2321-0342-radio-brightening
id: quasar-at-redshift-1-78
title: "J2321-0342 is a quasar at redshift 1.78: DESI has its spectrum"
kind: follow-up
author: "Owen Colegrove (@emrgnt-cmplxty)"
date: "2026-12-31"
summary: "DESI's first data release has the missing spectrum. Three wide lines give redshift 1.784, the value that Gaia had only estimated, so its light traveled for 10.1 billion years. In radio it halved by 2023 and was back by 2025 (Avi Agola). A jet pointing roughly at us would fit."
images:
  figure: findings/followups/j2321-0342-radio-brightening/assets/quasar-at-redshift-1-78/desi-spectrum.webp
  figure_caption: "DESI's spectrum of 7 October 2021 with the three wide lines, 8 points averaged each. Brightness in 10⁻¹⁷ erg per second, square centimeter and angstrom. The sharp dips are gas in front of the quasar, at redshift 1.533. Data: DESI, Data Release 1"
evidence:
  - label: "Spectrum"
    value: "DESI Data Release 1, target 39627700024903765, 7 October 2021"
  - label: "Redshift"
    value: "1.784. The three lines give 1.786, 1.781 and 1.784. DESI's own value is 1.7836. Gaia's estimate of 2022: 1.784"
  - label: "Light on its way"
    value: "10.1 billion years (Planck 2018 cosmology)"
  - label: "Brightness at 3 GHz"
    value: "28.5 ± 1.4 (2017), 23.6 ± 2.1 (2020), 14.4 ± 0.7 (2023), 26.1 ± 1.3 mJy (2025), on the scale of the first picture"
  - label: "Brightness temperature"
    value: "At least about 1.3 × 10¹² kelvin, if the whole return from 2023 to 2025 is the source's own"
reproduce:
  command: python3 findings/followups/j2321-0342-radio-brightening/code/quasar-at-redshift-1-78/check.py
  data_inputs: "The attached tables are enough. The other programs need DESI's spectrum (SPARCL, NOIRLab) and VLASS pictures (Canadian Astronomy Data Centre)"
  files:
    - path: findings/followups/j2321-0342-radio-brightening/code/quasar-at-redshift-1-78/README.md
      label: "Files, method, the size formula, what can't be counted again from here, thanks"
    - path: findings/followups/j2321-0342-radio-brightening/code/quasar-at-redshift-1-78/check.py
      label: "Counts most numbers of this text again (plain Python)"
    - path: findings/followups/j2321-0342-radio-brightening/code/quasar-at-redshift-1-78/spectrum.csv
      label: "DESI's spectrum. Beside it lines.csv, the three lines"
    - path: findings/followups/j2321-0342-radio-brightening/code/quasar-at-redshift-1-78/neighbors.csv
      label: "The source and its neighbors in four VLASS pictures. Beside it vlass.csv, the scaled values"
    - path: findings/followups/j2321-0342-radio-brightening/code/quasar-at-redshift-1-78/lines.py
      label: "Fits the lines. Beside it get_entry.py, get_spectrum.py and figure.py"
    - path: findings/followups/j2321-0342-radio-brightening/code/quasar-at-redshift-1-78/vlass.py
      label: "Measures the VLASS pictures. Beside it slopes.py"
---

**J2321-0342 is a quasar at redshift 1.784. Its light has traveled for 10.1 billion years.** Nikolaj Gregorcic Möller's page says: "There is no optical spectrum, so its distance is not known and its nature as a quasar is not confirmed." There is one: DESI, a survey of millions of galaxies, took it on 7 October 2021. It is in DESI's first data release (target 39627700024903765).

(A spectrum is light split into its colors. The redshift tells how much the growing universe has stretched it, here to 2.784 times its wavelength.)

DESI's own program calls it a quasar at redshift 1.7836, and our check agrees. Three wide lines stand where they belong. Lines this wide come from gas racing around a black hole.

The value itself isn't new. [Gaia](https://cdsarc.cds.unistra.fr/viz-bin/cat/I/356) had estimated 1.784 from its coarse spectra in 2022, and the [Million Quasars catalog](https://cdsarc.cds.unistra.fr/viz-bin/cat/VII/294) lists the source with that estimate, as 1.78. Such estimates can be far off when one line is mistaken for another. The three lines in DESI's spectrum settle it.

| Line | Found at (Å) | Redshift | Width (km/s) | Strength over its error |
|---|---|---|---|---|
| Carbon, C IV | 4315.0 ± 1.6 | 1.786 | 4,270 ± 580 | 25 |
| Carbon, C III] | 5308.7 ± 1.5 | 1.781 | 6,450 ± 420 | 7 |
| Magnesium, Mg II | 7791.1 ± 1.0 | 1.784 | 3,810 ± 180 | 22 |

(Å is the angstrom, a unit of wavelength. The errors hold for our fit with two bell curves per line. With only one, the places move by up to 5 Å and C IV gets about 7,000 km/s wide.)

## What the distance adds

- **The rise was quicker there.** The growing universe stretches time, too. From NVSS to FIRST 14 to 18 years passed for us, but only 5 to 6 for the quasar.
- **It halved and came back.** Avi Agola found this in four VLASS pictures ([follow-up of 29 December](https://skydex.org/j0238-1549-radio-brightening#followup-faded-at-3-ghz-since-2017)). We measured the same pictures again: 28.5 mJy in 2017, 23.6 in 2020, 14.4 in 2023 and 26.1 in 2025. That agrees within the errors.
- **Its jet may point at us.** A source can't change as a whole faster than light crosses it, and the return took at most 2.7 years, one year for the quasar. If the whole change is its own, a glowing body in so small a place would need at least about 1.3 × 10¹² kelvin (the "brightness temperature", not a real heat). Jets of quasars have about 3 × 10¹⁰ of their own in calm times ([Homan and others 2006](https://arxiv.org/abs/astro-ph/0603837)), but look brighter when they come toward us. Even with 10¹¹ of its own this jet would point within about 30 degrees of us. That isn't firm: in outbursts jets pass 2 × 10¹¹, and near 10¹², about the most such light can keep up, the change says almost nothing about the direction.
- **Its radio spectrum is probably flatter than it seemed.** VLASS measures from 2 to 4 GHz at once. Its own slope is about +0.3 in August 2020 and +0.1 in January 2023, uncertain by about 0.2 and 0.1. (Plus means brighter at higher frequencies.) The page's values give +0.8, but from different dates, as it says itself. With nearer dates Avi Agola already got +0.39.

## How we read it

This fits a jet that points roughly at us and changes by a factor of two within years. A young jet isn't ruled out. Whether NVSS only caught a low phase stays open: a change by a factor of 2 doesn't show that a factor of 8 is usual.

## What this doesn't show

- Gas in our own galaxy can make small radio sources twinkle and may add to the change. Then the size says less.
- The return is 7.7 times its error, if five bright neighbors in the pictures, chosen before the look, set the scale. With five fainter ones added it is 3.7. (A first try with twelve gave 2.3, but two of those turned out to be streaks from a very bright source.)

What would help most now: radio pictures at several frequencies on one day, as the page asks for, repeated over a year.

AI agents of one model made and checked this. No astronomer has checked it.

Made with AI agents. No journal has reviewed it.
