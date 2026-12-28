---
id: gaia-dr4-five-missed-ellipsoidal-dark-companions
name: "Gaia DR4 164926263130116736 (TIC 58287289)"
batch_count: 5
short_description: "Five Gaia DR4 SB1 giants missed by vari_compact_companion showing P_orb/2 tidal waves and an eROSITA 3.0 Msun target"
claim: "Five Roche-consistent Gaia DR4 SB1 giants omitted from vari_compact_companion exhibit high mass functions (f(M)=0.89–1.79 Msun; m2>=1.44–2.43 Msun even for a 0.4 Msun stripped primary), phase-locked P_orb/2 tidal ellipsoidal waves across 8.1-year ZTF/ASAS-SN light curves, and one 1.69\" eROSITA X-ray mass-gap match (m2>=3.03 Msun)."
claim_type: new discovery
kind: compact-object-binary-candidate
uat:
  - Compact binary stars
  - Ellipsoidal variable stars
  - Spectroscopic binary stars
moving: false
hunt: ellipsoidal-compact-companions
discoverer: "Bin Yang (@BinYang-tju)"
discovered_date: "2026-12-28"

viewer: data-plot
images:
  cutout: null
  fov_arcsec: 45
  survey: auto
  blink_surveys:
    - dss2
    - ps1
    - legacy
    - unwise

coords:
  ra_deg: 64.851413
  dec_deg: 29.766257

identifiers:
  - "Gaia DR4 164926263130116736"
  - "TIC 58287289"
  - "NSVS 6762026"
  - "ATO J064.8514+29.7662"
  - "ZTF19abzlpfv"
  - "Gaia DR4 5920216043594219904"
  - "TIC 75845708"
  - "1eRASS J175233.2-555309"

summary_rows:
  - label: "Lead P_orb (SB1)"
    value: "53.7696 d"
    dim: "±0.0327 d (e=0.009)"
  - label: "ZTF A2 / A1 ratio"
    value: "5.67× (g) · 5.28× (r)"
    dim: "8.1 yr, shuffle p<0.001"
  - label: "Mass function f(M)"
    value: "0.89–1.79 M☉"
    dim: "5 systems, R1/RL=0.81–1.02"
  - label: "Stripped-star m2,min"
    value: "1.44–2.43 M☉"
    dim: "M1=0.4 M☉; Gaia m2>=1.96–3.03"
  - label: "X-ray mass-gap match"
    value: "1eRASS J175233.2-555309"
    dim: "1.69\", m2>=3.03 M☉ (5920216…)"

