---
id: j1738-109-minute-modulation
name: J1738+1408 shows a 109.20-minute cycle twice as strong in red light
short_description: A fit to ZTF data predicts how bright this blue star was on six earlier Pan-STARRS nights.
claim: Gaia G and ZTF g and r independently recover a 109.20-minute cycle in Gaia DR4 4494568689833939712. The ZTF r amplitude is twice that in g. A fixed ZTF r model predicts earlier Pan-STARRS photometry.
claim_type: recovery
kind: Photometric period and color dependence of a known variable
uat:
  - Periodic variable stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 264.6504173
  dec_deg: 14.1448468
identifiers:
  - Gaia DR4 4494568689833939712
  - Gaia DR3 4494568689833939712
  - PS1 124972646504094315
  - PSO J264.6504+14.1449
summary_rows:
  - label: Brightness cycle
    value: 109.20 min
    dim: Separate period searches in Gaia G and ZTF g and r
  - label: Red to green amplitude
    value: 1.99
    dim: ZTF peak-to-peak amplitudes of 0.415 and 0.208 mag
  - label: Earlier observations
    value: 6 nights
    dim: 12 Pan-STARRS r measurements from 2010 to 2013
viewer: data-plot
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j1738-109-minute-modulation/fold.webp
  figure_caption: The top two panels show the ZTF fits. The orange curve below predicts the earlier Pan-STARRS r measurements with only a shift in mean magnitude. Up is brighter.
reproduce:
  command: python3 findings/code/j1738-109-minute-modulation/verify.py
  files:
    - path: findings/code/j1738-109-minute-modulation/README.md
      label: Archive links and data preparation
    - path: findings/code/j1738-109-minute-modulation/verify.py
      label: Period searches, alias test, predictions and figure
    - path: findings/code/j1738-109-minute-modulation/gaia.csv
      label: Gaia G relative times and photometry
    - path: findings/code/j1738-109-minute-modulation/ztf.csv
      label: ZTF photometry from both fields
    - path: findings/code/j1738-109-minute-modulation/ps1.csv
      label: Pan-STARRS1 photometry
  data_inputs: Derived Gaia DR4 G, ZTF and Pan-STARRS1 DR2 measurements for offline reproduction.
credit:
  observed_by: ESA Gaia / DPAC, ZTF and Pan-STARRS1
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia, ZTF and Pan-STARRS1
  release: Gaia DR4, public IRSA ZTF light curves and PS1 DR2 at MAST
  usage_rules: Derived photometry with credit to each survey and archive.
