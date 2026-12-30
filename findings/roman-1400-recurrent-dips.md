---
id: roman-1400-recurrent-dips
name: A possible eclipsing binary in Roman and ZTF images
short_description: An eclipse timing prediction from ground observations catches all three faint Roman measurements.
claim: The faint F213 measurements of Gaia DR3 2489954891255267712 cluster at the primary minimum predicted from ZTF alone. Alternating dips favor a possible 1.09847-day binary.
claim_type: candidate characterization
kind: eclipsing-binary
uat:
- Eclipsing binary stars
- Light curves
moving: false
discoverer: Philip Youssef (@phyous)
discovered_date: '2026-12-29'
credit:
  observed_by: NASA Roman WFI program 1400 and Zwicky Transient Facility
  measured_by: Philip Youssef with AI assistance
  found_by: Philip Youssef (@phyous), AI-assisted analysis
data:
  survey: Roman WFI, XMM-LSS
  release: Program 1400, 23–27 December 2026 UTC
  usage_rules: Public data via STScI MAST. Derived measurements and source credits below.
known_check:
  date: '2026-12-30'
  sources:
  - VizieR cones (VSX, Gaia DR3 variability and eclipsing binaries, ZTF periods)
  - Skydex
  - ZTF
  - Roman WFI
  - ALeRCE ZTF20ackqgpa
  result: ZTF20ackqgpa flagged a dip in 2020. The result concerns recurring timing. No secure classification or claim of first detection.
reported_to: Roman Field Notes, public analysis
coords:
  ra_deg: 36.5908608
  dec_deg: -4.4048911
identifiers:
- Gaia DR3 2489954891255267712
- ZTF20ackqgpa
summary_rows:
- label: Possible orbital period
  value: 1.09847 days
- label: Alternative
  value: 0.54923 days
- label: Roman F213 points
  value: 3 faint out of 10
reproduce:
  files:
  - path: findings/code/roman-1400-recurrent-dips/dips.csv
    label: All 962 points by phase and filter
  - path: findings/code/roman-1400-recurrent-dips/fold.csv
    label: ZTF phase bins and individual Roman F213 points
  repo: https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6
  data_inputs: Public Roman WFI program 1400. The linked analysis includes methods, per-exposure references and checks.
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/roman-1400-recurrent-dips/fold.csv", "x": "cycle_day", "y": ["relative_mag"], "by": "survey", "fold": 1.0984691}
    mode: "phase"
    x_label: "Phase, period 1.09847"
    y_label: "Relative magnitude"
    invert_y: true
    series:
      - label: "ZTF medians"
        style: points
        points:
          [[0.0103, 0.2062], [0.0306, 0.0595], [0.0456, -0.0071], [0.0689, -0.0142], [0.0885, -0.0218], [0.1099, -0.0076], [0.1303, 0.0049], [0.1484, 0.0305],
           [0.1681, -0.0124], [0.1882, -0.0173], [0.2084, -0.0063], [0.2311, -0.0136], [0.2496, -0.0379], [0.2718, -0.0033], [0.2854, -0.0353], [0.3098, 0.0045],
           [0.328, 0.0004], [0.3465, 0.008], [0.3695, 0.0043], [0.3906, -0.0022], [0.4091, -0.0117], [0.435, -0.007], [0.4529, 0.0031], [0.4711, 0.0091],
           [0.4895, 0.0708], [0.5108, 0.1276], [0.5318, -0.0011], [0.5522, -0.0095], [0.5692, 0.0116], [0.587, 0.0118], [0.6066, -0.0142], [0.6293, -0.0092],
           [0.6465, 0.004], [0.674, -0.0036], [0.6861, 0.0067], [0.7086, -0.0091], [0.7293, 0.0029], [0.7522, 0.0179], [0.7669, -0.0136], [0.7916, -0.011],
           [0.8094, -0.0247], [0.832, 0.0009], [0.8499, -0.0172], [0.8667, -0.0134], [0.8862, -0.007], [0.9116, -0.0196], [0.9284, -0.0032], [0.9482, -0.002],
           [0.9704, 0.0272], [0.9882, 0.151]]
      - label: "Roman"
        style: points
        points:
          [[0.0073, 0.1602], [0.0219, 0.1804], [0.0255, 0.1958], [0.072, -0.0179], [0.0758, -0.006], [0.0793, 0.0025], [0.1978, 0.0001], [0.3649, -0.0376],
           [0.3685, -0.0001], [0.3721, -0.0178]]
---

## Plain-language summary

An optical light curve from the ground predicts when this source should dim. All three faint infrared measurements from Roman fall in that window. A pair of stars eclipsing one another could explain the pattern.

## The timing test

A search of 952 ZTF points favored dips every 0.549233 days. Splitting the observations by date gave 0.549227 and 0.549233 days. Folding at twice the interval gives two possible minima near phases 0 and 0.504, with fitted depths of 0.250 and 0.175 mag. The improvement over equal depths is modest.

Using **only ZTF** to set phase zero at HJD 2459999.86731 and a trial period of 1.0984691 days puts the three faint Roman F213 points at phases 0.007–0.026. The other seven fall at 0.072–0.372. The chart shows individual infrared points and optical medians in 50 equal phase bins after subtracting each filter’s median magnitude. The data table retains all 962 measurements in relative magnitudes.

## Checks and caveats

The [2020 ZTF alert](https://alerce.online/object/ZTF20ackqgpa) already recorded a dip. Roman F213 flux dropped from about 367 to 306 µJy and recovered to 362 µJy. Three repeated detector positions support the change, though a neighbor 1.4″ away and flags including saturation in one recovery exposure complicate the photometry.

Roman missed the predicted secondary minimum in F213 and its faintest point arrived later than the fitted center. Selection and competing periods limit the interpretation. Observing consecutive minima in two colors would help test whether a deeper eclipse alternates with a shallower one.

[Replay V02](https://phyous.github.io/roman-1400/#V02) · AI-assisted analysis · [Roman archive](https://mast.stsci.edu/search/ui/#/roman_wfi) · [ZTF via IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html) · [Analysis and controls](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/review/variables)
