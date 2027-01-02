---
id: x-ray-pulsations-mxb-1658-298-568-hz-hendrik
name: Coherent 568 Hz X-ray pulsations from the eclipsing neutron star MXB 1658-298
short_description: Intermittent pulsations between August 2000 and August 2001 at the known burst oscillation frequency
claim: The eclipsing neutron star binary MXB 1658-298 shows coherent X-ray pulsations at 567.9334 Hz outside of bursts in archival RXTE data. They are clear in six observations between August 2000 and August 2001, with amplitudes of 0.8 to 2.0 percent. The orbital phase was not fitted but taken from the eclipses. The projected orbit is 0.729 light seconds. About 567 Hz was known from burst oscillations. A paper of 2021 lists 304 s of the same day as a weak candidate at 567.89 Hz. We found no secure detection in the persistent emission published before.
claim_type: archival candidate
status: candidate
kind: other-candidate
uat:
- Millisecond pulsars
- Low-mass x-ray binary stars
- Eclipsing binary stars
- X-ray bursters
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/x-ray-pulsations-mxb-1658-298-568-hz-hendrik/search-eclipse-pulse.webp
  cutouts:
  - src: findings/assets/x-ray-pulsations-mxb-1658-298-568-hz-hendrik/search-eclipse-pulse.webp
    label: Frequency search, X-ray eclipse and pulse profile of 10 August 2001
  - src: findings/assets/x-ray-pulsations-mxb-1658-298-568-hz-hendrik/orbit-removed.webp
    label: Signal without and with the orbital correction
  - src: findings/assets/x-ray-pulsations-mxb-1658-298-568-hz-hendrik/field.webp
    label: Position of MXB 1658-298, Dark Energy Camera, 40 arcsec wide
  cutout_label: RXTE
  crosshair: false
  survey: auto
coords:
  ra_deg: 255.5272
  dec_deg: -29.9456
  epoch_mjd: 52131.47
identifiers:
- MXB 1658-298
- MXB 1659-298
- X1658-298
- V2134 Oph
summary_rows:
- label: Spin frequency
  value: 567.9334 Hz
  dim: barycentric, orbit removed, uncertainty about 0.0002 Hz
- label: Orbital period
  value: 25618.0 s
  dim: from 30 eclipses in the same data, known value
- label: a sin i
  value: 0.729 light seconds
  dim: uncertainty about 0.001
- label: Companion
  value: at least 0.23 to 0.29 solar masses
  dim: for neutron stars of 1.4 to 2.0 solar masses
- label: Highest power
  value: '86'
  dim: 10 August 2001, next peak between 20 and 2000 Hz has 33 or less
- label: Pulse amplitude
  value: 0.8 to 2.0 %
  dim: 0.6 percent median upper limit in 1999
