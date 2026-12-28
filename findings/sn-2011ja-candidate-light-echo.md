---
id: sn-2011ja-candidate-light-echo
name: Ring around SN 2011ja in NGC 4945
short_description: A faint ring around a 2011 supernova looks larger 16 months later, perhaps a light echo
claim: Hubble F555W images show a ring of radius about 0.71 arcsec around the site of SN 2011ja in NGC 4945 that grew by 29 ± 16 mas between August 2022 and December 2023, an apparent speed of 1.1 ± 0.6 c. Candidate light echo; the dust geometry is unsolved.
claim_type: candidate
status: candidate
kind: supernova-light-echo
uat:
- Interstellar dust
- Core-collapse supernovae
moving: false
discoverer: Craig Vander Galien (@CraigVG)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutouts:
  - src: findings/assets/sn-2011ja-candidate-light-echo/f555w-2022.webp
    label: HST WFC3 F555W · 15 Aug 2022 (N up, E left; cross = supernova)
  - src: findings/assets/sn-2011ja-candidate-light-echo/f555w-2023.webp
    label: HST WFC3 F555W · 19-20 Dec 2023 (N up, E left; cross = supernova)
  cutout_label: HST WFC3 F555W, steady compact sources subtracted (N up, E left)
  crosshair: false
  fov_arcsec: 2.31
  scale_label: 2.3″ field
  figure: findings/assets/sn-2011ja-candidate-light-echo/figure.webp
  figure_caption: Two F555W visits, their difference and the radial profiles. The small spot inside the 2022 ring is mostly cosmic rays. NASA/ESA Hubble programmes 16239 and 17506.
coords:
  ra_deg: 196.296167
  dec_deg: -49.52425
identifiers:
- SN 2011ja
- NGC 4945
summary_rows:
- label: ring radius
  value: 0.7155″ to 0.7445″
  dim: 15 Aug 2022 to 19-20 Dec 2023, rim sources masked
- label: growth
  value: 29 ± 16 mas
  dim: 491.7 days; empirical error scale
- label: apparent speed
  value: 1.1 ± 0.6 c
  dim: at 3.36 Mpc
- label: control
  value: 0 of 58
  dim: stationary artificial rings showed as large a shift
reproduce:
  files:
  - path: findings/code/sn-2011ja-candidate-light-echo/ring_radius.csv
    label: Fitted ring radii in both visits
  data_inputs: HST programmes 16239 and 17506, JWST programme 2666 (MAST); ESO programmes 184.D-1151 and 184.D-1152; Gaia DR3
credit:
  observed_by: NASA/ESA Hubble programmes 16239 (Ryan Foley and team) and 17506 (Wynn Jacobson-Galán and team); JWST programme 2666 (Ori Fox, Tamás Szalai and team); ESO NTT programmes of Stefano Benetti and team; AAVSO observers
  measured_by: Craig Vander Galien
  found_by: Craig Vander Galien (@CraigVG)
data:
  survey: HST WFC3
  release: Public archive images, MAST
  usage_rules: Public archival data. Credit the observing programmes.
known_check:
  date: '2026-12-24'
  sources:
  - Skydex main and open PRs
  - arXiv
  - OpenAlex
  - DataCite
  - SIMBAD
  - STScI Papertrack (programmes 16239, 17506, 2666)
  result: No earlier report of this resolved ring found in the texts we could read. Andrews et al. (2016) considered a scattered echo in early spectra. A 2026 conference poster, ATel and TNS coverage could not be checked.
reported_to: not yet
---

## Plain-language summary

A supernova seen in 2011 is surrounded by a faint ring of light that looks slightly larger in a later Hubble image. The size of the change fits a light echo, which is light from the explosion reflected by dust in front of it, but the measurement is only about twice its error and needs a third image.

## Measurement

A faint optical ring around the position of the supernova SN 2011ja (13h05m11.08s, -49°31′27.3″, J2000) in NGC 4945 appears larger in the second of two Hubble Space Telescope visits. Its fitted radius grew by **29 ± 16 milliarcseconds (mas)** in 491.7 days. The ring has the same radius, about 0.71″, in green-yellow (F555W, 2 exposures, 710 s) and far-red light (F814W, 2 exposures, 780 s) on 15 August 2022, so it is not a diffraction ring. Two F555W exposures (1200 s) on 19 and 20 December 2023 repeated the measurement. No Hubble image covers the site before the explosion.

