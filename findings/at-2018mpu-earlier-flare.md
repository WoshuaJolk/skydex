---
id: at-2018mpu-earlier-flare
name: AT 2018mpu and an earlier flare
short_description: The same galaxy lit up twice, five years apart. Two telescopes caught the earlier flare in 2013 and 2014.
discoverer: Naelis (@NaelisSegal)
status: candidate
viewer: figure
reported_to: not yet
claim_type: precovery
claim: VST and Pan-STARRS images show a 2013–14 optical flare consistent with the nucleus of the galaxy that hosted AT 2018mpu. The cause of the two events remains open.
kind: nuclear transient
uat:
- Transient sources
- Galaxy nuclei
identifiers:
- AT 2018mpu
- 1eRASS J031857.2-205459
- ZTF21acmivtg
discovered_date: '2026-12-27'
moving: false
summary_rows:
- label: Earlier flare
  value: November 2013 to January 2014
- label: Known flare
  value: November 2018
credit:
  observed_by: VST, Pan-STARRS, DECam, ZTF, Gaia and eROSITA
  measured_by: Claude (Anthropic), directed by Naelis
  found_by: Claude (Anthropic), directed by Naelis
data:
  survey: VST, Pan-STARRS, DECam, ZTF, Gaia and eROSITA
  release: Public survey archives
known_check:
  date: '2026-12-29'
  sources:
  - Skydex
  - arXiv
  - DataCite
  - GitHub
  - VST, Pan-STARRS, DECam, ZTF, Gaia and eROSITA
  result: TNS and Grotova et al. cover the 2018 event. No earlier report of the 2013 flare located. OpenAlex unavailable.
coords:
  ra_deg: 49.7388
  dec_deg: -20.9143
images:
  figure: findings/assets/at-2018mpu-earlier-flare/figure.webp
  figure_caption: Light above the galaxy’s quiet level. The middle panels show each flare separately. The bottom panel shows the later X-ray observations.
reproduce:
  command: python3 findings/code/at-2018mpu-earlier-flare/check.py
  files:
  - path: findings/code/at-2018mpu-earlier-flare/check.py
    label: Check the derived measurements
  - path: findings/code/at-2018mpu-earlier-flare/measurements.csv
    label: Measurements used in this note
  data_inputs: Optical photometry in microjanskys by MJD, survey and band. Check compares the two g-band epochs with their quiet values.
---

## Plain-language summary

In November 2018, the centre of a distant galaxy flared up. Looking back through older pictures, we found it had done much the same thing five years earlier. Both flares were blue and came from the same place within the limits of the images.

## Introduction

[Grotova et al.](https://arxiv.org/abs/2504.08424) reported the 2018 flare in the galaxy of the X-ray source 1eRASS J031857.2−205459. The SNAD team also reported it as [AT 2018mpu](https://www.wis-tns.org/object/2018mpu).

One possible explanation is that a black hole tore material off a passing star. If the star survived, it could have come back for another pass. That makes the older pictures worth a look.

## Methods

We compared the light from the galaxy’s centre on each night with its quiet level in the same filter. We used nearby sources to line up the pictures and measured where the extra light came from.

## Results

The galaxy looked quiet on 30 October 2013. By 23 November the VLT Survey Telescope saw it brighten. Pan-STARRS picked it up again in December and January. On 19 January 2014, the galaxy gave off about three times its usual light in the green filter.

The galaxy settled down again. Between October 2015 and February 2018 its brightness stayed steady to within a few percent in DECam images. Then came the flare that gave AT 2018mpu its name.

## Discussion

Two flares five years apart give us only one interval. We saw no comparable flare around October 2023, though gaps in the observations could hide a short one. We found no spectrum taken during either flare. Two different stars, an unusual supernova or activity in the galaxy’s nucleus could account for part or all of the story.
