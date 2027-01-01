---
id: igr-j17361-201-hz-pulsar
name: "IGR J17361-4441 is a pulsar: 201 turns a second, 46-minute orbit"
short_description: "The 'white dwarf that shredded a planet' is a neutron star: 201 turns a second, in a 46-minute orbit"
claim: "The X-ray transient IGR J17361-4441 in the globular cluster NGC 6388, explained in 2014 as a white dwarf tearing a planet apart, shows pulsations at 200.843964 +- 0.000001 Hz in a circular orbit of 2753 +- 2 s (45.9 min) with a projected orbital radius of 4.92 +- 0.09 light-ms, in XMM-Newton data from 23 September 2011. One phase solution fits all 41,238 s (Z2 = 206; the same search at 30 other frequencies reaches 37 at most), and the orbit found in the first half of the data predicts the pulse in the second (Z2 = 73, noise gives 2). A white dwarf would break apart at this rate, so the source is a neutron star. We found no earlier report of a pulsation or an orbit. It has not been confirmed in a second observation."
claim_type: new discovery
status: candidate
kind: other-candidate
uat:
  - Millisecond pulsars
  - Low-mass x-ray binary stars
  - Neutron stars
  - Globular star clusters
moving: false
discoverer: "Misha Sychoff (@misha-sychoff)"
discovered_date: "2027-01-01"
images:
  cutout: null
  cutout_label: "The globular cluster NGC 6388; the X-ray star lies near its centre"
  fov_arcsec: 240
  survey: auto
coords:
  ra_deg: 264.07258
  dec_deg: -44.73499
identifiers:
  - "IGR J17361-4441"
summary_rows:
  - label: "Position"
    value: "17 36 17.42 -44 44 06.0"
    dim: "Chandra (Pooley et al. 2011, ATel 3627)"
  - label: "Rotation"
    value: "200.843964 Hz"
    dim: "one turn in 4.979 ms; statistical error 1e-6 Hz, MJD 55827.6393 TDB"
  - label: "Orbital period"
    value: "2753 +- 2 s"
    dim: "45.9 minutes"
  - label: "Orbit size"
    value: "4.92 +- 0.09 light-ms"
    dim: "neutron star, projected"
  - label: "Ascending node"
    value: "MJD 55827.41688 TDB"
    dim: "error 12 s"
  - label: "Companion"
    value: "at least 0.0063 solar masses"
    dim: "6.6 Jupiter masses, for a neutron star of 1.4"
  - label: "Pulse"
    value: "5 % of the star's light"
    dim: "semi-amplitude, 0.5-2.5 keV; not seen above 2.5 keV"
  - label: "Why it was missed"
    value: "earlier search ended at 150 Hz"
    dim: "same data, no orbit removed (Bozzo et al. 2014)"
reproduce:
  command: "python3 findings/code/igr-j17361-201-hz-pulsar/igr_j17361_pulsar.py"
  files:
    - path: findings/code/igr-j17361-201-hz-pulsar/delay.csv
      label: The numbers in the chart
    - path: findings/code/igr-j17361-201-hz-pulsar/igr_j17361_pulsar.py
      label: "Everything from the public file: raw excess, orbit search, one phase for all data, tests"
    - path: findings/code/igr-j17361-201-hz-pulsar/output.txt
      label: "What the script prints"
    - path: findings/code/igr-j17361-201-hz-pulsar/igr_j17361_result.json
      label: "Orbit, amplitudes by energy and detector column, noise level, pulse profile"
    - path: findings/code/igr-j17361-201-hz-pulsar/xmm_position.csv
      label: "Place of the telescope against the solar-system barycentre (its own orbit file, Earth from JPL Horizons)"
  repo: null
  data_inputs: "XMM-Newton observation 0679380301 (EPIC-pn Timing mode, MOS source list), from the public HEASARC copy on AWS"
credit:
  observed_by: "ESA XMM-Newton (time granted by the project scientist, N. Schartel)"
  measured_by: "Misha Sychoff with Claude (Anthropic)"
  found_by: "The star: INTEGRAL (Gibaud et al. 2011, ATel 3565). The pulsation: Misha Sychoff with Claude (Anthropic); errors searched for with Google Gemini"
