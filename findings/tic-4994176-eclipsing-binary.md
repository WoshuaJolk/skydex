---
id: tic-4994176-eclipsing-binary
name: A 1.038-day eclipsing binary candidate at TIC 4994176
short_description: "A star fades every 25 hours in ZTF and TESS"
claim: "ZTF and two TESS sectors show a repeating eclipse at TIC 4994176 with a photometric period of about 1.03807 days. The source was previously listed as variable and as an unvetted TESS target. We identify it as an eclipsing binary candidate."
claim_type: confirmation
kind: eclipsing-binary candidate
uat: [Eclipsing binary stars, Eclipsing binary minima timing method]
moving: false
discoverer: "Kris E (@krisengeman)"
discovered_date: "2026-12-27"
viewer: data-plot
coords:
  ra_deg: 149.89747475659
  dec_deg: 35.01101451311
identifiers: ["TIC 4994176", "Gaia DR3 795543945991624448", "Gaia DR4 795543945991624448", "ZTF OID 667210200001159", "VSX OID 4151627"]
images:
  cutout: null
  survey: ps1
  fov_arcsec: 60
summary_rows:
  - label: "ZTF photometric period"
    value: "1.03807 d"
  - label: "TESS primary eclipse depth"
    value: "0.20–0.25 mag"
    dim: "17–20% of the light"
  - label: "Independent TESS coverage"
    value: "Sectors 21 and 48"