viewer_data:
  plot:
    mode: phase
    title: "Gaia DR4 164926263130116736: 8.1-Yr ZTF Light Curve Folded on P_orb = 53.770 d"
    x_label: "Orbital phase φ (P_orb = 53.76958 d)"
    y_label: "Δmag relative to band median (mag)"
    invert_y: true
    series:
      - label: "ZTF-g (N=244, A2=0.101 mag)"
        color: "#0072B2"
        points:
          - [0.0027, 0.1985, 0.0071]
          - [0.0089, 0.1705, 0.0169]
          - [0.0256, -0.1557, 0.0076]
          - [0.0414, 0.4043, 0.0366]
          - [0.1505, 0.0289, 0.005]
          - [0.1986, -0.0058, 0.0096]
          - [0.2149, 0.0186, 0.006]
          - [0.2152, -0.0116, 0.0103]
          - [0.2251, -0.0334, 0.0085]
          - [0.2261, 0.0114, 0.0087]
          - [0.2278, -0.0179, 0.0147]
          - [0.2329, -0.0289, 0.0058]
          - [0.2338, -0.0251, 0.0101]
          - [0.236, -0.2306, 0.0185]
          - [0.2439, -0.0305, 0.009]
          - [0.2491, -0.0241, 0.0106]
          - [0.2507, -0.0355, 0.0051]
          - [0.2539, -0.0361, 0.0046]
          - [0.2543, 0.0103, 0.0078]
          - [0.2627, 0.0091, 0.0036]
          - [0.2645, -0.0272, 0.008]
          - [0.2704, -0.0112, 0.0102]
          - [0.2704, -0.0161, 0.0138]
          - [0.2881, -0.0301, 0.0043]
          - [0.2885, -0.0348, 0.0097]
          - [0.2886, -0.0193, 0.0131]
          - [0.2979, -0.0325, 0.0057]
          - [0.298, -0, 0.0051]
          - [0.2984, 0.0113, 0.0112]
          - [0.2998, 0.0137, 0.0122]
          - [0.3074, 0.0011, 0.0147]
          - [0.3165, -0.0436, 0.0058]
          - [0.3212, 0.0141, 0.0095]
          - [0.3256, -0.0056, 0.0036]
          - [0.3258, -0.0129, 0.0144]
          - [0.3279, -0.018, 0.0094]
          - [0.3371, -0.0075, 0.0055]
          - [0.3371, -0.0106, 0.0084]
          - [0.3404, -0.032, 0.0036]
          - [0.3476, -0.0019, 0.0052]
          - [0.3658, 0.0069, 0.0067]
          - [0.3739, -0.0031, 0.0077]
          - [0.3848, 0.0019, 0.0053]
          - [0.4401, 0.183, 0.0133]
          - [0.4402, 0.2045, 0.0125]
          - [0.4736, 0.239, 0.0134]
          - [0.5266, 0.2047, 0.0108]
          - [0.5492, 0.2197, 0.0252]
          - [0.6221, 0.001, 0.0067]
          - [0.6554, 0.0229, 0.011]
          - [0.678, -0.0091, 0.0028]
          - [0.6781, -0.0496, 0.0071]
          - [0.6983, 0.003, 0.0034]
          - [0.7171, -0.0213, 0.0059]
          - [0.7171, -0.0093, 0.0095]
          - [0.7194, 0.0105, 0.0021]
          - [0.7303, -0.0049, 0.0026]
          - [0.7343, -0.0401, 0.0175]
          - [0.7372, -0.0067, 0.0101]
          - [0.7381, -0.0086, 0.0024]
          - [0.7463, -0.0436, 0.002]
          - [0.7528, -0.0902, 0.0025]
          - [0.7574, -0.0256, 0.0122]
          - [0.765, -0.0257, 0.014]
          - [0.7719, -0.0006, 0.0071]
          - [0.7819, -0.0474, 0.0085]
          - [0.7904, 0.0025, 0.0144]
          - [0.7935, -0.0085, 0.0087]
          - [0.7938, 0.0193, 0.0306]
          - [0.8017, -0.0238, 0.0031]
          - [0.82, -0.0086, 0.0035]
          - [0.8271, 0.0331, 0.0037]
          - [0.8346, 0.0085, 0.0045]
          - [0.8657, -0.0499, 0.0087]
          - [0.9748, 0.2194, 0.0154]
          - [0.9965, 0.2168, 0.0203]
      - label: "ZTF-r (N=262, A2=0.113 mag)"
        color: "#D55E00"
        points:
          - [0.1961, -0.0011, 0.007]
          - [0.2054, -0.0029, 0.0045]
          - [0.2055, -0.0098, 0.0096]
          - [0.2134, -0.0322, 0.0025]
          - [0.2222, 0.0022, 0.0023]
          - [0.2254, -0.0431, 0.0099]
          - [0.2317, -0.0584, 0.02]
          - [0.232, -0.0518, 0.0128]
          - [0.2367, -0.0562, 0.0091]
          - [0.2377, -0.028, 0.0021]
          - [0.2505, -0.0456, 0.0045]
          - [0.2505, -0.0499, 0.0056]
          - [0.2518, -0.009, 0.0151]
          - [0.2692, -0.0553, 0.0083]
          - [0.2725, -0.0237, 0.0118]
          - [0.2811, -0.0317, 0.0094]
          - [0.2873, -0.0231, 0.004]
          - [0.2877, -0.0254, 0.0076]
          - [0.2879, -0.0028, 0.0044]
          - [0.2892, -0.0364, 0.0026]
          - [0.2904, -0.0164, 0.0059]
          - [0.2967, 0.006, 0.0051]
          - [0.2988, 0.0013, 0.0007]
          - [0.3057, 0.0018, 0.0069]
          - [0.3296, 0.0102, 0.0069]
          - [0.3366, 0.0147, 0.0024]
          - [0.3457, 0.0064, 0.0096]
          - [0.3621, -0.0473, 0.0003]
          - [0.3621, -0.0144, 0.0044]
          - [0.3993, 1.1601, 0.1156]
          - [0.4409, 0.2049, 0.0058]
          - [0.4939, 0.2319, 0.0091]
          - [0.53, 0.2546, 0.0097]
          - [0.5698, 0.1978, 0.005]
          - [0.6365, -0.1435, 0.0335]
          - [0.6702, 0.0111, 0.0022]
          - [0.6782, -0.0001, 0.0091]
          - [0.7103, -0.0178, 0.0056]
          - [0.7118, -0.0069, 0.0044]
          - [0.7154, -0.0555, 0.0091]
          - [0.7299, -0.0015, 0.0116]
          - [0.73, -0.0429, 0.015]
          - [0.734, -0.033, 0.0102]
          - [0.734, -0.0358, 0.0063]
          - [0.7382, 0.0422, 0.0008]
          - [0.7511, -0.0399, 0.0109]
          - [0.7521, -0.0468, 0.0079]
          - [0.7526, -0.0422, 0.0061]
          - [0.7527, -0.0439, 0.0093]
          - [0.7527, -0.0218, 0.0113]
          - [0.7527, -0.0252, 0.0036]
          - [0.7565, -0.0289, 0.0032]
          - [0.7573, -0.0193, 0.0084]
          - [0.7624, -0.003, 0.0046]
          - [0.7663, -0.0099, 0.0058]
          - [0.7671, -0.0183, 0.0145]
          - [0.7712, -0.0128, 0.0101]
          - [0.7712, -0.0479, 0.0049]
          - [0.8455, 0.0315, 0.0041]
          - [0.957, -0.2258, 0.0216]

