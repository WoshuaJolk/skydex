---
parent: gaia-four-block-periods
id: 28-more-short-cycles
title: 28 more short cycles compared with Gaia classifier frequencies
kind: follow-up
author: Xinghang Yu (@bestdo77)
date: '2026-12-29'
summary: All 28 candidate cycles improve held-out predictions in four Gaia time blocks. TESS or ZTF independently recovers 12. One Gaia half favours a competing peak in one field.
reproduce:
  command: python3 findings/followups/gaia-four-block-periods/code/28-more-short-cycles/verify.py
  files:
    - path: findings/followups/gaia-four-block-periods/code/28-more-short-cycles/fold.csv
      label: The numbers in the chart
    - path: findings/followups/gaia-four-block-periods/code/28-more-short-cycles/README.md
      label: Methods and archive queries
    - path: findings/followups/gaia-four-block-periods/code/28-more-short-cycles/gaia.csv
      label: Relative Gaia G measurements
    - path: findings/followups/gaia-four-block-periods/code/28-more-short-cycles/verify.py
      label: Repeat the Gaia searches
    - path: findings/followups/gaia-four-block-periods/code/28-more-short-cycles/catalog.csv
      label: Full supplemental catalog
    - path: findings/followups/gaia-four-block-periods/code/28-more-short-cycles/external.csv
      label: External period checks
    - path: findings/followups/gaia-four-block-periods/code/28-more-short-cycles/blocks.py
      label: Repeat four-block predictions
    - path: findings/followups/gaia-four-block-periods/code/28-more-short-cycles/quarters.csv
      label: Gains in each held-out block
  data_inputs: ESA Gaia DR4 relative G measurements and NASA TESS images via MAST, with ZTF photometry via IRSA
evidence:
  - label: Additional fields
    value: "28"
  - label: External peak matches
    value: "12"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/gaia-four-block-periods/code/28-more-short-cycles/fold.csv", "x": "phase", "y": ["bright"], "err": "error"}
    mode: "scatter"
    x_label: "Cycle phase"
    y_label: "Relative brightness (mag)"
    series:
      - label: "Gaia G"
        style: points
        points:
          [[0, 0.0145, 0.0051], [0.0089, 0.0185, 0.0051], [0.043, 0.0545, 0.0088], [0.0586, 0.0663, 0.0063], [0.0588, 0.0617, 0.004], [0.0706, 0.054, 0.0074], [0.0747, 0.0713, 0.0081], [0.0758, 0.0529, 0.0082],
           [0.1027, 0.0672, 0.006], [0.1062, 0.0875, 0.0083], [0.1222, 0.0768, 0.0051], [0.1313, 0.08, 0.0048], [0.1527, 0.0919, 0.0055], [0.1539, 0.079, 0.0066], [0.1691, 0.0928, 0.0064], [0.1697, 0.0897, 0.0069],
           [0.201, 0.0923, 0.0064], [0.2133, 0.0913, 0.0078], [0.2168, 0.1037, 0.0033], [0.2259, 0.0964, 0.0053], [0.2309, 0.1468, 0.1093], [0.279, 0.0739, 0.0044], [0.2949, 0.066, 0.0087], [0.3362, 0.0589, 0.0103],
           [0.357, 0.0594, 0.0266], [0.3721, 0.0473, 0.0064], [0.3956, 0.0174, 0.0073], [0.4107, 0.0033, 0.0085], [0.4342, 0.0125, 0.0086], [0.4501, 0.0087, 0.0046], [0.4586, -0.0167, 0.0097], [0.4599, 0.0359, 0.035],
           [0.4658, 0.009, 0.0041], [0.4732, -0.0084, 0.0048], [0.475, -0.0019, 0.005], [0.5106, -0.0183, 0.0033], [0.5112, -0.017, 0.005], [0.5122, -0.0152, 0.0093], [0.5289, -0.0271, 0.0068], [0.541, -0.0283, 0.0055],
           [0.543, -0.0522, 0.0051], [0.5597, -0.0432, 0.0124], [0.5893, -0.0536, 0.0054], [0.5901, -0.0474, 0.005], [0.599, -0.0433, 0.0061], [0.6068, -0.0338, 0.0088], [0.6149, -0.0509, 0.0093], [0.6352, -0.0655, 0.007],
           [0.638, -0.0587, 0.0069], [0.6392, -0.0211, 0.0472], [0.6533, -0.0574, 0.0056], [0.6676, -0.0626, 0.007], [0.6681, -0.0558, 0.0062], [0.6832, -0.0859, 0.0162], [0.6929, -0.0579, 0.0072], [0.7147, -0.0716, 0.0041],
           [0.7331, -0.0648, 0.0046], [0.746, -0.0708, 0.0046], [0.7472, -0.0678, 0.0092], [0.7627, -0.0645, 0.0091], [0.8078, -0.0645, 0.0148], [0.8229, -0.051, 0.0082], [0.8626, -0.0504, 0.0062], [0.9028, -0.0411, 0.0065],
           [0.9133, -0.0244, 0.0065], [0.9193, -0.0291, 0.0084], [0.9503, -0.0075, 0.0076], [0.9566, -0.0064, 0.0065], [0.9644, 0.0019, 0.0059], [0.9772, 0.0089, 0.0103], [0.9808, 0.0054, 0.0061], [0.9959, 0.0114, 0.0037]]
