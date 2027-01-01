---
id: swift-j1922-443-hz-pulsar
name: "Swift J1922.7-1716 is a pulsar: 443 turns a second, 2.7-hour orbit"
short_description: "A known X-ray star turns 443 times a second while it strips a tiny companion; its pulse sat in archives since 2005"
claim: "The neutron star in the X-ray binary Swift J1922.7-1716 pulses at 443.0618 Hz in a circular orbit of 9747.47 s (2.708 h) with a projected radius of 46.9 light-ms. NICER photons of the 2024 outburst connect in phase over 58 days (Z2 = 440, noise gives 2), and RXTE data of 21 October 2005 show the same frequency and orbit (power 103, p = 1e-19 after trials). We found no earlier report of a pulsation, spin or orbital period."
claim_type: new discovery
status: candidate
kind: other-candidate
uat:
  - Millisecond pulsars
  - Low-mass x-ray binary stars
  - Neutron stars
moving: false
discoverer: "Misha Sychoff (@misha-sychoff)"
discovered_date: "2026-12-31"
images:
  cutout: null
  cutout_label: "Swift J1922.7-1716, faint outside of outbursts"
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 290.65415
  dec_deg: -17.28363
identifiers:
  - "Swift J1922.7-1716"
summary_rows:
  - label: "Position"
    value: "19 22 37.00 -17 17 01.1"
    dim: "Swift/UVOT, 0.6 arcsec (GCN 12522)"
  - label: "Rotation"
    value: "443.0618143 Hz"
    dim: "one turn in 2.257 ms; MJD 60394.441 TDB"
  - label: "Orbital period"
    value: "9747.471 +- 0.011 s"
    dim: "2.7076 hours"
  - label: "Orbit size"
    value: "46.90 +- 0.03 light-ms"
    dim: "neutron star, projected"
  - label: "Ascending node"
    value: "MJD 60394.46924 TDB"
    dim: "error 1.3 s"
  - label: "Companion"
    value: "at least 0.026 solar masses"
    dim: "27 Jupiter masses, for a neutron star of 1.4"
  - label: "Second telescope"
    value: "RXTE, 21 October 2005"
    dim: "power 103 where 16 other frequencies reach 20 at most"
reproduce:
  command: "python3 findings/code/swift-j1922-443-hz-pulsar/j1922_pulsar.py all"
  files:
    - path: findings/code/swift-j1922-443-hz-pulsar/doppler.csv
      label: The numbers in the chart
    - path: findings/code/swift-j1922-443-hz-pulsar/j1922_pulsar.py
      label: "Everything from the public files: orbit search, phase connection, tests, RXTE"
    - path: findings/code/swift-j1922-443-hz-pulsar/output.txt
      label: "What the script prints"
    - path: findings/code/swift-j1922-443-hz-pulsar/j1922_result.json
      label: "Ephemeris, daily phases, amplitudes by energy and brightness, pulse profile"
    - path: findings/code/swift-j1922-443-hz-pulsar/pint_check.py
      label: "Our barycentre times against the timing package PINT, photon by photon"
    - path: findings/code/swift-j1922-443-hz-pulsar/pint_check.txt
      label: "What that comparison prints"
  repo: null
  data_inputs: "NICER observations 6204180101-102 and 7204180101-145, RXTE observation 91430-01-02-00, from the public HEASARC copy on AWS"
credit:
  observed_by: "NASA NICER; NASA RXTE"
  measured_by: "Misha Sychoff with Claude (Anthropic)"
  found_by: "The star: Swift/BAT team (Tueller et al. 2005). The pulsation: Misha Sychoff with Claude (Anthropic); errors searched for with Google Gemini"
data:
  survey: "NICER; RXTE/PCA"
  release: "HEASARC public archive, read 2026-12-31"
  usage_rules: "public archives"
