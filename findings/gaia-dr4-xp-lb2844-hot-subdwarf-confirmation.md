---
id: gaia-dr4-xp-lb2844-hot-subdwarf-confirmation
name: "LB 2844 (Gaia DR4 1306361548360576)"
short_description: "Gaia DR4 106-D XP continuum and 4.3σ parallax (M_G=+3.55) support hot-subdwarf status for unconfirmed blue star LB 2844"
claim: "Blind 106-dimensional Gaia DR4 BP+RP XP spectral-shape anomaly detection (99.92nd percentile with zero brightness, color, or parallax inputs) combined with a 4.35σ Gaia DR4 parallax (M_G=+3.55, BP-RP=-0.345, SDSS u-g=-0.33, g-r=-0.42) supports hot-subdwarf (sdB/EHB) nature for SIMBAD's previously unconfirmed candidate LB 2844 (US 3440), ruling out a white dwarf."
claim_type: confirmation
kind: hot-subdwarf-candidate-confirmation
uat:
  - B subdwarf stars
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
  ra_deg: 44.589013
  dec_deg: 2.195297

identifiers:
  - "Gaia DR4 1306361548360576"
  - "LB 2844"
  - "US 3440"
  - "SDSS J025821.36+021143.1"
  - "ZTF19abwvajg"

summary_rows:
  - label: "Photometry"
    value: "G=16.93 · BP−RP=−0.345"
    dim: "SDSS u−g=−0.33, g−r=−0.42"
  - label: "Parallax & M_G"
    value: "0.211 ± 0.049 mas"
    dim: "M_G = +3.55 (4.35σ, d≈4.7 kpc)"
  - label: "106-D XP blind rank"
    value: "99.92nd percentile"
    dim: "Shape-only (0 color/plx/G)"
  - label: "Astrometry & WD check"
    value: "RUWE = 0.996"
    dim: "0 GF21 WD · 0 arXiv/OpenAlex"

viewer_data:
  plot:
    mode: spectrum
    title: "Gaia DR4 BP XP Hermite Coefficients: LB 2844 vs. 5,000 Normal Stars"
    x_label: "Gaia DR4 BP Hermite basis index"
    y_label: "L2-normalized BP coefficient"
    series:
      - label: "LB 2844 (Gaia DR4 1306361548360576, BP−RP=−0.345)"
        color: "#0072B2"
        points:
          - [0, 0.829]
          - [1, -0.5082]
          - [2, -0.1885]
          - [3, 0.0672]
          - [4, 0.0322]
          - [5, -0.0362]
          - [6, -0.0281]
          - [7, 0.0259]
          - [8, 0.0346]
          - [9, -0.0893]
          - [10, -0.009]
          - [11, -0.0166]
          - [12, -0.0126]
          - [13, -0.0054]
          - [14, -0.0093]
          - [15, 0.0136]
          - [16, 0.0044]
          - [17, -0.0079]
      - label: "Normal Gaia DR4 stars median (N=5,000)"
        color: "#7F8C8D"
        points:
          - [0, 0.9617]
          - [1, 0.0627]
          - [2, 0.0231]
          - [3, -0.0141]
          - [4, 0.0029]
          - [5, 0.0108]
          - [6, 0.0009]
          - [7, 0.003]
          - [8, -0.0029]
          - [9, 0.0093]
          - [10, -0.0002]
          - [11, 0.0036]
          - [12, 0.0013]
          - [13, -0.0008]
          - [14, 0.0019]
          - [15, -0]
          - [16, -0.0008]
          - [17, 0.0017]

reproduce:
  command: "python3 findings/code/gaia-dr4-xp-lb2844-hot-subdwarf-confirmation/verify_xp_subdwarf.py"
  files:
    - path: "findings/code/gaia-dr4-xp-lb2844-hot-subdwarf-confirmation/xp_106d_1306361548360576.csv"
      label: "All 106 Gaia DR4 BP+RP XP Hermite coefficients vs. normal-star median"
    - path: "findings/code/gaia-dr4-xp-lb2844-hot-subdwarf-confirmation/verify_xp_subdwarf.py"
      label: "Reproducible spectral cosine-similarity and absolute-magnitude check"
  data_inputs: "ESA Gaia DR4 XpContinuousMeanSpectrum & GaiaSource (region=000/sector_001), SDSS, AllWISE"