viewer_data:
  export_pill: RXTE
  plot:
    mode: scatter
    x_label: MJD
    y_label: Pulse amplitude (%)
    series:
    - label: Pulse detected, power above 25
      color: '#e08a3c'
      points:
      - - 51763.786
        - 1.08
      - - 52027.681
        - 0.9
      - - 52029.738
        - 0.78
      - - 52032.722
        - 1.04
      - - 52131.442
        - 1.95
      - - 52132.642
        - 1.98
    - label: Power 25 or less
      color: '#8d867c'
      points:
      - - 51273.845
        - 0.32
      - - 51273.892
        - 0.43
      - - 51273.963
        - 0.11
      - - 51274.031
        - 0.1
      - - 51274.511
        - 0.0
      - - 51274.546
        - 0.21
      - - 51274.613
        - 0.0
      - - 51274.679
        - 0.0
      - - 51274.746
        - 0.0
      - - 51275.613
        - 0.0
      - - 51275.679
        - 0.0
      - - 51276.412
        - 0.19
      - - 51276.478
        - 0.21
      - - 51276.684
        - 0.21
      - - 51277.478
        - 0.25
      - - 51277.544
        - 0.23
      - - 51277.61
        - 0.22
      - - 51277.819
        - 0.45
      - - 51278.371
        - 0.18
      - - 51278.41
        - 0.16
      - - 51278.476
        - 0.28
      - - 51278.543
        - 0.0
      - - 51278.61
        - 0.0
      - - 51280.234
        - 0.24
      - - 51280.275
        - 0.1
      - - 51280.342
        - 0.31
      - - 51281.675
        - 0.42
      - - 51282.302
        - 0.4
      - - 51282.34
        - 0.2
      - - 51282.407
        - 0.11
      - - 51282.473
        - 0.08
      - - 51283.755
        - 0.77
      - - 51284.673
        - 0.11
      - - 51284.743
        - 0.3
      - - 51284.812
        - 0.17
      - - 51285.753
        - 0.0
      - - 51285.812
        - 0.41
      - - 51285.882
        - 0.0
      - - 51285.952
        - 0.23
      - - 51286.672
        - 0.33
      - - 51286.742
        - 0.05
      - - 51286.811
        - 0.18
      - - 51287.471
        - 0.14
      - - 51287.537
        - 0.11
      - - 51288.603
        - 0.46
      - - 51288.67
        - 0.18
      - - 51288.739
        - 0.23
      - - 51289.36
        - 0.09
      - - 51289.403
        - 0.26
      - - 51289.469
        - 0.18
      - - 51289.536
        - 0.0
      - - 51292.548
        - 0.13
      - - 51292.602
        - 0.0
      - - 51292.669
        - 0.0
      - - 51293.542
        - 0.0
      - - 51293.602
        - 0.29
      - - 51293.669
        - 0.58
      - - 51295.007
        - 0.29
      - - 51295.073
        - 0.17
      - - 51295.136
        - 0.0
      - - 51297.602
        - 0.21
      - - 51297.669
        - 0.29
      - - 51297.736
        - 0.0
      - - 51298.474
        - 0.38
      - - 51298.535
        - 0.0
      - - 51298.601
        - 0.0
      - - 51298.668
        - 0.0
      - - 51300.534
        - 0.26
      - - 51300.601
        - 0.1
      - - 51300.669
        - 0.14
      - - 51302.533
        - 0.38
      - - 51302.599
        - 0.32
      - - 51302.666
        - 0.07
      - - 51302.733
        - 0.0
      - - 51303.466
        - 0.34
      - - 51303.532
        - 0.16
      - - 51303.599
        - 0.26
      - - 51307.596
        - 0.2
      - - 51307.662
        - 0.39
      - - 51307.729
        - 0.22
      - - 51313.458
        - 0.32
      - - 51331.271
        - 0.43
      - - 51331.307
        - 0.23
      - - 51334.455
        - 0.4
      - - 51335.643
        - 0.63
      - - 51337.121
        - 0.4
      - - 51389.134
        - 0.0
      - - 51393.449
        - 0.25
      - - 51396.13
        - 1.37
      - - 51397.315
        - 0.72
      - - 51466.104
        - 0.1
      - - 51467.291
        - 0.0
      - - 51469.957
        - 0.5
      - - 51557.426
        - 0.23
      - - 51561.281
        - 0.03
      - - 51562.469
        - 0.0
      - - 51677.81
        - 0.0
      - - 51681.663
        - 0.0
      - - 51682.845
        - 0.54
      - - 51764.385
        - 0.74
      - - 51764.973
        - 0.7
      - - 51835.249
        - 0.26
      - - 51836.427
        - 0.0
      - - 51837.024
        - 0.43
      - - 51974.306
        - 0.08
      - - 51974.904
        - 0.59
      - - 51975.5
        - 0.48
      - - 51976.376
        - 0.52
      - - 51976.961
        - 0.39
      - - 51977.003
        - 0.0
      - - 52030.931
        - 0.89
      - - 52032.125
        - 0.35
      - - 52076.591
        - 0.62
      - - 52077.185
        - 0.34
      - - 52077.79
        - 0.27
      - - 52078.378
        - 0.22
      - - 52078.977
        - 0.19
      - - 52133.232
        - 0.27
      - - 52133.829
        - 0.73
      - - 52136.479
        - 1.07
      - - 52159.328
        - 0.6
      - - 52166.147
        - 0.83
      - - 52176.819
        - 1.58
      - - 52182.443
        - 1.44
      - - 53510.319
        - 0.91
      - - 54321.096
        - 0.0
reproduce:
  command: python3 findings/code/x-ray-pulsations-mxb-1658-298-568-hz-hendrik/summary.py
  files:
  - path: findings/code/x-ray-pulsations-mxb-1658-298-568-hz-hendrik/summary.py
    label: Detections, limits and companion mass
  - path: findings/code/x-ray-pulsations-mxb-1658-298-568-hz-hendrik/from_raw_data.py
    label: Pulse power from the public raw data
  - path: findings/code/x-ray-pulsations-mxb-1658-298-568-hz-hendrik/observations.csv
    label: All RXTE segments
  - path: findings/code/x-ray-pulsations-mxb-1658-298-568-hz-hendrik/profile.csv
    label: Folded pulse profile
  - path: findings/code/x-ray-pulsations-mxb-1658-298-568-hz-hendrik/search_10_august_2001.csv
    label: Frequency search
  - path: findings/code/x-ray-pulsations-mxb-1658-298-568-hz-hendrik/README.md
    label: File contents
  repo: null
  data_inputs: Public RXTE PCA event lists of MXB 1658-298, proposals 40050, 40414, 50410, 60048 and 60419.