data:
  survey: "XMM-Newton EPIC-pn"
  release: "HEASARC public archive, read 2027-01-01"
  usage_rules: "public archives"
known_check:
  date: "2027-01-01"
  sources: ["arXiv 1409.6664 (the same observation) and 1407.5081", "Chandra page on NGC 6388, 16 April 2015", "review with a table of accreting millisecond pulsars, arXiv 2610.10691 (October 2026)", "P. Freire's list of pulsars in globular clusters", "OpenAlex, 32 works that name the star", "DataCite", "web search", "Skydex entries"]
  result: "Bozzo et al. (2014) searched this observation for periodic signals up to 150 Hz, found a slow flicker near 0.1 Hz and no pulsation (limit 5.7 %). Del Santo et al. (2014) explained the outburst with a planet torn apart by a white dwarf; the Chandra page lists the missing pulsations among the reasons, and a paper of December 2026 (arXiv 2612.07319) still cites the star as such a case. The October 2026 table of pulsars does not have it, and none of the 11 radio pulsars known in NGC 6388 has this period. NASA ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/igr-j17361-201-hz-pulsar/delay.csv", "x": "orbit", "y": ["delay_ms"], "line": ["model_ms"], "err": "error_ms"}
    mode: "scatter"
    x_label: "Place in the 45.9-minute orbit (turns)"
    y_label: "Pulse arrives late by (ms)"
    series:
      - label: "XMM-Newton, 2011"
        style: points
        points:
          [[0.0312, 0.62, 0.28], [0.0938, 2.42, 0.41], [0.1562, 4.23, 0.26], [0.2188, 4.49, 0.37], [0.2812, 4.56, 0.23], [0.3438, 4.32, 0.17], [0.4062, 2.81, 0.18], [0.4688, 0.77, 0.22],
           [0.5312, -0.59, 0.2], [0.5938, -2.66, 0.2], [0.6562, -4.15, 0.35], [0.7188, -5.17, 0.32], [0.7812, -4.92, 0.18], [0.8438, -4.25, 0.39], [0.9062, -2.76, 0.49], [0.9688, -0.71, 0.21]]
      - label: "Circular orbit"
        style: line
        points:
          [[0, 0], [0.0333, 1.023], [0.05, 1.521], [0.0667, 2.002], [0.0833, 2.461], [0.1, 2.893], [0.1167, 3.293], [0.1333, 3.657],
           [0.15, 3.981], [0.1667, 4.262], [0.1833, 4.496], [0.2, 4.68], [0.2167, 4.814], [0.2333, 4.894], [0.25, 4.921], [0.2667, 4.894],
           [0.2833, 4.814], [0.3, 4.68], [0.3167, 4.496], [0.3333, 4.262], [0.35, 3.981], [0.3667, 3.657], [0.3833, 3.293], [0.4, 2.893],
           [0.4167, 2.461], [0.4333, 2.002], [0.45, 1.521], [0.4667, 1.023], [0.5333, -1.023], [0.55, -1.521], [0.5667, -2.002], [0.5833, -2.461],
           [0.6, -2.893], [0.6167, -3.293], [0.6333, -3.657], [0.65, -3.981], [0.6667, -4.262], [0.6833, -4.496], [0.7, -4.68], [0.7167, -4.814],
           [0.7333, -4.894], [0.75, -4.921], [0.7667, -4.894], [0.7833, -4.814], [0.8, -4.68], [0.8167, -4.496], [0.8333, -4.262], [0.85, -3.981],
           [0.8667, -3.657], [0.8833, -3.293], [0.9, -2.893], [0.9167, -2.461], [0.9333, -2.002], [0.95, -1.521], [0.9667, -1.023], [1, 0]]
---

## Plain-language summary

In 2011 an X-ray star flared up in the globular cluster NGC 6388, and NASA's Chandra team later told its story as "White Dwarf May Have Shredded Passing Planet". Hidden in its X-rays is a signal that pulses 201 times a second. Even the densest white dwarf would fly apart at a few turns a second, so this is a neutron star. The pulses come early and late every 46 minutes because a companion of at least 7 Jupiter masses circles it. That companion weighs as much as a big planet, but it stayed in one piece and fed the star. So far the signal is known from one observation only.

