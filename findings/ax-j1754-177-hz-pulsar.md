---
id: ax-j1754-177-hz-pulsar
name: "AX J1754.2-2754 is a pulsar: 177 turns a second, 36-minute orbit"
short_description: "A faint X-ray star turns 177 times a second; its companion laps it in 36 minutes, the shortest orbit of its kind"
claim: "The neutron star in the X-ray binary AX J1754.2-2754 pulses at 176.870226 Hz in a circular orbit of 2147.5 +- 1.2 s (35.8 min) with a projected radius of 3.92 light-ms, in XMM-Newton data of 17 March 2011. One phase solution fits all 42,244 s (Z2 = 326; the same search at 30 other frequencies reaches 34 at most), and the orbit from one half of the data predicts the pulse in the other (Z2 = 157 and 149, noise gives 2). If confirmed, no accreting millisecond pulsar we know of has a shorter orbit. We found no earlier report of a pulsation or a measured orbital period. A second observation is still missing."
claim_type: new discovery
status: candidate
kind: other-candidate
uat:
  - Millisecond pulsars
  - Low-mass x-ray binary stars
  - Neutron stars
moving: false
discoverer: "Misha Sychoff (@misha-sychoff)"
discovered_date: "2027-01-01"
images:
  cutout: null
  cutout_label: "AX J1754.2-2754, faint at visible wavelengths"
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 268.56029
  dec_deg: -27.90982
identifiers:
  - "AX J1754.2-2754"
summary_rows:
  - label: "Position"
    value: "17 54 14.47 -27 54 35.3"
    dim: "0.3 arcsec (Shaw et al. 2017)"
  - label: "Rotation"
    value: "176.8702259 Hz"
    dim: "one turn in 5.654 ms; statistical error 8e-7 Hz, MJD 55637.7469 TDB"
  - label: "Orbital period"
    value: "2147.5 +- 1.2 s"
    dim: "35.8 minutes"
  - label: "Orbit size"
    value: "3.92 +- 0.07 light-ms"
    dim: "neutron star, projected"
  - label: "Ascending node"
    value: "MJD 55637.50947 TDB"
    dim: "error 13 s"
  - label: "Companion"
    value: "at least 0.0059 solar masses"
    dim: "6 Jupiter masses, for a neutron star of 1.4"
  - label: "Plain Fourier transform"
    value: "power 55 and 54, noise up to 33"
    dim: "the two highest of 49 million frequencies, no orbit removed"
  - label: "Pulse"
    value: "12 % of the star's light"
    dim: "semi-amplitude, 0.5-5 keV (8.5 % rms)"
reproduce:
  command: "python3 findings/code/ax-j1754-177-hz-pulsar/ax_j1754_pulsar.py"
  files:
    - path: findings/code/ax-j1754-177-hz-pulsar/delay.csv
      label: The numbers in the chart
    - path: findings/code/ax-j1754-177-hz-pulsar/ax_j1754_pulsar.py
      label: "Everything from the public file: raw excess, orbit search, one phase for all data, tests"
    - path: findings/code/ax-j1754-177-hz-pulsar/output.txt
      label: "What the script prints"
    - path: findings/code/ax-j1754-177-hz-pulsar/ax_j1754_result.json
      label: "Orbit, amplitudes by energy and detector column, noise level, pulse profile"
    - path: findings/code/ax-j1754-177-hz-pulsar/xmm_position.csv
      label: "Place of the telescope against the solar-system barycentre (JPL Horizons)"
    - path: findings/code/ax-j1754-177-hz-pulsar/integral_burst.py
      label: "The long burst of March 2017 in INTEGRAL data: no pulse"
    - path: findings/code/ax-j1754-177-hz-pulsar/integral_burst.txt
      label: "What that script prints"
  repo: null
  data_inputs: "XMM-Newton observation 0651450101 (EPIC-pn Timing mode, MOS source list) and INTEGRAL science window 179200170010 (JEM-X), from the public HEASARC copy on AWS"
