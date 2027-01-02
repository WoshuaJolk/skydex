---
id: hi-line-shape-star-formation
discoverer: "@citizenlee"
discovered_date: "2027-01-02"
moving: false
viewer: data-plot
name: What a second radio telescope tells us about star formation
short_description: "A second look at hydrogen slightly improves predictions of how fast galaxies form stars"
claim: "Adding FAST line shape to a model already using Arecibo shape reduced squared prediction error for log UV plus infrared star formation rate by 1.71% in 1,682 held-out galaxies. The gain borders on zero in sky resampling and depends on the photometry."
claim_type: measurement
kind: Multiwavelength prediction test
topic: extragalactic
uat: ["H I line emission", "Star formation", "Radio spectroscopy"]
hunt: multiwavelength-galaxy-connections
summary_rows:
  - label: Galaxies in two sky regions
    value: "6,755 training · 1,682 test"
    dim: "Same test galaxies for both telescopes"
  - label: Mean squared error
    value: "0.16482 to 0.16200 dex²"
    dim: "Adding FAST after Arecibo"
  - label: Gain after adding optical color
    value: "0.58%"
    dim: "The result depends on other available data"
credit:
  observed_by: "FAST FASHI, Arecibo ALFALFA, SDSS, GALEX and WISE"
  measured_by: "Zhang et al., Haynes et al., Durbala et al. and the NASA-Sloan Atlas team"
  found_by: "OpenAI Codex performed the search, statistical analysis, review and writing for @citizenlee."
data:
  survey: "FASHI, ALFALFA, SDSS, WISE and GALEX"
  release: "FASHI DR2 Tables 2–3, ALFALFA alpha.100, Durbala et al. (2020) Tables 1–2, NASA-Sloan Atlas v1_0_1"
  usage_rules: "Public survey measurements. Credits, file locations and selection in README.md."
known_check:
  date: "2027-01-02"
  sources: ["Skydex entries and pull requests", "Yu, Ho and Wang 2022", "FASHI DR2 paper", "arXiv", "OpenAlex", "Zenodo"]
  result: "HI profile shape and star formation are already linked in ALFALFA. I found no earlier test of the incremental FAST width ratio on held-out galaxies observed by both telescopes. This is a catalogue prediction experiment."
reported_to: "not yet"
reproduce:
  command: python3 findings/code/hi-line-shape-star-formation/check.py
  data_inputs: "Attached test predictions. README.md gives the full fit and secondary NASA-Sloan Atlas check from public tables."
  files:
    - path: findings/code/hi-line-shape-star-formation/README.md
      label: Study design, sources and rerun instructions
    - path: findings/code/hi-line-shape-star-formation/inputs.csv
      label: Public catalogues and file checks
    - path: findings/code/hi-line-shape-star-formation/prepare.py
      label: Rebuild the matched galaxies and neighbor flags
    - path: findings/code/hi-line-shape-star-formation/predict.py
      label: Fit on Spring and score on Fall
    - path: findings/code/hi-line-shape-star-formation/check.py
      label: Verify predictions, bins and sky tests offline
    - path: findings/code/hi-line-shape-star-formation/blocks.py
      label: Refit on paired resamples of sky regions
    - path: findings/code/hi-line-shape-star-formation/extra.py
      label: Trace the extreme rate and switch UV photometry
    - path: findings/code/hi-line-shape-star-formation/holdout.csv
      label: All 1,682 test galaxies with four predictions
    - path: findings/code/hi-line-shape-star-formation/models.csv
      label: Primary result and sensitivity fits
    - path: findings/code/hi-line-shape-star-formation/bins.csv
      label: Mean and median rate residuals by line shape
    - path: findings/code/hi-line-shape-star-formation/sky.csv
      label: Regional resampling and leave-one-region-out tests
    - path: findings/code/hi-line-shape-star-formation/refit.csv
      label: Regional bootstrap including new training fits
    - path: findings/code/hi-line-shape-star-formation/outlier.csv
      label: AGC 1242 and its NASA-Sloan Atlas UV fit
    - path: findings/code/hi-line-shape-star-formation/aperture.csv
      label: Same galaxies under five rate estimates
viewer_data:
  plot:
    made_from: {"file": "findings/code/hi-line-shape-star-formation/bins.csv", "x": "fifth", "y": ["mean"], "err": "se", "by": "survey"}
    mode: "scatter"
    x_label: "Line widening (fifth)"
    y_label: "Excess log rate (dex)"
    series:
      - label: "FAST"
        style: points
        points:
          [[1, -0.07431, 0.01767], [2, -0.04098, 0.02926], [3, -0.01355, 0.01818], [4, 0.06138, 0.01798], [5, 0.10547, 0.02437]]
      - label: "Arecibo"
        style: points
        points:
          [[1, -0.03895, 0.03065], [2, -0.00446, 0.01838], [3, -0.01822, 0.01908], [4, -0.00723, 0.01853], [5, 0.10676, 0.02134]]
---

## Plain-language summary

A galaxy’s hydrogen gives off a radio signal whose shape depends on how its gas moves. Measuring that shape with a second telescope helped predict how quickly galaxies form stars, though the improvement was small enough to depend on how we measured their light.

## Introduction

[Yu, Ho and Wang](https://arxiv.org/abs/2203.13405) linked the shape of the hydrogen line to star formation using Arecibo spectra. How much can [FAST](https://arxiv.org/abs/2606.31539) add for the very same galaxies?

## Methods

I trained on 6,755 galaxies in the spring sky and tested on 1,682 in the fall sky, predicting [Durbala et al.’s](https://arxiv.org/abs/2011.02588) log star formation rate from ultraviolet and infrared light. I included stellar and gas mass, distance, apparent flattening, signal strength and both line widths at half peak. For each survey I measured how much wider the line gets at a fifth of its peak, using log₁₀(W20/W50 − 1).

## Results

The chart groups test galaxies into fifths by excess widening for each telescope separately. It shows mean log rate above the baseline prediction, with one standard error. The difference between the highest and lowest FAST groups was 0.180 dex, a factor of 1.51 in relative rate.

Adding FAST shape after Arecibo shape cut mean squared error by 1.71%. Resampling 5° sky cells and refitting gave a central 95% range of 0.02% to 3.78%. With 20° cells the range included zero.

| Check | Error reduction |
|---|---:|
| Omit AGC 1242, an extreme ultraviolet fit | 2.23% |
| Include optical color | 0.58% |
| Predict the infrared rate alone | 2.85% |
| Predict the ultraviolet rate alone | −0.04% |

## Discussion

AGC 1242 accounts for 23% of the squared error before adding FAST shape. Its extreme rate traces to a 1.58σ ultraviolet flux in the [NASA-Sloan Atlas](https://www.sdss4.org/dr17/manga/manga-target-selection/nsa/).

Among 1,539 test galaxies with two usable ultraviolet measurements, switching from a fitted profile to aperture photometry cut the gain from 2.60% to 1.39%. Dust, selection and differences in how the surveys fit line edges could all contribute. A decisive test would measure both radio spectra identically and predict star formation from independent hydrogen emission-line measurements.
