---
id: gaia-dr4-three-bright-detached-dark-companions
name: "Gaia DR4 2057359913992473344 (TIC 202809316)"
batch_count: 3
short_description: "Three bright (G=7.5–12.1) detached Gaia DR4 ORBITAL_SB1 giants with 1.8–2.7 Msun dark companions and pure cool SEDs"
claim: "Three bright (G=7.46–12.14) detached Gaia DR4 astrometric+spectroscopic (ORBITAL_SB1) giants outside bh_two_body_orbit exhibit 106–975σ orbits around 1.79–2.74 Msun dark companion candidates, narrow vbroad (8.0–10.3 km/s), and single cool-star SEDs ruling out luminous hot companions."
claim_type: new discovery
kind: compact-object-binary-candidate
uat:
  - Astrometric binary stars
  - Spectroscopic binary stars
  - Compact binary stars
moving: false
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
  ra_deg: 304.524406
  dec_deg: 35.757327

identifiers:
  - "Gaia DR4 2057359913992473344"
  - "TIC 202809316"
  - "UCAC4 629-094969"
  - "Gaia DR4 5065286383666887680"
  - "HD 18220"
  - "TIC 279328387"
  - "Gaia DR4 6063600885398889344"
  - "UCAC3 68-210906"

summary_rows:
  - label: "Lead mass m2"
    value: "2.74 M☉"
    dim: "[2.53, 2.95] M☉ (119σ)"
  - label: "Brightest target"
    value: "HD 18220 (G=7.46)"
    dim: "m2=1.93 M☉ (975σ)"
  - label: "Detachment R1/RL"
    value: "0.16–0.40"
    dim: "Wide P=210–862 d"
  - label: "Rotational vbroad"
    value: "8.0–10.3 km/s"
    dim: "Pure cool-star SEDs"

viewer_data:
  plot:
    mode: spectrum
    title: "Normalized 0.23–11.6 μm SEDs: Pure Single Cool-Star Photospheres"
    x_label: "Wavelength λ (μm)"
    y_label: "log10(νFν / peak)"
    x_log: true
    series:
      - label: "Gaia DR4 2057359913992473344 (m2=2.74 M☉, 11 bands)"
        color: "#0072B2"
        points:
          - [0.481, -1.0249]
          - [0.5036, -0.8379]
          - [0.6218, -0.5086]
          - [0.7769, -0.2902]
          - [1.235, 0]
          - [1.662, -0.0318]
          - [2.159, -0.2158]
          - [3.3526, -0.6673]
          - [4.6028, -1.0874]
          - [11.561, -2.1793]
          - [22.088, -2.8573]
      - label: "HD 18220 / 5065286383666887680 (m2=1.93 M☉, 12 bands)"
        color: "#E69F00"
        points:
          - [0.1539, -5.2489]
          - [0.2316, -2.9324]
          - [0.5036, -0.2106]
          - [0.6218, -0.0955]
          - [0.7769, 0]
          - [1.235, -0.0287]
          - [1.662, -0.1129]
          - [2.159, -0.3409]
          - [3.3526, -0.8476]
          - [4.6028, -1.2053]
          - [11.561, -2.3908]
          - [22.088, -3.2212]

reproduce:
  command: "python3 findings/code/gaia-dr4-three-bright-detached-dark-companions/verify_detached.py"
  files:
    - path: "findings/code/gaia-dr4-three-bright-detached-dark-companions/catalog.csv"
      label: "Three-target detached Gaia DR4 ORBITAL_SB1 vetted catalog"
    - path: "findings/code/gaia-dr4-three-bright-detached-dark-companions/seds_detached_dark.csv"
      label: "11–12 band panchromatic observed SEDs (GALEX/PS1/Gaia/2MASS/AllWISE)"
    - path: "findings/code/gaia-dr4-three-bright-detached-dark-companions/verify_detached.py"
      label: "Reproducible Keplerian mass-function and SED summary script"
  data_inputs: "ESA Gaia DR4 nss_two_body_orbit, nss_masses, gaia_source; GALEX, PS1, 2MASS, AllWISE via VizieR"

credit:
  observed_by: "ESA Gaia DR4, GALEX, Pan-STARRS1, 2MASS, AllWISE"
  measured_by: "ESA Gaia DPAC, VizieR/CDS"
  found_by: "Bin Yang (@BinYang-tju)"

data:
  survey: "ESA Gaia DR4 + GALEX + Pan-STARRS1 + 2MASS + AllWISE"
  release: "Gaia DR4 (Dec 2026), GALEX AIS, PS1 DR2, AllWISE"
  usage_rules: "Public archival catalog astrometry, spectroscopy, and photometry"

