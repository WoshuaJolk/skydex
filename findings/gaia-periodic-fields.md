---
id: gaia-periodic-fields
name: 19 Gaia variable candidates with cycles from 1.69 to 56.50 min
short_description: Four ground surveys recover a 36.46-minute cycle in WDJ0008−2541. Its colours suggest a star hotter than 60,000 K.
claim: Gaia DR4 2335510753509244032 and 5915465191299488000 show smooth, large brightness changes every 36.46 and 56.50 minutes. A third source, Gaia DR4 5711519184637739648, shows a 53.93-minute signal in Gaia and ZTF.
claim_type: candidate sample
kind: short-period variable candidates
uat:
- Periodic variable stars
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-27'
batch_count: 19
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
- Gaia DR4 339722739065278720
- Gaia DR4 1292888067809406720
- Gaia DR4 4077240663477110912
- Gaia DR4 6029047083286438272
- Gaia DR4 4042449680461948800
- Gaia DR4 5936070112227113344
- Gaia DR4 4036324369853456256
summary_rows:
- label: Pulsator candidates
  value: 36.46 and 56.50 min
  dim: 0.116 and 0.114 mag peak to peak
- label: Gaia DR4 5711519184637739648
  value: 53.93 min
  dim: ZTF r agrees, g has a rival peak
- label: 19 fields
  value: 12 candidate cycles
  dim: 7 exploratory signals
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/gaia-periodic-fields/folds.webp
  figure_caption: Original Gaia G folds including comparison stars. Dots show visits and lines show medians in 16 phase bins.
reproduce:
  command: python3 findings/code/gaia-periodic-fields/verify.py
  files:
  - path: findings/code/gaia-periodic-fields/gaia_checks.csv
    label: Gaia DR4 catalogue periods and scan-angle checks for each source
  - path: findings/code/gaia-periodic-fields/periods.json
    label: Source index with Gaia periods, ZTF evidence and credit
  - path: findings/code/gaia-periodic-fields/ztf_peaks.csv
    label: Strongest period from each separate ZTF search
  - path: findings/code/gaia-periodic-fields/ztf_results.csv
    label: Brightness swings and phase changes at the Gaia period
  - path: findings/code/gaia-periodic-fields/ztf_targets.csv
    label: ZTF object IDs and positions relative to Gaia
  - path: findings/code/gaia-periodic-fields/ztf_epochs_1.csv
    label: ZTF heliocentric dates and magnitudes, part 1
  - path: findings/code/gaia-periodic-fields/ztf_repeat.py
    label: Check amplitudes, daily aliases and shifts in phase
  - path: findings/code/gaia-periodic-fields/ztf_search.py
    label: Find the strongest peak in each ZTF light curve
  - path: findings/code/gaia-periodic-fields/ztf_plot.py
    label: Plot the three bands side by side
  - path: findings/code/gaia-periodic-fields/ztf_notes.md
    label: Measurements, selection and reproduction instructions
  - path: findings/code/gaia-periodic-fields/catalog.csv
    label: Positions, trial periods and caveats
  - path: findings/code/gaia-periodic-fields/photometry.csv
    label: Working photometry
  - path: findings/code/gaia-periodic-fields/verify.py
    label: Check weighted powers in the full series and both halves
  - path: findings/code/gaia-periodic-fields/comparisons.csv
    label: Prior measurements and search peaks for comparison
  - path: findings/code/gaia-periodic-fields/wdj0008_colours.py
    label: Colour check using Wasserbaech’s table. Run with Python 3 in a SkyDex checkout.
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and ZTF
  usage_rules: Derived measurements with survey attribution.
known_check:
  sources:
  - SkyDex
  - Project cross-matches and published catalogues
  result: Five trial periods match both Gaia catalogue searches. Earlier TESS tests for two rapid variables examined different periods.
reported_to: not yet
---
## Plain-language summary
Two stars brighten and fade by more than a tenth of a magnitude in less than an hour. One of them, WDJ0008−2541, appears much hotter than the blue large-amplitude pulsators that first drew our attention. A third star repeats every 54 minutes in space and on the ground.