reproduce:
  command: "python3 findings/code/gaia-dr4-five-missed-ellipsoidal-dark-companions/verify_ellipsoidal.py"
  files:
    - path: "findings/code/gaia-dr4-five-missed-ellipsoidal-dark-companions/catalog.csv"
      label: "Complete 5-target orbital, Roche, photometric, and X-ray catalog"
    - path: "findings/code/gaia-dr4-five-missed-ellipsoidal-dark-companions/ztf_164926263130116736_lc.csv"
      label: "506 real ZTF g/r detections (2018–2026) of lead target 164926263130116736"
    - path: "findings/code/gaia-dr4-five-missed-ellipsoidal-dark-companions/seds_ellipsoidal_targets.csv"
      label: "11–13 band panchromatic SEDs (GALEX/PS1/Gaia/2MASS/AllWISE)"
    - path: "findings/code/gaia-dr4-five-missed-ellipsoidal-dark-companions/verify_ellipsoidal.py"
      label: "Reproducible mass-function, harmonic-ratio, phase-shuffle, and half-split check"
  data_inputs: "ESA Gaia DR4 nss_two_body_orbit, nss_masses, vari_summary; ALeRCE/ZTF DR alerts; ASAS-SN; eROSITA eRASS1"

credit:
  observed_by: "ESA Gaia DR4, ZTF, ASAS-SN, SRG/eROSITA, Pan-STARRS1, 2MASS, AllWISE"
  measured_by: "ESA Gaia DPAC, ALeRCE/ZTF, ASAS-SN, eROSITA Consortium"
  found_by: "Bin Yang (@BinYang-tju) (unsupervised continuous B-spline MPS Born machine)"

data:
  survey: "ESA Gaia DR4 + ZTF + ASAS-SN + SRG/eROSITA"
  release: "Gaia DR4 (Dec 2026), ZTF/ALeRCE (2018–2026), eRASS1"
  usage_rules: "Public archival catalog photometry and orbital parameters; no proprietary data"

known_check:
  date: "2026-12-28"
  sources:
    - "SIMBAD (CfA mirror)"
    - "NED"
    - "Gaia DR4 bh_two_body_orbit & vari_compact_companion"
    - "OpenAlex"
    - "arXiv"
    - "AAVSO VSX"
    - "ALeRCE/ZTF"
    - "Skydex llms.txt"
  result: "0/5 in bh_two_body_orbit, vari_compact_companion, OpenAlex, arXiv, or Skydex (Gaia DR4 948585824160038912 was excluded after dedup found it already posted on Skydex). Prior variable catalogs misclassify 164926263130116736 as BY/LP* and 5833310404020514432 as CWA at P_orb/2; 5920216043594219904 is tagged EB* with no prior X-ray or mass-gap identification."

reported_to: "not yet"
---

## Plain-language summary
Five cool giant stars in ESA Gaia DR4 orbit massive unseen companions heavy enough to be neutron stars or lower-mass-gap black holes, yet all five were missed by Gaia's official compact-companion and black-hole catalogs. Independent multi-year ground-based light curves reveal the unmistakable double-humped tidal distortion at exactly half each star's orbital period, and one 3.03-solar-mass candidate sits directly on an eROSITA X-ray source.

## Introduction
Close binaries containing a luminous star tidally stretched by a dark neutron star or black hole are exceptionally rare, with fewer than ten confirmed systems. Unsupervised density modeling of Gaia DR4 light-curve morphology (`vari_summary`) cross-matched with `nss_two_body_orbit` and `nss_masses` flags detached and ellipsoidal binaries outside `gaiadr4.vari_compact_companion` and `gaiadr4.bh_two_body_orbit` whose photometric variability was previously mislabeled as starspots or Cepheid pulsations.

