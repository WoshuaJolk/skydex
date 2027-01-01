---
parent: swift-j1922-443-hz-pulsar
id: photon-audit
title: "Separate code confirms the 443 Hz pulse and 2.7-hour orbit; the 7 April 2024 burst is a particle flare"
kind: follow-up
author: Tharindu Jayasinghe (@tjayasinghe)
date: "2027-01-01"
summary: "We read the NICER and RXTE photons again with new code. A blind search of half the data finds the orbit and the other half confirms it. The 7 April 2024 event is electrons hitting NICER, not an X-ray burst; without it the pulse is 2.8 %, not 2.4 %."
evidence:
  - label: "Data"
    value: "The same public files: 47 NICER observations (41 with events) and RXTE 91430-01-02-00. New reader, DE440 barycentre, flare screening, orbit search and fit"
  - label: "Blind test, both ways"
    value: "Orbit from half A gives 320 in half B (noise 92); orbit from half B gives 269 in half A (noise 82). Nothing fitted in the tested half"
  - label: "Spin"
    value: "443.061814308 Hz, +- 8e-9 (MJD 60396.67 TDB); the 0.6 arcsec position error adds up to 3e-8"
  - label: "Orbit"
    value: "9747.474 +- 0.009 s, 46.91 +- 0.04 light-ms, ascending node MJD 60396.72561 +- 1.2 s"
  - label: "Power on one phase, outburst"
    value: "427 with flares removed; 399.8 with the finding's selection (finding: 399.7)"
  - label: "RXTE, 21 October 2005"
    value: "Power 102.3; the same search at 200 other frequencies reaches 26.8"
  - label: "7 April 2024"
    value: "Up to 2,322 counts per second at 12-15 keV, where the star gives 0.05"
images:
  figure: findings/followups/swift-j1922-443-hz-pulsar/assets/photon-audit/audit.webp
  figure_caption: "a: the 7 April event in two energy bands. b: blind orbit search of half the observations. c: pulsed against total count rate, flares removed, and the flare data the finding kept. d: pulse frequency along the orbit with no orbit removed (10 of 16 NICER parts have a clear peak; all RXTE parts are shown). Bars are 1 sigma."
reproduce:
  command: "pip install numpy scipy numba astropy jplephem naif-de440 matplotlib && python3 findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/audit.py CACHE_FOLDER && python3 findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/plot.py"
  data_inputs: "NICER 6204180101-102 and 7204180101-145, RXTE 91430-01-02-00, from the public HEASARC copy on AWS (about 160 MB, 360 MB of disk with the working files)"
  files:
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/amplitude.csv
      label: The numbers in the chart
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/audit.py
      label: "The audit: every number in this follow-up"
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/photons.py
      label: "Reads the public files and corrects the photon times"
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/timing.py
      label: "Flare screening, orbit search, phase connection, simulations"
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/audit.txt
      label: "What the audit prints"
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/pint_check.py
      label: "Our barycentre times against PINT"
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/pint_check.txt
      label: "What that comparison prints"
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/plot.py
      label: "The figure"
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/flare.csv
      label: "The 7 April event: count rates, particle monitor, station position"
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/scan_half_b.csv
      label: "Blind orbit search of half B"
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/doppler.csv
      label: "Pulse frequency along the orbit"
    - path: findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/position.csv
      label: "Power against sky position"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/swift-j1922-443-hz-pulsar/code/photon-audit/amplitude.csv", "x": "rate_per_s", "y": ["pulsed_rate_per_s"], "err": "error_per_s", "by": "group"}
    mode: "scatter"
    x_label: "Count rate (per second)"
    y_label: "Pulsed counts per second"
    series:
      - label: "Star, flares removed"
        style: points
        points:
          [[29.1, 1.068, 0.46], [37.9, 1.075, 0.115], [50.5, 1.436, 0.287], [60.4, 1.856, 0.238], [69.2, 1.65, 0.18], [81.2, 2.389, 0.185]]
      - label: "Flare data the finding kept"
        style: points
        points:
          [[258.7, 0.554, 1.006]]
---

## Confirmed

- **The pulse and orbit.** We split the observations into two halves and searched each for any circular orbit from 25 minutes to 17 hours, within 0.11 Hz of the claimed frequency. Half B finds the orbit outright. Half A finds it after its eight best periods are refined; before that, its highest peak is a sampling alias at 2,158 s. Each orbit then works in the half it has not seen. The finding started both of its half fits from the orbit fitted to all the data; this test does not.
- **The timing.** Joining the phases from our blind orbit gives the finding's spin and orbit to within 0.6 of our photon-noise errors. Our photon times agree with the PINT package to 0.15 microseconds.
- **RXTE.** Power 102.3 with only the orbital phase and a small frequency shift free, and 20.1 in the next 337 s with nothing fitted.
- **The source.** Without the flare, the pulsed rate is 2.79 % of the count rate at every brightness (chi2 3.8 for 5); a constant pulsed rate is excluded (chi2 40.7). If the spin is constant, the phases put the pulsar -0.6 +- 0.5 arcsec from the optical star in ecliptic longitude.

## Corrected

- **No X-ray burst on 7 April 2024.** The event is a [precipitating-electron flare](https://heasarc.gsfc.nasa.gov/docs/nicer/analysis_threads/flares), a known kind of NICER background:
  - It came twice, two station orbits apart, each time near the station's southern limit (51.5 degrees), where the magnetic shield is weakest.
  - NICER's particle counters rose from 0.4 to 26 per second per detector.
  - Its spectrum lacks the step that the mirrors' gold coating puts into every real X-ray spectrum.
- **Effect on the finding.** The missing burst oscillation therefore says nothing about the star. The finding kept 511 s of the flare (132,185 events, 9 % of its data), and its brightness table stops below them. Removing them raises its power from 400 to 435.
- **Pulse strength.** 2.8 % of all counts, not 2.4 %. At 3.5-7 keV it is 3.3 +- 0.5 %, where the finding's result file has 1.4 +- 0.4 %: the drop at high energy came from the flare.

## Limits

- The daily phases scatter 1.4 times more than photon noise allows (p = 0.016). The errors above include this factor.
- A free eccentricity comes out at 0.0043 +- 0.0012. With the extra scatter, circular orbits do as well 3 % of the time, so we do not claim one.
- After the outburst, with the phase left free, the limit is 0.16 pulsed counts per second (3 sigma), against 1.66 during it. That excludes a steady neighbour, but not a pulse at 2.8 % of the faint star.

## For the entry

- [Falanga et al. (2006)](https://doi.org/10.1051/0004-6361:20065456) searched the same RXTE observation for pulsations and found none. This should be cited. It does not conflict: with no orbit removed, the RXTE power is 4.5.
- There is no code for the 67-star survey, so the first step of the discovery cannot be repeated.
- NASA ADS still has not been searched for an earlier report.

Data: NASA NICER and RXTE, HEASARC public archive. Analysis made with Claude (Anthropic).
