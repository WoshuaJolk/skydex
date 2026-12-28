---
id: gaia-dr4-ztf-edge-on-binaries-self-lensing-null
name: "No repeating self-lensing flashes seen in 8,441 edge-on Gaia binaries, though most real ones would be too faint to see"
short_description: "No repeating self-lensing flash in 8,441 edge-on Gaia binaries. Most real ones are too faint for this data"
subtitle: "0 confirmed · 1,665 binaries observed at two or more predicted flash times · rules out only bright, well-timed flashes · expected flashes are mostly far fainter"
claim: "A search of 8,441 nearly edge-on Gaia DR4 binaries with unseen companions, most of them at least 1.2 solar masses, using ZTF, Gaia and TESS brightness data, confirmed no repeating self-lensing flash. If flashes were bright and came at the predicted time, fewer than 0.227% of the 1,665 binaries observed at two or more of those times would have one (95% confidence). The flashes expected from general relativity are at most 5 mmag in the 473 binaries lined up well enough, below what this search could detect."
claim_type: null-result
status: reported
kind: self-lensing-binary-null
uat:
  - Gravitational lensing
  - Astrometric binary stars
  - Stellar mass black holes
  - Neutron stars
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-28"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/figure.webp
  figure_caption: "Left: share of simulated flashes found, by brightness. Right: flash sizes expected in the 1,665 binaries observed twice or more"
  crosshair: false
coords: null
identifiers: []
summary_rows:
  - label: "confirmed flashes"
    value: "0 of 8,441 binaries"
    dim: "2 passed the detection rules and were rejected: an eclipsing binary and a star with outbursts"
  - label: "observed at two or more predicted times"
    value: "1,665 binaries"
    dim: "473 of them are lined up well enough to flash; 18 are in Gaia's black hole table"
  - label: "limit for bright, well-timed flashes"
    value: "< 0.227%"
    dim: "95% confidence; < 6.42% for companions of 3 or more solar masses (57 stars); < 18.97% for Gaia's black hole table (18 stars)"
  - label: "limit for 100 mmag flashes at random times"
    value: "< 0.79%"
    dim: "95% confidence; < 19.6% and < 37.1% for the same two groups"
  - label: "largest expected flash"
    value: "5.1 mmag"
    dim: "among the 473 binaries lined up well enough; the search found none of 60 simulated 10 mmag flashes per period range"
reproduce:
  command: "python3 findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/verify_finding.py"
  files:
    - path: findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/verify_finding.py
      label: "Recomputes the quoted numbers from the tables (standard library only)"
    - path: findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/survey_counts.csv
      label: "Binaries searched, observed and rejected"
    - path: findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/test_results.csv
      label: "Results of the three tests made before opening the data"
    - path: findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/known_binaries.csv
      label: "Result for each of the seven known self-lensing binaries"
    - path: findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/random_time_recovery.csv
      label: "Simulated flashes at random times: brightness, period and number found"
    - path: findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/covered_binaries_by_period.csv
      label: "The 1,665 binaries by period, group and data source"
    - path: findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/predicted_flash_sizes.csv
      label: "Flash sizes expected from general relativity"
    - path: findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/flash_time_errors.csv
      label: "How well Gaia predicts the flash time of the 1,665 binaries"
    - path: findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/upper_limits.csv
      label: "95% limits under each assumption"
    - path: findings/code/gaia-dr4-ztf-edge-on-binaries-self-lensing-null/rejected_triggers.csv
      label: "The two rejected cases"
  repo: null
  data_inputs: "Gaia DR4 binary orbits, black hole orbit table and epoch photometry; ZTF DR24 light curves; TESS 2-minute light curves"
credit:
  observed_by: "ESA Gaia mission; Zwicky Transient Facility; NASA TESS and Kepler"
  prior_work: "Kawahara et al. (2026) and earlier SkyDex searches by @woshuajolk, @MarceColl, @SinatrasC, @AlchemistChaos and @ckorhonen"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Gaia DR4, ZTF DR24 and TESS"
  release: "Gaia Data Release 4; ZTF Data Release 24"
  usage_rules: "All inputs are public archive products."