## Introduction

IGR J17361-4441 stayed bright for about 200 days. It was first interpreted as an X-ray binary (Bozzo et al. 2011). Del Santo et al. (2014) attributed its decline and a cool glow in its spectrum to a planet torn apart by a white dwarf. Two hallmarks of a neutron star were missing: pulsations and X-ray bursts. Bozzo et al. (2014) searched the observation used here up to 150 Hz, without an orbit, and found no pulsation.

## Methods

A tight orbit smears the signal of a pulsar. We therefore search observations in the fast Timing mode of XMM-Newton for a 60-1200 Hz signal and a circular orbit together. The first 116 observations gave back nine known pulsars and this new one (power 159 at 0.5-8 keV); everything else stayed below 67. For this star we then tried a million orbits around the best place and connected the pulse phases over the whole observation (155,145 photons of 0.5-2.5 keV). Photon times are corrected to the solar-system barycentre.

## Results

Z2 is the power of the fundamental; noise gives 2.

| Test | Pulsar | Noise |
|---|---|---|
| Power of 512 s segments, no orbit (standard deviations) | 7.7 | next best window 5.9 |
| The same along the best orbit | 11.0 | highest of 100 other frequencies 6.4 |
| One phase for the whole observation (Z2) | 206 | highest of 30 other frequencies 37 |
| Orbit from the first half, Z2 in the second with nothing refitted | 73 | 2 |
| No orbit removed: 17 sidebands one orbital frequency apart, added | 232 | highest of 116 other places 59 |
| Detector columns away from the star (Z2) | 2.2 | 2 |
| Earth and spacecraft motion left in (Z2) | 25 at best | about 20 for so many trials |

The semi-amplitude is 5.3 +- 0.4 % of the star's light at 0.5-2.5 keV and 0.0 +- 0.5 % at 2.5-10 keV. It falls from 5.9 to 4.6 % in the second half, where our own blind search lands on the wrong orbit; the more direct search by Avi Agola finds the right one there. The phase is steady over 16 time segments (chi2 = 14.1, 11 degrees of freedom). No other point source in the MOS images has more than 2 % of the star's light.

## Discussion

The companion has at least 0.0063 solar masses, and less than 0.0145 in nine random orbits out of ten (for a 1.4-solar-mass neutron star). To feed the star from so small an orbit it must be about ten times denser than gold, so it is probably the stripped core of a star. Close relatives are XTE J1807-294 (191 Hz, 40 minutes) and NGC 6440 X-2 (206 Hz, 57 minutes, also in a globular cluster). The cool glow (0.08 keV, as if from a surface 1,300 km in radius) still needs an explanation; we have not refitted the spectrum.

All of this rests on one observation. In 2011 Chandra read out its camera every 1.5 s, and the fast Swift exposures contain too few photons. We know of no later outburst. RXTE looked at the star for 1.6 ks on 17 August 2011, but only above 2 keV, and we see no pulse above 2.5 keV. Avi Agola has since searched the same XMM-Newton file (0679380301) with separate code and finds the same spin and orbit (follow-up [own-code-finds-the-same-pulsar](https://skydex.org/igr-j17361-201-hz-pulsar/own-code-finds-the-same-pulsar)). A radio search of NGC 6388 at 4.979 ms is the next test.

## Corrections
2027-01-01: the independent analysis by Avi Agola is now named in the discussion, with the RXTE observation that he pointed out. His search also finds the orbit from the second half of the data alone, where ours had landed on the wrong one; the results now say so. No number has changed.

2027-01-01, second correction: we had taken the place of XMM-Newton from JPL Horizons, and its orbit for this satellite is wrong, by about 250 km on this day and by up to 130,000 km in 2015. With the orbit file that comes with the observation, the frequency moves from 200.8439621 to 200.8439642 Hz, two standard errors. The orbit and the strength of the pulse stay within their errors. The script, its output and the chart are replaced.