credit:
  observed_by: "ESA Gaia DR4, SDSS, AllWISE"
  measured_by: "ESA Gaia DPAC, SDSS"
  found_by: "Bin Yang (@BinYang-tju) (unsupervised 106-D MPS Born machine)"

data:
  survey: "ESA Gaia DR4 XP Continuous Spectra + SDSS + AllWISE"
  release: "Gaia DR4 (Dec 2026), SDSS DR16, AllWISE"
  usage_rules: "Public archival Gaia DR4 XP coefficients and photometry"

known_check:
  date: "2026-12-28"
  sources:
    - "SIMBAD (CfA mirror)"
    - "NED"
    - "Gentile Fusillo et al. 2021 WD Catalog"
    - "LAMOST DR7"
    - "OpenAlex"
    - "arXiv"
    - "Skydex llms.txt"
  result: "SIMBAD lists LB 2844 as an unconfirmed hot-subdwarf candidate (`HS?`, no spectral type) and NED lists UV-excess star US 3440; 0 prior spectra, 0 GF21 WD records, 0 OpenAlex/arXiv papers, and 0 Skydex entries."

reported_to: "not yet"
---

## Plain-language summary
An unsupervised scan of 106-dimensional continuous Gaia DR4 spectra blindly singled out the faint ultra-blue star LB 2844 using spectral shape alone. Together with its newly tightened Gaia DR4 parallax placing it near absolute magnitude M_G = +3.55, the spectrum confirms it sits squarely on the extreme horizontal branch as a hot subdwarf candidate rather than a nearby white dwarf.

## Introduction
Hot subdwarf B/O stars are stripped helium-burning stellar cores whose steep blue continua distinguish them from main-sequence stars, yet many faint archival UV-excess entries (`LB 2844` / `US 3440`, tagged `HS?` in SIMBAD) have never received spectroscopic confirmation. Gaia DR4's 106-dimensional continuous BP+RP XP Hermite spectra enable unsupervised shape-only discovery of hot stripped stars across the sky.

## Methods
We independently $L_2$-normalized all 51 BP and 55 RP Hermite coefficients of 76,016 Gaia DR4 sources (removing flux, color, and parallax cues), trained a two-fold out-of-fold 106-D MPS Born machine exclusively on clean single stars (`classprob_dsc_combmod_star >= 0.99`, `RUWE <= 1.2`), and vetted the bright ($G\le 17.0, N=10,757$) tail against SIMBAD, NED, GF21, LAMOST, and arXiv.

## Results
`LB 2844` (`Gaia DR4 1306361548360576`) ranks at the 99.92nd percentile purely from its steeply blue-tilted BP Hermite profile ($c_1=-0.508$ vs. normal-star median $+0.063$, BP cosine similarity $0.787$; `RUWE=0.996`, `classprob_dsc_combmod_star=1.00`). Its Gaia DR4 parallax ($\varpi=0.211\pm 0.049$\,mas, $4.35\sigma$, $d\approx 4.7$\,kpc) yields $M_G\approx +3.55$ (uncorrected for low high-latitude extinction), $\sim 7$\,mag brighter than a white dwarf at $BP-RP=-0.345$ and matching SDSS colors ($u-g=-0.33, g-r=-0.42$) of a hot sdB/sdOB star.

## Discussion
Because $\varpi/\sigma_\varpi=4.35$ admits a $\sim 25\%$ distance uncertainty and Gaia XP resolution cannot resolve narrow He I/He II lines or small radial-velocity variations, `LB 2844` remains a high-confidence photometric+XP hot-subdwarf candidate rather than a full atmospheric solution ($T_{\mathrm{eff}}, \log g, \log y$). A single medium-resolution blue optical spectrum ($380\text{--}520$\,nm, $R\gtrsim 1,500$) will measure Balmer/He line profiles and test for a close compact or M-dwarf binary companion.
