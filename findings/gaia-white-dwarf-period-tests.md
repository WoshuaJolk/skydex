---
id: gaia-white-dwarf-period-tests
name: A 68.84-second signal and longer cycles in 32 white dwarf candidates
short_description: Gaia records a repeating signal in both halves of 166 visits. Could rapid rotation or pulsation
  explain it?
claim: We identify 23 candidate periods and nine more uncertain trials in 32 white dwarf candidate fields. Gaia
  DR4 4525742661987823104 shows a 68.84-second signal. Its phase changes by only 0.013 cycles between the two
  halves at the fitted frequency.
claim_type: candidate sample
kind: period tests in white dwarf candidates
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 32
coords:
  ra_deg: 279.80012429
  dec_deg: 20.773301
identifiers:
- Gaia DR4 4525742661987823104
- Gaia DR4 5416053300420647168
- Gaia DR4 30012303751796864
- Gaia DR4 1454622616185847936
- Gaia DR4 2900871042577041024
- Gaia DR4 2961179873835777408
- Gaia DR4 5567253088589205376
- Gaia DR4 5063894054052370304
- Gaia DR4 5383092999836049792
- Gaia DR4 3463462765662848128
- Gaia DR4 6069879852679725184
- Gaia DR4 4282126718181109760
- Gaia DR4 6714043441481231616
- Gaia DR4 5249326655725529472
- Gaia DR4 6664286073559655808
- Gaia DR4 3369022928816971648
- Gaia DR4 4036160744401288064
- Gaia DR4 6094781969981944704
- Gaia DR4 2737376171788093696
- Gaia DR4 5414298655954106752
- Gaia DR4 6262958969300897152
- Gaia DR4 6006949197290663424
- Gaia DR4 5404892780674570880
- Gaia DR4 5230049983503598080
- Gaia DR4 6034560618616672896
- Gaia DR4 2369424060091391104
- Gaia DR4 4390681746002706176
- Gaia DR4 4656842239431980800
- Gaia DR4 4657117151811846656
- Gaia DR4 1967172369638700928
- Gaia DR4 4352755462498433792
- Gaia DR4 3982007636324256000
summary_rows:
- label: Gaia 4525742661987823104
  value: 68.84 seconds
  dim: 166 Gaia G visits
- label: Gaia 4036160744401288064
  value: 127.52 minutes
  dim: 0.287 mag fitted peak to peak
- label: Sample
  value: 23 candidates
  dim: 9 exploratory folds
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/gaia-white-dwarf-period-tests/folds.webp
  figure_caption: Gaia G by phase. Dots show visits and lines show medians in 16 phase bins.
reproduce:
  command: python3 findings/code/gaia-white-dwarf-period-tests/verify.py
  files:
  - path: findings/code/gaia-white-dwarf-period-tests/catalog.csv
    label: Positions, trial periods and caveats
  - path: findings/code/gaia-white-dwarf-period-tests/photometry.csv
    label: Working photometry
  - path: findings/code/gaia-white-dwarf-period-tests/verify.py
    label: Check weighted powers in the full series and both halves
  - path: findings/code/gaia-white-dwarf-period-tests/comparisons.csv
    label: Prior measurements and search peaks for comparison
data:
  survey: Gaia
  release: Gaia DR4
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
We identify 23 candidate periods and nine more uncertain trials in 32 white dwarf candidate fields. Gaia DR4 4525742661987823104 shows a 68.84-second signal. Its phase changes by only 0.013 cycles between the two halves at the fitted frequency.

## Results
The shortest candidate has a fitted peak-to-peak amplitude of 43 millimagnitudes. Its 68.84-second fold accounts for 55% of the weighted variance. Such a short period deserves a test with sub-minute integrations. The sparse Gaia cadence leaves cycle-count ambiguities. We cannot infer a spin or pulsation period from this fit alone.

At the longer end, Gaia DR4 4036160744401288064 shows a 127.52-minute modulation in both time halves. Heating of a companion and geometric effects in a binary could produce long cycles. Test the orbital interpretation with velocities or alternating minima. Some white dwarf classifications are photometric. In crowded fields the source of the light may be a neighbour.

## Period tests
We inspected a heterogeneous shortlist from searches of Gaia DR4 G photometry. At each listed period we fit a constant plus one sinusoid using inverse variance weights. We repeat the fit in the first and second halves in time. Power is the fractional reduction in weighted squared residuals from a constant. The fitted amplitude is twice the sinusoid semi-amplitude. Times are Gaia days relative to JD 2455197.5. Positive centred millimagnitudes mean brighter.

We label a fold exploratory if either half has power below 0.20, the fitted phases differ by more than 0.10 cycles, or earlier checks raised a substantial peak, stability or host concern. These thresholds describe a retrospective screen. The same observations selected the frequencies. The halves test consistency, not independent detection. We have no calibrated survey-wide false-positive rate. The precision in the table allows reproduction of each fold.

## Prior records
We separately list 5 comparison stars with earlier reports or close search peaks. The comparison table links the sources. These checks are excluded from the sample counts and the plotted folds.

We compared identifiers against SkyDex entries, available catalogue cross-matches and selected Zenodo tables. Some stars have earlier variability flags, comparison measurements or automated Gaia frequencies. This report provides measured folds and split tests. It does not assign priority for each period. See the catalogue notes for overlaps and ambiguous sources. Comparison samples include [a Gaia brightening search](https://skydex.org/gaia-dr4-white-dwarf-brightenings) and [a search around bright stars](https://skydex.org/gaia-dr4-white-dwarfs-beside-brighter-stars). Approximate positions are rounded field coordinates. Use the full Gaia IDs for pointing.

Xinghang Yu, Tianjin University. Data from [ESA Gaia and DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4).