credit:
  observed_by: "ESA XMM-Newton (observation led by N. Degenaar); ESA INTEGRAL"
  measured_by: "Misha Sychoff with Claude (Anthropic)"
  found_by: "The star: ASCA Galactic centre survey (Sakano et al. 2002); its neutron star: Chelovekov and Grebenev (2007). The pulsation: Misha Sychoff with Claude (Anthropic); errors searched for with Google Gemini"
data:
  survey: "XMM-Newton EPIC-pn; INTEGRAL JEM-X"
  release: "HEASARC public archive, read 2027-01-01"
  usage_rules: "public archives"
known_check:
  date: "2027-01-01"
  sources: ["review with a table of accreting millisecond pulsars, arXiv 2610.10691 (October 2026)", "arXiv 1303.6640, 1707.02349 and 2407.18867", "catalogue of ultracompact binaries, arXiv 2305.07691", "Astronomer's Telegram 10195", "XRBcats", "OpenAlex, 42 works that name the star", "DataCite", "web search", "Skydex entries"]
  result: "The star was first seen in 1999, and an X-ray burst of 2005 showed a neutron star. Armas Padilla et al. (2013) used this observation (printed there as 0651450201) to look for pulsations, found none and announced a full description, which we could not find. Shaw et al. (2017) write that no orbital period has been measured and estimate some hours from the infrared brightness; XRBcats carries that estimate as 0.225 d. The October 2026 table of pulsars does not have the star, and the 2023 catalogue of ultracompact binaries has it as a candidate. NASA ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/ax-j1754-177-hz-pulsar/delay.csv", "x": "orbit", "y": ["delay_ms"], "line": ["model_ms"], "err": "error_ms"}
    mode: "scatter"
    x_label: "Place in the 35.8-minute orbit (turns)"
    y_label: "Pulse arrives late by (ms)"
    series:
      - label: "XMM-Newton, 2011"
        style: points
        points:
          [[0.0312, 0.46, 0.21], [0.0938, 2.3, 0.16], [0.1562, 3.14, 0.19], [0.2188, 4.1, 0.25], [0.2812, 3.56, 0.21], [0.3438, 3.63, 0.38], [0.4062, 2.12, 0.2], [0.4688, 0.87, 0.22],
           [0.5312, -0.53, 0.29], [0.5938, -2.51, 0.18], [0.6562, -3.33, 0.2], [0.7188, -3.94, 0.18], [0.7812, -3.56, 0.18], [0.8438, -3.1, 0.15], [0.9062, -2.01, 0.33], [0.9688, -0.86, 0.23]]
      - label: "Circular orbit"
        style: line
        points:
          [[0, 0], [0.0333, 0.814], [0.05, 1.211], [0.0667, 1.593], [0.0833, 1.959], [0.1, 2.303], [0.1167, 2.621], [0.1333, 2.911],
           [0.15, 3.169], [0.1667, 3.393], [0.1833, 3.579], [0.2, 3.726], [0.2167, 3.832], [0.2333, 3.896], [0.25, 3.917], [0.2667, 3.896],
           [0.2833, 3.832], [0.3, 3.726], [0.3167, 3.579], [0.3333, 3.393], [0.35, 3.169], [0.3667, 2.911], [0.3833, 2.621], [0.4, 2.303],
           [0.4167, 1.959], [0.4333, 1.593], [0.45, 1.211], [0.4667, 0.814], [0.5333, -0.814], [0.55, -1.211], [0.5667, -1.593], [0.5833, -1.959],
           [0.6, -2.303], [0.6167, -2.621], [0.6333, -2.911], [0.65, -3.169], [0.6667, -3.393], [0.6833, -3.579], [0.7, -3.726], [0.7167, -3.832],
           [0.7333, -3.896], [0.75, -3.917], [0.7667, -3.896], [0.7833, -3.832], [0.8, -3.726], [0.8167, -3.579], [0.8333, -3.393], [0.85, -3.169],
           [0.8667, -2.911], [0.8833, -2.621], [0.9, -2.303], [0.9167, -1.959], [0.9333, -1.593], [0.95, -1.211], [0.9667, -0.814], [1, 0]]
