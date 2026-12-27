---
id: gaia-periodic-fields
name: Short-period variability in 24 Gaia fields
short_description: A 53.93-minute cycle recurs in Gaia and both ZTF filters. Two smoother waves may come from
  pulsation.
claim: We find 17 candidate periods and seven exploratory signals in 24 Gaia fields. Gaia DR4 5711519184637739648
  varies every 53.934 minutes. Separate searches of Gaia G and ZTF g and r recover the same cycle.
claim_type: candidate sample
kind: short-period variable candidates
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 24
coords:
  ra_deg: 272.77108624
  dec_deg: -37.34725859
identifiers:
- Gaia DR4 4037614371800103936
- Gaia DR4 4514116288619507072
- Gaia DR4 5233544063963121664
- Gaia DR4 5407274838253246720
- Gaia DR4 1812911060058831232
- Gaia DR4 5958201078029655040
- Gaia DR4 2335510753509244032
- Gaia DR4 5950346716672669952
- Gaia DR4 5915632424431760512
- Gaia DR4 5672964779343677056
- Gaia DR4 5711519184637739648
- Gaia DR4 5915465191299488000
- Gaia DR4 2414702734902984704
- Gaia DR4 5534971500217752704
- Gaia DR4 5302837898077348608
- Gaia DR4 5840566841476999936
- Gaia DR4 2397905186527558400
- Gaia DR4 339722739065278720
- Gaia DR4 1292888067809406720
- Gaia DR4 4077240663477110912
- Gaia DR4 6029047083286438272
- Gaia DR4 4042449680461948800
- Gaia DR4 5936070112227113344
- Gaia DR4 4036324369853456256
summary_rows:
- label: Gaia 5711519184637739648
  value: 53.934 minutes
  dim: Gaia G and both ZTF filters
- label: Two smooth waves
  value: 36.46 and 56.50 minutes
  dim: Tests for large-amplitude pulsation
- label: Sample
  value: 17 candidates
  dim: 7 exploratory folds
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/gaia-periodic-fields/folds.webp
  figure_caption: Gaia G by phase. Dots show visits and lines show medians in 16 phase bins.
reproduce:
  command: python3 findings/code/gaia-periodic-fields/verify.py
  files:
  - path: findings/code/gaia-periodic-fields/catalog.csv
    label: Positions, trial periods and caveats
  - path: findings/code/gaia-periodic-fields/photometry.csv
    label: Working photometry
  - path: findings/code/gaia-periodic-fields/verify.py
    label: Check weighted powers in the full series and both halves
  - path: findings/code/gaia-periodic-fields/comparisons.csv
    label: Prior measurements and search peaks for comparison
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and ZTF
  usage_rules: Derived measurements with survey attribution.
known_check:
  sources:
  - SkyDex
  - Project cross-matches and published catalogues
  result: We excluded identified duplicate period reports. Some objects enter earlier target lists or Gaia automated
    results. Completeness of prior-period checks varies by source.
reported_to: not yet
---
## Plain-language summary
We find 17 candidate periods and seven exploratory signals in 24 Gaia fields. Gaia DR4 5711519184637739648 varies every 53.934 minutes. Separate searches of Gaia G and ZTF g and r recover the same cycle.

## Results
For Gaia DR4 5711519184637739648 the measured peaks are 53.93391 minutes in 120 Gaia visits, 53.93385 in 157 ZTF g measurements and 53.93392 in 492 ZTF r measurements. The fitted full amplitudes are about 60, 79 and 68 millimagnitudes respectively. Gaia photometry is supplied here. The ZTF values summarize separate searches.

Gaia DR4 2335510753509244032 and 5915465191299488000 have smooth 36.46 and 56.50 minute cycles with full amplitudes near 0.11 magnitude. The first star has stronger ZTF peaks elsewhere. Surface gravity and temperature would help test whether either is a blue large-amplitude pulsator. Other entries could be binaries. The shortest trials are particularly sensitive to aliases.

## Period tests
We inspected a heterogeneous shortlist from searches of Gaia DR4 G photometry. At each listed period we fit a constant plus one sinusoid using inverse variance weights. We repeat the fit in the first and second halves in time. Power is the fractional reduction in weighted squared residuals from a constant. The fitted amplitude is twice the sinusoid semi-amplitude. Times are Gaia days relative to JD 2455197.5. Positive centred millimagnitudes mean brighter.

We label a fold exploratory if either half has power below 0.20, the fitted phases differ by more than 0.10 cycles, or earlier checks raised a substantial peak, stability or host concern. These thresholds describe a retrospective screen. The same observations selected the frequencies. The halves test consistency, not independent detection. We have no calibrated survey-wide false-positive rate. The precision in the table allows reproduction of each fold.

## Prior records
We separately refit 7 comparison stars with earlier reports or close search peaks. The comparison table links the sources. These checks are excluded from the sample counts and the plotted folds.

We compared identifiers against SkyDex entries, available catalogue cross-matches and selected Zenodo tables. Some stars have earlier variability flags, comparison measurements or automated Gaia frequencies. This report provides measured folds and split tests. It does not assign priority for each period. See the catalogue notes for overlaps and ambiguous sources. Some entries occur in [Sahoo et al.](https://academic.oup.com/mnras/article/499/4/5508/5918385) or in [prior TESS tests](https://skydex.org/hot-subdwarf-binary-candidates-gaia-dr4-ztf).

Xinghang Yu, Tianjin University. Data from [ESA Gaia and DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4). Additional data from [ZTF via IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html).
