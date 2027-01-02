---
id: m63-x-ray-source-216-second-pulse
name: "216-second X-ray pulse candidate in the galaxy M63 (NGC 5055 ULX2)"
short_description: "One of the two brightest X-ray sources in the Sunflower Galaxy brightens and fades every 3.6 minutes"
claim: "NGC 5055 ULX2, an X-ray source of about 1e39 erg/s in the galaxy M63, varies with a steady period of 215.622 ± 0.011 s in June 2025 and 215.568 ± 0.047 s in December 2021, seen in both kinds of XMM-Newton camera. Only this one telescope has seen the pulse, and its cause is not settled."
claim_type: candidate detection
status: candidate
kind: compact-object
uat:
  - Ultraluminous x-ray sources
  - X-ray binary stars
  - Compact binary stars
moving: false
discoverer: "Franco Ranzoni (@francoranzoni-web)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/m63-x-ray-source-216-second-pulse/xray.webp"
      label: "XMM-Newton X-ray picture, four visits of 2021 and 2025 added (red 0.5-1, green 1-2, blue 2-12 keV)"
    - src: "findings/assets/m63-x-ray-source-216-second-pulse/visible.webp"
      label: "The same field in visible light (Sloan Digital Sky Survey)"
  fov_arcsec: 720
  scale_label: "12 arcminutes wide, north up, east left"
coords:
  ra_deg: 198.91964
  dec_deg: 42.03048
  epoch_mjd: null
identifiers:
  - "NGC 5055 ULX2"
  - "[LB2005] NGC 5055 ULX2"
  - "[RW2000] NGC 5055 X-4"
  - "[RPS97] NGC 5055 2"
summary_rows:
  - label: Period, June 2025
    value: "215.622 ± 0.011 s"
    dim: "Three visits of 8 to 11 June joined, phases kept"
  - label: Period, December 2021
    value: "215.568 ± 0.047 s"
    dim: "One visit of 36 hours"
  - label: Change in 3.5 years
    value: "Less than 0.15 s"
    dim: "95 percent limit"
  - label: Swing
    value: "10 ± 2% (2021), 16 ± 2% (June 2025)"
    dim: "Half the distance from lowest to highest brightness, as a share of the mean; one smooth wave"
  - label: Chance
    value: "A few in a million"
    dim: "Our estimate for the whole search: the four visits added give 2e-16 per try, where our control with scrambled photons expects one false alarm per search at about 1e-10"
  - label: X-ray flux
    value: "1.05e-13 (2021) and 0.74e-13 erg/cm²/s (8 June 2025)"
    dim: "0.2 to 12 keV, XMM-Newton pipeline; about 1.0e39 and 0.7e39 erg/s at 9.04 Mpc (arXiv:2511.13686)"
  - label: Visible light
    value: "No star down to magnitude 24.3"
    dim: "Hubble, filter F606W, 26 June 1994, 5 sigma"
viewer_data:
  plot:
    made_from: {"file": "findings/code/m63-x-ray-source-216-second-pulse/folded_pulse.csv", "x": "seconds", "y": ["brightness"], "err": "error", "by": "when"}
    mode: "scatter"
    x_label: "Seconds through one 216-second cycle"
    y_label: "Brightness (mean = 1)"
    series:
      - label: "June 2025"
        style: points
        points:
          [[8.7, 0.818, 0.045], [26.7, 0.813, 0.045], [44.7, 0.988, 0.049], [62.6, 1.062, 0.05], [80.6, 1.101, 0.05], [98.6, 1.196, 0.053], [116.5, 1.186, 0.053], [134.5, 1.014, 0.049],
           [152.5, 1.033, 0.049], [170.4, 0.982, 0.049], [188.4, 0.947, 0.048], [206.4, 0.857, 0.046]]
      - label: "December 2021"
        style: points
        points:
          [[10.1, 0.922, 0.05], [28.1, 0.932, 0.051], [46.1, 1.009, 0.052], [64, 0.95, 0.051], [82, 1.136, 0.054], [100, 1.128, 0.054], [117.9, 1.06, 0.053], [135.9, 0.997, 0.052],
           [153.9, 1.03, 0.053], [171.8, 1.09, 0.054], [189.8, 0.864, 0.05], [207.7, 0.882, 0.049]]