credit:
  observed_by: Rossi X-ray Timing Explorer (NASA)
  measured_by: Hendrik (@Ginandstocks) with Claude, from public event lists
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: RXTE PCA
  release: HEASARC public archive
  usage_rules: public data; derived measurements only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position and name
  - OpenAlex full text, by names and frequency
  - arXiv
  result: Burst oscillations near 567 Hz are known since 2001 (arXiv astro-ph/0108009). Bahar et al. 2021 (arXiv 2102.03132) list 304 s of 10 August 2001 at 567.89 Hz with 4.5 sigma, but the source is missing in their results after the orbital correction. A claim of 890 Hz from 2020 (arXiv 2010.06638) was withdrawn by its authors. No secure detection in the persistent emission found. The Astronomer's Telegrams listed for 1658-298, 1659-298 and MXB 1659 were searched by title. ATel 8046 and ATel 8699 were read in full and report no pulsation. SIMBAD could not be checked.
reported_to: not yet
---

## Plain-language summary
MXB 1658-298 is a neutron star that pulls gas from a small companion. Every seven hours the companion passes in front of it. During explosions on its surface the X-ray light flickered about 567 times per second. In the calm light between the explosions, nobody had securely seen this beat. It is there after all, but only at times. Only a handful of such intermittent pulsars are known.

## Evidence
- **Orbit known in advance.** The eclipse tells when the neutron star is farthest away. Only the size of the orbit and the frequency were free. With the orbit shifted by half a turn the signal disappears.
- **Same frequency on different days.** Observations months apart agree within about 0.0003 Hz.
- **Gone in eclipse.** On 10 August 2001 the pulse vanishes while the companion covers the neutron star. The power is then 0.1.
- **Second harmonic.** A signal at twice the frequency has a power of 30.
- **All detectors.** The four active detectors show the pulse separately and in phase.

Output of from_raw_data.py, searching 567.90 to 567.97 Hz:
- 60048-04-01-00, orbit from the eclipses: 501263 photons, power 83.6 at 567.9334 Hz
- 60048-04-01-00, same orbit, half a turn wrong: 501263 photons, power 14.0 at 567.9220 Hz
- 60048-04-02-00, orbit from the eclipses: 183628 photons, power 29.6 at 567.9334 Hz
- 60048-04-02-00, same orbit, half a turn wrong: 183628 photons, power 12.4 at 567.9314 Hz
- 60048-02-01-00, orbit from the eclipses: 876127 photons, power 42.5 at 567.9331 Hz
- 60048-02-01-00, same orbit, half a turn wrong: 876127 photons, power 12.2 at 567.9133 Hz

Output of summary.py:
- Segments with a power above 25 at 567.9333 Hz (chance probability of one below 4e-6)
- 50410-01-04-00, 2000-08-07: power 44.5, amplitude 1.08 percent
- 60048-02-01-00, 2001-04-28: power 34.2, amplitude 0.9 percent
- 60048-02-02-00, 2001-04-30: power 26.0, amplitude 0.78 percent
- 60048-02-05-00, 2001-05-03: power 30.8, amplitude 1.04 percent
- 60048-04-01-00, 2001-08-10: power 86.1, amplitude 1.95 percent
- 60048-04-02-00, 2001-08-11: power 31.2, amplitude 1.98 percent
- 1999: 93 segments, no detection, median upper limit 0.56 percent
- 10 August 2001, folded profile, fundamental: power 87, amplitude 1.85 percent
- 10 August 2001, folded profile, second harmonic: power 28, amplitude 1.05 percent
- Search from 20 to 2000 Hz: highest power 79 near 567 Hz, next 30
- companion at least 0.23 solar masses for a neutron star of 1.4
- companion at least 0.29 solar masses for a neutron star of 2.0

## Limits
- All detections come from one instrument.
- XMM-Newton (24 September 2015) and NuSTAR (2015 and 2016) show no pulse, with limits of 1.3, 2.2 and 1.2 percent.
- The frequency is limited by the eclipse times, which scatter by several seconds. A change of the spin cannot be measured this way.
- The circular orbit is an assumption.
- Brightness alone does not explain when the pulse appears. It is also missing at similar count rates in 1999.

## Confidence
- **Real pulsation:** very high.
- **It comes from MXB 1658-298:** very high, because of the eclipses and the known burst frequency.
- **First secure detection outside of bursts:** likely, with the gaps named above.

## What would help now
A deep search with the same fixed orbit during the next outburst, for example with NICER.

## Corrections

- **2026-12-30:** Ricardo Pinho published an independent recalculation of four pulsars from the same public raw data (Zenodo, doi 10.5281/zenodo.25773559). Its report confirms this pulse at 567.93340 Hz. Significance there: 9.34 sigma, absent during the eclipse. It uses the same data, so it is not a detection with another telescope.
- **2026-12-30:** An independent blind search from 20 to 2048 Hz finds 567.934 Hz as the highest peak on 10 August 2001 (75, next 43). The other five observations are not significant in a blind search on their own, only at the known frequency. The orbit radius comes out as 0.727 instead of 0.729 light seconds, so its uncertainty is about 0.002.
