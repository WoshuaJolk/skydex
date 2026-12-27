---
id: gaia-white-dwarf-period-tests
name: 15 white dwarf candidates including a 299-second ZTF recovery
short_description: A 299-second cycle stands out in both ZTF colours. We also recover the 255-second pulse of a known white dwarf.
claim: Gaia DR4 1454622616185847936 varies every 298.872 seconds. Separate searches of 1,421 ZTF measurements recover this cycle in green and red. Gaia DR4 30012303751796864 recovers a known ZZ Ceti period.
claim_type: candidate sample
kind: period tests in white dwarf candidates
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 15
coords:
  ra_deg: 279.80012429
  dec_deg: 20.773301
identifiers:
- Gaia DR4 4525742661987823104
- Gaia DR4 5416053300420647168
- Gaia DR4 1454622616185847936
- Gaia DR4 2900871042577041024
- Gaia DR4 2961179873835777408
- Gaia DR4 5567253088589205376
- Gaia DR4 5063894054052370304
- Gaia DR4 5383092999836049792
- Gaia DR4 5230049983503598080
- Gaia DR4 6034560618616672896
- Gaia DR4 2369424060091391104
- Gaia DR4 4390681746002706176
- Gaia DR4 4656842239431980800
- Gaia DR4 4657117151811846656
- Gaia DR4 1967172369638700928
summary_rows:
- label: Known comparison TIC 640201450
  value: 254.874 s
  dim: 66 Gaia and 887 ZTF visits
- label: Gaia DR4 1454622616185847936
  value: 298.872 s
  dim: 133 Gaia and 1,421 ZTF visits
- label: Period assessment
  value: 7 candidate periods
  dim: 8 exploratory trials including the scan warning
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/gaia-white-dwarf-period-tests/folds.webp
  figure_caption: Original Gaia G folds including comparison stars. Dots show visits and lines show medians in 16 phase bins.
reproduce:
  command: python3 findings/code/gaia-white-dwarf-period-tests/verify.py
  files:
  - path: findings/code/gaia-white-dwarf-period-tests/gaia_checks.csv
    label: Gaia DR4 catalogue periods and scan-angle checks for each source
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
  result: Both catalogue searches match 16 periods. TIC 640201450 is a known ZZ Ceti star from Romero et al. (2024). We make no blanket priority claim.
reported_to: not yet
---
## Plain-language summary
Two white dwarf candidates brighten and fade in under five minutes. The faster one is a known pulsator with almost the same swing in green and red light. The slower one shows a larger swing in green. Fast observations in both colours at once could test whether pulsations or rotating surface features drive these changes.

Gaia DR4 4525742661987823104 is a cautionary case. Its 68.84-second fit may trace the changing orientation of the Gaia observations. Neither ZTF filter recovers the signal.

Of the original 32 fields, seven retain candidate periods and eight are exploratory. We removed 16 Gaia catalogue matches and one published ZZ Ceti period from the target list. The latter serves as a ZTF comparison.

