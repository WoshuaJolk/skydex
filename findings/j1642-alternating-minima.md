---
id: j1642-alternating-minima
name: A 36.52-minute cycle with possible alternating minima in J1642-4247
short_description: Gaia sees a 0.22 mag swing every 36.52 minutes. The dips may differ in depth on odd and even cycles.
claim: I measure a 36.51754-minute photometric period in Gaia DR4 5967770887866744448. Both halves of the G series recover it independently. A difference near odd- and even-cycle minima motivates testing a 73.035-minute cycle.
claim_type: recovery
kind: New photometric period in a known variable and a test for alternating minima
uat:
  - Variable stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 250.6306327916206
  dec_deg: -42.797717667915954
identifiers:
  - Gaia DR4 5967770887866744448
  - Gaia DR3 5967770887866744448
  - TIC 1339420683
  - SkyMapper DR4 123244373
summary_rows:
  - label: Photometric period
    value: 36.51754 minutes
    dim: Strongest peak in both halves of the Gaia G series
  - label: Peak-to-peak amplitude
    value: 0.220 mag
    dim: Sinusoidal fit to 58 Gaia G transits over 1,863 days
  - label: Possible longer cycle
    value: 73.035 minutes
    dim: Alternating minima need an independent optical test
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j1642-alternating-minima/fold.webp
  figure_caption: The same 58 Gaia G visits folded at the measured period and twice that period. Colors distinguish the two time halves. The dashed curve repeats the upper fit twice. The lower solid curve allows alternating cycles.
reproduce:
  command: python3 findings/code/j1642-alternating-minima/verify.py
  files:
    - path: findings/code/j1642-alternating-minima/verify.py
      label: Period searches, alternating-cycle tests and figure
    - path: findings/code/j1642-alternating-minima/README.md
      label: Archive selections and model comparison
    - path: findings/code/j1642-alternating-minima/gaia.csv
      label: Gaia G, BP and RP transits
    - path: findings/code/j1642-alternating-minima/source.csv
      label: Astrometry and Gaia classification features
    - path: findings/code/j1642-alternating-minima/virac.csv
      label: VIRAC2 Ks measurements for two neighboring sources
  data_inputs: Gaia DR4 epoch photometry and classifier features, VVV and VVVX VIRAC2 time series.
credit:
  observed_by: ESA Gaia / DPAC and VVV / VVVX at ESO
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and VVV
  release: Gaia DR4 and VIRAC2
  usage_rules: Derived photometry with credit to Gaia, DPAC, ESO and VIRAC2. Retrieval details are in the README.
known_check:
  date: '2026-12-28'
  sources:
    - Gaia DR2, DR3 and DR4, TIC, SkyMapper and VIRAC2
    - VSX, GCVS, VIVACE, OmegaWhite I, Wang et al. 2023 and Sahoo et al. 2020 via VizieR
    - Skydex, GitHub pull requests, arXiv and Zenodo
  result: Gaia flags this source as variable without a preferred class. I found no prior report of the 36.52-minute cycle in the records checked. SIMBAD and NED were unavailable and OpenAlex rate-limited the queries.
reported_to: not yet
---
## Plain-language summary

J1642-4247 brightens and fades roughly every 36 minutes and 31 seconds. If alternate dips really differ in depth, the entire pattern could take twice as long to repeat.

## Introduction

[Gaia DR4](https://gea.esac.esa.int/archive/) flags this G = 19.08 star as variable but assigns no preferred class. Its classification features point to about 11 days. I searched the individual visits for a shorter cycle and tested whether points near minimum differ between odd and even cycle numbers. Gaia did not sample two adjacent minima.

## Methods

I ran independent weighted Lomb–Scargle searches on all 58 G transits and on each chronological half over 0.01 to 100 cycles per day. Holding the full-series frequency fixed, I fitted two harmonics at the shorter period, then allowed alternate cycles to differ by adding two terms at half and three halves of the measured frequency. I fitted each half and predicted the other, then repeated the comparison after dropping one observation at a time.

## Results

The strongest periods were 36.517542 minutes overall and 36.517518 and 36.517528 minutes in the two halves. The G sinusoid spans 0.220 mag peak to peak, and both BP and RP show modulation at the G frequency. A 73.035-minute pattern reduced the weighted prediction error across time halves by 30%. Omitting one visit could erase that gain. A separate whole-series comparison still favoured the longer model weakly. The difference in Bayesian information criterion (long minus short) was −3.9 and ranged from −8.3 to −1.3 when leaving out one visit at a time.

## Discussion

A close binary could produce two unequal minima per orbit. The [VIRAC2](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=II/387/virac2) sources 1.19 arcsec apart have 33 and 65 usable Ks visits, respectively. Neither independently confirms the short cycle, and both show seeing-dependent photometry. Continuous optical observations over several hours on separate nights could distinguish a repeating double wave from a single pulsation and test which source varies.

## Corrections

2026-12-29. Distinguished odd and even cycle numbers from consecutive observations and separated prediction sensitivity from model selection.
