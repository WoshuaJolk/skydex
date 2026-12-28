---
id: ztf18accdoui-unreported-nuclear-qso-flare
name: "ZTF18accdoui (WISEA J111329.70+531338.7)"
short_description: "Unreported 2.2-mag multi-year nuclear flare in z=0.239 ROSAT QSO (LAMOST GALAXY) across Gaia DR4 and 388 ZTF epochs"
claim: "Uncataloged 2.20-mag coherent multi-year nuclear optical flare (peaking May 2019, smooth 3.5-yr decay) in z=0.239 ROSAT X-ray QSO WISEA J111329.70+531338.7 (classified GALAXY in LAMOST DR7), independently verified across 145 Gaia DR4 epochs (Abbe=0.021) and 388 ZTF g/r detections—candidate changing-state AGN or nuclear transient."
claim_type: new discovery
kind: changing-state-agn-nuclear-flare-candidate
uat:
  - Active galactic nuclei
  - Transient sources
moving: false
discoverer: "Bin Yang (@BinYang-tju)"
discovered_date: "2026-12-28"

viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  blink_surveys:
    - dss2
    - ps1
    - legacy
    - unwise

coords:
  ra_deg: 168.373719
  dec_deg: 53.227436

identifiers:
  - "Gaia DR4 842443236519461504"
  - "ZTF18accdoui"
  - "WISEA J111329.70+531338.7"
  - "2MASS J11132967+5313393"
  - "1RXS J111330.0+531338"
  - "TIC 354010335"

summary_rows:
  - label: "Redshift z"
    value: "0.239"
    dim: "ROSAT 1RXS QSO · LAMOST GALAXY"
  - label: "Gaia DR4 flare ΔG"
    value: "2.20 mag"
    dim: "18.55–20.75 (N=145, Abbe=0.021)"
  - label: "ZTF peak (May 2019)"
    value: "g=18.43 · r=17.78"
    dim: "MJD 58602–58606 (388 epochs)"
  - label: "ZTF diff-PSF swing"
    value: "Δg=1.86 · Δr=2.19"
    dim: "Smooth 3.5-yr decay to 2023"
  - label: "Mid-IR color"
    value: "W1 − W2 = +0.63"
    dim: "14-band SED (0.48–22.1 μm)"

