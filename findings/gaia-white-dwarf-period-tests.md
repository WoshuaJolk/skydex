---
id: gaia-white-dwarf-period-tests
name: 32 white dwarf candidates with cycles from 68.84 s to 165.85 min
short_description: A 299-second cycle stands out in both ZTF colours. We also recover the 255-second pulse of a known white dwarf.
claim: Gaia DR4 1454622616185847936 varies every 298.872 seconds. Separate searches of 1,421 ZTF measurements recover this cycle in green and red. Gaia DR4 30012303751796864 recovers a known ZZ Ceti period.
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
- label: Gaia DR4 30012303751796864
  value: 254.874 s
  dim: 66 Gaia and 887 ZTF visits
- label: Gaia DR4 1454622616185847936
  value: 298.872 s
  dim: 133 Gaia and 1,421 ZTF visits
- label: Gaia DR4 4525742661987823104
  value: 68.84 s in Gaia
  dim: No matching peak in 802 ZTF visits
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/gaia-white-dwarf-period-tests/folds.webp
  figure_caption: Gaia G by phase. Dots show visits and lines show medians in 16 phase bins.
reproduce:
  command: python3 findings/code/gaia-white-dwarf-period-tests/verify.py
  files:
  - path: findings/code/gaia-white-dwarf-period-tests/ztf_peaks.csv
    label: Strongest period from each separate ZTF search
  - path: findings/code/gaia-white-dwarf-period-tests/ztf_results.csv
    label: Brightness swings and phase changes at the Gaia period
  - path: findings/code/gaia-white-dwarf-period-tests/ztf_targets.csv
    label: ZTF object IDs and positions relative to Gaia
  - path: findings/code/gaia-white-dwarf-period-tests/ztf_epochs_1.csv
    label: ZTF heliocentric dates and magnitudes, part 1
  - path: findings/code/gaia-white-dwarf-period-tests/ztf_epochs_2.csv
    label: ZTF heliocentric dates and magnitudes, part 2
  - path: findings/code/gaia-white-dwarf-period-tests/local_periods.py
    label: Refit the three light curves separately and resample observing dates
  - path: findings/code/gaia-white-dwarf-period-tests/local_periods.csv
    label: Gaia and ZTF periods with local sensitivity to the observing dates
  - path: findings/code/gaia-white-dwarf-period-tests/ztf_repeat.py
    label: Check amplitudes, daily aliases and shifts in phase
  - path: findings/code/gaia-white-dwarf-period-tests/ztf_search.py
    label: Find the strongest peak in each ZTF light curve
  - path: findings/code/gaia-white-dwarf-period-tests/ztf_plot.py
    label: Plot the three bands side by side
  - path: findings/code/gaia-white-dwarf-period-tests/ztf_notes.md
    label: Measurements, selection and reproduction instructions
  - path: findings/code/gaia-white-dwarf-period-tests/exposure_check.py
    label: Sensitivity of 30-second exposures to the 68.84 s signal
  - path: findings/code/gaia-white-dwarf-period-tests/periods.json
    label: Gaia DR4 source IDs, periods in seconds and minutes, amplitudes and fit statistics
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
  result: The sample includes one known ZZ Ceti recovery, TIC 640201450 (Romero et al. 2024). Other objects may have earlier records.
reported_to: not yet
---
## Plain-language summary
Two white dwarf candidates brighten and fade in under five minutes. The faster one is a known pulsator with almost the same swing in green and red light. The slower one shows a larger swing in green. Fast observations in both colours at once could test whether pulsations or rotating surface features drive these changes.

Gaia recorded a possible 68.84-second cycle in the brightness of the white dwarf candidate Gaia DR4 4525742661987823104. If the signal comes from the white dwarf itself, the star could be spinning rapidly or pulsating.

We searched 32 fields containing white dwarf candidates. In 23 fields, the brightness changes lined up at the same trial period in the first and second halves of the observations and passed our other checks. Of these 23, one is a known pulsator and 22 remain candidates. Five cycles are shorter than ten minutes. We show the remaining nine fields separately because the signal was less consistent, another period competed with it, or the light may have come from a nearby star.

