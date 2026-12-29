---
id: j1506-101-minute-dips
name: J1506−6503 dims every 101.84 minutes in Gaia and TESS
short_description: A TESS timing prediction matches all eight deep Gaia dips.
claim: TESS independently measures a 101.843-minute brightness cycle in the known variable Gaia DR4 5872888635064556288. Its deepest Gaia visits agree with the TESS minimum. The source is an eclipsing cataclysmic variable candidate.
claim_type: recovery
kind: Photometric period measurement of a known variable
uat:
  - Eclipsing binary stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 226.5824609
  dec_deg: -65.0587154
identifiers:
  - Gaia DR4 5872888635064556288
  - Gaia DR3 5872888635064556288
  - TIC 1123223292
  - WDJ150619.86-650331.21
  - VSX 5472558
  - 1eRASS J150619.5-650333
summary_rows:
  - label: Brightness cycle
    value: 101.843 min
    dim: Four-harmonic search in five TESS sectors
  - label: Deep Gaia dips
    value: 8 of 8
    dim: Within 0.026 cycle of the TESS minimum
  - label: Largest Gaia drop
    value: 1.05 mag
    dim: Relative to median G over 176 visits
viewer: data-plot
images:
  fov_arcsec: 65
  survey: auto
  figure: findings/assets/j1506-101-minute-dips/fold.webp
  figure_caption: Both series use the original Gaia trial period. The upper points are individual Gaia visits. The lower points are TESS means in 100 phase bins with standard errors. Up is brighter.
reproduce:
  command: python3 findings/code/j1506-101-minute-dips/verify.py
  files:
    - path: findings/code/j1506-101-minute-dips/README.md
      label: Data access, methods and caveats
    - path: findings/code/j1506-101-minute-dips/extract.py
      label: Retrieve TESS cutouts, extract flux and search periods
    - path: findings/code/j1506-101-minute-dips/verify.py
      label: Test the timing prediction and reproduce the plot
    - path: findings/code/j1506-101-minute-dips/gaia.csv
      label: Relative Gaia G photometry
    - path: findings/code/j1506-101-minute-dips/comparison.csv
      label: Target and ten nearby Gaia sources
    - path: findings/code/j1506-101-minute-dips/sectors.csv
      label: Independent searches and pixel checks
    - path: findings/code/j1506-101-minute-dips/timing.csv
      label: Three leading TESS timing solutions
    - path: findings/code/j1506-101-minute-dips/bins.csv
      label: TESS phase bin statistics
    - path: findings/code/j1506-101-minute-dips/days.csv
      label: Paired daily flux comparisons
  data_inputs: Derived Gaia G photometry and statistics from public TESS full-frame images
credit:
  observed_by: ESA Gaia / DPAC and NASA TESS via MAST
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77), period measurement. Schwope et al. (2026) listed the dwarf nova candidate. Haden Wasserbaech previously listed this target in a Skydex sample.
data:
  survey: Gaia and TESS
  release: Gaia DR4 and TESS sectors 12, 38, 39, 65, 99, 100, 101 and 102
  usage_rules: Derived measurements with credit to ESA Gaia / DPAC, NASA TESS and MAST.
known_check:
  date: '2026-12-28'
  sources:
    - Gaia DR3 and DR4 short-timescale catalogs and DR4 classifier features
    - VSX, TESS-EBs and the TESS Ten Thousand Catalog via VizieR
    - Skydex repository, pull requests and Zenodo searches
    - Schwope et al. (2026), Table 5, row 109
  result: Known variable. Schwope et al. list a dwarf nova candidate with no period. Wasserbaech listed this star in spike_stars.csv but did not include it among the six timed systems. The Gaia catalog frequencies differ. The VSX row via VizieR lacks a period. SIMBAD and live VSX were unavailable. Other reports may exist. No priority claim.
