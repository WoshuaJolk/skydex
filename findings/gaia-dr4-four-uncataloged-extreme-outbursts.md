---
id: gaia-dr4-four-uncataloged-extreme-outbursts
name: "Gaia DR4 5600451403391956480 (TIC 129084014)"
batch_count: 4
short_description: "Four uncataloged Gaia DR4 outbursts (2.1–3.6 mag, 0 SIMBAD/VSX) led by a dusty W1-W2=+0.94 mid-IR eruptor"
claim: "Four astrometrically clean (RUWE<=1.10), Gaia-unclassified sources from an exhaustive 296.7M-star Gaia DR4 blind scan exhibit 2.11–3.56 mag optical outbursts with zero prior SIMBAD, VSX, ASAS-SN, or literature records, led by a dusty mid-IR excess source (W1-W2=+0.94, 14-band SED)."
claim_type: new discovery
kind: uncataloged-eruptive-variable-candidate
uat:
  - Eruptive variable stars
  - Transient sources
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
  ra_deg: 118.609929
  dec_deg: -28.629028

identifiers:
  - "Gaia DR4 5600451403391956480"
  - "TIC 129084014"
  - "WISEA J075426.37-283744.5"
  - "Gaia DR4 170329679884731008"
  - "Gaia DR4 5834715721684869120"
  - "Gaia DR4 5870122744876118400"

summary_rows:
  - label: "Amplitude ΔG"
    value: "2.11–3.56 mag"
    dim: "67–136 Gaia DR4 epochs"
  - label: "Lead mid-IR color"
    value: "W1 − W2 = +0.94"
    dim: "Mid-IR/opt νFν = 7.3×"
  - label: "Astrometry"
    value: "RUWE = 1.01–1.10"
    dim: "Unblended single sources"
  - label: "Prior variable records"
    value: "0 SIMBAD · 0 VSX"
    dim: "0 OpenAlex · 0 arXiv"

viewer_data:
  plot:
    mode: spectrum
    title: "Gaia DR4 5600451403391956480: 14-Band Observed SED (0.48–11.6 μm)"
    x_label: "Wavelength λ (μm)"
    y_label: "log10(νFν / optical νFν)"
    x_log: true
    series:
      - label: "Observed SED (PS1 + Gaia + 2MASS + AllWISE, W1-W2=+0.94)"
        color: "#D55E00"
        points:
          - [0.481, -0.5364]
          - [0.5036, -0.3945]
          - [0.617, 0]
          - [0.6218, -0.2368]
          - [0.752, 0.1297]
          - [0.7769, 0.0426]
          - [0.866, 0.3696]
          - [1.235, 0.7591]
          - [1.662, 0.5533]
          - [2.159, 0.8353]
          - [3.3526, 0.8626]
          - [4.6028, 0.8441]
          - [11.561, 0.7642]
          - [22.088, 0.7746]

reproduce:
  command: "python3 findings/code/gaia-dr4-four-uncataloged-extreme-outbursts/verify_outbursts.py"
  files:
    - path: "findings/code/gaia-dr4-four-uncataloged-extreme-outbursts/catalog.csv"
      label: "Four-target uncataloged Gaia DR4 outburst catalog"
    - path: "findings/code/gaia-dr4-four-uncataloged-extreme-outbursts/sed_5600451403391956480.csv"
      label: "14-band panchromatic observed SED of lead source 5600451403391956480"
    - path: "findings/code/gaia-dr4-four-uncataloged-extreme-outbursts/verify_outbursts.py"
      label: "Reproducible variability and mid-IR excess check"
  data_inputs: "ESA Gaia DR4 VariSummary (100% 1,788 shards, 296,695,703 clean stars), Pan-STARRS1, 2MASS, AllWISE, LAMOST DR7"

credit:
  observed_by: "ESA Gaia DR4, Pan-STARRS1, 2MASS, AllWISE, LAMOST"
  measured_by: "ESA Gaia DPAC, VizieR/CDS"
  found_by: "Bin Yang (@BinYang-tju) (unsupervised continuous B-spline MPS Born machine)"

data:
  survey: "ESA Gaia DR4 + Pan-STARRS1 + 2MASS + AllWISE"
  release: "Gaia DR4 (Dec 2026), AllWISE, PS1 DR2"
  usage_rules: "Public archival catalog photometry and variability summaries"