[Compare Gaia and both ZTF colours](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-white-dwarf-period-tests/ztf_folds.webp). We searched 7,424 [ZTF measurements](https://irsa.ipac.caltech.edu/Missions/ztf.html) from 10 fields. The [individual peaks](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/gaia-white-dwarf-period-tests/ztf_peaks.csv) and [source index](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/gaia-white-dwarf-period-tests/periods.json) include disagreements. [Original report](https://github.com/macrogrants/skydex/pull/4257).

## Results
Gaia gives 4.247901 min for Gaia DR4 30012303751796864. In separate searches, 423 green and 464 red ZTF measurements give 4.247901431 and 4.247901223 min. The brightness swings are 0.041 mag in Gaia G, 0.040 mag in g and 0.038 mag in r. This is the known ZZ Ceti star TIC 640201450. [Romero et al. (2024), Tables 1 and 3](https://arxiv.org/pdf/2407.07260) report 254.87 seconds from TESS. We count it as an independent recovery.

For Gaia DR4 1454622616185847936, the strongest peaks in 721 green and 700 red measurements give 4.981199980 and 4.981198468 min. At the Gaia period of 298.872 seconds, the fitted swings are 0.047 and 0.031 mag. The green peak is much stronger than the red one.

The [Gaia EDR3 white dwarf catalogue](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/508/3877/maincat) lists the two stars as WDJ032109.02+141056.37 and WDJ140241.54+321719.02. Its hydrogen atmosphere models give about 12,000 and 13,000 K respectively. The catalogue identifies the candidates. Our comparison tests their periods.

For Gaia DR4 4352755462498433792 the green peak is near 100.47 minutes, while the red search favours 478.68 minutes. We keep this case exploratory.

The five shortest of the 23 consistent periods are 68.84 seconds, 4.07 minutes, 4.25 minutes, 4.98 minutes and 5.97 minutes. For the shortest, we split 166 Gaia G observations spanning 5.3 years into two sets of 83. At the fitted period, the peaks in the two sets differ by 0.013 cycles, or about 0.9 seconds.

The 68.84-second fit has a peak-to-peak amplitude of 43 millimagnitudes and accounts for 55% of the weighted variance. The gaps between Gaia visits leave the number of intervening cycles uncertain. A continuous light curve with exposures of a few seconds could test whether the signal repeats from one cycle to the next.

For the 68.84-second source, a 30-second exposure would reduce a steady 43 mmag sine wave to about 31 mmag. At that period we measure just 2.3 and 4.5 mmag in ZTF g and r. In a simulation with the same sampling, a steady wave of that size would be easy to see. A different amplitude between colours or observing seasons, a frequency error or a sampling artefact could explain the discrepancy.

At the longer end, Gaia DR4 4036160744401288064 shows a 127.52-minute modulation in both time halves. Heating of a companion and geometric effects in a binary could produce long cycles. Test the orbital interpretation with velocities or alternating minima. Some white dwarf classifications are photometric. In crowded fields the source of the light may be a neighbour.

## Period tests
We inspected a heterogeneous shortlist from searches of Gaia DR4 G photometry. At each listed period we fit a constant plus one sinusoid using inverse variance weights. We repeat the fit in the first and second halves in time. Power is the fractional reduction in weighted squared residuals from a constant. The fitted amplitude is twice the sinusoid semi-amplitude. Times are Gaia days relative to JD 2455197.5. Positive centred millimagnitudes mean brighter.

We label a fold exploratory if either half has power below 0.20, the fitted phases differ by more than 0.10 cycles, or earlier checks raised a substantial peak, stability or host concern. These thresholds describe a retrospective screen. The same observations selected the frequencies. The halves test consistency, not independent detection. We have no calibrated survey-wide false-positive rate. The precision in the table allows reproduction of each fold.

## Prior records
Outside these 32 fields we list 5 additional comparison stars with earlier reports or close search peaks. The comparison table links the sources. These checks are excluded from the sample counts and the plotted folds.

We compared identifiers against SkyDex entries, available catalogue cross-matches and selected Zenodo tables. Some stars have earlier variability flags, comparison measurements or automated Gaia frequencies. This report provides measured folds and split tests. It does not assign priority for each period. See the catalogue notes for overlaps and ambiguous sources. Comparison samples include [a Gaia brightening search](https://skydex.org/gaia-dr4-white-dwarf-brightenings) and [a search around bright stars](https://skydex.org/gaia-dr4-white-dwarfs-beside-brighter-stars). Approximate positions are rounded field coordinates. Use the full Gaia IDs for pointing.

Xinghang Yu, Tianjin University. Data from [ESA Gaia and DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4).

## Gaia DR4 periods by source

Full Gaia IDs and periods follow. Digits reproduce the folds. See the CSV for flags and comparison measurements.

### 22 candidate periods and one known recovery

|Source|P (min)|P (s)|Peak to peak (mmag)|
|---|---:|---:|---:|
|Gaia DR4 4525742661987823104|1.1473656516|68.841939096|42.87|
|Gaia DR4 5416053300420647168|4.067873|244.07238|45.75|
|Gaia DR4 30012303751796864 (known ZZ Ceti)|4.247901|254.87406|41.02|
|Gaia DR4 1454622616185847936|4.9812|298.872|45.18|
|Gaia DR4 2900871042577041024|5.972949|358.37694|91.68|
|Gaia DR4 2961179873835777408|10.662388|639.74328|53.58|
|Gaia DR4 5567253088589205376|40.493212|2429.59272|51.33|
|Gaia DR4 5063894054052370304|47.497308|2849.83848|24.29|
|Gaia DR4 5383092999836049792|73.113105|4386.7863|197.0|
|Gaia DR4 3463462765662848128|74.485784|4469.14704|280.91|
|Gaia DR4 6069879852679725184|82.225256|4933.51536|210.95|
|Gaia DR4 4282126718181109760|82.779594|4966.77564|182.55|
|Gaia DR4 6714043441481231616|83.19061|4991.4366|237.58|
|Gaia DR4 5249326655725529472|89.327778|5359.66668|187.16|
|Gaia DR4 6664286073559655808|102.034366|6122.06196|173.26|
|Gaia DR4 3369022928816971648|110.959152|6657.54912|159.48|
|Gaia DR4 4036160744401288064|127.515263|7650.91578|286.93|
|Gaia DR4 6094781969981944704|141.45595|8487.357|225.08|
|Gaia DR4 2737376171788093696|141.55608|8493.3648|183.22|
|Gaia DR4 5414298655954106752|144.283898|8657.03388|217.93|
|Gaia DR4 6262958969300897152|153.369221|9202.15326|195.8|
|Gaia DR4 6006949197290663424|163.380206|9802.81236|293.86|
|Gaia DR4 5404892780674570880|165.854137|9951.24822|196.05|

### 9 exploratory periods

|Source|P (min)|P (s)|Peak to peak (mmag)|
|---|---:|---:|---:|
|Gaia DR4 5230049983503598080|1.56378806|93.8272836|41.42|
|Gaia DR4 6034560618616672896|2.1297685918|127.786115508|459.48|
|Gaia DR4 2369424060091391104|4.7696970293|286.181821758|52.17|
|Gaia DR4 4390681746002706176|4.8695747728|292.174486368|22.84|
|Gaia DR4 4656842239431980800|13.2683550149|796.101300894|297.18|
|Gaia DR4 4657117151811846656|13.2818578864|796.911473184|577.8|
|Gaia DR4 1967172369638700928|26.5585332152|1593.511992912|99.53|
|Gaia DR4 4352755462498433792|100.468829|6028.12974|299.11|
|Gaia DR4 3982007636324256000|150.12631|9007.5786|57.23|