known_check:
  date: "2026-12-31"
  sources: ["list of accreting millisecond pulsars, arXiv 2610.10691 (October 2026)", "Astronomer's Telegrams 3741, 16451, 16461 and 16523", "OpenAlex, 21 works that name the star", "Falanga et al. 2006, A&A 456, L5", "DataCite", "web search", "Skydex entries"]
  result: "The star has been known since 2005 and as a neutron star since its X-ray bursts of 2011. The October 2026 list has 26 sources and does not include this one, and the telegrams on the 2024 outburst (X-ray, optical, radio) report no pulsation. No text we found gives a spin or a measured orbital period; Falanga et al. (2006) searched the same RXTE observation for periods from 2 ms to 1000 s without correcting for an orbit and gave limits of 4-5 % near 2.3 ms; the pulse there is at 3 % of all counts, background included. Degenaar et al. (2012) expected an orbit between about 1.5 and 5 hours and searched the Swift bursts only below 250 Hz. NASA ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/swift-j1922-443-hz-pulsar/doppler.csv", "x": "orbit", "y": ["nicer_mhz", "rxte_mhz"], "line": ["model_mhz"], "err": "error"}
    mode: "scatter"
    x_label: "Place in the 2.71-hour orbit (turns)"
    y_label: "Pulse frequency minus 443.0618 Hz (mHz)"
    series:
      - label: "NICER, 2024"
        style: points
        points:
          [[0.0472, -12.7, 0.4], [0.1275, -10.9, 0.35], [0.2175, -1.6, 0.35], [0.3025, 4.7, 0.25], [0.3605, 7.2, 0.4], [0.4628, 13.2, 0.15], [0.5548, 14.1, 0.4], [0.6459, 7.1, 0.3],
           [0.7399, 0.8, 0.65], [0.7745, -0.8, 0.4], [0.8716, -9.5, 0.4], [0.9608, -13, 0.3]]
      - label: "RXTE, 2005"
        style: points
        points:
          [[0.4918, 13.2], [0.5539, 12.6], [0.6147, 9.7], [0.6744, 5.1], [0.735, -1.4], [0.7963, -3.2], [0.0626, -12.5]]
      - label: "Circular orbit"
        style: line
        points:
          [[0, -13.39], [0.0167, -13.32], [0.0333, -13.1], [0.05, -12.74], [0.0667, -12.24], [0.0833, -11.6], [0.1, -10.84], [0.1167, -9.95],
           [0.1333, -8.96], [0.15, -7.87], [0.1667, -6.7], [0.1833, -5.45], [0.2, -4.14], [0.2167, -2.79], [0.2833, 2.79], [0.3, 4.14],
           [0.3167, 5.45], [0.3333, 6.7], [0.35, 7.87], [0.3667, 8.96], [0.3833, 9.95], [0.4, 10.84], [0.4167, 11.6], [0.4333, 12.24],
           [0.45, 12.74], [0.4667, 13.1], [0.4833, 13.32], [0.5, 13.39], [0.5167, 13.32], [0.5333, 13.1], [0.55, 12.74], [0.5667, 12.24],
           [0.5833, 11.6], [0.6, 10.84], [0.6167, 9.95], [0.6333, 8.96], [0.65, 7.87], [0.6667, 6.7], [0.6833, 5.45], [0.7, 4.14],
           [0.7167, 2.79], [0.7833, -2.79], [0.8, -4.14], [0.8167, -5.45], [0.8333, -6.7], [0.85, -7.87], [0.8667, -8.96], [0.8833, -9.95],
           [0.9, -10.84], [0.9167, -11.6], [0.9333, -12.24], [0.95, -12.74], [0.9667, -13.1], [0.9833, -13.32], [1, -13.39]]
---

## Plain-language summary

A neutron star squeezes more than the mass of the Sun into a ball the size of a city. This one turns 443 times a second while it pulls gas off a companion that is probably down to a few dozen Jupiter masses, and its weak, wobbling pulse went unnoticed in public archives for 21 years.

## Introduction