reproduce:
  command: "python3 findings/code/m63-x-ray-source-216-second-pulse/analyze.py"
  files:
    - path: findings/code/m63-x-ray-source-216-second-pulse/folded_pulse.csv
      label: The numbers in the chart
    - path: findings/code/m63-x-ray-source-216-second-pulse/analyze.py
      label: One script for the periods, the scrambled copies and the chart (numpy only)
    - path: findings/code/m63-x-ray-source-216-second-pulse/README.md
      label: What each table holds
    - path: findings/code/m63-x-ray-source-216-second-pulse/photons_2021.csv
      label: Photons of December 2021
    - path: findings/code/m63-x-ray-source-216-second-pulse/photons_2025.csv
      label: Photons of June 2025
    - path: findings/code/m63-x-ray-source-216-second-pulse/on_times.csv
      label: When each camera was looking
    - path: findings/code/m63-x-ray-source-216-second-pulse/visits.csv
      label: The four visits with observation numbers
  repo: null
  data_inputs: "Public XMM-Newton event files 0885180101, 0961271301, 0961271401 and 0961271501 at NASA's HEASARC"
credit:
  observed_by: "ESA XMM-Newton (programmes of D. Walton, 2021, and C. Pinto, 2025); Sloan Digital Sky Survey and NASA/ESA Hubble Space Telescope (visible light)"
  measured_by: "Franco Ranzoni, with Claude (Anthropic), from the public event files"
  found_by: "Franco Ranzoni, with Claude (Anthropic) used for the search, measurements and write-up"
data:
  survey: "XMM-Newton"
  release: "XMM-Newton Science Archive pipeline products, read through HEASARC on 2 January 2027"
  usage_rules: "Public archive data. Based on observations obtained with XMM-Newton, an ESA science mission with instruments and contributions directly funded by ESA Member States and NASA. The visible-light picture is credited to the Sloan Digital Sky Survey (www.sdss.org) and stays under that survey's own terms, not under the licence of this page."
known_check:
  date: "2027-01-02"
  sources: ["SIMBAD (one paper on the source, 2005ApJS..157...59L)", "arXiv, listings to 1 January 2027", "ATNF Pulsar Catalogue 2.9.0", "Zenodo", "GitHub code search", "Skydex, by position and name", "web search"]
  result: "The source itself is long known. No earlier report of a period was found. Brian Jordan's Skydex survey of 22 December 2026 (fermi-xmm-viterbi-intermittent-timing-survey) tested it between 0.25 and 50 seconds and found no pulse; 216 seconds lies outside that range. Not checked: the full list of periods of the EXTraS project, which we could not open, and unpublished work on the visits of 2021 and 2025."
reported_to: "not yet"
---
## Plain-language summary
In the galaxy M63, also called the Sunflower Galaxy, one of the two brightest X-ray sources brightens and fades every 3.6 minutes, in December 2021 and again in June 2025. It may be a small star and a neutron star or black hole that circle each other faster than any known pair, but only one telescope has seen the pulse so far.

## Introduction
NGC 5055 ULX2 was listed as an ultraluminous X-ray source by Liu and Bregman in 2005 and is source 22 in the Chandra list of Luo et al. (astro-ph/0701125). We found no published period for it.

## Methods
The source came up in a search of the whole XMM-Newton archive for regular pulses. We moved the photons of four visits to the centre of the Solar System, gave each photon its chance of coming from this source, and measured the strength of every period near 216 s, for each visit and each kind of camera. As controls we moved every photon of 8 June 2025 by up to 25 minutes, 7,000 times over, and looked for the same period in 571 other sources of these visits.

## Results
The period is the same in 2021 and 2025 and in both kinds of camera (noise gives a strength of 2 on average).

| XMM-Newton | Period (s) | Strength | Swing |
|---|---|---|---|
| 6 December 2021 | 215.568 ± 0.047 | 23 | 10 ± 2% |
| 8 June 2025 | 215.582 ± 0.027 | 51 | 18 ± 3% |
| 10 June 2025 | 216.1 ± 0.6 | 6 | 12 ± 5% |
| 11 June 2025 | 215.70 ± 0.24 | 13 | 15 ± 4% |
| June 2025 joined | 215.622 ± 0.011 | 64 | 16 ± 2% |
| joined, pn camera alone | 215.626 ± 0.016 | 29 | 13 ± 3% |
| joined, MOS cameras alone | 215.618 ± 0.014 | 38 | 21 ± 3% |

On 8 June 2025 this is the strongest period between 10 and 1,500 s, with 52; the highest of the 7,000 scrambled copies reaches 44. None of the 571 other sources shows it, and one steady period fits all three visits of June 2025, over 1,263 turns.

## Discussion
Only XMM-Newton has seen the pulse: its two visits of 2007 and one Chandra visit of 2001 caught too few photons. If the period is an orbit, a white dwarf feeds a neutron star or black hole every 3.6 minutes, faster than the record pair HM Cancri with 321.5 s (arXiv:1003.0658). The spin of a neutron star fits less well: fed at this rate, it should turn 1.2 to 3 times as fast after 3.5 years (our estimate), unless an extreme magnetic field holds it in balance. A white dwarf of our own galaxy in front of M63 is unlikely, not excluded. One more long XMM-Newton visit would test the period; about three days of Chandra (our estimate) would bring in a second telescope.