reported_to: not yet
viewer_data:
  # graph drawn from findings/code/j1506-101-minute-dips/gaia.csv
  plot:
    mode: "phase"
    x_label: "Phase of the 101.84-minute cycle"
    y_label: "G minus median G (mag)"
    invert_y: true
    series:
    - label: "Gaia G"
      color: "#1d4ed8"
      style: "points"
      points: [[-0.48329464, 0.0805264], [-0.48158657, -0.152548], [-0.47921097, 0.0101204], [-0.47917493, 0.0470676], [-0.4781508, 0.0618801], [-0.47278584, 0.182617], [-0.47104911, -0.191408], [-0.45983954, 0.0862637], [-0.44372003, -0.0925198], [-0.44251684, 0.00774765], [-0.4396524, 0.172028], [-0.43681616, 0.133034], [-0.4351848, -0.274033], [-0.43236976, 0.0555725], [-0.4263545, 0.038414], [-0.42508384, -0.0547161], [-0.41172159, -0.142723], [-0.41091139, -0.0714588], [-0.40954672, 0.142984], [-0.40394501, -0.259644], [-0.39542543, 0.0982018], [-0.38942095, -0.227137], [-0.38151007, 0.0777683], [-0.38008463, 0.0419483], [-0.36955849, 0.114143], [-0.36169652, 0.0822754], [-0.34281832, -0.21916], [-0.34174342, 0.0130425], [-0.33888508, -0.130079], [-0.33770682, -0.0693798], [-0.33479193, 0.0298119], [-0.33366171, 0.0294914], [-0.31518573, -0.351931], [-0.31314163, 0.0816402], [-0.30715675, 0.0742321], [-0.3060899, -0.0617256], [-0.29934182, 0.0186272], [-0.29574668, 0.00363922], [-0.2928533, -0.158426], [-0.29088022, -0.043354], [-0.26788289, 0.0324993], [-0.26671898, -0.00480461], [-0.26281323, -0.0941544], [-0.26075148, 0.159397], [-0.26036178, 0.0287991], [-0.25928133, -0.0585442], [-0.25583151, -0.0541229], [-0.24874773, -0.0569839], [-0.24552435, 0.0941219], [-0.23494266, -0.353228], [-0.23288023, 0.0863171], [-0.23137323, -0.0619564], [-0.22108136, -0.032877], [-0.21202699, -0.197401], [-0.20508324, 0.0692921], [-0.20235635, 0.0416279], [-0.19979857, -0.0990715], [-0.19276208, 0.10224], [-0.1849725, 0.0301456], [-0.17455157, -0.108227], [-0.1590749, 0.0652714], [-0.15711831, -0.113293], [-0.14025841, -0.0339928], [-0.13627857, -0.34053], [-0.12817414, -0.0357895], [-0.12655619, -0.0406303], [-0.11072617, -0.120817], [-0.09337709, -0.0739861], [-0.093166063, -0.0954437], [-0.084653705, -0.0733566], [-0.083853238, 0.0865955], [-0.08060085, 0.0149307], [-0.079735779, -0.167397], [-0.06905269, 0.111252], [-0.066846868, 0.0709591], [-0.061783804, 0.0760727], [-0.04669506, -0.12022], [-0.044661088, 0.231623], [-0.037949289, 0.283318], [-0.031233335, 0.207699], [-0.02268166, 0.309912], [-0.020679289, 0.38517], [-0.018700001, 0.505646], [-0.016170075, 0.721682], [-0.016058989, 1.02226], [-0.015357565, 0.786774], [-0.010402504, 1.05113], [0.020374537, 0.691647], [0.020730792, 0.749613], [0.027692824, 0.1262], [0.03037001, 0.105249], [0.030835116, 0.0747833], [0.03239478, 0.156094], [0.036018637, 0.120121], [0.051100804, -0.085022], [0.052787403, 0.212271], [0.058480563, 0.15354], [0.059035479, -0.0109482], [0.064315624, 0.00505829], [0.065942757, 0.168194], [0.067139659, -0.119568], [0.073410936, -0.308807], [0.081269946, 0.0841751], [0.082073591, -0.0364037], [0.082688728, -0.12862], [0.093355389, 0.0929203], [0.094985894, 0.045332], [0.097512766, 0.0413265], [0.098851349, 0.00793076], [0.11982573, 0.0237789], [0.12114946, -0.138288], [0.12547444, -0.0230637], [0.12769943, 0.34063], [0.14136872, 0.169054], [0.14771163, -0.111958], [0.1559775, -0.0142956], [0.15712139, 0.03862], [0.15932996, 0.108671], [0.16753938, -0.001194], [0.17032291, 0.156898], [0.17219554, 0.0725307], [0.17619782, -0.0437164], [0.17889409, -0.047369], [0.19124955, -0.0389252], [0.19410644, -0.320045], [0.19537798, 0.000371933], [0.19837356, -0.143543], [0.19992778, -0.073307], [0.20209094, 0.0171452], [0.20353812, 0.113264], [0.20568549, -0.000371933], [0.21078264, -0.0210247], [0.22257206, -0.00935173], [0.22408992, 0.0951557], [0.22534184, -0.150528], [0.2299884, 0.0853615], [0.23147596, -0.154806], [0.23507425, -0.253691], [0.24185811, -0.16695], [0.24481864, -0.0124264], [0.26966893, -0.0454826], [0.27053185, 0.106642], [0.27279904, -0.0355911], [0.27442677, 0.0562363], [0.27748386, -0.164906], [0.30576164, -0.0114136], [0.31607762, -0.0970745], [0.3192451, -0.108456], [0.32643675, -0.0584793], [0.33199914, -0.00758362], [0.3347862, -0.0524235], [0.34403159, -0.0879211], [0.35215776, -0.0258694], [0.36252382, 0.119095], [0.3728849, -0.092989], [0.37850097, -0.0268402], [0.38303068, -0.035038], [0.39387745, -0.0921669], [0.39619827, -0.00481987], [0.40058324, -0.111982], [0.40752185, 0.122547], [0.41998166, -0.169115], [0.42545468, -0.294056], [0.4254786, 0.0725155], [0.42637584, 0.049778], [0.42876587, 0.0425053], [0.43111408, -0.135576], [0.4323, -0.0869942], [0.43416038, -0.0192719], [0.44771233, -0.258841], [0.4528071, 0.117311], [0.46446169, -0.00374794], [0.4740569, 0.00315475], [0.47542951, -0.0930672], [0.47785907, 0.23147], [0.47864289, 0.0190697]]
