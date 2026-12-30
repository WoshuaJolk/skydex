---
id: j1805-108-minute-eclipse
name: A white dwarf candidate with possible eclipses every 108.58 minutes
short_description: Gaia saw J1805+1239 fade twice. At the same phase, ZTF missed it on 80 visits from 2018 to 2025.
claim: I link two dips in Gaia DR4 4495636311329739648 to a recurring gap in ZTF detections at a trial period of 108.58 minutes.
claim_type: link
kind: Possible eclipses of a white dwarf
uat:
- Eclipsing binary stars
- Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-29'
coords:
  ra_deg: 271.464471
  dec_deg: 12.653932
identifiers:
- Gaia DR4 4495636311329739648
- Gaia DR3 4495636311329739648
- WDJ180551.47+123914.40
summary_rows:
- label: Photometric cycle
  value: 108.58 min
  dim: Weighted Gaia G and unweighted ZTF r agree
- label: Gaia fades
  value: 0.875 and 0.891 mag
  dim: 23.75 days apart, consistent with 315 cycles
- label: ZTF detections
  value: 0 of 80
  dim: 777 of 1,201 outside the seven-minute window
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j1805-108-minute-eclipse/evidence.webp
  figure_caption: Two Gaia visits show falling light over 34 seconds. Below, the pale bars count ZTF visits with a nearby star detected. The dark bars count visits that also record J1805+1239.
reproduce:
  command: python3 findings/code/j1805-108-minute-eclipse/verify.py
  files:
  - path: findings/code/j1805-108-minute-eclipse/verify.py
    label: Recompute timing tests and optionally draw the figure with --plot
  - path: findings/code/j1805-108-minute-eclipse/README.md
    label: Data provenance and analysis choices
  - path: findings/code/j1805-108-minute-eclipse/photometry.csv
    label: Gaia and ZTF relative magnitudes
  - path: findings/code/j1805-108-minute-eclipse/ingress.csv
    label: Individual Gaia detector measurements during the dips
  - path: findings/code/j1805-108-minute-eclipse/epochs.csv
    label: Target and comparison-star detection times in ZTF field 537
  data_inputs: Gaia DR4 epoch photometry and detector fluxes, ZTF DR24 via SNAD
credit:
  observed_by: ESA Gaia / DPAC and the Zwicky Transient Facility
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: ESA Gaia / DPAC and the Zwicky Transient Facility
  release: Gaia DR4 epoch photometry and detector fluxes, ZTF DR24 via SNAD
  usage_rules: Derived measurements from public survey products. Archive links and acknowledgments accompany the code.
known_check:
  date: '2026-12-29'
  sources:
  - Gentile Fusillo et al. (2021) and Gaia DR3 via VizieR
  - AAVSO VSX via VizieR within 5 arcsec
  - Skydex repository and pull requests by Gaia ID and WDJ name stem
  - Web searches by Gaia ID and coordinate name
  - NED, ALeRCE and the SkyDex checker VSX query within 20 arcsec for VSX
  result: NED lists GALEXASC J180551.45+123913.8 at 0.4 arcsec. Gaia DR3 measures proper motion of +5.55 and −13.75 mas/yr. No ALeRCE alert object was returned within 15 arcsec. No VSX match within 20 arcsec. Gaia DR4 spurious_signal tabulates a peak at 13.26192 cycles per day, close to this trial period. That entry supplies a frequency, without identifying an eclipse. The white dwarf candidate is catalogued. I found no previous report of this eclipse timing in the sources checked. SIMBAD, OpenAlex and some Gaia archive queries were incomplete. This report links archival measurements without claiming priority.
reported_to: not yet
---

## Plain-language summary

Every 108.58 minutes, J1805+1239 appears to fade enough to drop out of the ZTF catalog. Gaia caught the light falling twice, almost exactly 315 cycles apart. A companion passing in front of a white dwarf could explain both observations.

## Introduction

[Gentile Fusillo et al. (2021)](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/508/3877) list WDJ180551.47+123914.40 as a white dwarf candidate with a probability of 0.886. At G = 20.48, the star is faint enough that a deep eclipse might leave a gap in a ground-based light curve.

## Methods

I searched 71 Gaia G measurements and 509 ZTF r detections independently. I then folded ZTF field 537 at the Gaia period, using the first Gaia dip as the time reference. I counted a visit whenever at least one comparison star in the same field and filter had a valid measurement.

## Results

The two Gaia visits were 23.75 days apart. Both show declines over about 34 seconds. The weighted Gaia G and unweighted ZTF r searches give 108.58176 minutes. I kept the full Gaia fit for folding. The last digits specify the calculation. Weighting the ZTF detections by their errors instead favours a peak near one day.

With both deep points removed, the 69 remaining Gaia visits still give a peak near 108.58 minutes. Its significance depends strongly on the noise model. I do not count it as an independent detection.

As a separate check, dividing the interval between the dips by 314, 315 or 316 gives the following results for the first seven minutes after the reference time. With 314 cycles ZTF detects the target on 50 of 81 visits. With 315 it detects the target on none of 79, and with 316 it does so on 61 of 83. The table uses the full Gaia fit, which places one additional visit inside the window.

| ZTF filter | First seven minutes from the reference phase | Rest of the cycle |
|---|---:|---:|
| g | 0 of 31 | 298 of 387 |
| r | 0 of 49 | 479 of 814 |

The gap occurs in every year from 2018 through 2025, in both odd and even cycles. Requiring two comparison stars still leaves 60 visits with no target detection. I chose the seven-minute window after inspecting the data. Searching the entire folded cycle, the longest uninterrupted run of missing detections spans 93 opportunities. In 10,000 trials that shifted each observing day by a random phase, the longest run was 17.

## Discussion

The gap favours the 315-cycle interpretation among the three tested. The randomization tests the chosen period and does not include selection across the survey. The first Gaia dip marks a time during fading. We have no direct timing of mid-eclipse or egress. The repeated gap supports a short eclipse. Its duration and depth remain open because ZTF can omit faint or flagged measurements. Measuring the flux at the same position in the original ZTF images, including visits with no catalog detection, would test whether the star dims below the survey limit.

## Corrections

2026-12-30. Added the Gaia frequency record, the baseline between dips and adjacent cycle counts. Clarified the effect of weighting and the limits of the missing detections. The fold and original counts are unchanged.
