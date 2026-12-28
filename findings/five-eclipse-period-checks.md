---
id: five-eclipse-period-checks
name: Shallow dips halfway between deep eclipses
short_description: Two of five Gaia eclipse candidates have catalog periods twice the spacing between deep dips.
claim: At the Gaia hybrid frequencies, five selected systems show midpoint contrasts of 0.056 to 0.097 mag in G. The evidence for a shallow dip is strongest in J2203 and J1339.
claim_type: recovery
kind: eclipse morphology and period comparison
uat:
  - Eclipsing binary stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 5
coords:
  ra_deg: 330.8212538794788
  dec_deg: 48.401257219936866
identifiers:
  - Gaia DR4 1976163793474760320
  - ZTF J220317.09+482404.6
  - Gaia DR4 5592976850319875072
  - TIC 774363039
  - Gaia DR4 6720592377561161088
  - Gaia DR4 5835075571196069376
  - Gaia DR4 5850478389027852288
summary_rows:
  - label: J2203+4824
    value: 78.188 min
    dim: ZTF catalog gives 156.375 min
  - label: J0731-3149
    value: 117.036 min
    dim: TESS sectors 61 and 88 recover the ~117 min period
  - label: J1339-6818
    value: 191.397 min
    dim: Gaia eclipse model gives 382.795 min
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/five-eclipse-period-checks/figure.webp
  figure_caption: Gaia G observations and a ZTF check. Shading marks the shallower dip. The horizontal axis uses the spacing of deep dips.
reproduce:
  command: python3 findings/code/five-eclipse-period-checks/check.py
  files:
    - path: findings/code/five-eclipse-period-checks/README.md
      label: Selection, units and limitations
    - path: findings/code/five-eclipse-period-checks/sample.csv
      label: Five Gaia IDs, coordinates and trial frequencies
    - path: findings/code/five-eclipse-period-checks/epochs.csv
      label: Gaia G epochs
    - path: findings/code/five-eclipse-period-checks/ztf.csv
      label: J2203 folded ZTF observations
    - path: findings/code/five-eclipse-period-checks/s61.csv
      label: J0731 TESS sector 61
    - path: findings/code/five-eclipse-period-checks/s88.csv
      label: J0731 TESS sector 88
    - path: findings/code/five-eclipse-period-checks/check.py
      label: Recompute contrasts, TESS peaks and figure
  data_inputs: Attached measurements from Gaia DR4, IRSA ZTF and MAST TESSCut. See README for extraction and dependencies.
credit:
  observed_by: ESA Gaia / DPAC, ZTF, NASA TESS
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and TESS
  release: Gaia DR4, ZTF public light curves and TESS full-frame images
  usage_rules: Derived measurements with original survey credits.
known_check:
  date: '2026-12-27'
  sources:
    - Gaia DR4 gaia_source, vari_classifier_feature, vari_short_timescale and vari_eclipsing_binary
    - Chen et al. 2020 ZTF catalog and AAVSO VSX via VizieR
    - Skydex public index and GitHub pull request search by Gaia ID
  result: All five have Gaia ECL classifications and public frequencies. J2203 is also VSX 2132794. This is a comparison of known signals. SIMBAD access was unsuccessful and prior work under other aliases remains possible.
reported_to: not yet
---
## Plain-language summary

We looked for a shallow dip halfway between deep eclipses in five systems. J2203 and J1339 show the clearest evidence. For the other three, the choice of folding period or light from nearby stars complicates the comparison.

## Introduction

[Chen et al. (2020), Table 2](https://doi.org/10.3847/1538-4365/ab9cae) list ZTF J220317.09+482404.6 as an EA system with a 156.37536 minute period. Its deep dips repeat every 78.188 minutes, which is also the timescale in the Gaia DR4 short-timescale table. For J1339, Gaia's fitted eclipse period is twice the spacing between deep minima.

## Methods

I selected five systems with narrow minima and folded 474 Gaia G measurements at the published [Gaia hybrid frequencies](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_cls/ssec_cu7var_cls_calibration.html). I compared the median magnitude within 0.04 cycle of phase 0.5 with that at offsets of 0.075 to 0.14 cycle on either side. Time splits and 5,000 within-window permutations check the contrast at fixed phase. AI tools assisted with analysis, figures and writing.

## Results

The contrast is positive in both time halves for each system. The ranges below are 95% bootstrap intervals conditional on the chosen fold and windows.

| Target | Deep-dip spacing (min) | G contrast (mag) | Central / flank points |
| --- | ---: | ---: | ---: |
| J2203+4824 | 78.188 | 0.086 (0.065–0.104) | 8 / 13 |
| J0731−3149 | 117.036 | 0.056 (0.039–0.076) | 12 / 14 |
| J1801−4541 | 66.386 | 0.074 (0.053–0.105) | 10 / 7 |
| J1613−5800 | 76.380 | 0.097 (0.077–0.133) | 9 / 5 |
| J1339−6818 | 191.397 | 0.067 (0.019–0.093) | 8 / 14 |

J2203 shows a similar contrast of 0.079 mag in each of ZTF g and r. For J0731, separate TESS searches over 1–100 cycles per day peak at 117.07 and 117.02 minutes in sectors 61 and 88.

## Discussion

I give the most weight to J2203 and J1339. In J0731 and J1801, small changes in folding frequency can change the midpoint contrast. J1613 lies in a crowded field. For J0731 the TESS peaks support the roughly 117-minute spacing alone. They do not independently establish the shallow dip. Fixed-phase TESS checks for J1801 and J1613 were inconclusive.

The profiles resemble the irradiated binaries in [Wang et al. (2023), Fig. 5](https://doi.org/10.1093/mnras/stad2120). Sparse sampling, broad modulation and blended light, especially for J1613, limit the interpretation. These selected profiles establish neither a hot subdwarf classification nor a revised orbit. A full radial velocity curve spanning twice the deep-dip spacing would test the alternatives.

## Corrections

2026-12-28 — I distinguished the five systems by the strength of the midpoint evidence and clarified the scope of the J0731 TESS recovery. All tabulated contrasts remain conditional on the adopted frequencies and windows.