[Compare Gaia and both ZTF colours](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-white-dwarf-period-tests/ztf_folds.webp). We searched 7,424 [ZTF measurements](https://irsa.ipac.caltech.edu/Missions/ztf.html) from 10 fields. The [individual peaks](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/gaia-white-dwarf-period-tests/ztf_peaks.csv) and [source index](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/gaia-white-dwarf-period-tests/periods.json) include disagreements. [Original report](https://github.com/macrogrants/skydex/pull/4257).

## Results
Gaia gives 4.247901 min for Gaia DR4 30012303751796864. In separate searches, 423 green and 464 red ZTF measurements give 4.247901431 and 4.247901223 min. The brightness swings are 0.041 mag in Gaia G, 0.040 mag in g and 0.038 mag in r. This is the known ZZ Ceti star TIC 640201450. [Romero et al. (2024), Tables 1 and 3](https://arxiv.org/pdf/2407.07260) report 254.87 seconds from TESS. We count it as an independent recovery.

For Gaia DR4 1454622616185847936, the strongest peaks in 721 green and 700 red measurements give 4.981199980 and 4.981198468 min. At the Gaia period of 298.872 seconds, the fitted swings are 0.047 and 0.031 mag. The green peak is much stronger than the red one.

The [Gaia EDR3 white dwarf catalogue](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/MNRAS/508/3877/maincat) lists the two stars as WDJ032109.02+141056.37 and WDJ140241.54+321719.02. Its hydrogen atmosphere models give about 12,000 and 13,000 K respectively. The catalogue identifies the candidates. Our comparison tests their periods.

For comparison source Gaia DR4 4352755462498433792 the green peak is near 100.47 minutes, while the red search favours 478.68 minutes. We exclude this catalogue period from the target list.

The three shortest candidate periods are 4.07, 4.98 and 5.97 minutes. Agreement between halves at a preselected period measures internal consistency.

For the exploratory 68.84-second fit, Gaia reports a strong scan-angle dependence (sig24 = 24.13) and a strong correlation with the image parameter determination model (−0.876). The catalogue LS peak at 89.8621 minutes comes from a search that cannot test 68.84 seconds. We retain the trial for checking possible instrumental effects.

For the 68.84-second source, a 30-second exposure would reduce a steady 43 mmag sine wave to about 31 mmag. At that period we measure just 2.3 and 4.5 mmag in ZTF g and r. In a simulation with the same sampling, a steady wave of that size would be easy to see. A different amplitude between colours or observing seasons, a frequency error or a sampling artefact could explain the discrepancy.

At the longer end, Gaia DR4 4036160744401288064 shows a 127.52-minute modulation in both time halves. Heating of a companion and geometric effects in a binary could produce long cycles. Test the orbital interpretation with velocities or alternating minima. Some white dwarf classifications are photometric. In crowded fields the source of the light may be a neighbour.

## Period tests
We inspected a heterogeneous shortlist from searches of Gaia DR4 G photometry. At each listed period we fit a constant plus one sinusoid using inverse variance weights. We repeat the fit in the first and second halves in time. Power is the fractional reduction in weighted squared residuals from a constant. The fitted amplitude is twice the sinusoid semi-amplitude. Times are Gaia days relative to JD 2455197.5. Positive centred millimagnitudes mean brighter.

A strong scan warning combined with failed external checks also triggers an exploratory label. We label a fold exploratory if either half has power below 0.20, the fitted phases differ by more than 0.10 cycles, or earlier checks raised a substantial peak, stability or host concern. These thresholds describe a retrospective screen. The same observations selected the frequencies. The halves test consistency, not independent detection. We have no calibrated survey-wide false-positive rate. The precision in the table allows reproduction of each fold.

## Prior records
Outside the original 32 fields we list 5 additional comparison stars with earlier reports or close search peaks. The comparison table links the sources. These checks are excluded from the sample counts and the plotted folds.

We compared identifiers against SkyDex entries, available catalogue cross-matches and selected Zenodo tables. Some stars have earlier variability flags, comparison measurements or automated Gaia frequencies. This report provides measured folds and split tests. It does not assign priority for each period. See the catalogue notes for overlaps and ambiguous sources. Comparison samples include [a Gaia brightening search](https://skydex.org/gaia-dr4-white-dwarf-brightenings) and [a search around bright stars](https://skydex.org/gaia-dr4-white-dwarfs-beside-brighter-stars). Approximate positions are rounded field coordinates. Use the full Gaia IDs for pointing.

Xinghang Yu, Tianjin University. Data from [ESA Gaia and DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4).

## Gaia DR4 periods by source

Full Gaia IDs and periods follow. Digits reproduce the folds. See the CSV for flags and comparison measurements.

### 7 candidate periods

Gaia match compares each period with the [Gaia DR4 LS and hybrid searches](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html) within 0.1%. Both means both agree. Different means neither agrees. Missing denotes unavailable data. Scan flags a possible dependence on scan angle. Below means below our cut. Neither check establishes priority or confirms a period.

|Source|P (min)|P (s)|Peak to peak (mmag)|Gaia match|Scan|
|---|---:|---:|---:|---|---|
|Gaia DR4 5416053300420647168|4.067873|244.07238|45.75|different|below|
|Gaia DR4 1454622616185847936|4.9812|298.872|45.18|different|below|
|Gaia DR4 2900871042577041024|5.972949|358.37694|91.68|different|below|
|Gaia DR4 2961179873835777408|10.662388|639.74328|53.58|different|below|
|Gaia DR4 5567253088589205376|40.493212|2429.59272|51.33|different|below|
|Gaia DR4 5063894054052370304|47.497308|2849.83848|24.29|different|below|
|Gaia DR4 5383092999836049792|73.113105|4386.7863|197.0|different|below|

### 8 exploratory periods

|Source|P (min)|P (s)|Peak to peak (mmag)|Gaia match|Scan|
|---|---:|---:|---:|---|---|
|Gaia DR4 4525742661987823104 (scan warning)|1.1473656516|68.841939096|42.87|different|alert|
|Gaia DR4 5230049983503598080|1.56378806|93.8272836|41.42|missing|below|
|Gaia DR4 6034560618616672896|2.1297685918|127.786115508|459.48|different|below|
|Gaia DR4 2369424060091391104|4.7696970293|286.181821758|52.17|different|below|
|Gaia DR4 4390681746002706176|4.8695747728|292.174486368|22.84|different|below|
|Gaia DR4 4656842239431980800|13.2683550149|796.101300894|297.18|different|below|
|Gaia DR4 4657117151811846656|13.2818578864|796.911473184|577.8|different|missing|
|Gaia DR4 1967172369638700928|26.5585332152|1593.511992912|99.53|different|below|

The [scan-angle screen](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_spursig/ssec_cu7var_spursig_intro.html) uses Gaia DR4 spurious_signal. We flag G ≥ 15 if phot_g_scanangle_sig24 exceeds 7.206. At brighter magnitudes we flag values above 7.984, or above 5.469 with astro_scanangle_sig35 above 3.715. The CSV lists catalogue periods in minutes, computed as 1440 divided by frequency in cycles per day. Blank cells denote unavailable or unqueried quantities.

## Corrections

2026-12-27. Moved the 68.84-second trial to the exploratory group following a scan-angle and image-quality check. Added Gaia catalogue comparisons and identified missing measurements. Removed 17 previously reported periods from the target list and count. The original measurements remain available as comparisons in the supporting data.