---

## Findings

I applied the four-block test from this collection to 28 additional stars. Their strongest short cycles differ from both the Lomb–Scargle and hybrid frequencies in the [Gaia DR4 classifier feature table](https://gea.esac.esa.int/archive/). I selected them for this disagreement, so the sample cannot measure the catalog error rate.

The [supplemental catalog](https://github.com/macrogrants/skydex/blob/main/findings/followups/gaia-four-block-periods/code/28-more-short-cycles/catalog.csv) keeps these 28 fields separate from the original 126. It lists the preferred and competing frequencies, evidence by survey and nearby Gaia sources.

## Four-block test

I split each time series into four nearly equal groups by date order. At the period and harmonic order selected from the full series, I fitted three groups and predicted the fourth. Relative to predicting the training mean, all 112 held-out groups showed smaller weighted squared errors. The smallest pooled reduction was 76.7%. This measures internal consistency at a selected frequency, not a blind detection.

## Methods

I searched each [Gaia G series](https://gea.esac.esa.int/archive/) and both time-ordered halves separately using a weighted Lomb–Scargle periodogram from 0.05 to 100 cycles per day. I repeated the fit at the selected frequency after removing the two points farthest from the median. The external searches used [TESS cutouts](https://mast.stsci.edu/tesscut/) and available [ZTF photometry](https://irsa.ipac.caltech.edu/) without fixing the peak to the Gaia result. A match requires a frequency difference smaller than half the inverse time span of the tested series.

## Results

All 28 fits retained at least 80% of the weighted variance after trimming. Both halves recovered the cycle in 27 stars. For Gaia DR4 3968143443238498432 the first half favours 54.292 minutes over the full series value of 54.867 minutes.

Eleven TESS fields and one ZTF source agree with the Gaia search. Nine of those twelve also agree in both halves of at least one external series. For the star shown, Gaia DR4 6323754746771561344, the catalog LS feature corresponds to 123.48 minutes. Gaia and ZTF g, r and i separately favour 50.892 minutes. Only g and r pass both ZTF half tests. Gaia reports multiple peaks in 1% of successful image windows for this source (ipd_frac_multi_peak = 1). A brighter neighbour lies 18.77 arcsec away. The frequency agreement alone cannot locate the variable component. The chart shows individual Gaia visits with brighter points higher.

## Discussion

TESS pixels span about 21 arcseconds. A brighter neighbour 14.6 arcseconds from Gaia DR4 6190952055877480576 complicates attribution of its 71.68-minute cycle. External non-recovery is inconclusive for faint or blended sources. The catalog includes the competing peak, the single-survey cases and the independent checks. A period alone does not determine the stellar type or establish an orbit.

## Prior work

I checked Gaia DR4 classifier frequencies and the eclipsing-binary and short-timescale tables, VSX and selected survey catalogs via VizieR, the Skydex public index and cached Flanagan tables. The chart source has a nearby ZTF alert, ZTF19aalbodw. I do not claim these stars were previously unknown. The period comparison is subject to incomplete prior coverage.

Gaia DR4 2725562812700370304 is 0.17 arcsec from ZTFJ220015.33+092743.7 in the suspected-variable list of [Chen et al. (2020), Table 3](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/249/18/table3). The published periods are 72.1440 minutes in g and 72.1584 minutes in r. Both values are close to our 72.1522 minutes. The offsets correspond to about 4.2 and 3.2 frequency bins over the 1,843-day Gaia baseline. We credit the earlier period measurements separately from the 12 external peak matches in our own tests.