---
## Plain-language summary

This star fades briefly every 101.84 minutes. The timing measured from TESS images predicts when Gaia caught the star at its faintest, even years earlier.

## Introduction

[Haden Wasserbaech](https://skydex.org/gaia-false-quasar-redshift-stars) included this star in a [sample of 946 stars with suspect Gaia quasar redshifts](https://github.com/macrogrants/skydex/blob/main/findings/code/gaia-false-quasar-redshift-stars/spike_stars.csv). It was outside the six systems timed there. [Gaia DR4](https://gea.esac.esa.int/archive/) classifies it as a cataclysmic variable, but the classifier and short-timescale frequencies correspond to 109.72 and 36.31 minutes.

[Schwope et al. (2026), Table 5, row 109](https://arxiv.org/html/2607.28066v1) list the same Gaia DR3 source as **1eRASS J150619.5-650333**, a dwarf nova candidate. Both period columns are blank. The new measurement here is the interval between dips and its agreement across Gaia and TESS.

## Methods

A box search in 176 Gaia G visits suggested 101.843 minutes. I extracted aperture photometry from eight [TESS sectors](https://mast.stsci.edu/tesscut/). In the five sectors sampled every 200 seconds, I independently scanned 3–45 cycles per day by summing Lomb–Scargle powers at each trial frequency and its next three harmonics.

## Results

The five separate searches gave 101.842–101.852 minutes. For each of the three strongest distinct peaks in the combined search, I used the faintest of 100 TESS phase bins to predict the Gaia dips without adjusting the phase. All eight visits more than 0.35 mag below median brightness fell within 0.026 cycle of the best prediction.

| TESS period (min) | Deep Gaia visits within 0.04 cycle |
| --- | --- |
| 101.84310 | 8 of 8 |
| 101.83605 | 0 of 8 |
| 101.85018 | 0 of 8 |

A single sinusoid can favor half the period. Comparing the dip with the opposite phase on 129 paired days gives a mean flux deficit of 1.92 ± 0.11 electrons per second. Odd and even dips differ by −0.05 ± 0.12 electrons per second over 127 paired days. These data cannot rule out two similar eclipses in a 203.69-minute orbit.

## Discussion

The deepest difference pixel coincided with the target pixel in all five fast sectors. None of ten nearby Gaia sources showed comparable dips, but the nearest two are only 3.0 and 4.5 arcseconds away inside a 21-arcsecond TESS pixel. Two late Gaia dips were weak or absent in BP.

The narrow dips suggest eclipses. Fast resolved photometry could locate the source, and spectra across the cycle could test for accretion and establish the orbital period.

## Corrections

2026-12-29. Credited the earlier dwarf nova classification, corrected the rounded sector range and quantified the odd–even comparison.
