---
id: gaia-dr4-single-lined-orbits-of-double-lined-stars
name: "Gaia DR4 Single-Lined Orbits of Double-Lined Binaries Show a Smaller Velocity Swing Than Published"
short_description: "When DR4 fits a double-lined binary with one set of velocities, the swing is typically 10 to 15 per cent low"
claim: "For 145 binaries that ground-based work lists with two sets of spectral lines and that Gaia DR4 solves as single-lined, the median DR4 velocity swing is 0.85 times the published one (95 per cent interval 0.78 to 0.91), against 0.992 for 1101 binaries with one set of lines. For the 54 with well-graded published orbits it is 0.90 (0.84 to 0.95)."
claim_type: audit
kind: literature-correction
uat:
  - "Spectroscopic binary stars"
  - "Radial velocity"
  - "Astronomy databases"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "Gaia DR4 nss_two_body_orbit"
  - "SB9"
summary_rows:
  - label: "Velocity swing, DR4 over published (double-lined)"
    value: "0.85"
    dim: "145 binaries; 56 per cent are below 0.9"
  - label: "Same ratio, well-graded published orbits"
    value: "0.90"
    dim: "54 binaries with SB9 grade 4 or 5"
  - label: "Same ratio, single-lined stars"
    value: "0.992"
    dim: "1101 binaries"
  - label: "Lines barely separated"
    value: "0.55"
    dim: "56 binaries with swing sum under twice the line width"
  - label: "Low cases that a DR4 column warns of"
    value: "44 per cent"
    dim: "goodness of fit or line width"
reproduce:
  command: "python3 findings/code/gaia-dr4-single-lined-orbits-of-double-lined-stars/check.py"
  files:
    - path: findings/code/gaia-dr4-single-lined-orbits-of-double-lined-stars/pairs.csv
      label: "1604 SB9 systems (1591 stars) with the published and DR4 periods and velocity swings"
    - path: findings/code/gaia-dr4-single-lined-orbits-of-double-lined-stars/check.py
      label: "Recomputes every number (Python standard library)"
    - path: findings/code/gaia-dr4-single-lined-orbits-of-double-lined-stars/chart.csv
      label: The numbers in the chart
  data_inputs: "SB9, the ninth catalogue of spectroscopic binary orbits (VizieR B/sb9); Gaia DR4 two-body, velocity-only orbit and source tables (ESA Gaia archive); identifiers from SIMBAD"
credit:
  observed_by: "ESA Gaia and the observers behind the SB9 orbits"
  measured_by: "ESA Gaia DPAC; the authors of the SB9 orbits"
  found_by: "Comparison by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4; SB9"
  release: "Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Gosset et al. 2025, the DR3 single-lined orbit paper (arXiv:2410.14372)"
    - "The DR4 paper on single-lined binaries (arXiv:2612.07386), read for blends and velocity swings"
    - "Gaia DR4 documentation pages on single-lined orbits, searched by keyword"
    - "arXiv abstract searches, DOI records through DataCite and Crossref, and Skydex findings"
  result: "Gosset et al. already describe the effect for DR3: blended pairs give too small a velocity swing and mass function, with one worked example (HD 223323). The DR4 paper checks periods and gives no size for the swing. We found no size measured over a sample, for DR3 or DR4. ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-single-lined-orbits-of-double-lined-stars/chart.csv", "x": "separation_over_width", "y": ["double_lined", "single_lined_control"]}
    mode: "scatter"
    x_label: "Sum of the two velocity swings over line width (1 = under 2, 3 = 2 to 4, 5 = 4 to 6, 7 = above 6)"
    y_label: "Double-lined stars, median DR4 over published swing"
    series:
      - label: "Double-lined stars, median DR4 over published swing"
        style: points
        points:
          [[1, 0.548], [3, 0.897], [5, 0.921], [7, 0.957]]
      - label: "Single-lined stars, all"
        style: points
        points:
          [[1, 0.992], [3, 0.992], [5, 0.992], [7, 0.992]]
---

## Plain-language summary
In a binary with two visible sets of spectral lines, each star swings back and forth. When the two sets overlap in Gaia's spectra, they can be measured as one. A blended line moves less than the real star, so the orbit looks smaller and the companion lighter. Gosset et al. (2025) described this for Gaia's previous release. Here we measure its size.

## Methods
We matched SB9 orbits to Gaia DR4 orbits of the same star with periods agreeing within 5 per cent. Each star counts once. The ratio compares the velocity swing (semi-amplitude K) of the first star; DR4 is nearer the second star's swing in only 7 of 145 cases, and leaving them out changes little (0.845). The control is SB9 stars that never showed a second set of lines. The pass line was written before the comparison.

## Results
| SB9 type | DR4 solution | Binaries | Median ratio |
|---|---|---|---|
| Double-lined | one set of velocities | 145 | 0.850 |
| Double-lined | two sets | 316 | 0.998 |
| Single-lined | one set | 1101 | 0.992 |

The size depends on which orbits are kept. The median is 0.90 (0.84 to 0.95) for the 54 double-lined systems with SB9 grade 4 or 5, 0.88 when periods agree within 1 per cent, and 0.93 for the 84 whose DR4 swing has an error under 5 per cent. The control stays at 0.992 to 0.994 in each case.

The control shows no trend with brightness. Its own 0.8 per cent shortfall is statistically clear (0.990 to 0.995) and we have no explanation for it. Against the control, the double-lined ratio is 0.857.

The shortfall varies most with how far apart the lines get compared with their width: the median ratio is 0.55 when the sum of the two swings is under twice Gaia's line-broadening value, 0.90 at two to four times, 0.92 at four to six and 0.96 above six.

Over all 145, the median mass function is 0.61 of the published one. For a primary of one solar mass seen edge-on, the smallest companion mass comes out at 0.81 of its value.

## Warning signs
Of 81 systems with a ratio below 0.9, a poor goodness of fit flags 26 per cent and a large line width 38 per cent; either flags 44 per cent. The thresholds flag about 7 per cent of the single-lined control. Most affected orbits show no warning.

## Limits
- The sample is selected by the effect itself: DR4 uses one set of velocities mainly when the lines overlap (38 of 53 systems with a swing sum under 40 km/s, 68 of 322 above 80). The numbers apply to a DR4 single-lined orbit already known to hide a second set of lines. They are no correction for DR4 single-lined orbits in general.
- SB9 pairs are mostly bright.
- Gaia's line width is itself widened by a blend, so the trend with it is partly circular.
- The published orbits are taken as correct; 10 per cent of the control also falls below 0.9.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