[Compare Gaia and both ZTF colours](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-periodic-fields/ztf_folds.webp). We searched 5,458 [ZTF measurements](https://irsa.ipac.caltech.edu/Missions/ztf.html) from 9 fields. The [individual peaks](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/gaia-periodic-fields/ztf_peaks.csv) and [source index](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/gaia-periodic-fields/periods.json) include disagreements. [Original report](https://github.com/macrogrants/skydex/pull/4256). The extra digits reproduce the folds.

## Results
**WDJ000844.56−254142.62 (Gaia DR4 2335510753509244032)** varies every 36.4591 minutes in Gaia. ZTF alone favours other periods. In [a follow-up to this entry](https://skydex.org/gaia-periodic-fields#followup-wdj0008-2541-not-a-blap), Haden Wasserbaech recovered 36.4592 minutes by combining ZTF, Pan-STARRS, SkyMapper and DECam without Gaia. His comparison of ultraviolet and optical colours puts the star above about 60,000 K, well above the usual range for a blue large-amplitude pulsator. What drives the cycle remains open.

**Does one survey drive the temperature result?** I repeated the colour fits using [Wasserbaech’s published photometry and models](https://github.com/macrogrants/skydex/blob/main/findings/followups/gaia-periodic-fields/code/wdj0008-2541-not-a-blap/colours.csv), leaving out GALEX, SkyMapper or Pan-STARRS in turn. Even without GALEX and assuming no reddening, the eight optical bands favour a hotter star. For the hydrogen atmosphere at log g = 7, the fit statistic χ² falls from 50.12 at 35,000 K to 3.13 at the upper grid edge of 150,000 K. That edge does not give a precise temperature. The [recalculation](https://github.com/macrogrants/skydex/blob/main/findings/code/gaia-periodic-fields/wdj0008_colours.py) uses the same observations and fits one brightness offset per model.

**Gaia DR4 5915465191299488000** varies every 56.50 minutes. Its smooth wave still makes it a candidate for a spectroscopic test of the blue pulsator interpretation.

Gaia DR4 5711519184637739648 shows a 60 mmag swing in Gaia G. At the Gaia period, the ZTF swings are 87 mmag in g and 67 mmag in r. With 493 red measurements the strongest peak is 53.93394 min. In 159 green measurements, a nearby daily alias at 51.98160 min is slightly stronger. Our earlier selection had 157 and 492 points and favoured 53.93 min in both bands. The green ranking depends on which visits enter the search.

## Candidate periods
We retain 12 candidate periods after removing five matches to the Gaia catalogue. We list seven less certain trials separately. Amplitudes are peak to peak in Gaia G.

Gaia match compares each period with the [Gaia DR4 LS and hybrid searches](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_variability/ssec_dm_vari_classifier_feature.html) within 0.1%. Both means both agree. Different means neither agrees. Missing denotes unavailable data. Scan flags a possible dependence on scan angle. Below means below our cut. Neither check establishes priority or confirms a period.

|Source|P (min)|P (s)|Candidate type|Evidence and limits|Gaia match|Scan|
|---|---:|---:|---|---|---|---|
|Gaia DR4 4037614371800103936|5.468459|328.10754|Rapid pulsator candidate|38.1 mmag. Sahoo et al. (2020). Earlier TESS tests at 120.02 min passed in 0/4 sectors.|different|below|
|Gaia DR4 4514116288619507072|5.907995|354.4797|Rapid variable|16.89 mmag. A small but persistent swing.|different|below|
|Gaia DR4 5233544063963121664|6.060632|363.63792|Rapid variable|44.48 mmag. Both Gaia halves support the cycle.|different|below|
|Gaia DR4 5407274838253246720|6.295222|377.71332|Rapid pulsator candidate|74.82 mmag. Sahoo et al. (2020). Earlier TESS tests at 109.09 min passed in 0/4 sectors.|different|below|
|Gaia DR4 1812911060058831232|6.330596|379.83576|Rapid variable|16.59 mmag. A low-amplitude signal.|different|below|
|Gaia DR4 5958201078029655040|9.1491974585|548.95184751|Large-amplitude rapid variable|96.27 mmag. Colour alone leaves the temperature open.|missing|below|
|Gaia DR4 2335510753509244032|36.4591251714|2187.547510284|Very hot variable candidate|116.31 mmag. Four ground surveys together recover the cycle. Colours disfavor a classical BLAP.|different|below|
|Gaia DR4 5950346716672669952|40.828316|2449.69896|Short-period variable|103.97 mmag. The swing exceeds a tenth of a magnitude.|different|below|
|Gaia DR4 5915632424431760512|51.5649669115|3093.89801469|Pulsation or binary modulation|84.67 mmag. Both mechanisms can give a smooth wave.|different|below|
|Gaia DR4 5672964779343677056|52.6055868951|3156.335213706|Large-amplitude variable|256.57 mmag. Rotation and accretion are possible.|different|missing|
|Gaia DR4 5711519184637739648|53.9339153054|3236.034918324|Three-colour variable|59.65 mmag. ZTF r independently recovers this cycle.|different|below|
|Gaia DR4 5915465191299488000|56.5043053721|3390.258322326|Possible blue pulsator|114.06 mmag. The smooth wave resembles pulsation.|different|below|

### Exploratory signals

|Source|P (min)|P (s)|Candidate type|Evidence and limits|Gaia match|Scan|
|---|---:|---:|---|---|---|---|
|Gaia DR4 339722739065278720|1.691095|101.4657|Known dwarf nova|1112.35 mmag. MGAB-V256. Weak in the second half.|different|below|
|Gaia DR4 1292888067809406720|1.838284955|110.2970973|Rapid signal in PG 1442+342|9.77 mmag. The shortest cycles need independent checks.|different|below|
|Gaia DR4 4077240663477110912|2.7339197964|164.035187784|Unresolved rapid variable|19.38 mmag. A nearby star may contribute.|different|below|
|Gaia DR4 6029047083286438272|3.8000627358|228.003764148|Unresolved rapid variable|351.22 mmag. A nearby star may contribute.|different|missing|
|Gaia DR4 4042449680461948800|4.8737081795|292.42249077|Rapid signal|122.23 mmag. The fit is less consistent.|missing|below|
|Gaia DR4 5936070112227113344|5.766005|345.9603|Two period choices|44.91 mmag. Gaia also lists 23.24708 min.|different|below|
|Gaia DR4 4036324369853456256|7.6766668239|460.600009434|Competing periods|422.08 mmag. A 2.72636 min peak competes.|missing|below|

## Period tests
We fitted a sine wave to the Gaia G observations and to each half separately, giving more weight to precise visits. Exploratory signals have a weak half (power below 0.20), a phase shift over 0.10 cycle or an earlier concern about the peak or host. The same data selected the periods, so the halves measure consistency.

## Prior records

The [earlier TESS table](https://github.com/macrogrants/skydex/blob/main/findings/followups/hot-subdwarf-binary-candidates-gaia-dr4-ztf/code/southern-tess-test-85-new-periods/tess_test_all_480.csv) tested 120.02 and 109.09 minutes for the two Sahoo sources. Those tests did not address the 5.47 and 6.30 minute signals. Both Gaia catalogue searches match five of the 24 periods.
We separately refit 7 comparison stars with earlier reports or close search peaks. The comparison table links the sources. These checks are excluded from the sample counts and the plotted folds.

We compared identifiers against SkyDex entries, available catalogue cross-matches and selected Zenodo tables. Some stars have earlier variability flags, comparison measurements or automated Gaia frequencies. This report provides measured folds and split tests. It does not assign priority for each period. See the catalogue notes for overlaps and ambiguous sources. Some entries occur in [Sahoo et al.](https://academic.oup.com/mnras/article/499/4/5508/5918385) or in [prior TESS tests](https://skydex.org/hot-subdwarf-binary-candidates-gaia-dr4-ztf).

I thank Haden Wasserbaech (@spartanhaden) for testing the period with ground surveys, identifying the temperature discrepancy and sharing the [photometry, model grid and analysis](https://github.com/macrogrants/skydex/pull/4338).

Xinghang Yu, Tianjin University. Data from [ESA Gaia and DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4). Additional data from [ZTF via IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html).

The [scan-angle screen](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu7var/sec_cu7var_spursig/ssec_cu7var_spursig_intro.html) uses Gaia DR4 spurious_signal. We flag G ≥ 15 if phot_g_scanangle_sig24 exceeds 7.206. At brighter magnitudes we flag values above 7.984, or above 5.469 with astro_scanangle_sig35 above 3.715. The CSV lists catalogue periods in minutes, computed as 1440 divided by frequency in cycles per day. Blank cells denote unavailable or unqueried quantities.

## Corrections

2026-12-27. Identified the periods used in earlier TESS tests, corrected the green ZTF peak in the catalogue and added Gaia catalogue and scan checks. Removed 5 previously reported periods from the target list and count. The original measurements remain available as comparisons in the supporting data.

2026-12-27. Updated the interpretation of WDJ0008−2541 after Wasserbaech’s follow-up and added a check that omits each survey in turn. The sample and periods are unchanged.
