---
id: gaia-periodic-fields
name: 24 Gaia variable candidates with cycles from 1.69 to 178.59 min
short_description: Two possible blue pulsators vary by about 0.11 mag. A third star shows a 54-minute cycle in three colours.
claim: Gaia DR4 2335510753509244032 and 5915465191299488000 show smooth, large brightness changes every 36.46 and 56.50 minutes. A third source, Gaia DR4 5711519184637739648, shows a 53.93-minute signal in Gaia and ZTF.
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
- label: Pulsator candidates
  value: 36.46 and 56.50 min
  dim: 0.116 and 0.114 mag peak to peak
- label: Gaia DR4 5711519184637739648
  value: 53.93 min
  dim: ZTF r agrees, g has a rival peak
- label: 24 fields
  value: 17 candidate cycles
  dim: 7 exploratory signals
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/gaia-periodic-fields/folds.webp
  figure_caption: Gaia G by phase. Dots show visits and lines show medians in 16 phase bins.
reproduce:
  command: python3 findings/code/gaia-periodic-fields/verify.py
  files:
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
Two stars brighten and fade by more than a tenth of a magnitude in less than an hour. Their smooth waves make them interesting targets for a search for blue large-amplitude pulsators. A third star repeats every 54 minutes in space and in ground-based observations.

[Compare Gaia and both ZTF colours](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-periodic-fields/ztf_folds.webp). We searched 5,458 [ZTF measurements](https://irsa.ipac.caltech.edu/Missions/ztf.html) from 9 fields. The [individual peaks](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/gaia-periodic-fields/ztf_peaks.csv) and [source index](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/gaia-periodic-fields/periods.json) include disagreements. [Original report](https://github.com/macrogrants/skydex/pull/4256). The extra digits reproduce the folds.

## Results
Gaia DR4 2335510753509244032 and 5915465191299488000 vary every 36.46 and 56.50 minutes. A spectrum could tell us whether either is hot enough to be a blue large-amplitude pulsator. Other periods are stronger in the available ZTF data for the first star.

Gaia DR4 5711519184637739648 shows a 60 mmag swing in Gaia G. At the Gaia period, the ZTF swings are 87 mmag in g and 67 mmag in r. With 493 red measurements the strongest peak is 53.93394 min. In 159 green measurements, a nearby daily alias at 51.98160 min is slightly stronger. Our earlier selection had 157 and 492 points and favoured 53.93 min in both bands. The green ranking depends on which visits enter the search.

## Candidate periods
The first 17 pass the Gaia checks. We list seven less certain trials separately. Amplitudes are peak to peak in Gaia G.

|Source|P (min)|P (s)|Candidate type|Evidence and limits|
|---|---:|---:|---|---|
|Gaia DR4 4037614371800103936|5.468459|328.10754|Rapid pulsator candidate|38.1 mmag. Sahoo catalogue source.|
|Gaia DR4 4514116288619507072|5.907995|354.4797|Rapid variable|16.89 mmag. A small but persistent swing.|
|Gaia DR4 5233544063963121664|6.060632|363.63792|Rapid variable|44.48 mmag. Both Gaia halves support the cycle.|
|Gaia DR4 5407274838253246720|6.295222|377.71332|Rapid pulsator candidate|74.82 mmag. Sahoo catalogue source. A prior TESS search tested another period.|
|Gaia DR4 1812911060058831232|6.330596|379.83576|Rapid variable|16.59 mmag. A low-amplitude signal.|
|Gaia DR4 5958201078029655040|9.1491974585|548.95184751|Large-amplitude rapid variable|96.27 mmag. Colour alone leaves the temperature open.|
|Gaia DR4 2335510753509244032|36.4591251714|2187.547510284|Possible blue pulsator|116.31 mmag. A smooth wave. ZTF favours other peaks.|
|Gaia DR4 5950346716672669952|40.828316|2449.69896|Short-period variable|103.97 mmag. The swing exceeds a tenth of a magnitude.|
|Gaia DR4 5915632424431760512|51.5649669115|3093.89801469|Pulsation or binary modulation|84.67 mmag. Both mechanisms can give a smooth wave.|
|Gaia DR4 5672964779343677056|52.6055868951|3156.335213706|Large-amplitude variable|256.57 mmag. Rotation and accretion are possible.|
|Gaia DR4 5711519184637739648|53.9339153054|3236.034918324|Three-colour variable|59.65 mmag. ZTF r independently recovers this cycle.|
|Gaia DR4 5915465191299488000|56.5043053721|3390.258322326|Possible blue pulsator|114.06 mmag. The smooth wave resembles pulsation.|
|Gaia DR4 2414702734902984704|70.174837|4210.49022|Short-period variable|190.24 mmag. The Gaia classifier lists a similar frequency.|
|Gaia DR4 5534971500217752704|79.552281|4773.13686|Short-period variable|163.09 mmag. The Gaia classifier lists a similar frequency.|
|Gaia DR4 5302837898077348608|94.5934098932|5675.604593592|Short-period variable|125.04 mmag. The cycle lasts over an hour.|
|Gaia DR4 5840566841476999936|110.737588|6644.25528|Possible binary|64.64 mmag. Sahoo catalogue source.|
|Gaia DR4 2397905186527558400|178.590243|10715.41458|Low-amplitude variable|29.12 mmag. The Gaia classifier lists a similar frequency.|

### Exploratory signals

|Source|P (min)|P (s)|Candidate type|Evidence and limits|
|---|---:|---:|---|---|
|Gaia DR4 339722739065278720|1.691095|101.4657|Known dwarf nova|1112.35 mmag. MGAB-V256. Weak in the second half.|
|Gaia DR4 1292888067809406720|1.838284955|110.2970973|Rapid signal in PG 1442+342|9.77 mmag. The shortest cycles need independent checks.|
|Gaia DR4 4077240663477110912|2.7339197964|164.035187784|Unresolved rapid variable|19.38 mmag. A nearby star may contribute.|
|Gaia DR4 6029047083286438272|3.8000627358|228.003764148|Unresolved rapid variable|351.22 mmag. A nearby star may contribute.|
|Gaia DR4 4042449680461948800|4.8737081795|292.42249077|Rapid signal|122.23 mmag. The fit is less consistent.|
|Gaia DR4 5936070112227113344|5.766005|345.9603|Two period choices|44.91 mmag. Gaia also lists 23.24708 min.|
|Gaia DR4 4036324369853456256|7.6766668239|460.600009434|Competing periods|422.08 mmag. A 2.72636 min peak competes.|

## Period tests
We fitted a sine wave to the Gaia G observations and to each half separately, giving more weight to precise visits. Exploratory signals have a weak half (power below 0.20), a phase shift over 0.10 cycle or an earlier concern about the peak or host. The same data selected the periods, so the halves measure consistency.

## Prior records
We separately refit 7 comparison stars with earlier reports or close search peaks. The comparison table links the sources. These checks are excluded from the sample counts and the plotted folds.

We compared identifiers against SkyDex entries, available catalogue cross-matches and selected Zenodo tables. Some stars have earlier variability flags, comparison measurements or automated Gaia frequencies. This report provides measured folds and split tests. It does not assign priority for each period. See the catalogue notes for overlaps and ambiguous sources. Some entries occur in [Sahoo et al.](https://academic.oup.com/mnras/article/499/4/5508/5918385) or in [prior TESS tests](https://skydex.org/hot-subdwarf-binary-candidates-gaia-dr4-ztf).

Xinghang Yu, Tianjin University. Data from [ESA Gaia and DPAC](https://www.cosmos.esa.int/web/gaia/data-release-4). Additional data from [ZTF via IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html).