---

## Plain-language summary

A neutron star turns 177 times a second while a companion of some 6 to 20 Jupiter masses races around it in 36 minutes. Both stars and the space between them would fit between the Earth and the Moon.

## Introduction

AX J1754.2-2754 lies in the direction of the centre of our Galaxy and is a faint X-ray source, a few 1e35 erg/s at most. An X-ray burst in 2005 showed that it holds a neutron star, and a long burst in 2017 hinted at helium and a very close pair (Chenevez et al., ATel 10195). Its spin and its orbit were unknown.

## Methods

We looked for weak rhythms of 60-1200 Hz in the 609 open event lists of the fast Timing mode of XMM-Newton. This star showed an excess at 176.869-176.873 Hz (7 standard deviations, not enough by itself after so many trials). We then tried a million combinations of frequency and circular orbit (15 minutes to 25 hours) around it and joined the pulse phases over longer and longer stretches, up to the whole observation. Photon times are referred to the solar-system barycentre with the position of the spacecraft from JPL Horizons; an independent Earth ephemeris gives the same times to 0.2 microseconds apart from a constant.

## Results

Z2 is the power of the fundamental; noise gives 2.

| Test | Pulsar | Noise |
|---|---|---|
| One plain Fourier transform of all data, no orbit | 55 and 54, three orbital steps apart | highest of 49 million frequencies 33 |
| Power of 512 s pieces along the best orbit (standard deviations) | 13.6 | median 4.9, highest of 100 other frequencies 6.6 |
| One phase for the whole observation (Z2) | 326 | 23, highest of 30 other frequencies 34 |
| Orbit from the first half, Z2 in the second with nothing fitted | 157 | 2 |
| Orbit from the second half, Z2 in the first with nothing fitted | 149 | 2 |
| Single-pixel and double-pixel events (Z2) | 275 and 53, same amplitude | 2 |
| Detector columns away from the star, 20,724 photons (Z2) | 3.3 | 2 |

The pulse sits only in the detector columns where the star falls, and no other source in the field reaches 6 % of its light in the images of the MOS cameras. The phase stays constant through 16 pieces of time (chi2 = 16.2). The pulse is strong from 0.5 to 5 keV and not seen above (2.3 +- 2.2 % at 5-7 keV). There is nothing at half the frequency, and an eccentric orbit fits no better.

## Discussion

The mass function is 1.04e-7 solar masses. Only a dense companion with little hydrogen fits into so small an orbit, so it is probably the stripped core of a star. The shortest orbit in the October 2026 table is that of IGR J17062-6143, 37.97 minutes (Strohmayer et al. 2018), another faint and long-lasting source. Our orbit disagrees with the hours estimated from the infrared star at this position (Shaw et al. 2017), so that light may come from a jet or from another star.

All of this rests on one observation. The long burst of 2017 in INTEGRAL data shows no oscillation at 177 Hz (below 5 %), which neither confirms nor excludes the pulsar. Avi Agola has since searched the same file with separate code and finds the same spin and orbit, in each half of the data on its own (follow-up [own-code-finds-the-same-pulsar](https://skydex.org/ax-j1754-177-hz-pulsar/own-code-finds-the-same-pulsar)). The star has been quiescent since 2017 (Heinke et al. 2025), so new data must wait for its next bright phase.

## Corrections
2027-01-01: the independent analysis by Avi Agola is now named in the discussion. No number has changed.

2027-01-01, second note: the orbit of XMM-Newton in JPL Horizons, which we used, is wrong, by up to 130,000 km in 2015. On this day the error is below 60 km. With the orbit file that comes with the observation we get 176.8702262 Hz, 2147.53 s and 3.918 light-ms, all within the errors given here, so the numbers stay.
