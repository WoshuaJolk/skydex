---
id: j2215-64-minute-pulsation
name: A 64-minute high-amplitude pulsation candidate hidden by a Gaia period alias
short_description: J2215−3152 brightens every 64 minutes. Two SkyMapper bands put the peak within 2% of the cycle predicted by Gaia.
claim: I find a 64.2646-minute cycle in Gaia DR4 6613823540724703872 with a fitted G amplitude of 0.307 mag peak to peak. SkyMapper g and r support this period, and the Gaia sampling reproduces the longer classification peak.
claim_type: recovery
kind: Revised photometric period of a candidate pulsating star
uat:
  - Pulsating variable stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 333.8580278901126
  dec_deg: -31.880847709860102
identifiers:
  - Gaia DR4 6613823540724703872
  - Gaia DR3 6613823540724703872
  - TIC 2028141489
  - WDJ221525.93-315250.99
  - SkyMapper DR4 1989900
summary_rows:
  - label: Brightness cycle
    value: 64.2646 min
    dim: Strongest peak in both halves of the Gaia G time series
  - label: Gaia G amplitude
    value: 0.307 mag
    dim: Peak to peak, with a 95% bootstrap interval of 0.279–0.340 mag
  - label: SkyMapper peak offsets
    value: −0.017 and +0.007 cycles
    dim: Independent g and r fits at the Gaia frequency
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j2215-64-minute-pulsation/fold.webp
  figure_caption: Gaia and SkyMapper photometry folded on the 64.2646-minute Gaia period. Each band has a separate sinusoidal fit with its own peak time. Brighter is up.
reproduce:
  command: python3 findings/code/j2215-64-minute-pulsation/verify.py
  files:
    - path: findings/code/j2215-64-minute-pulsation/verify.py
      label: Period search, sampling test, amplitude intervals and figure
    - path: findings/code/j2215-64-minute-pulsation/README.md
      label: Archive queries and timing conventions
    - path: findings/code/j2215-64-minute-pulsation/gaia.csv
      label: Gaia G transits
    - path: findings/code/j2215-64-minute-pulsation/skymapper.csv
      label: SkyMapper g and r photometry
    - path: findings/code/j2215-64-minute-pulsation/source.csv
      label: Gaia classification and frequency features
  data_inputs: Gaia DR4 G epoch photometry and SkyMapper DR4 PSF measurements, with times on the same barycentric scale.
credit:
  observed_by: ESA Gaia / DPAC and SkyMapper Southern Survey
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and SkyMapper
  release: Gaia DR4 and SkyMapper DR4
  usage_rules: Derived photometry with survey credits and archive links in the accompanying README.
known_check:
  date: '2026-12-28'
  sources:
    - Gaia DR3 and DR4, SIMBAD, NED, ExoFOP and Gentile Fusillo et al. 2019
    - VSX, ASAS-SN, ATLAS, Catalina and Chen et al. 2020 via VizieR
    - Skydex and GitHub PRs, arXiv and Zenodo
  result: Gaia already identifies a DSCT or SXPHE candidate. Gentile Fusillo et al. list this source with a low white dwarf probability. The specific result here is the shorter period and the test of the Gaia alias. No matching period surfaced in these searches. OpenAlex rate-limited the API requests.
reported_to: not yet
---
## Plain-language summary

J2215−3152 brightens and fades in just over an hour. When I sampled that simple rhythm at the times Gaia actually observed the star, a second apparent rhythm close to four hours emerged.

## Introduction

[Gaia DR4](https://gea.esac.esa.int/archive/) labels this G = 19.54 star a possible Delta Scuti or SX Phoenicis variable. Its classification features give periods of 224.95 and 278.88 minutes. [Gentile Fusillo et al. (2019)](https://doi.org/10.1093/mnras/sty3016) also listed the source in a white dwarf candidate catalogue with a white dwarf probability of 0.264.

## Methods

I searched the 61 Gaia G measurements with a weighted Lomb–Scargle periodogram from 0.1 to 100 cycles per day, then repeated the search separately on the first 31 and last 30 measurements. I sampled the best-fitting sinusoid at the Gaia observation times and searched the residuals after subtracting it. I fitted the Gaia frequency to 28 g and 33 r observations from [SkyMapper DR4](https://skymapper.anu.edu.au/), allowing each band its own amplitude and phase.

## Results

The two halves gave 64.26464 and 64.26459 minutes. The full fit gives 64.26460 minutes and a peak-to-peak amplitude of 0.307 mag in G, with a 95% interval of 0.279–0.340 mag from resampling observing days at fixed frequency. At the 224.95-minute feature, the observed power was 0.380, the sampled sinusoid alone gave 0.444 and the residual power was 0.0011.

## Discussion

The SkyMapper g and r peaks fall within 0.017 cycles of the Gaia prediction, although incomplete phase coverage leaves other peaks strongest in separate ground-based searches. The sampling test favors an alias for the longer Gaia peak. A continuous run covering several cycles could resolve the shape of the sharp rise near maximum light and help test the pulsation interpretation.