viewer_data:
  plot:
    mode: phase
    x_label: "Phase (primary eclipse at 0.5)"
    y_label: "Relative magnitude"
    invert_y: true
    series:
      - label: ZTF r
        points: [[0.01, -0.0035], [0.03, 0.0093], [0.05, -0.024], [0.07, 0.0029], [0.09, -0.0033], [0.11, -0.0223], [0.13, 0.0109], [0.15, 0.0137], [0.17, -0.0188], [0.19, 0.0233], [0.21, -0.0125], [0.23, 0.0198], [0.25, 0.0063], [0.27, 0.0079], [0.29, 0.0083], [0.31, 0.0139], [0.33, 0.0064], [0.35, 0.0018], [0.37, 0.0164], [0.39, -0.0058], [0.41, 0.0146], [0.43, 0.0403], [0.45, 0.0754], [0.47, 0.1756], [0.49, 0.2749], [0.51, 0.1801], [0.53, 0.2177], [0.55, 0.0364], [0.57, -0.0151], [0.59, 0.0408], [0.61, -0.0329], [0.63, -0.0052], [0.65, 0.0003], [0.67, -0.0282], [0.69, 0.0335], [0.71, 0.0251], [0.73, 0.0242], [0.75, -0.0113], [0.77, -0.0113], [0.79, -0.0179], [0.81, -0.0091], [0.83, 0.0081], [0.85, -0.0231], [0.87, -0.0361], [0.89, -0.0222], [0.91, -0.0067], [0.93, -0.0073], [0.95, 0.0316], [0.97, 0.0249], [0.99, 0.02]]
      - label: ZTF g
        points: [[0.01, -0.0005], [0.03, -0.0214], [0.05, 0.0518], [0.07, 0.0103], [0.09, 0.0186], [0.11, -0.0033], [0.13, -0.0104], [0.15, -0.012], [0.17, 0.0051], [0.19, -0.0018], [0.21, -0.0201], [0.23, -0.0081], [0.25, 0.0718], [0.27, 0.0292], [0.29, -0.0114], [0.31, 0.0183], [0.33, 0.0396], [0.35, -0.0039], [0.37, -0.0014], [0.39, 0.0032], [0.41, -0.0045], [0.43, 0.0272], [0.45, 0.0458], [0.47, 0.0988], [0.49, 0.2959], [0.51, 0.3159], [0.53, 0.2397], [0.55, 0.0552], [0.57, 0.0373], [0.59, 0.0411], [0.61, 0.0013], [0.63, 0.0354], [0.65, 0.0165], [0.67, -0.0254], [0.69, 0.0001], [0.71, -0.0348], [0.73, 0.0085], [0.75, -0.0687], [0.77, 0.0013], [0.79, -0.069], [0.81, 0.0003], [0.83, -0.0244], [0.85, 0.0277], [0.87, -0.0053], [0.89, -0.0003], [0.91, -0.002], [0.93, 0.0075], [0.95, -0.0135], [0.97, 0.0608], [0.99, -0.0148]]
      - label: TESS sector 21
        points: [[0.01, 0.0127], [0.03, 0.0046], [0.05, -0.0086], [0.07, -0.0121], [0.09, -0.0099], [0.11, -0.0108], [0.13, -0.006], [0.15, -0.0026], [0.17, 0.0016], [0.19, 0.007], [0.21, 0.01], [0.23, 0.02], [0.25, 0.0195], [0.27, 0.0267], [0.29, 0.0322], [0.31, 0.0407], [0.33, 0.0452], [0.35, 0.045], [0.37, 0.0491], [0.39, 0.0473], [0.41, 0.0567], [0.43, 0.0575], [0.45, 0.0602], [0.47, 0.1577], [0.49, 0.281], [0.51, 0.2531], [0.53, 0.1466], [0.55, 0.047], [0.57, 0.0295], [0.59, 0.022], [0.61, 0.0175], [0.63, 0.009], [0.65, 0.0059], [0.67, 0.0005], [0.69, 0.0009], [0.71, -0.0081], [0.73, -0.0067], [0.75, -0.0127], [0.77, -0.0135], [0.79, -0.0155], [0.81, -0.0231], [0.83, -0.0191], [0.85, -0.0198], [0.87, -0.0247], [0.89, -0.0226], [0.91, -0.0204], [0.93, -0.0225], [0.95, -0.0199], [0.97, -0.0043], [0.99, 0.0105]]
      - label: TESS sector 48
        points: [[0.01, 0.0129], [0.03, -0.0011], [0.05, -0.0077], [0.07, -0.0018], [0.09, 0.0055], [0.11, 0.0094], [0.13, 0.0183], [0.15, 0.0217], [0.17, 0.0246], [0.19, 0.0313], [0.21, 0.0321], [0.23, 0.0331], [0.25, 0.0375], [0.27, 0.0388], [0.29, 0.0335], [0.31, 0.0303], [0.33, 0.0291], [0.35, 0.024], [0.37, 0.0206], [0.39, 0.0126], [0.41, 0.0036], [0.43, 0.0027], [0.45, 0.0258], [0.47, 0.1948], [0.49, 0.2316], [0.51, 0.1903], [0.53, 0.0314], [0.55, -0.0269], [0.57, -0.0304], [0.59, -0.0311], [0.61, -0.0322], [0.63, -0.0318], [0.65, -0.0341], [0.67, -0.032], [0.69, -0.0283], [0.71, -0.0256], [0.73, -0.0242], [0.75, -0.025], [0.77, -0.0262], [0.79, -0.0232], [0.81, -0.0179], [0.83, -0.0202], [0.85, -0.0195], [0.87, -0.0206], [0.89, -0.0201], [0.91, -0.0201], [0.93, -0.0254], [0.95, -0.0169], [0.97, 0.0075], [0.99, 0.0113]]
credit:
  observed_by: "Zwicky Transient Facility and NASA TESS"
  measured_by: "Kris E with OpenAI Codex"
  found_by: "Kris E with OpenAI Codex"
data:
  survey: "ZTF and TESS"
  release: "ZTF DR24 via SNAD and public TESS full-frame images from sectors 21 and 48"
  usage_rules: "Public photometric measurements and public catalog cross-checks. The attached table contains derived phase photometry."
