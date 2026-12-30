---
id: toi-2758-gaia-tess-period-test
name: TOI-2758.01
short_description: "Nine Gaia measurements came from three visits. TESS distinguishes the two proposed periods."
claim: "All three Gaia visits inside the 1.4914-day model also fall inside the published 4.5303-day transit windows. In four TESS sectors only the longer prediction consistently finds deep dips. The shorter period is consistent with a sampling alias."
claim_type: audit
kind: exoplanet
uat: ["Exoplanets", "Photometry"]
status: candidate
moving: false
discoverer: "David Hodge (@davidhodge)"
github: ["davidhodge"]
discovered_date: "2026-12-30"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 104.240485
  dec_deg: -16.746469
identifiers: ["TOI-2758.01", "TIC 147034452", "Gaia DR3 2947615168824073984", "Gaia DR4 2947615168824073984", "2MASS J06565773-1644474"]
summary_rows:
  - label: "Gaia measurements"
    value: "3 visits in 3 bands"
  - label: "4.5303-day prediction"
    value: "2.88% median loss in 12 windows"
  - label: "1.4914-day prediction"
    value: "0.044% median loss in 52 windows"
credit:
  observed_by: "NASA TESS and ESA/Gaia/DPAC"
  measured_by: "David Hodge using Skyhunt with OpenAI Codex"
  found_by: "TESS and the earlier CTOI work of Olmschenk et al. (2021). Binnenfeld et al. (2026) identify the Gaia counterpart. This audit tests their published predictions."
data:
  survey: "TESS two-minute SPOC photometry and Gaia DR4"
  release: "TESS sectors 87, 108, 109 and 110 via MAST. Gaia DR4 transit parameters and public epoch photometry."
  usage_rules: "Derived measurements with links to the original public products and credit to NASA TESS, MAST, Caltech/IPAC and ESA/Gaia/DPAC."
known_check:
  date: "2026-12-30"
  sources:
    - "NASA Exoplanet Archive, ExoFOP-TESS and the TESS SPOC light curves"
    - "Gaia DR4 and Binnenfeld et al. (2026), arXiv 2612.03385, entry 765"
    - "Skydex, arXiv and Santa Cruz Carrión's source catalog on Zenodo, record 25446210"
  result: "The source and both periods are already public. This is a test of visit overlap and predictive performance. I found no earlier Skydex report for this target. Broader searches of SIMBAD, OpenAlex and the Zenodo index were incomplete. No priority or planet validation is claimed."
reported_to: "not yet"
reproduce:
  command: "python3 -B findings/code/toi-2758-gaia-tess-period-test/verify.py"
  files:
    - path: findings/code/toi-2758-gaia-tess-period-test/chart.csv
      label: "Plot values and the number of events per bin"
    - path: findings/code/toi-2758-gaia-tess-period-test/chart-events.csv
      label: "Corrected-light measurements in each plotted bin"
    - path: findings/code/toi-2758-gaia-tess-period-test/visits.csv
      label: "Offsets in minutes for each Gaia visit and band"
    - path: findings/code/toi-2758-gaia-tess-period-test/windows.csv
      label: "Every predicted center, coverage and both flux measurements"
    - path: findings/code/toi-2758-gaia-tess-period-test/grid.csv
      label: "Period and phase searches by flux product and sector"
    - path: findings/code/toi-2758-gaia-tess-period-test/injections.csv
      label: "Recovery of extra dips at twelve placements per sector"
    - path: findings/code/toi-2758-gaia-tess-period-test/verify.py
      label: "Check the reduced tables with the Python standard library"
    - path: findings/code/toi-2758-gaia-tess-period-test/recompute.py
      label: "Repeat the measurements from public archive files"
    - path: findings/code/toi-2758-gaia-tess-period-test/inputs.csv
      label: "Public TESS products, byte counts and SHA-256 digests"
    - path: findings/code/toi-2758-gaia-tess-period-test/README.md
      label: "Selection, catalog queries, interpretation and data credits"
    - path: findings/code/toi-2758-gaia-tess-period-test/FILES.sha256
      label: "Checksums of the supporting files"
  data_inputs: "All reduced inputs are included. A second script accepts four original light curves and the public Gaia epoch table as described in README.md."