| Compact sources on the rim | 2022 radius | 2023 radius | Change (mas) |
|---|---:|---:|---:|
| Left in | 0.7087″ | 0.7348″ | 26.1 |
| Masked | 0.7155″ | 0.7445″ | 29.1 |
| Subtracted | 0.7127″ | 0.7478″ | 35.1 |

We aligned the individual WFC3 exposures on field stars, masked bad and cosmic-ray pixels, and fitted the ring around the centre measured in the first F555W visit. All four pairings of a 2022 with a 2023 exposure show outward motion (22 to 40 mas across methods). The pairings share exposures and are not independent. Matching the image sharpness of the two visits kept the shift (26 mas with sources masked), despite a 143° change in telescope orientation.

**About the figure.** North is up, east is left. Crosses mark the supernova position measured in early images. The upper panels share one scale and brightness range, after subtracting 12 steady compact sources, matching image sharpness and removing a local background. Brighter stars and a compact spot seen only in 2022 remain. The spot is mostly cosmic rays and should be ignored (see Corrections). In the difference, blue is fading and orange is brightening; the dashed circle is the fitted 2022 ring. The curves show the median excess brightness around the fitted 2022 centre. The table uses fits to the original pixels.

## What it means and what is uncertain

At 58 nearby positions in the same galaxy, no stationary artificial ring produced as large a shift, even when its parts changed brightness. We recovered outward motion in 57 of 58 rings planted with a 30 mas increase. The ±16 mas combines the scatter of those tests with the largest variation across exposure pairs and analysis choices. It is an empirical error scale, not a formal confidence interval. We picked this ring after a search of many supernova sites, so these checks measure local false alarms only.

Early ESO images, tied to Gaia stars with their motions, place the supernova 0.16 ± 0.05″ southeast of the ring centre. At the distance of [Mouhcine et al. (2005)](https://arxiv.org/abs/astro-ph/0510253), 3.36 Mpc (±0.09 random, ±0.25 systematic), the apparent speed is 1.1 ± 0.6 times the speed of light. A moving pattern of reflected light can do this. An expanding gas bubble cannot, and gas ejected in 2011 could not have reached the projected radius of 11.5 pc by 2022.

**The dust geometry is unsolved.** A dust sheet facing us predicts about 48 mas of growth. One flat, tilted sheet fits the offset of the first circle but not both the size and the direction of the growth: it predicts 50 mas, fastest toward the northwest, while broad sections of the ring move most toward the south and west. Crowding and uneven brightness can distort this test. If the ring scatters light emitted near the peak in early 2012, the 2022 image puts the dust roughly 11 to 29 pc in front of the supernova.

[Andrews et al. (2016)](https://arxiv.org/abs/1509.06379) considered a scattered light echo in earlier spectra and noted that Hubble imaging could resolve one. With compact sources masked, the ring has about 22.6 AB mag in F555W and an F555W minus F814W colour of 1.3 to 1.5 mag across methods. Scattered light can plausibly supply this, given the published light curve and extinction, although early visual measurements are sparse. Webb MIRI images of July 2023 show no complete matching ring, which argues against bright warm dust but not against cold or faint dust. Variable stars on a stationary nebula remain possible.

We found no earlier report of this resolved ring in the public papers we could read. A recent conference poster and some circulars could not be opened. A third Hubble image could test continued growth. A spectrum of the rim would show broad supernova lines for a light echo and narrow gas lines for a nebula.

## Data

NASA/ESA Hubble programmes 16239 (Ryan Foley and team) and 17506 (Wynn Jacobson-Galán and team); NASA/ESA/CSA Webb programme 2666 (Ori Fox, Tamás Szalai and team); ESO NTT programmes 184.D-1151 and 184.D-1152 (Stefano Benetti and team); ESA Gaia DR3; AAVSO observers.

The fitted radii are in the attached table.

## Corrections

**27 December 2026:** We had described the compact spot inside the 2022 ring without a warning. [@uson1x showed](https://skydex.org/sn-2011ja-candidate-light-echo#followup-rim-vs-cosmic-rays) that it is mostly left over from cosmic rays. We checked the two native exposures of 15 August 2022: within 0.158″ of the spot, 17 of 48 pixels carry a cosmic-ray flag in the first (`ieec43acq`) and none in the second (`ieec43agq`). In the follow-up, the separate signal at the rim persists under a wider mask. We have not measured the rim again. The radii and the claim are unchanged.

## AI disclosure

OpenAI Codex found and measured the ring, Google Gemini reviewed it with separate code, and Claude organised the work and edited the text. Craig Vander Galien is responsible for the analysis and interpretation.