known_check:
  date: "2026-12-28"
  sources:
    - "SIMBAD (CfA mirror)"
    - "NED"
    - "AAVSO VSX"
    - "ASAS-SN Variable Stars"
    - "ALeRCE/ZTF"
    - "OpenAlex"
    - "arXiv"
    - "Skydex llms.txt"
  result: "0/4 have any SIMBAD, VSX, ASAS-SN, OpenAlex, arXiv, or Skydex records (`170329679884731008` has 2 unclassified ZTF stellar alerts). A fifth candidate (`461733761991598592`) was dropped because SIMBAD flagged `TYC 3714-1066-1` 5.03\" away."

reported_to: "not yet"
---

## Plain-language summary
Scanning all 296.7 million stars in ESA Gaia DR4 without supervision uncovered four previously uncataloged sources that brightened or faded by 2.1 to 3.6 magnitudes—more than a 7- to 26-fold change in light—yet appear in no variable-star catalog or scientific paper. The lead target glows brightly in the mid-infrared, pointing to warm circumstellar dust, a young eruptive star, or an obscured active nucleus.

## Introduction
Supervised survey classifiers miss rare eruptive events whose light-curve shapes fall outside predefined templates, leaving genuine large-amplitude transients hidden in `UNCLASSIFIED` archive pools. Unsupervised anomaly detection across the entire Gaia DR4 `VariSummary` archive recovers extreme coherent outbursts while rejecting crowded-field artifacts.

## Methods
We streamed all 1,788 official Gaia DR4 `VariSummary` Parquet shards (296,695,703 clean stars with $N_G\ge 25$) through an unsupervised continuous B-spline MPS Born machine trained on 40,000 all-sky stars, enforced six-flag astrometric cleanliness (`RUWE <= 1.10`, unblended), and cross-matched the top `UNCLASSIFIED` tail against 11--13 archives plus SIMBAD, NED, OpenAlex, and arXiv. We dropped one additional candidate (`461733761991598592`) during reality vetting because a bright Tycho star (`TYC 3714-1066-1`) sits $5.03''$ away.

## Results
All four clean targets exhibit multi-magnitude optical excursions over 4.8--5.4 years of Gaia DR4 monitoring with smooth coherent variability ($\mathcal{A}_G=0.0065\text{--}0.54$). Lead target `5600451403391956480` ($\Delta G=2.56$\,mag, 106 epochs) displays a strong mid-IR excess ($W1-W2=+0.94$\,mag, mid-IR/optical $\nu F_\nu$ ratio $7.3\times$), while `170329679884731008` is a bright northern-sky target ($G=14.03$) with an archival LAMOST DR7 stellar spectrum but zero prior variable-star records.

| Gaia DR4 ID | RA, Dec (deg) | $G$ range (mag) | $\Delta G$ | $N_G$ | $\mathcal{A}_G$ | RUWE | Key Multi-Wavelength Feature |
|---|---|---|---|---|---|---|---|
| `5600451403391956480` | 118.610, $-28.629$ | 18.10–20.66 | 2.56 | 106 | 0.104 | 1.10 | AllWISE $W1-W2=+0.94$ (14-band SED) |
| `170329679884731008` | 60.107, $+32.591$ | 11.85–14.04 | 2.19 | 67 | 0.541 | 1.01 | Bright N-sky, LAMOST DR7 star |
| `5834715721684869120` | 241.088, $-59.323$ | 15.17–17.28 | 2.11 | 77 | 0.0065 | 1.05 | Ultra-smooth 4.8-yr evolution |
| `5870122744876118400` | 204.131, $-58.705$ | 16.67–20.23 | 3.56 | 136 | 0.228 | 1.01 | Extreme 3.56-mag burst (0 IR/X-ray) |

## Discussion
Without epoch-level spectroscopic classification during outburst, these four uncataloged sources could represent FUor/EXor young stellar outbursts, long-timescale cataclysmic variables, microlensing/dust-dipping events, or obscured flaring AGN (especially for `5600451403391956480`). Low-resolution optical/NIR spectroscopy (immediately feasible on 1–2 m telescopes for bright northern `170329679884731008` and southern `5834715721684869120`) plus Gaia DR4 epoch light-curve inspection will establish their physical classes.