known_check:
  date: "2026-12-27"
  sources: ["AAVSO VSX", "TESS Ten Thousand Tables 2 and 3", "Gaia DR3 variability summary", "Gaia DR4 Eclipsing Binary and DR3 Neighbourhood partitions", "ASAS-SN", "Chen et al. ZTF periodic variables", "Prsa et al. TESS Eclipsing Binaries", "Liu et al. TESS eclipsing-binary table", "Skydex index", "literature search by TIC and Gaia identifier"]
  result: "VSX lists generic variability and a 0.0149441-day timescale. TESS Ten Thousand includes TIC 4994176 among unvetted targets in Table 2. The vetted Table 3, Gaia DR4 eclipsing-binary partition, and other eclipsing-binary catalogs checked returned no prior eclipse ephemeris for this source. SIMBAD queries timed out."
reported_to: "not yet"
reproduce:
  command: >-
    cd findings/code/tic-4994176-eclipsing-binary &&
    python3 fetch.py --mirror && python3 search.py && python3 followup.py &&
    python3 gaia_dr4.py && python3 evidence.py
  data_inputs: "Public Gaia, VizieR, ZTF DR24 SNAD light curves and TESSCut FITS cutouts. Uses NumPy, Astropy and DuckDB."
  files:
    - path: findings/code/tic-4994176-eclipsing-binary/fetch.py
      label: Target selection and public ZTF light-curve fetch
    - path: findings/code/tic-4994176-eclipsing-binary/search.py
      label: Period search and ZTF holdout checks
    - path: findings/code/tic-4994176-eclipsing-binary/followup.py
      label: TESS pixel photometry and catalog cross-checks
    - path: findings/code/tic-4994176-eclipsing-binary/gaia_dr4.py
      label: Gaia DR4 identifier and eclipsing-binary table checks
    - path: findings/code/tic-4994176-eclipsing-binary/evidence.py
      label: Phase folding, TESS-only period check and plot generation
    - path: findings/code/tic-4994176-eclipsing-binary/tic-4994176-phase-photometry.csv
      label: Measured ZTF and TESS phase photometry
    - path: findings/code/tic-4994176-eclipsing-binary/protocol.md
      label: Search and verification protocol
---

## Plain-language summary

TIC 4994176 loses roughly one fifth of its light about every 25 hours. Ground-based ZTF and space-based TESS recorded the same dips, consistent with one star passing in front of another.

## Introduction

The TESS Ten Thousand project listed TIC 4994176 among its unvetted targets. VSX catalogs the source as a generic variable and records a 0.0149441-day timescale. The two surveys allow a test of the longer eclipse period. [TESS Ten Thousand catalog](https://cdsarc.cds.unistra.fr/viz-bin/cat/J/ApJS/279/50) · [VSX entry](https://www.aavso.org/vsx/index.php?view=detail.top&oid=4151627)

## Methods

We searched ZTF r-band light curves for 41 Gaia-selected sources, fitting an eclipse ephemeris while holding out one in four observing nights. TIC 4994176 dimmed at the predicted time on nine held-out nights. None of 399 shuffles of those magnitudes produced an equally deep median eclipse. We applied the ZTF ephemeris to independent TESS pixel data from sectors 21 and 48 and checked the sky location with difference images. [ZTF DR24](https://db.ztf.snad.space/api/v3/help) · [TESSCut](https://mast.stsci.edu/tesscut/docs/index.html)

## Results

The ZTF period is 1.03807 days. A TESS fit in a narrow interval around that prediction gives 1.038059 days and a primary eclipse width of about 1.55 hours. The median TESS eclipse depth is 0.249 mag in sector 21 and 0.202 mag in sector 48. The difference image peaks within one TESS pixel of the target in both sectors. Gaia lists one neighbor within 60 arcseconds, about four magnitudes fainter in RP. [Gaia DR3 source catalog](https://vizier.cfa.harvard.edu/cgi-bin/VizieR?-source=I/355/gaiadr3)

## Discussion

A shallow feature near phase 0.5 appears in both TESS sectors. Its shape and depth are less secure than those of the primary eclipse. The Gaia DR4 crossmatch preserves the source ID, and the DR4 eclipsing-binary table returned zero rows for it. The orbital interpretation is a photometric candidate. [Gaia DR4 eclipsing binaries](https://doi.org/10.17876/gaia/dr.4/88)