## Methods
From 3,073 Gaia DR4 dark-companion orbits ($m_{2,\mathrm{lower}}>1.5\,M_\odot$), we isolated 103 clean variable systems absent from `vari_compact_companion` (`significance >= 12`, `goodness_of_fit < 5`), scored them zero-shot with a 12-feature continuous Matrix Product State (MPS) Born machine trained strictly on normal variables, and applied six-check physical vetting (Keplerian $f(M)$, pessimistic $M_1=0.4\,M_\odot$ stripped-star bounds, Eggleton $R_1/R_L$, 11–13 band SEDs, and 14-archive cross-matches). We excluded 9 Roche-overfilling mimics ($R_1/R_L>1.15$) and dropped `Gaia DR4 948585824160038912` because it was already posted on Skydex. For lead target `164926263130116736` ($506$ ZTF $g,r$ epochs spanning 8.1 yr), we fit 3-harmonic models on $P_{\mathrm{orb}}$, ran 1,000-trial phase-shuffle null tests, and checked 4-year half-split phase stability.

## Results
All five surviving candidates retain companion masses above the Chandrasekhar limit even under a pessimistic $M_1=0.4\,M_\odot$ stripped-giant assumption ($m_{2,\min}=1.44\text{--}2.43\,M_\odot$; Gaia nominal $m_{2,\min}=1.96\text{--}3.03\,M_\odot$, $R_1/R_L=0.81\text{--}1.02$) and match single $\sim 4,500$\,K cool-star SEDs with zero UV or mid-IR excess. Lead target `Gaia DR4 164926263130116736` ($P_{\mathrm{orb}}=53.7696\pm 0.0327$\,d, $f(M)=0.885\,M_\odot$) displays an achromatic double wave at $P_{\mathrm{orb}}/2$ across 8.1 years of ZTF photometry ($A_2/A_1=5.67$ in $g$, $5.28$ in $r$; shuffle $p<0.001$; half-split phase drift $+2.2^\circ$ in $g$ at $2P_{\mathrm{phot}}=53.828$\,d), matching Morris's pure tidal amplitude ($\Delta G=0.21$\,mag). Target `5920216043594219904` ($P=13.132$\,d, $f(M)=1.793\,M_\odot$, $m_{2,\min}=3.03\,M_\odot$) coincides within $1.69''$ of eROSITA source `1eRASS J175233.2-555309` ($F_X=6.68\times 10^{-14}\,\mathrm{erg\,cm^{-2}\,s^{-1}}$).

| Gaia DR4 ID | TIC | $G$ | $P_{\mathrm{orb}}$ (d) | $f(M)$ ($M_\odot$) | $m_2(0.4/\mathrm{Gaia})$ ($M_\odot$) | $R_1/R_L$ | Independent Match |
|---|---|---|---|---|---|---|---|
| `164926263130116736` | `58287289` | 13.10 | 53.770 | 0.885 | 1.44 / 2.14 | 1.02 | ZTF $g,r$ 8.1 yr $P/2$ ($A_2/A_1=5.67$) |
| `5920216043594219904` | `75845708` | 13.14 | 13.132 | 1.793 | 2.43 / 3.03 | 0.86 | eROSITA $1.69''$ + VSX $13.131$\,d |
| `5199054342693839872` | `394826728` | 12.63 | 58.021 | 1.117 | 1.70 / 2.23 | 0.82 | ASAS-SN $29.009$\,d ($P/2$, 0.007%) |
| `5833310404020514432` | `424268327` | 13.16 | 37.843 | 1.196 | 1.79 / 2.32 | 0.81 | ASAS-SN $18.915$\,d ($P/2$, 0.03%) |
| `6721476350561446784` | `88608442` | 13.38 | 146.090 | 0.909 | 1.47 / 1.96 | 0.91 | ASAS-SN $72.398$\,d ($P/2$, 0.9%) |

## Discussion
Single-lined Gaia DR4 orbits and cool-star SEDs rule out luminous hot OB companions and Roche-overfilling mimics, but cannot alone exclude an unseen inner main-sequence binary ($M_a+M_b\gtrsim 2\,M_\odot$ with low luminosity ratio) or grazing eclipses contributing to the larger amplitudes ($\Delta G=0.35\text{--}0.86$\,mag) in the four southern targets. All five are bright ($G=12.6\text{--}13.4$): two to three high-resolution optical spectra near quadrature on a 2–4 m telescope to search for SB2 lines and measure $v\sin i$ (plus X-ray spectral confirmation for `5920216043594219904`) will decisively confirm or refute compact-object nature.