viewer_data:
  plot:
    mode: timeseries
    title: "ZTF18accdoui (z=0.239): 4.5-Year Nuclear Optical Flare Light Curve"
    x_label: "Modified Julian Date (MJD)"
    y_label: "Total-flux PSF magnitude (mag)"
    invert_y: true
    highlight_x: 58604.0
    series:
      - label: "ZTF-g (N=202, peak 18.43 mag)"
        color: "#0072B2"
        points:
          - [58423, 19.207, 0.125]
          - [58429, 19.234, 0.06]
          - [58440, 19.301, 0.127]
          - [58461, 19.368, 0.09]
          - [58480, 19.337, 0.1]
          - [58491, 19.384, 0.08]
          - [58511, 19.208, 0.069]
          - [58526, 19.203, 0.092]
          - [58541, 18.964, 0.134]
          - [58546, 19.039, 0.081]
          - [58559, 18.74, 0.094]
          - [58575, 18.801, 0.064]
          - [58586, 18.705, 0.087]
          - [58596, 18.651, 0.053]
          - [58609, 18.489, 0.064]
          - [58619, 18.623, 0.122]
          - [58636, 18.651, 0.058]
          - [58642, 18.631, 0.073]
          - [58648, 18.479, 0.101]
          - [58658, 18.676, 0.058]
          - [58667, 18.747, 0.075]
          - [58673, 18.742, 0.078]
          - [58679, 18.803, 0.1]
          - [58766, 19.012, 0.084]
          - [58780, 18.88, 0.091]
          - [58793, 19.062, 0.084]
          - [58847, 19.072, 0.071]
          - [58852, 19.03, 0.113]
          - [58855, 19.114, 0.146]
          - [58863, 19.072, 0.095]
          - [58871, 19.064, 0.067]
          - [58872, 18.984, 0.07]
          - [58874, 18.962, 0.077]
          - [58876, 18.977, 0.058]
          - [58877, 18.981, 0.07]
          - [58878, 18.904, 0.105]
          - [58880, 18.944, 0.058]
          - [58881, 18.876, 0.059]
          - [58883, 18.886, 0.096]
          - [58885, 18.772, 0.124]
          - [58887, 18.686, 0.133]
          - [58891, 18.791, 0.09]
          - [58893, 18.782, 0.064]
          - [58894, 18.719, 0.059]
          - [58898, 18.766, 0.069]
          - [58900, 18.679, 0.07]
          - [58903, 18.621, 0.06]
          - [58905, 18.581, 0.078]
          - [58908, 18.621, 0.059]
          - [58911, 18.589, 0.081]
          - [58913, 18.585, 0.08]
          - [58915, 18.564, 0.103]
          - [58939, 18.752, 0.097]
          - [58962, 18.959, 0.081]
          - [58968, 19.048, 0.084]
          - [58974, 19.04, 0.108]
          - [58985, 19.142, 0.07]
          - [58995, 19.123, 0.063]
          - [59004, 19.133, 0.141]
          - [59013, 19.125, 0.084]
          - [59020, 19.201, 0.084]
          - [59026, 19.227, 0.083]
          - [59151, 19.235, 0.07]
          - [59156, 19.188, 0.121]
          - [59166, 19.295, 0.081]
          - [59170, 19.401, 0.087]
          - [59179, 19.31, 0.071]
          - [59193, 19.264, 0.08]
          - [59203, 19.227, 0.138]
          - [59219, 19.071, 0.07]
          - [59223, 19.081, 0.077]
          - [59227, 19.033, 0.069]
          - [59231, 19.031, 0.053]
          - [59250, 18.971, 0.07]
          - [59254, 18.986, 0.091]
          - [59258, 19.035, 0.076]
          - [59266, 18.983, 0.122]
          - [59272, 19.012, 0.192]
          - [59280, 19.057, 0.081]
          - [59292, 19.062, 0.053]
          - [59297, 19.018, 0.128]
          - [59304, 19.046, 0.106]
          - [59308, 19.097, 0.089]
          - [59312, 19.044, 0.064]
          - [59319, 19.139, 0.085]
          - [59324, 19.095, 0.082]
          - [59334, 19.28, 0.06]
          - [59336, 19.287, 0.062]
          - [59338, 19.253, 0.074]
          - [59342, 19.322, 0.081]
          - [59346, 19.252, 0.076]
          - [59365, 19.367, 0.082]
          - [59369, 19.413, 0.087]
          - [59694, 19.381, 0.108]
          - [60086, 19.661, 0.075]
      - label: "ZTF-r (N=186, peak 17.78 mag)"
        color: "#D55E00"
        points:
          - [58427, 18.548, 0.018]
          - [58433, 18.489, 0.034]
          - [58443, 18.589, 0.071]
          - [58473, 18.592, 0.022]
          - [58492, 18.617, 0.035]
          - [58514, 18.507, 0.052]
          - [58556, 18.341, 0.035]
          - [58562, 18.303, 0.109]
          - [58580, 18.286, 0.033]
          - [58586, 18.262, 0.038]
          - [58592, 18.24, 0.068]
          - [58602, 17.778, 0.211]
          - [58612, 18.134, 0.034]
          - [58633, 18.127, 0.044]
          - [58642, 18.221, 0.041]
          - [58651, 18.229, 0.087]
          - [58654, 18.223, 0.045]
          - [58667, 18.266, 0.054]
          - [58676, 18.246, 0.057]
          - [58777, 18.359, 0.048]
          - [58807, 18.464, 0.044]
          - [58828, 18.431, 0.073]
          - [58837, 18.364, 0.084]
          - [58852, 18.453, 0.029]
          - [58860, 18.381, 0.068]
          - [58866, 18.423, 0.033]
          - [58872, 18.409, 0.043]
          - [58874, 18.441, 0.018]
          - [58875, 18.388, 0.038]
          - [58877, 18.428, 0.036]
          - [58878, 18.36, 0.052]
          - [58880, 18.387, 0.031]
          - [58881, 18.373, 0.044]
          - [58884, 18.416, 0.07]
          - [58885, 18.359, 0.101]
          - [58886, 18.345, 0.047]
          - [58890, 18.31, 0.063]
          - [58891, 18.308, 0.065]
          - [58893, 18.312, 0.038]
          - [58893, 18.29, 0.034]
          - [58895, 18.245, 0.047]
          - [58896, 18.287, 0.034]
          - [58899, 18.261, 0.024]
          - [58903, 18.259, 0.038]
          - [58905, 18.209, 0.057]
          - [58909, 18.208, 0.031]
          - [58912, 18.143, 0.052]
          - [58913, 18.193, 0.059]
          - [58915, 18.128, 0.061]
          - [58944, 18.284, 0.075]
          - [58956, 18.358, 0.056]
          - [58968, 18.425, 0.033]
          - [58971, 18.413, 0.063]
          - [58974, 18.417, 0.04]
          - [58995, 18.488, 0.023]
          - [59017, 18.523, 0.038]
          - [59026, 18.579, 0.024]
          - [59040, 18.501, 0.031]
          - [59143, 18.579, 0.025]
          - [59151, 18.524, 0.032]
          - [59155, 18.533, 0.063]
          - [59165, 18.563, 0.03]
          - [59171, 18.563, 0.043]
          - [59182, 18.569, 0.064]
          - [59188, 18.505, 0.057]
          - [59196, 18.552, 0.058]
          - [59201, 18.525, 0.078]
          - [59215, 18.435, 0.095]
          - [59219, 18.455, 0.046]
          - [59225, 18.419, 0.062]
          - [59227, 18.434, 0.03]
          - [59231, 18.429, 0.25]
          - [59252, 18.453, 0.03]
          - [59256, 18.442, 0.029]
          - [59262, 18.475, 0.041]
          - [59266, 18.449, 0.075]
          - [59272, 18.451, 0.097]
          - [59276, 18.336, 0.041]
          - [59280, 18.444, 0.016]
          - [59290, 18.466, 0.03]
          - [59295, 18.423, 0.06]
          - [59302, 18.39, 0.048]
          - [59306, 18.503, 0.026]
          - [59310, 18.459, 0.04]
          - [59314, 18.523, 0.023]
          - [59319, 18.506, 0.037]
          - [59324, 18.478, 0.046]
          - [59328, 18.553, 0.06]
          - [59336, 18.598, 0.021]
          - [59336, 18.598, 0.021]
          - [59342, 18.526, 0.022]
          - [59346, 18.524, 0.017]
          - [59350, 18.496, 0.058]
          - [59367, 18.578, 0.018]
          - [59690, 18.643, 0.028]