known_check:
  date: "2026-12-28"
  sources:
    - "SIMBAD (CfA mirror)"
    - "NED"
    - "Gaia DR4 bh_two_body_orbit"
    - "OpenAlex"
    - "arXiv"
    - "AAVSO VSX"
    - "Skydex llms.txt"
  result: "0/3 in bh_two_body_orbit, OpenAlex, arXiv, or Skydex. A fourth system from our initial selection (Gaia DR4 4400243305273493248 / BD-05 4107) was excluded because OpenAlex returned a 2026 Research Note arguing for an ordinary luminous companion."

reported_to: "not yet"
---

## Plain-language summary
Three unusually bright giant stars in ESA Gaia DR4—including the naked-eye-adjacent star HD 18220 (G=7.46)—trace high-significance astrometric and spectroscopic orbits around invisible 1.8 to 2.7 solar-mass companions. Multi-wavelength light profiles from the ultraviolet to the mid-infrared show only single cool stars with no hint of a hot luminous partner, making them prime, easily observable targets for compact-object follow-up.

## Introduction
Wide detached astrometric+spectroscopic binaries (`ORBITAL_SB1`) in Gaia provide direct dynamical companion masses without tidal distortion biases, yet Gaia's official black-hole table (`bh_two_body_orbit`) focuses on the highest-mass systems. Vetting bright lower-mass-gap and heavy neutron-star candidates ($m_2\approx 1.8\text{--}2.7\,M_\odot$) with multi-wavelength SEDs isolates clean targets accessible to small-aperture high-resolution spectrographs.

## Methods
From Gaia DR4 `nss_masses` joined with `nss_two_body_orbit`, we selected high-significance ($106\text{--}975\sigma$) detached `ORBITAL_SB1` systems with $m_{2,\mathrm{lower}}>1.5\,M_\odot$ outside `bh_two_body_orbit`, independently verified Keplerian mass functions $f(M)$ and Eggleton Roche filling factors $R_1/R_L$, and assembled 11--12 band SEDs across GALEX, Pan-STARRS1, Gaia, 2MASS, and AllWISE. Literature vetting via OpenAlex caught a 2026 Research Note on a fourth candidate (`BD-05 4107` / `4400243305273493248`), which we dropped cleanly.

## Results
All three survivors are widely detached ($R_1/R_L=0.16\text{--}0.40$, consistent with Morris's prediction of $<2.4$\,mmag tidal amplitude and their low Gaia DR4 variability $\Delta G=0.02\text{--}0.06$\,mag), exhibit narrow rotational broadening ($\mathtt{vbroad}=8.0\text{--}10.3\,\mathrm{km\,s^{-1}}$), and match single $4,200\text{--}4,750$\,K photospheres across $0.23\text{--}11.6\,\mu\mathrm{m}$ (e.g., HD~18220 shows GALEX $NUV-G=8.2$).

| Gaia DR4 ID | SIMBAD Name | $G$ | $P_{\mathrm{orb}}$ (d) | Sig. | $f(M)$ ($M_\odot$) | $m_2$ ($M_\odot$) | $R_1/R_L$ | $\mathtt{vbroad}$ |
|---|---|---|---|---|---|---|---|---|
| `2057359913992473344` | `UCAC4 629-094969` | 12.14 | 404.95 | 119$\sigma$ | 0.817 | $2.74\,[2.53,2.95]$ | 0.16 | 10.3 km/s |
| `5065286383666887680` | `HD 18220` | 7.46 | 209.66 | 975$\sigma$ | 0.717 | $1.93\,[1.79,2.06]$ | 0.24 | 8.0 km/s |
| `6063600885398889344` | `UCAC3 68-210906` | 11.42 | 861.98 | 106$\sigma$ | 0.510 | $1.79\,[1.69,1.88]$ | 0.40 | 9.9 km/s |

## Discussion
While single cool-star SEDs rule out luminous hot companions, photometric SEDs and SB1 orbits cannot yet distinguish a dark neutron star or mass-gap black hole from a hierarchical inner pair of faint main-sequence stars ($M_a+M_b\approx 1.8\text{--}2.7\,M_\odot$ with small flux ratio relative to the giant primary). High-SNR echelle spectroscopy ($R\gtrsim 40,000$) in the blue/optical and near-IR—requiring under 10 minutes per target on a 2 m telescope—will decisively test for secondary absorption lines or confirm dark compact remnants.