known_check:
  date: '2026-12-28'
  sources:
    - Gaia DR4 gaia_source and vari_classifier_feature
    - AAVSO VSX, Chen et al. 2020, GCVS and ASAS-SN via VizieR
    - Skydex public index and GitHub pull request search
  result: Gaia DR4 lists an LS frequency of 1.2385972 cycles per day in vari_classifier_feature. No preferred class is given. No match appeared within 6 arcsec in the listed external catalogs. SIMBAD was unavailable. Other names and batch tables may contain earlier reports. No priority claim.
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/j1738-109-minute-modulation/ztf.csv
  plot:
    mode: "phase"
    x_label: "Phase of the 109.20-minute cycle"
    y_label: "ZTF brightness (mag)"
    invert_y: true
    series:
    - label: "ZTF r (binned)"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.47694684, 20.5098, 0.0256], [-0.42423351, 20.4739, 0.0289], [-0.37237014, 20.3848, 0.0226], [-0.32489865, 20.2982, 0.0243], [-0.27278023, 20.3148, 0.0227], [-0.22474203, 20.2648, 0.0228], [-0.1759246, 20.265, 0.0231], [-0.12439492, 20.3394, 0.0295], [-0.073556409, 20.3851, 0.0272], [-0.027483965, 20.4408, 0.0276], [0.025222224, 20.4803, 0.0273], [0.075427039, 20.6198, 0.0328], [0.12500201, 20.6248, 0.0396], [0.17958416, 20.666, 0.0319], [0.22331276, 20.684, 0.0431], [0.27657229, 20.6994, 0.0343], [0.32410277, 20.7047, 0.0371], [0.37979672, 20.6812, 0.0321], [0.42716776, 20.6285, 0.0313], [0.47422505, 20.5474, 0.0324]]
    - label: "ZTF g (binned)"
      color: "#c83232"
      style: "points"
      points: [[-0.47400309, 20.2368, 0.0258], [-0.41805509, 20.2189, 0.031], [-0.36798084, 20.1499, 0.0298], [-0.32185627, 20.1422, 0.0282], [-0.26980214, 20.044, 0.0411], [-0.22230242, 20.1376, 0.03], [-0.17423086, 20.1042, 0.0323], [-0.12783406, 20.0919, 0.0398], [-0.075180277, 20.2009, 0.0312], [-0.029518386, 20.1574, 0.0391], [0.027155067, 20.2054, 0.064], [0.079907038, 20.2996, 0.047], [0.13019524, 20.3049, 0.0407], [0.17668979, 20.3351, 0.0399], [0.2284273, 20.2733, 0.0322], [0.27359298, 20.3124, 0.0381], [0.32631029, 20.272, 0.0411], [0.37647843, 20.2973, 0.0338], [0.42935525, 20.2612, 0.0417], [0.47809487, 20.2436, 0.0297]]
---
## Plain-language summary

J1738+1408 brightens and fades every 109 minutes. Its brightness changes about twice as much in red light as in green. A curve fitted to observations from 2018–2025 also predicts which of six earlier nights caught the star bright or faint.

## Introduction

[Gaia DR4](https://gea.esac.esa.int/archive/) lists a classifier frequency equivalent to 1,162.61 minutes for this blue source. The spurious_signal row refers to that catalogue frequency. I checked whether the observing schedule could produce that peak from a shorter cycle.

## Methods

I searched 0.002–30 cycles per day separately in Gaia G and in the g and r bands of [ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html) field 536. I fitted one frequency to the two ZTF bands, allowing independent phases and amplitudes. I held back field 1582 and the [Pan-STARRS1 data](https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?objID=124972646504094315). Only the mean magnitude could change when testing the red prediction against Pan-STARRS.

## Results

The strongest peaks gave 109.19991 minutes in Gaia G (111 points), 109.19957 in ZTF g (421) and 109.19975 in ZTF r (758). The joint ZTF period was 109.19973 minutes. The red-to-green amplitude ratio was 1.99 with a 95% interval of 1.56–2.54 from resampling nights at fixed period.

The ZTF r prediction correlated with the 12 Pan-STARRS r measurements at 0.949. Removing any one night gave 0.945–0.977. Fitting only a mean offset to all 12 points reduced weighted chi-square from 126.1 for constant light to 14.9 for the ZTF prediction. Only the observed ordering of six night pairs out of 720 permutations matched the measured correlation. These measurements cover only part of the cycle. The 38 held-out ZTF r points gave a correlation of 0.762.

Sampling a single 109.20-minute sinusoid at the Gaia epochs produced power 0.471 at the catalog frequency, close to the observed 0.478. ZTF g and r gave only 0.003 and 0.008 there. This favors a sampling alias.

## Discussion

[Heating of a cool companion](https://doi.org/10.3847/1538-4357/ad9de5) could explain the stronger red modulation. Allowing alternating cycles did not improve the Bayesian information criterion in any of the three main series. The orbital period could still be twice the photometric period. Spectroscopy across both cycles could test for orbital motion and emission from a heated companion. The negative Gaia parallax precludes a reliable inverse-parallax distance.

## Corrections

2026-12-29. Clarified the Gaia feature and the fixed ZTF prediction on six Pan-STARRS nights.