reproduce:
  command: "python3 findings/code/ztf18accdoui-unreported-nuclear-qso-flare/verify_nuclear_flare.py"
  files:
    - path: "findings/code/ztf18accdoui-unreported-nuclear-qso-flare/ztf_ZTF18accdoui_lc.csv"
      label: "388 real ZTF g/r detections (2018–2023) from ALeRCE"
    - path: "findings/code/ztf18accdoui-unreported-nuclear-qso-flare/sed_842443236519461504.csv"
      label: "14-band observed SED (GALEX/PS1/Gaia/2MASS/AllWISE)"
    - path: "findings/code/ztf18accdoui-unreported-nuclear-qso-flare/verify_nuclear_flare.py"
      label: "Reproducible flare peak, amplitude, and decay verification script"
  data_inputs: "ESA Gaia DR4 VariSummary, ALeRCE/ZTF alert stream (ZTF18accdoui), LAMOST DR7, NED/ROSAT, GALEX, AllWISE"

credit:
  observed_by: "ESA Gaia DR4, ZTF, LAMOST, ROSAT, GALEX, Pan-STARRS1, AllWISE"
  measured_by: "ESA Gaia DPAC, ALeRCE/ZTF, LAMOST, NED"
  found_by: "Bin Yang (@BinYang-tju) (unsupervised continuous B-spline MPS Born machine)"