viewer_data:
  plot:
    made_from: {"file": "findings/code/toi-2758-gaia-tess-period-test/chart.csv", "x": "minutes", "line": ["TOI_percent", "Gaia_percent"]}
    mode: "scatter"
    x_label: "Minutes from predicted center"
    y_label: "TESS light lost (%)"
    series:
      - label: "4.5303 days"
        style: line
        points:
          [[-120, -0.118], [-105, 0.113], [-90, -0.141], [-75, 1.196], [-60, 2.404], [-45, 2.548], [-30, 2.877], [-15, 2.831],
           [0, 3.055], [15, 3.266], [30, 2.652], [45, 2.382], [60, 1.886], [75, 0.304], [90, -0.064], [105, -0.142],
           [120, -0.029]]
      - label: "1.4914 days"
        style: line
        points:
          [[-120, 0.008], [-105, -0.033], [-90, -0.014], [-75, 0.068], [-60, -0.123], [-45, -0.041], [-30, 0.024], [-15, -0.05],
           [0, 0.061], [15, 0.122], [30, 0.015], [45, -0.043], [60, -0.061], [75, 0.034], [90, 0.004], [105, 0.096],
           [120, 0.196]]
---

## Plain-language summary

Two catalogs predict different days for the same star to dim. At first glance the shorter period has nine supporting measurements from Gaia. They came from three visits, with Gaia measuring three bands during each visit. The longer period predicts a dip on all three dates too.

TESS supplies the missing test. It watched many more dates on which the shorter period alone predicts a dip. Those dips are absent at comparable depth.

## Introduction

[TOI-2758.01](https://exofop.ipac.caltech.edu/tess/target.php?id=147034452) is a known planet candidate. The [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/) lists 4.5302876 days. The [Gaia DR4 planetary transit table](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_planetary_transit.html) lists 1.4914021 days for the same source. [Binnenfeld et al.](https://arxiv.org/abs/2612.03385) identify the match and describe how sparse sampling can give alternative periods. The ratio is 3.038, slightly more than three.

## Methods

I held both predictions fixed, converted Gaia's timescale to the one used for TESS and counted the actual visits in each predicted transit. All nine Gaia measurements inside the shorter prediction fall inside the longer prediction. The three visits have detector flags. A strict cut removes all three, so their brightness alone carries little weight in this test.

For TESS I required well sampled observations at the predicted center and on both sides. I excluded short-period windows overlapping a buffer around the known dips. Of 24 long-period and 71 short-period predictions, 12 and 52 respectively passed. The plot compares corrected TESS light at the same minutes from each prediction. Its 15-minute bins use a common baseline and take the median over events. The center bin has 12 and 46 events under these additional coverage cuts.

## Results

The 12 longer-period windows each show more than 2.51% loss in corrected light. The largest loss among 52 short-period windows is 0.504%. Direct aperture light gives the same separation, with medians of 2.262% and 0.043%.

Even after allowing the short period to vary by 2% in either direction and testing all phases on a two-minute grid, the strongest repeated drop outside the known transits is 0.283% or less in any sector. For a sensitivity check I added 1.066% artificial dips to the measured flux at twelve different phases in each sector. All 48 placements were recovered within 14.1 minutes in both flux products. The products share the same exposures.

## Discussion

The longer period predicts the observed deep events. The shorter one is consistent with a sampling alias, where a few visits happen to fit more than one repeating pattern. This illustrates the [Gaia team's caution about using these periods for predictions](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_pt/ssec_cu7var_pt_qa.html).

The tests concern deep dips with similar durations. A shallower signal, a change with wavelength or a different eclipse shape could escape this test. The injected dips entered the extracted light curves, so this checks timing coverage and the analysis only. A blended or eclipsing stellar source remains possible. The planet-candidate status is unchanged.
