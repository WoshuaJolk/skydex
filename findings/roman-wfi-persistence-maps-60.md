---
id: roman-wfi-persistence-maps-60
name: 'Roman WFI persistence: 60 maps of the glow left behind by saturated stars'
batch_count: 60
short_description: How long saturated stars leave a glow on Roman’s detectors, mapped in 9 fields up to 9 exposures
  later
claim: In 60 stacked maps from Roman Wide Field Instrument commissioning data, saturated stars leave a measurable
  glow on the detector in the next exposure in the deep fields, the Abell 3128 field, the program 1007 Kepler-field
  mosaic and all four ecliptic samples, at 49 to 120 nJy in a small aperture. Two exposures later it is detected
  only in the two 307 s ecliptic samples (24 ± 5 and 14 ± 3 nJy), and three exposures later only in one of them
  (9 ± 3 nJy). The mean stacks show no detection in M13, the Kepler tile, program 1043, the LMC or the Galactic
  bulge. In 45 of the 60 entries, artificial signals planted at the expected brightness were not recovered to within
  the accuracy set beforehand, so faint amplitudes and limits are approximate.
claim_type: measurement
status: candidate
kind: instrument-calibration
uat:
- Astronomical detectors
- Calibration
- Astronomical instrumentation
- Infrared astronomy
moving: false
discoverer: Phuong M. Cao (@pmcao), Anna Cao, Alex Cao
discovered_date: '2026-12-14'
viewer: data-plot
summary_rows:
- label: One exposure later
  value: 49 to 120 nJy
  dim: 7 of 12 samples show a clear signal
- label: Two exposures later
  value: 24 ± 5 and 14 ± 3 nJy
  dim: 307 s ecliptic samples only
- label: Recovery tests failed
  value: 45 of 60 entries
  dim: planted signals at the expected brightness
reproduce:
  files:
  - path: findings/code/roman-wfi-persistence-maps-60/amplitudes.csv
    label: All 87 amplitudes, with errors, detection result and recovery test
  - path: findings/code/roman-wfi-persistence-maps-60/entries.csv
    label: All 60 original entries with full claims and links to their pages and code
  data_inputs: Public Roman WFI Level-2 commissioning exposures, programs 1006, 1007, 1020, 1043, 1049, 1054, 1055,
    1061, 1062, 1083, 1084 and 1087
credit:
  observed_by: Nancy Grace Roman Space Telescope Wide Field Instrument commissioning data, processed and served
    by the Roman SOC at STScI (MAST)
  measured_by: '@pmcao, Anna Cao and Alex Cao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the
    public products'
viewer_data:
  plot:
    title: Glow left by saturated stars, by number of exposures later
    x_label: Exposures later (lag)
    y_label: Mean signal in a 1.8-pixel aperture (nJy)
    series:
    - label: Ecliptic 307 s, September
      mode: lines+markers
      color: '#2563eb'
      points:
      - - 1
        - 120.0
        - 4.0
      - - 2
        - 24.0
        - 5.0
    - label: Ecliptic 307 s, October
      mode: lines+markers
      color: '#0891b2'
      points:
      - - 1
        - 64.0
        - 8.0
      - - 2
        - 14.0
        - 3.0
      - - 3
        - 9.0
        - 3.0
    - label: Ecliptic 294 s
      mode: lines+markers
      color: '#7c3aed'
      points:
      - - 1
        - 83.0
        - 5.0
      - - 2
        - 10.0
        - 6.0
      - - 3
        - -2.0
        - 9.0
    - label: Ecliptic 120 s
      mode: lines+markers
      color: '#db2777'
      points:
      - - 1
        - 72.0
        - 5.0
      - - 2
        - 5.0
        - 4.0
      - - 3
        - -3.0
        - 14.0
    - label: Kepler-field mosaic (1007)
      mode: lines+markers
      color: '#ea580c'
      points:
      - - 1
        - 71.0
        - 11.0
      - - 2
        - 25.0
        - 14.0
      - - 3
        - 10.0
        - 11.0
    - label: Abell 3128 field (1061)
      mode: lines+markers
      color: '#16a34a'
      points:
      - - 1
        - 48.7
        - 10.3
      - - 2
        - -1.0
        - 10.0
      - - 3
        - -27.0
        - 27.0
---

## Summary

A saturated star leaves a faint glow on the detector pixels it hit, which can look like a source in later exposures. These 60 entries stack the later exposures at the pixel where each saturated star had been, and compare that with nearby control positions. Together they follow the glow for up to nine exposures across nine sets of fields.

- **One exposure later:** there is a clear signal in seven of the 12 samples, from 49 to 120 nJy.
- **Two exposures later:** only the two 307 s ecliptic samples still show it, at 24 ± 5 and 14 ± 3 nJy.
- **Three exposures later:** only one of those was measured, and it is at 9 ± 3 nJy.
- **Four or more exposures later:** one value passes the detection rule, 8 ± 3 nJy in the deep fields at lag 4. Unsaturated comparison stars in the same images give 6.5 ± 11.3 nJy and none of the 17 detectors passes separately, so this is weak evidence.

## Results

Mean signal in a 1.8-pixel aperture (nJy) for the main saturated-star sample in each field. Lag is the number of exposures since the star was observed. Bold values are more than 3σ or were flagged as detections in the original entry. Blank cells were not measured in this batch.