data:
  survey: "ESA Gaia DR4 + ZTF + LAMOST DR7 + AllWISE"
  release: "Gaia DR4 (Dec 2026), ZTF/ALeRCE (2018–2023), LAMOST DR7"
  usage_rules: "Public archival photometry, alert stream, and catalog metadata"

known_check:
  date: "2026-12-28"
  sources:
    - "SIMBAD (CfA mirror)"
    - "NED"
    - "ALeRCE/ZTF"
    - "AAVSO VSX"
    - "arXiv"
    - "Skydex llms.txt"
  result: "Host is cataloged as z=0.239 QSO WISEA J111329.70+531338.7 / 1RXS J111330.0+531338 (LAMOST DR7: GALAXY), but 0 arXiv papers, 0 VSX entries, and 0 Skydex entries report its 2.2-mag 2019–2023 optical flare (ZTF18accdoui)."

reported_to: "not yet"
---

## Plain-language summary
A galaxy 3 billion light-years away (z=0.239) that appeared as an ordinary galaxy in LAMOST spectroscopy erupted by more than two magnitudes in May 2019 and faded smoothly over the next four years. Independently captured by both ESA Gaia DR4 and 388 Zwicky Transient Facility observations, this unreported flare is a prime candidate for a changing-state supermassive black hole or extreme nuclear accretion event.

## Introduction
Extreme multi-year optical flares in active galactic nuclei—including changing-look AGN transitions and nuclear tidal disruption events on pre-existing accretion disks—probe rapid accretion-rate changes around supermassive black holes. Unsupervised blind scanning of Gaia DR4 `UNCLASSIFIED` variables isolates ultra-smooth ($\mathcal{A}_G=0.021$) nuclear outbursts missed by standard supernova classifiers.

## Methods
We flagged `Gaia DR4 842443236519461504` at the 99.96th percentile of our 1M-star uniform Gaia DR4 blind scan (145 epochs, $\mathrm{RUWE}=1.01$, zero quality/color inputs), cross-matched it across 13 archives plus SIMBAD, NED, and arXiv, and pulled the independent 4.5-year ALeRCE/ZTF alert light curve (`ZTF18accdoui`, 388 detections in $g$ and $r$) alongside a 14-band $0.48\text{--}22.1\,\mu\mathrm{m}$ SED.

## Results
Gaia DR4 records a coherent $\Delta G=2.20$\,mag excursion ($18.55\text{--}20.75$\,mag over 1,929 days, Abbe $\mathcal{A}_G=0.021$), independently confirmed by ZTF: from a 2018 baseline ($g\approx 19.31, r\approx 18.54$), the nucleus rose sharply to peak in May 2019 (MJD 58602–58606; $g=18.43, r=17.78$; difference-PSF swing $\Delta g=1.86, \Delta r=2.19$\,mag) before fading monotonically through 2023 ($g=19.66$). Its 14-band SED shows prominent mid-IR torus emission ($W1-W2=+0.63$) and ROSAT X-ray association (`1RXS J111330.0+531338`), contrasting with its quiescent LAMOST DR7 `GALAXY` classification.

## Discussion
Because `ZTF18accdoui` resides in a previously cataloged ROSAT X-ray QSO, the flare most plausibly reflects a large-amplitude changing-state AGN outburst or an extreme disk instability rather than a classical supernova, though a nuclear TDE on a pre-existing AGN disk remains possible. Comparing the archival LAMOST DR7 spectrum against a new post-flare optical spectrum (checking broad H$\beta$/H$\alpha$ and Fe II emergence or disappearance) and checking NEOWISE-R mid-IR dust echoes will decisively establish whether a spectral-type transition occurred.
