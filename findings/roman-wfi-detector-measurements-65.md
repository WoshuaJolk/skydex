---
id: roman-wfi-detector-measurements-65
name: 'Roman WFI detectors: 65 further measurements from commissioning data'
batch_count: 65
short_description: '65 checks of Roman’s detectors: flat fields, crosstalk, cosmic rays, noise and star halos'
claim: 65 measurements of the Roman Wide Field Instrument detectors from public commissioning data, in 14 kinds
  of test. The clearest positive result is a repeatable pixel-to-pixel flat-field residual of about 0.6% to 1% in
  the program 1061, ecliptic and M13 data. No confirmed amplifier steps, large-scale sky-flat patterns or stacked-pixel
  brighter-fatter effect are found, and no pooled crosstalk signal is claimed. These add to the 66 measurements
  already on Skydex.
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
- label: Repeatable pixel-to-pixel residual
  value: about 0.6% to 1%
  dim: 1061, ecliptic and M13 data
- label: Amplifier steps confirmed
  value: '0'
  dim: 10 entries
- label: Brighter-fatter groups passing
  value: 0 of 52
  dim: stacked pixels, 6 entries
reproduce:
  files:
  - path: findings/code/roman-wfi-detector-measurements-65/entries.csv
    label: All 65 original entries with full claims and links to their pages and code
  data_inputs: Public Roman WFI Level-2 commissioning exposures, programs 1006 to 1087, and Gaia DR4
credit:
  observed_by: Nancy Grace Roman Space Telescope Wide Field Instrument commissioning data, processed and served
    by the Roman SOC at STScI (MAST)
  measured_by: '@pmcao, Anna Cao and Alex Cao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the
    public products'
viewer_data:
  plot:
    title: Number of entries for each kind of test
    x_label: Kind of test, numbered in table order
    y_label: Entries
    series:
    - label: Entries (65 in total)
      mode: markers
      color: '#2563eb'
      points:
      - - 1
        - 10
      - - 2
        - 9
      - - 3
        - 9
      - - 4
        - 9
      - - 5
        - 8
      - - 6
        - 6
      - - 7
        - 4
      - - 8
        - 3
      - - 9
        - 2
      - - 10
        - 1
      - - 11
        - 1
      - - 12
        - 1
      - - 13
        - 1
      - - 14
        - 1
---

## Summary

These 65 entries test how Roman's 18 detectors behave, one program or group of programs at a time. Most are limits. The clearest positive result is a small pixel-to-pixel pattern left in the calibrated images of three data sets.

## Results by test

| Test | Entries | Result |
| --- | ---: | --- |
| Amplifier and readout segment steps | 10 | No confirmed steps. In nine entries 0 of 1,021 groups pass every test. One of 72 main M13 groups passes, but it fails the pixel check. |
| Crosstalk | 9 | No pooled crosstalk signal is claimed. A few individual detector pairs pass out of thousands tested, and they have not been confirmed. |
| Per-pixel flat residuals | 9 | A repeatable residual is found in the 1061 (90 of 90 groups), ecliptic (338 of 338) and M13 (16 of 18 detectors) data, with typical amplitudes of 0.6% to 1%. None is established in the other six entries. |
| Cosmic-ray tracks | 9 | Counts of 2 to 6 pixel tracks. In crowded fields these are upper limits, because star cores can look like tracks. |
| PSF halo wings | 8 | Brightness profiles out to 110 arcsec for eight program sets. The outer rings are limits in crowded fields. |
| Brighter-fatter effect in stacked pixels | 6 | 0 of 52 groups pass every test. |
| Nonlinearity below saturation | 4 | No curvature can be assigned to the detector. Two entries are consistent with zero, and colour effects explain or confuse the other two. |
| Large-scale sky-flat residuals | 3 | 0 of 406 measurable maps pass every test. |
| Cosmic-ray single-pixel rate | 2 | Program 1007 gives 0.033 to 0.051 events per million pixel-seconds. Program 1062 gives negative net rates in all six filters, so there is no detection there. |
| Pixel noise | 1 | Neighbouring pixels are correlated at about 0.57 in the LMC data. |
| PSF variation | 1 | PSF width varies by about 0.8% across each detector in the LMC data. |
| Dark-current audit | 1 | Dark current could not be measured. The six programs checked have no dedicated dark exposures. |
| Flickering-pixel follow-up | 1 | Of 720 flickering-pixel candidates followed up, 715 show the original pattern again and 241 switch between two states. |
| Saturated-star flux recovery | 1 | 61 of 65 stars brighter than G = 13 in program 1026 lose flux to saturation. This is one exposure. |