| Field | Lag 1 | Lag 2 | Lag 3 | Lag 4 | Lag 5 | Lag 6 | Lag 7 | Lag 8 | Lag 9 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Deep fields (1049, 1062, 1084) | **80 ± 8** |  |  | **8 ± 3** | 19 ± 19 | −3 ± 10 | −4 ± 5 | 8 ± 27 | −5 ± 4 |
| Abell 3128 field (1061) | **48.7 ± 10.3** | −1 ± 10 | −27 ± 27 | −28 ± 32 | −10 ± 14 | −6 ± 11 | 34 ± 46 | 36 ± 43 | 3 ± 19 |
| Kepler-field mosaic (1007) | **71 ± 11** | 25 ± 14 | 10 ± 11 | 9 ± 10 | −69 ± 41 | −18 ± 59 | 0 ± 61 | 16 ± 58 |  |
| Ecliptic, 120 s (1020/1083 S120) | **72 ± 5** | 5 ± 4 | −3 ± 14 | 5 ± 4 | 13 ± 20 | 8 ± 6 | −15 ± 11 | −14 ± 13 | −51 ± 41 |
| Ecliptic, 294 s (1020/1083 S294) | **83 ± 5** | 10 ± 6 | −2 ± 9 | 135 ± 150 | 67 ± 54 | −117 ± 67 | −21 ± 16 | 11 ± 8 | 2 ± 5 |
| Ecliptic, 307 s, September (S307) | **120 ± 4** | **24 ± 5** |  |  |  |  |  |  |  |
| Ecliptic, 307 s, October (S307Q) | **64 ± 8** | **14 ± 3** | **9 ± 3** |  |  |  |  |  |  |
| M13 (1055) | 18 ± 15 | −16 ± 13 | −23 ± 18 | −54 ± 21 |  | −41 ± 17 | −7 ± 15 | −23 ± 15 | −40 ± 18 |
| Kepler tile (1087) | 7.5 ± 21.5 | −3.6 ± 11.7 | 20.5 ± 14.7 | 28.7 ± 15.5 |  | 42.2 ± 44.6 | −17.6 ± 30.3 | 20.9 ± 14.7 | −15.6 ± 19.6 |
| Program 1043 | 1 ± 15 | 9 ± 9 | −6 ± 18 | 1 ± 15 | 1 ± 13 | −90 ± 79 | −99 ± 96 |  |  |
| LMC (1006) | −216 ± 23 | −315 ± 29 | −215 ± 28 | −257 ± 41 | −357 ± 37 | −313 ± 62 | −276 ± 38 | −272 ± 41 |  |
| Galactic bulge (1054) | −311 ± 1440 | −2588 ± 1568 | −2074 ± 898 | −611 ± 864 | −1689 ± 838 | −8314 ± 3858 | −3270 ± 3671 | 9 ± 1253 | −1027 ± 893 |

The samples use different exposure times, gaps between exposures and star brightness ranges, so the rows should not be compared as if they were one experiment. Program 1043 and the Kepler tile use brighter stars than the others.

## Limits

- **The LMC and bulge values are not persistence.** The negative amplitudes also appear around unsaturated comparison stars at a similar level (for example −216 ± 23 against −398 ± 36 nJy in the LMC at lag 1), which points to crowding.
- **Recovery tests failed in 45 of the 60 entries.** Artificial signals planted at the expected brightness came back outside the range of 0.80 to 1.25 set beforehand. Brighter planted signals were usually recovered better. The per-value result is in `amplitudes.csv`.
- **The deep-field lag 1 value** is 10 times its error, but the original entry does not state whether the pooled value passed its detection rule.
- **M13 and the Kepler tile are less clear than the table suggests.** Their means are not detections, but the median stacks at lag 1 are positive (43 and 23.5 nJy), which the original entries report as a diagnostic.
- **Detector and filter are partly mixed together** in the samples, so differences between detectors are not established.

## Data and credit

The numbers here are copied from the original entries. They were not measured again for this summary. The original pages, code and figures are in the closed PRs [#1546](https://github.com/macrogrants/skydex/pull/1546), [#1569](https://github.com/macrogrants/skydex/pull/1569), [#1572](https://github.com/macrogrants/skydex/pull/1572), [#1575](https://github.com/macrogrants/skydex/pull/1575), [#1576](https://github.com/macrogrants/skydex/pull/1576), [#1582](https://github.com/macrogrants/skydex/pull/1582), [#1589](https://github.com/macrogrants/skydex/pull/1589), [#1591](https://github.com/macrogrants/skydex/pull/1591), [#1592](https://github.com/macrogrants/skydex/pull/1592), [#1594](https://github.com/macrogrants/skydex/pull/1594), [#1596](https://github.com/macrogrants/skydex/pull/1596), [#1601](https://github.com/macrogrants/skydex/pull/1601), [#1604](https://github.com/macrogrants/skydex/pull/1604), [#1606](https://github.com/macrogrants/skydex/pull/1606), [#1609](https://github.com/macrogrants/skydex/pull/1609), [#1610](https://github.com/macrogrants/skydex/pull/1610), [#1612](https://github.com/macrogrants/skydex/pull/1612), [#1619](https://github.com/macrogrants/skydex/pull/1619), [#1628](https://github.com/macrogrants/skydex/pull/1628), [#1629](https://github.com/macrogrants/skydex/pull/1629), and `entries.csv` links to each page. Earlier aperture measurements of the same effect are in [the 66-measurement detector entry](https://skydex.org/roman-wfi-commissioning-detector-characterization-66).