Swift J1922.7-1716 lights up in X-rays for months at a time, among others in 2005, 2011 and 2024. X-ray bursts in 2011 showed that it holds a neutron star (Degenaar et al. 2012, ApJ 759, 8), but its spin and orbit were unknown.

## Methods

We added power spectra of NICER data for 67 neutron-star and unclassified X-ray binaries. This star showed an excess at 443.05-443.08 Hz (p = 2e-13 before counting trials), so we searched circular orbits of 25 minutes to 14 hours (2e8 trials) and then joined the pulse phases over longer and longer gaps. Photon times were moved to the solar-system barycentre with our own code (JPL DE421); it agrees with the timing package PINT to 2.5 microseconds, a thousandth of a turn, on four NICER and two RXTE files. NICER also counts bursts of electrons, so stretches where the rate at 12-15 keV exceeds 2 per second are left out (2,783 s in 12 observations). Controls: orbit from one half of the observations, tested on the other; the same orbit at 160 other frequencies; RXTE data taken 18 years earlier, with only the orbital phase and a tiny frequency shift left free.

## Results

| Test (power Z2 of the fundamental) | Pulsar | Noise |
|---|---|---|
| NICER, 83 pieces, power added without phases | 631 | 166 +- 17, highest of 160 frequencies 212 |
| NICER, orbit from the other half | 331 and 300 | 82 and 84 |
| NICER, one phase for the 58 days of the outburst | 440 | 2 |
| RXTE, 3555 s, frequency fixed | 96 | at most 20 at 16 other frequencies |
| RXTE, frequency left free (2,196 trials) | 103 | |
| RXTE, no orbital correction | 4.5 | |
| RXTE, next 337 s, nothing fitted | 20 | 2 |

The pulsed count rate rises and falls with the star's brightness and is gone (-0.04 +- 0.02 per second) after the outburst, so the pulse belongs to this star and not to a neighbour. The semi-amplitude is 2.8 % of the counts in the outburst, 1.9 % below 0.8 keV and about 3 % above 1.2 keV. The second harmonic is 0.8 %, and there is nothing at half the frequency. If the orbit does not drift strongly, 59,654 orbits lie between the ascending nodes of 2005 and 2024 (59,653.94 +- 0.07 counted with the NICER period); a constant period would then be 9747.462 +- 0.001 s.

## Discussion

The mass function is 8.7e-6 solar masses. Unless we see the orbit almost face-on, the companion is a brown dwarf or a stripped star, as in SAX J1808.4-3658, and such pairs may later become "black widow" pulsars. Eccentricity is below 0.01 (99 %). During the 2024 outburst a position error of 0.6 arcsec moves the frequency by up to 3e-8 Hz and imitates a spin change of 2e-14 Hz/s, so we claim no change in the spin. The RXTE frequency alone is 1.7e-4 Hz higher (2.6 sigma). In 0.36 of an orbit it trades off against the orbital phase, so a small fluctuation moves it far; we do not take it as a real change. Tharindu Jayasinghe has since read the same files with new code and finds the same pulse and orbit (follow-up [photon-audit](https://skydex.org/swift-j1922-443-hz-pulsar/photon-audit)). What is still missing is a new observation: optical photometry can look for the 2.7-hour period, and X-ray timing of the next outburst can test the pulse.

## Corrections
2027-01-01: the event of 7 April 2024 was electrons hitting NICER and not an X-ray burst, as Tharindu Jayasinghe showed in the follow-up [photon-audit](https://skydex.org/swift-j1922-443-hz-pulsar/photon-audit). Our first selection kept its counts, and they diluted the pulse. The script now leaves out such flares, and the table, the chart and all NICER numbers come from the new run: the semi-amplitude rises from 2.4 to 2.8 %, the phase-connected power from 400 to 440. Frequency and orbit stayed the same within their errors. The search of the 2005 data by Falanga et al. (2006), which we had missed, is now in the check of earlier work.