## Limits

- **Flat-field residuals:** the program 1061 images come from one night, and two of the three ecliptic samples come from one date each, so those results show the pattern repeats between pointings and not over time. M13 and the 307 s ecliptic sample cover more than one date.
- **LMC flat fields:** 25 of 162 groups pass the main tests, but the recovery test failed (correlation 0.827 where 0.9 was required), so the original entry claims none of them.
- **Crosstalk:** the pairs that pass are 2 of 1,224 in program 1007, 1 of 3,672 per program and 2 of 1,224 pooled in the deep fields, 1 of 1,224 in program 1043 (which the original entry calls marginal), 2 in the ecliptic data (both with negative coefficients), and 42 pair groups in the single program 1026 exposure.
- **Program 1026** has one exposure, so nothing measured there can be checked for repeatability.
- **Early data:** results may change as STScI updates the calibration files.

## Original entries

The numbers here are copied from the original entries. They were not measured again for this summary. Full claims are in `entries.csv`, and each link below opens the original page.

| Test | Program | Original entry | PR |
| --- | --- | --- | --- |
| Amplifier and readout segment steps | 1026 | [`roman-1026-f146-readout-segment-level-steps`](https://github.com/macrogrants/skydex/blob/8887ef4bb3034dff3c8f5168354df17926ba97f3/findings/roman-1026-f146-readout-segment-level-steps.md) | [#1547](https://github.com/macrogrants/skydex/pull/1547) |
| Amplifier and readout segment steps | 1007 | [`roman-commissioning-1007-amplifier-segment-level-steps`](https://github.com/macrogrants/skydex/blob/1749c5e78a3f40ca4a6fc197d2da84a2ae0a2995/findings/roman-commissioning-1007-amplifier-segment-level-steps.md) | [#1549](https://github.com/macrogrants/skydex/pull/1549) |
| Amplifier and readout segment steps | 1043 | [`roman-commissioning-1043-amplifier-segment-level-steps`](https://github.com/macrogrants/skydex/blob/8887ef4bb3034dff3c8f5168354df17926ba97f3/findings/roman-commissioning-1043-amplifier-segment-level-steps.md) | [#1547](https://github.com/macrogrants/skydex/pull/1547) |
| Amplifier and readout segment steps | 1061 | [`roman-commissioning-1061-readout-segment-level-steps`](https://github.com/macrogrants/skydex/blob/8887ef4bb3034dff3c8f5168354df17926ba97f3/findings/roman-commissioning-1061-readout-segment-level-steps.md) | [#1547](https://github.com/macrogrants/skydex/pull/1547) |
| Amplifier and readout segment steps | 1054 | [`roman-commissioning-bulge-1054-amplifier-segment-level-steps`](https://github.com/macrogrants/skydex/blob/7e57bb69c5453e8164df6b3159fd92f1d2eed6da/findings/roman-commissioning-bulge-1054-amplifier-segment-level-steps.md) | [#1540](https://github.com/macrogrants/skydex/pull/1540) |
| Amplifier and readout segment steps | 1049, 1062, 1084 | [`roman-commissioning-deep-field-readout-segment-level-steps`](https://github.com/macrogrants/skydex/blob/7e57bb69c5453e8164df6b3159fd92f1d2eed6da/findings/roman-commissioning-deep-field-readout-segment-level-steps.md) | [#1540](https://github.com/macrogrants/skydex/pull/1540) |
| Amplifier and readout segment steps | 1020, 1083 | [`roman-commissioning-ecliptic-readout-segment-level-steps`](https://github.com/macrogrants/skydex/blob/1749c5e78a3f40ca4a6fc197d2da84a2ae0a2995/findings/roman-commissioning-ecliptic-readout-segment-level-steps.md) | [#1549](https://github.com/macrogrants/skydex/pull/1549) |
| Amplifier and readout segment steps | 1087 | [`roman-commissioning-kepler-tile-1087-f146-readout-segment-level-steps`](https://github.com/macrogrants/skydex/blob/87b278b2420adc58c6481f22b5fb6a557920b21b/findings/roman-commissioning-kepler-tile-1087-f146-readout-segment-level-steps.md) | [#1551](https://github.com/macrogrants/skydex/pull/1551) |
| Amplifier and readout segment steps | 1018, 1006 | [`roman-commissioning-lmc-1018-1006-amplifier-segment-level-steps`](https://github.com/macrogrants/skydex/blob/8887ef4bb3034dff3c8f5168354df17926ba97f3/findings/roman-commissioning-lmc-1018-1006-amplifier-segment-level-steps.md) | [#1547](https://github.com/macrogrants/skydex/pull/1547) |
| Amplifier and readout segment steps | 1055 | [`roman-commissioning-m13-1055-stare-amplifier-segment-level-steps`](https://github.com/macrogrants/skydex/blob/87b278b2420adc58c6481f22b5fb6a557920b21b/findings/roman-commissioning-m13-1055-stare-amplifier-segment-level-steps.md) | [#1551](https://github.com/macrogrants/skydex/pull/1551) |
| Crosstalk | 1007 | [`roman-1007-crosstalk-coefficient-measurement`](https://github.com/macrogrants/skydex/blob/ec03f94a75b30733d9bac7f1c493bebd481b0ada/findings/roman-1007-crosstalk-coefficient-measurement.md) | [#1546](https://github.com/macrogrants/skydex/pull/1546) |
| Crosstalk | 1026 | [`roman-1026-crosstalk-coefficient`](https://github.com/macrogrants/skydex/blob/8887ef4bb3034dff3c8f5168354df17926ba97f3/findings/roman-1026-crosstalk-coefficient.md) | [#1547](https://github.com/macrogrants/skydex/pull/1547) |
| Crosstalk | 1043 | [`roman-1043-crosstalk-coefficient-measurement`](https://github.com/macrogrants/skydex/blob/bc5127f97306588163f9550ca2d3f065b2a3d0ad/findings/roman-1043-crosstalk-coefficient-measurement.md) | [#1566](https://github.com/macrogrants/skydex/pull/1566) |
| Crosstalk | 1061 | [`roman-1061-crosstalk-coefficient-measurement`](https://github.com/macrogrants/skydex/blob/706ad787bd8812037cafddb30146c70cedb618a1/findings/roman-1061-crosstalk-coefficient-measurement.md) | [#1545](https://github.com/macrogrants/skydex/pull/1545) |
| Crosstalk | 1054 | [`roman-commissioning-bulge-1054-crosstalk-coefficients`](https://github.com/macrogrants/skydex/blob/1749c5e78a3f40ca4a6fc197d2da84a2ae0a2995/findings/roman-commissioning-bulge-1054-crosstalk-coefficients.md) | [#1549](https://github.com/macrogrants/skydex/pull/1549) |
| Crosstalk | 1049, 1062, 1084 | [`roman-commissioning-deep-crosstalk-coefficient-census`](https://github.com/macrogrants/skydex/blob/ec03f94a75b30733d9bac7f1c493bebd481b0ada/findings/roman-commissioning-deep-crosstalk-coefficient-census.md) | [#1546](https://github.com/macrogrants/skydex/pull/1546) |
| Crosstalk | 1020, 1083 | [`roman-ecliptic-crosstalk-coefficients-1020-1083`](https://github.com/macrogrants/skydex/blob/1749c5e78a3f40ca4a6fc197d2da84a2ae0a2995/findings/roman-ecliptic-crosstalk-coefficients-1020-1083.md) | [#1549](https://github.com/macrogrants/skydex/pull/1549) |
| Crosstalk | 1006, 1018 | [`roman-lmc-wfi-crosstalk-coefficients`](https://github.com/macrogrants/skydex/blob/ec03f94a75b30733d9bac7f1c493bebd481b0ada/findings/roman-lmc-wfi-crosstalk-coefficients.md) | [#1546](https://github.com/macrogrants/skydex/pull/1546) |
| Crosstalk | 1055 | [`roman-m13-1055-crosstalk-coefficient-measurement`](https://github.com/macrogrants/skydex/blob/1749c5e78a3f40ca4a6fc197d2da84a2ae0a2995/findings/roman-m13-1055-crosstalk-coefficient-measurement.md) | [#1549](https://github.com/macrogrants/skydex/pull/1549) |
| Per-pixel flat residuals | 1007 | [`roman-commissioning-1007-per-pixel-flat-gain-measurement`](https://github.com/macrogrants/skydex/blob/4f76dcf22fbd41f9c8334a0dbec107fa5ebbe53b/findings/roman-commissioning-1007-per-pixel-flat-gain-measurement.md) | [#1609](https://github.com/macrogrants/skydex/pull/1609) |
| Per-pixel flat residuals | 1026 | [`roman-commissioning-1026-per-pixel-flat-gain-limits`](https://github.com/macrogrants/skydex/blob/5ddc3e7739d1021d43dedf5ca1ab98c3e0776062/findings/roman-commissioning-1026-per-pixel-flat-gain-limits.md) | [#1569](https://github.com/macrogrants/skydex/pull/1569) |
| Per-pixel flat residuals | 1043 | [`roman-commissioning-1043-per-pixel-flat-field-gain-measurement`](https://github.com/macrogrants/skydex/blob/906d2f2c91a26bd57e75c8fab076abfa869fdadb/findings/roman-commissioning-1043-per-pixel-flat-field-gain-measurement.md) | [#1576](https://github.com/macrogrants/skydex/pull/1576) |
| Per-pixel flat residuals | 1061 | [`roman-commissioning-1061-per-pixel-flat-gain-measurement`](https://github.com/macrogrants/skydex/blob/68f03a04b23dafe8b838b4ded3a51f97a286dc45/findings/roman-commissioning-1061-per-pixel-flat-gain-measurement.md) | [#1589](https://github.com/macrogrants/skydex/pull/1589) |
| Per-pixel flat residuals | 1054 | [`roman-commissioning-bulge-1054-per-pixel-flat-residuals`](https://github.com/macrogrants/skydex/blob/50d63fa47327f88029dfc66b755f323fc2a538d2/findings/roman-commissioning-bulge-1054-per-pixel-flat-residuals.md) | [#1592](https://github.com/macrogrants/skydex/pull/1592) |
| Per-pixel flat residuals | 1020, 1083 | [`roman-commissioning-ecliptic-per-pixel-flat-gain-measurement`](https://github.com/macrogrants/skydex/blob/3d550ddd0e84de19ff2d631ea0e6c979e33143b0/findings/roman-commissioning-ecliptic-per-pixel-flat-gain-measurement.md) | [#1606](https://github.com/macrogrants/skydex/pull/1606) |
| Per-pixel flat residuals | 1055 | [`roman-commissioning-m13-1055-stare-per-pixel-flat-field-gain-measurement`](https://github.com/macrogrants/skydex/blob/9058d34c76f5a9ee59a4d4ce36dd3008c58afeb4/findings/roman-commissioning-m13-1055-stare-per-pixel-flat-field-gain-measurement.md) | [#1579](https://github.com/macrogrants/skydex/pull/1579) |
| Per-pixel flat residuals | 1087 | [`roman-kepler-1087-f146-per-pixel-flat-gain-measurement`](https://github.com/macrogrants/skydex/blob/9058d34c76f5a9ee59a4d4ce36dd3008c58afeb4/findings/roman-kepler-1087-f146-per-pixel-flat-gain-measurement.md) | [#1579](https://github.com/macrogrants/skydex/pull/1579) |
| Per-pixel flat residuals | 1018, 1006 | [`roman-lmc-1018-1006-per-pixel-flat-gain-measurement`](https://github.com/macrogrants/skydex/blob/a1b2cb5f436123f928f34f1f8687fa963056fb66/findings/roman-lmc-1018-1006-per-pixel-flat-gain-measurement.md) | [#1582](https://github.com/macrogrants/skydex/pull/1582) |
| Cosmic-ray tracks | 1007 | [`roman-1007-cosmic-ray-multi-pixel-track-census`](https://github.com/macrogrants/skydex/blob/24174bf18cb6318ecd8033537ecb412b289b2982/findings/roman-1007-cosmic-ray-multi-pixel-track-census.md) | [#1601](https://github.com/macrogrants/skydex/pull/1601) |
| Cosmic-ray tracks | 1026 | [`roman-1026-cosmic-ray-multi-pixel-track-census`](https://github.com/macrogrants/skydex/blob/1ae06968a24db9f20b8f4a7eba9fa99851d33749/findings/roman-1026-cosmic-ray-multi-pixel-track-census.md) | [#1591](https://github.com/macrogrants/skydex/pull/1591) |
| Cosmic-ray tracks | 1043 | [`roman-1043-cosmic-ray-multi-pixel-track-census`](https://github.com/macrogrants/skydex/blob/50d63fa47327f88029dfc66b755f323fc2a538d2/findings/roman-1043-cosmic-ray-multi-pixel-track-census.md) | [#1592](https://github.com/macrogrants/skydex/pull/1592) |
| Cosmic-ray tracks | 1061 | [`roman-1061-cosmic-ray-multi-pixel-track-census`](https://github.com/macrogrants/skydex/blob/246ffb8ab37027536a96c60ef375ccaa5c0f21ee/findings/roman-1061-cosmic-ray-multi-pixel-track-census.md) | [#1584](https://github.com/macrogrants/skydex/pull/1584) |
| Cosmic-ray tracks | 1087 | [`roman-1087-kepler-f146-cosmic-ray-multi-pixel-track-census`](https://github.com/macrogrants/skydex/blob/704cf59e5a4539fe42cae21adb660c4032c80ef9/findings/roman-1087-kepler-f146-cosmic-ray-multi-pixel-track-census.md) | [#1575](https://github.com/macrogrants/skydex/pull/1575) |
| Cosmic-ray tracks | 1054 | [`roman-bulge-1054-cosmic-ray-multi-pixel-track-census`](https://github.com/macrogrants/skydex/blob/4f76dcf22fbd41f9c8334a0dbec107fa5ebbe53b/findings/roman-bulge-1054-cosmic-ray-multi-pixel-track-census.md) | [#1609](https://github.com/macrogrants/skydex/pull/1609) |
| Cosmic-ray tracks | 1049, 1062, 1084 | [`roman-deep-fields-cosmic-ray-multi-pixel-track-census`](https://github.com/macrogrants/skydex/blob/68f03a04b23dafe8b838b4ded3a51f97a286dc45/findings/roman-deep-fields-cosmic-ray-multi-pixel-track-census.md) | [#1589](https://github.com/macrogrants/skydex/pull/1589) |
| Cosmic-ray tracks | 1020, 1083 | [`roman-ecliptic-1020-1083-cosmic-ray-multi-pixel-track-census`](https://github.com/macrogrants/skydex/blob/1991c86524787c727b6f50c2a092ab9733c43590/findings/roman-ecliptic-1020-1083-cosmic-ray-multi-pixel-track-census.md) | [#1610](https://github.com/macrogrants/skydex/pull/1610) |
| Cosmic-ray tracks | 1018, 1006 | [`roman-lmc-1018-1006-cosmic-ray-multi-pixel-track-census`](https://github.com/macrogrants/skydex/blob/50d63fa47327f88029dfc66b755f323fc2a538d2/findings/roman-lmc-1018-1006-cosmic-ray-multi-pixel-track-census.md) | [#1592](https://github.com/macrogrants/skydex/pull/1592) |
| PSF halo wings | 1007 | [`roman-1007-psf-halo-wing-profile-measurement`](https://github.com/macrogrants/skydex/blob/9058d34c76f5a9ee59a4d4ce36dd3008c58afeb4/findings/roman-1007-psf-halo-wing-profile-measurement.md) | [#1579](https://github.com/macrogrants/skydex/pull/1579) |
| PSF halo wings | 1026 | [`roman-1026-psf-halo-wing-profile-measurement`](https://github.com/macrogrants/skydex/blob/5ddc3e7739d1021d43dedf5ca1ab98c3e0776062/findings/roman-1026-psf-halo-wing-profile-measurement.md) | [#1569](https://github.com/macrogrants/skydex/pull/1569) |
| PSF halo wings | 1043 | [`roman-1043-psf-halo-wing-profile-measurement`](https://github.com/macrogrants/skydex/blob/906d2f2c91a26bd57e75c8fab076abfa869fdadb/findings/roman-1043-psf-halo-wing-profile-measurement.md) | [#1576](https://github.com/macrogrants/skydex/pull/1576) |
| PSF halo wings | 1061 | [`roman-1061-psf-halo-wing-profile-measurement`](https://github.com/macrogrants/skydex/blob/704cf59e5a4539fe42cae21adb660c4032c80ef9/findings/roman-1061-psf-halo-wing-profile-measurement.md) | [#1575](https://github.com/macrogrants/skydex/pull/1575) |
| PSF halo wings | 1054 | [`roman-commissioning-bulge-1054-psf-halo-wing-profile-measurement`](https://github.com/macrogrants/skydex/blob/148599ed7dc367843086a3e53086798cefa67ea6/findings/roman-commissioning-bulge-1054-psf-halo-wing-profile-measurement.md) | [#1572](https://github.com/macrogrants/skydex/pull/1572) |
| PSF halo wings | 1020, 1083 | [`roman-commissioning-ecliptic-1020-1083-psf-halo-wing-profile-measurement`](https://github.com/macrogrants/skydex/blob/bc5127f97306588163f9550ca2d3f065b2a3d0ad/findings/roman-commissioning-ecliptic-1020-1083-psf-halo-wing-profile-measurement.md) | [#1566](https://github.com/macrogrants/skydex/pull/1566) |
| PSF halo wings | 1087 | [`roman-commissioning-kepler-tile-1087-psf-halo-wing-profile-measurement`](https://github.com/macrogrants/skydex/blob/9058d34c76f5a9ee59a4d4ce36dd3008c58afeb4/findings/roman-commissioning-kepler-tile-1087-psf-halo-wing-profile-measurement.md) | [#1579](https://github.com/macrogrants/skydex/pull/1579) |
| PSF halo wings | 1055 | [`roman-m13-1055-stare-psf-halo-wing-profile-measurement`](https://github.com/macrogrants/skydex/blob/148599ed7dc367843086a3e53086798cefa67ea6/findings/roman-m13-1055-stare-psf-halo-wing-profile-measurement.md) | [#1572](https://github.com/macrogrants/skydex/pull/1572) |
| Brighter-fatter effect in stacked pixels | 1054 | [`roman-bulge-1054-brighter-fatter-stacked-pixel-profiles-measurement`](https://github.com/macrogrants/skydex/blob/246ffb8ab37027536a96c60ef375ccaa5c0f21ee/findings/roman-bulge-1054-brighter-fatter-stacked-pixel-profiles-measurement.md) | [#1584](https://github.com/macrogrants/skydex/pull/1584) |
| Brighter-fatter effect in stacked pixels | 1049, 1062, 1084 | [`roman-commissioning-brighter-fatter-stacked-pixel-profiles-deep-fields-measurement`](https://github.com/macrogrants/skydex/blob/a1b2cb5f436123f928f34f1f8687fa963056fb66/findings/roman-commissioning-brighter-fatter-stacked-pixel-profiles-deep-fields-measurement.md) | [#1582](https://github.com/macrogrants/skydex/pull/1582) |
| Brighter-fatter effect in stacked pixels | 1087 | [`roman-commissioning-brighter-fatter-stacked-pixel-profiles-kepler-tile-1087-measurement`](https://github.com/macrogrants/skydex/blob/a1b2cb5f436123f928f34f1f8687fa963056fb66/findings/roman-commissioning-brighter-fatter-stacked-pixel-profiles-kepler-tile-1087-measurement.md) | [#1582](https://github.com/macrogrants/skydex/pull/1582) |
| Brighter-fatter effect in stacked pixels | 1018, 1006 | [`roman-commissioning-brighter-fatter-stacked-pixel-profiles-lmc-fields-measurement`](https://github.com/macrogrants/skydex/blob/246ffb8ab37027536a96c60ef375ccaa5c0f21ee/findings/roman-commissioning-brighter-fatter-stacked-pixel-profiles-lmc-fields-measurement.md) | [#1584](https://github.com/macrogrants/skydex/pull/1584) |
| Brighter-fatter effect in stacked pixels | 1020, 1083 | [`roman-ecliptic-1020-1083-brighter-fatter-stacked-pixel-profiles-measurement`](https://github.com/macrogrants/skydex/blob/68f03a04b23dafe8b838b4ded3a51f97a286dc45/findings/roman-ecliptic-1020-1083-brighter-fatter-stacked-pixel-profiles-measurement.md) | [#1589](https://github.com/macrogrants/skydex/pull/1589) |
| Brighter-fatter effect in stacked pixels | 1055 | [`roman-m13-1055-brighter-fatter-stacked-pixel-profile-measurement`](https://github.com/macrogrants/skydex/blob/246ffb8ab37027536a96c60ef375ccaa5c0f21ee/findings/roman-m13-1055-brighter-fatter-stacked-pixel-profile-measurement.md) | [#1584](https://github.com/macrogrants/skydex/pull/1584) |
| Nonlinearity below saturation | 1026 | [`roman-1026-unsaturated-nonlinearity-curvature-measurement`](https://github.com/macrogrants/skydex/blob/706ad787bd8812037cafddb30146c70cedb618a1/findings/roman-1026-unsaturated-nonlinearity-curvature-measurement.md) | [#1545](https://github.com/macrogrants/skydex/pull/1545) |
| Nonlinearity below saturation | 1054 | [`roman-bulge-1054-nonlinearity-residual-curvature-measurement`](https://github.com/macrogrants/skydex/blob/d8f463aa94f623ad1d4660861e1c2e18ba8076d4/findings/roman-bulge-1054-nonlinearity-residual-curvature-measurement.md) | [#1543](https://github.com/macrogrants/skydex/pull/1543) |
| Nonlinearity below saturation | 1018, 1006 | [`roman-lmc-1018-1006-unsaturated-nonlinearity-curvature`](https://github.com/macrogrants/skydex/blob/706ad787bd8812037cafddb30146c70cedb618a1/findings/roman-lmc-1018-1006-unsaturated-nonlinearity-curvature.md) | [#1545](https://github.com/macrogrants/skydex/pull/1545) |
| Nonlinearity below saturation | 1055 | [`roman-m13-1055-unsaturated-nonlinearity-curvature-measurement`](https://github.com/macrogrants/skydex/blob/d8f463aa94f623ad1d4660861e1c2e18ba8076d4/findings/roman-m13-1055-unsaturated-nonlinearity-curvature-measurement.md) | [#1543](https://github.com/macrogrants/skydex/pull/1543) |
| Large-scale sky-flat residuals | 1061 | [`roman-commissioning-1061-large-scale-sky-flat-residuals`](https://github.com/macrogrants/skydex/blob/d8f463aa94f623ad1d4660861e1c2e18ba8076d4/findings/roman-commissioning-1061-large-scale-sky-flat-residuals.md) | [#1543](https://github.com/macrogrants/skydex/pull/1543) |
| Large-scale sky-flat residuals | 1020, 1083 | [`roman-commissioning-ecliptic-large-scale-sky-flat-residuals`](https://github.com/macrogrants/skydex/blob/d8f463aa94f623ad1d4660861e1c2e18ba8076d4/findings/roman-commissioning-ecliptic-large-scale-sky-flat-residuals.md) | [#1543](https://github.com/macrogrants/skydex/pull/1543) |
| Large-scale sky-flat residuals | 1018, 1006 | [`roman-commissioning-lmc-1018-1006-sky-flat-residuals`](https://github.com/macrogrants/skydex/blob/7e57bb69c5453e8164df6b3159fd92f1d2eed6da/findings/roman-commissioning-lmc-1018-1006-sky-flat-residuals.md) | [#1540](https://github.com/macrogrants/skydex/pull/1540) |
| Cosmic-ray single-pixel rate | 1007 | [`roman-1007-cosmic-ray-sharp-pixel-rate`](https://github.com/macrogrants/skydex/blob/98cdda21a977fd625479b1290383cf7fdc0c28d2/findings/roman-1007-cosmic-ray-sharp-pixel-rate.md) | [#2401](https://github.com/macrogrants/skydex/pull/2401) |
| Cosmic-ray single-pixel rate | 1062 | [`roman-1062-cosmic-ray-sharp-pixel-rate`](https://github.com/macrogrants/skydex/blob/d8f463aa94f623ad1d4660861e1c2e18ba8076d4/findings/roman-1062-cosmic-ray-sharp-pixel-rate.md) | [#1543](https://github.com/macrogrants/skydex/pull/1543) |
| Pixel noise | 1018, 1006 | [`roman-lmc-1018-1006-detector-pixel-noise-measurement`](https://github.com/macrogrants/skydex/blob/7e57bb69c5453e8164df6b3159fd92f1d2eed6da/findings/roman-lmc-1018-1006-detector-pixel-noise-measurement.md) | [#1540](https://github.com/macrogrants/skydex/pull/1540) |
| PSF variation | 1018, 1006 | [`roman-lmc-psf-spatial-variation-measurement`](https://github.com/macrogrants/skydex/blob/7e57bb69c5453e8164df6b3159fd92f1d2eed6da/findings/roman-lmc-psf-spatial-variation-measurement.md) | [#1540](https://github.com/macrogrants/skydex/pull/1540) |
| Dark-current audit | 1049, 1062, 1084, 1087, 1054, 1055 | [`roman-commissioning-dark-current-audit-limits`](https://github.com/macrogrants/skydex/blob/9058d34c76f5a9ee59a4d4ce36dd3008c58afeb4/findings/roman-commissioning-dark-current-audit-limits.md) | [#1579](https://github.com/macrogrants/skydex/pull/1579) |
| Flickering-pixel follow-up | 1087 | [`roman-1087-kepler-rtn-candidate-followup-timeseries`](https://github.com/macrogrants/skydex/blob/246ffb8ab37027536a96c60ef375ccaa5c0f21ee/findings/roman-1087-kepler-rtn-candidate-followup-timeseries.md) | [#1584](https://github.com/macrogrants/skydex/pull/1584) |
| Saturated-star flux recovery | 1026 | [`roman-1026-bright-star-saturated-flux-recovery`](https://github.com/macrogrants/skydex/blob/98cdda21a977fd625479b1290383cf7fdc0c28d2/findings/roman-1026-bright-star-saturated-flux-recovery.md) | [#2401](https://github.com/macrogrants/skydex/pull/2401) |

The earlier [66-measurement detector entry](https://skydex.org/roman-wfi-commissioning-detector-characterization-66) covers related tests in other programs.