known_check:
  date: "2026-12-28"
  sources:
    - "Kawahara et al. (2026), arXiv:2612.16695"
    - "SkyDex pages gaia-dr4-tess-self-lensing-bh-null, cross-dataset-self-lensing-bh-null, gaia-dr4-tess-whole-sky-self-lensing-bh-null, gaia-dr4-bright-nss-tess-self-lensing-bh-null, gaia-dr4-faint-nss-microlensing-slb-null, tyche-2026-self-lensing-bh-sb1-null and tess-whole-archive-self-lensing-bh-limit"
  result: "Several earlier searches also found no black hole flashes. Their samples overlap this one, and the overlap was not counted. ADS and OpenAlex were not searched."
reported_to: "not yet"
---

## Plain-language summary

When a black hole or neutron star passes in front of its companion star, its gravity can briefly make the star look brighter, once per orbit. We looked for such flashes in 8,441 Gaia binaries seen nearly edge-on and confirmed none. The data could show only bright flashes, and most real ones should be much fainter.

**Read this first.**

- **This result does not rule out black holes in these binaries.** General relativity predicts flashes of at most 5.1 mmag (about 0.5%) in the binaries lined up well enough to flash. The search found none of the simulated 10 mmag flashes.
- **The strictest limit, 0.227%, assumes a bright flash at the predicted time.** Its 97.7% success rate comes from simulated flashes of 46 to 462 mmag. For 100 mmag flashes at random times, the limit is 0.79%.
- **Flash times are poorly known.** The search allowed shifts of up to two days. The orbit errors we derive are larger than that for 1,601 of the 1,665 binaries, so it may have looked at the wrong time.

## Introduction

Self-lensing flashes can reveal dark companions, and a few white dwarfs have been found this way ([Kawahara et al. 2026](https://arxiv.org/abs/2612.16695)). [Earlier](https://skydex.org/gaia-dr4-tess-self-lensing-bh-null) [SkyDex](https://skydex.org/cross-dataset-self-lensing-bh-null) [searches](https://skydex.org/gaia-dr4-tess-whole-sky-self-lensing-bh-null) for black holes, mainly with TESS, found none. We used ZTF and Gaia's own brightness data, which cover more orbits over several years.

## Methods

We chose Gaia DR4 binaries with periods of 50 to 1,500 days, orbits within about 9 degrees of edge-on, and an unseen companion of at least 1.2 solar masses. That gives 8,403. We added 38 orbits from Gaia's black hole table under looser rules: periods of 1.9 to 2,621 days and tilts up to 13.5 degrees from edge-on. For 26 of them Gaia's data gave us no minimum companion mass.

We removed smooth changes that repeat with the orbit, then looked for a short brightening at each predicted time. A detection needed at least two orbits. The rules were fixed before the real data was opened. Two earlier versions of the method had failed the false-alarm test, with 3 and 1 false alarms in 2,000. The version used here passed all three tests:

| Test | Result |
|---|---:|
| Known self-lensing binaries found | 6 of 7 |
| Simulated bright flashes found | 293 of 300 |
| False alarms in signal-free data | 0 of 2,000 |

The seven known binaries were the same ones used for the earlier versions. The one missed is SLB5.

## Results

ZTF covers 4,152 of the binaries, Gaia all 8,441 and TESS 66. We have data at two or more predicted flash times for 1,665. Two binaries passed the detection rules. One is an eclipsing binary that was fainter than normal at every predicted time. The other is a hot star with outbursts throughout its orbit. We rejected both.

| 95% upper limit on the share with a flash | Binaries | Bright flash at the predicted time | 100 mmag flash at a random time |
|---|---:|---:|---:|
| All | 1,665 | 0.227% | 0.79% |
| Companion of 3 or more solar masses | 57 | 6.42% | 19.6% |
| Gaia black hole table | 18 | 18.97% | 37.1% |

These are two-sided 95% limits. The random-time column uses the recovery measured for ZTF at each period, times 0.65 for binaries with no ZTF data. That factor is an assumption. Periods under 50 days were not simulated, so the 10 such binaries in the black hole table use the value for 50 to 200 days.

## Discussion

Only 473 of the 1,665 binaries are lined up closely enough to flash, if Gaia's angles are right. Their typical expected flash is 0.02 mmag. The null result therefore matches what general relativity predicts, and it says little about how many companions are black holes. Finding these flashes needs steadier photometry from space, and better orbits to say when to look.
