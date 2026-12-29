---
id: j0309-unequal-eclipses
name: Unequal eclipses reveal a 14.64-hour cycle in a Gaia binary candidate
short_description: J0309+1022 shows alternating deep and shallow dips. Separate box searches in Gaia and two ZTF bands favour 14.64 hours.
claim: I recover a 14.64-hour brightness cycle in Gaia DR4 15489954171887232, twice the period implied by the Gaia LS and hybrid features. The primary window is fainter than the opposite window by 0.191 mag in ZTF g and 0.218 mag in r.
claim_type: recovery
kind: Photometric period refinement for an eclipsing binary candidate
uat:
  - Eclipsing binary stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 47.29801597149222
  dec_deg: 10.371093366066471
identifiers:
  - Gaia DR4 15489954171887232
  - Gaia DR3 15489954171887232
  - TIC 640127947
  - SDSS DR9 1237664088596938867
summary_rows:
  - label: Full cycle
    value: 14.64 hours
    dim: Strongest single-box peak in Gaia G, ZTF g and ZTF r
  - label: Gaia classification feature
    value: 7.32 hours
    dim: Folding at this interval superposes the two minima
  - label: Difference between windows
    value: 0.191 and 0.218 mag
    dim: Mean magnitude contrast in ZTF g and r
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j0309-unequal-eclipses/fold.webp
  figure_caption: One cycle of J0309+1022. The shaded intervals are half a cycle apart. Points are single measurements, with uncertainties in Gaia and phase-bin means in ZTF. Brighter is up.
reproduce:
  command: python3 findings/code/j0309-unequal-eclipses/verify.py
  files:
    - path: findings/code/j0309-unequal-eclipses/verify.py
      label: Three blind searches, eclipse comparison and figure
    - path: findings/code/j0309-unequal-eclipses/README.md
      label: Archive queries, search grid and phase windows
    - path: findings/code/j0309-unequal-eclipses/gaia.csv
      label: Gaia G transits
    - path: findings/code/j0309-unequal-eclipses/ztf.csv
      label: ZTF g and r photometry with exposure IDs
    - path: findings/code/j0309-unequal-eclipses/source.csv
      label: Gaia classification and frequency features
  data_inputs: Gaia DR4 epoch photometry, classification features and public ZTF g and r detections.
credit:
  observed_by: ESA Gaia / DPAC and the Zwicky Transient Facility
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and public ZTF light curves at NASA/IPAC IRSA
  usage_rules: Derived photometry with credit to Gaia, ZTF and IRSA. Archive queries are in the accompanying README.
known_check:
  date: '2026-12-28'
  sources:
    - Gaia DR3 and DR4, SIMBAD, NED and ExoFOP
    - VSX, ASAS-SN, ATLAS, Catalina and Chen et al. 2020 via VizieR
    - Skydex and GitHub PRs, arXiv and Zenodo
  result: Gaia DR4 already classifies the star as ECL. The LS and hybrid features imply about 439.27 minutes. The derived model_half_frequency already corresponds to 14.64 hours. I found no dedicated Gaia DR4 eclipsing-binary solution or earlier comparison of the two eclipse depths in the sources checked. OpenAlex rate-limited the API requests.
reported_to: not yet
---
## Plain-language summary

J0309+1022 fades twice in about 14 hours and 39 minutes. Folding its brightness measurements every 7 hours and 19 minutes mixes a deep dip with a much shallower one.

## Introduction

[Gaia DR4](https://gea.esac.esa.int/archive/) classifies this G = 20.32 source as an eclipsing binary candidate. The LS and hybrid frequencies correspond to 439.27 and 439.28 minutes. Gaia also tabulates half the model frequency (1.639084 cycles per day), which gives 14.64 hours by construction. I tested whether the star returns to the same brightness pattern after one or two of those intervals.

## Methods

I ran separate box searches on 70 Gaia G measurements and on 565 g and 742 r detections from [ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html), after subtracting the median magnitude of each ZTF object ID. For the comparison in ZTF, I fixed the original Gaia search period of 878.5309 minutes and centered a window on the six faintest Gaia measurements. I compared the mean magnitude within 0.06 cycles of that center with the mean in an equal window half a cycle later.

## Results

The strongest single-box grid peaks occurred at 878.536, 878.536 and 878.547 minutes in Gaia G, ZTF g and ZTF r, respectively. The primary window was fainter by 0.191 mag in g and 0.218 mag in r, with 95% intervals of 0.097–0.277 and 0.133–0.290 mag from 10,000 resamples of observing nights. The difference had the same sign in both time halves of each ZTF band. In each band the two windows draw on different nights, so a zero-point difference between nights could affect the contrast.

## Discussion

The unequal minima favor a 14.64-hour photometric cycle and make this the leading orbital period candidate. The window averages measure the contrast between the two parts of the cycle. Denser observations through both minima could measure their full depths and durations, especially where the star approaches the survey detection limit.

## Corrections

2026-12-29. Specified the box search, the derived Gaia half-frequency and the lack of same-night pairs across minima.
