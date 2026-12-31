---
id: roman-wfi-first-light-multiepoch-tns-transients
name: "25 Roman Transients in Abell 3128, Fornax, COSMOS, EDF-N and the North Ecliptic Pole"
batch_count: 25
short_description: "25 new points of light in Roman's first images, many of them possible supernovae in distant galaxies"
claim: "We report 25 transient candidates in public Roman WFI commissioning images from October to December 2026, registered on the IAU Transient Name Server as AT 2026aqrg-aqrn, aqsf-aqsr and arca-arcd. Discovery magnitudes run from 20.93 to 26.16 AB; 20 were filed as possible supernovae and none has a spectrum."
claim_type: new discovery
kind: transient-candidate
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
  - Infrared astronomy
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-27"
viewer: figure
images:
  cutout: findings/assets/roman-wfi-first-light-multiepoch-tns-transients/roman_colour.webp
  cutout_label: "AT 2026aqrg · Roman F158/F106/F062 · 2026-10-27 (N up, E left)"
  cutouts:
    - src: findings/assets/roman-wfi-first-light-multiepoch-tns-transients/euclid_2024.webp
      label: "AT 2026aqrg · Before: Euclid VIS · July 2024"
    - src: findings/assets/roman-wfi-first-light-multiepoch-tns-transients/roman_f062.webp
      label: "AT 2026aqrg · After: Roman F062 · 2026-10-27"
    - src: findings/assets/roman-wfi-first-light-multiepoch-tns-transients/roman_colour.webp
      label: "AT 2026aqrg · Roman F158/F106/F062 colour · 2026-10-27"
  crosshair: true
  fov_arcsec: 8
  scale_label: '8" field'
  figure: findings/assets/roman-wfi-first-light-multiepoch-tns-transients/figure.webp
  figure_caption: "Four of the 25 before (Euclid) and after (Roman), plus reported light curves of a riser and a fader."
coords:
  ra_deg: 52.940900
  dec_deg: -53.016319
  epoch_mjd: 61340.013
identifiers:
  - "AT 2026aqrg"
  - "AT 2026aqrh"
  - "AT 2026aqri"
  - "AT 2026aqrj"
  - "AT 2026aqrk"
  - "AT 2026aqrl"
  - "AT 2026aqrm"
  - "AT 2026aqrn"
  - "AT 2026aqsf"
  - "AT 2026aqsg"
  - "AT 2026aqsh"
  - "AT 2026aqsi"
  - "AT 2026aqsj"
  - "AT 2026aqsk"
  - "AT 2026aqsl"
  - "AT 2026aqsm"
  - "AT 2026aqsn"
  - "AT 2026aqso"
  - "AT 2026aqsp"
  - "AT 2026aqsq"
  - "AT 2026aqsr"
  - "AT 2026arca"
  - "AT 2026arcb"
  - "AT 2026arcc"
  - "AT 2026arcd"
summary_rows:
  - label: Discovery magnitude
    value: "20.93 to 26.16 AB"
    dim: "brightest: AT 2026aqrg"
  - label: TNS type
    value: "20 possible SN, 5 unclassified"
    dim: "no spectra"
  - label: Fields
    value: "EDF-N 12, Abell 3128 5, Fornax 3, NEP 3, COSMOS 2"
  - label: Also reported by others
    value: "6 of 25"
    dim: "marked in the table"
reproduce:
  command: "python3 findings/code/roman-wfi-first-light-multiepoch-tns-transients/summarize.py"
  files:
    - path: findings/code/roman-wfi-first-light-multiepoch-tns-transients/catalog.csv
      label: "Catalog of all 25 transients"
    - path: findings/code/roman-wfi-first-light-multiepoch-tns-transients/photometry.csv
      label: "All 126 reported photometry points"
    - path: findings/code/roman-wfi-first-light-multiepoch-tns-transients/summarize.py
      label: "Recomputes the counts and brightness changes quoted here"
  data_inputs: "Public Roman WFI Level 2 and Level 3 commissioning images from the STScI/MAST archive; Euclid DR1 VIS and NISP mosaics from IRSA."
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope (WFI commissioning programs); ESA Euclid"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Roman WFI commissioning"
  release: "Public STScI/MAST Roman archive, images from 2026-10-01 to 2026-12-01; Euclid DR1"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-31"
  sources:
    - "IAU TNS (5 arcsec, before filing and again 2026-12-31)"
    - "Skydex (all findings, follow-ups and tables on main, 2026-12-31)"
    - "SkyBoT, Gaia DR4, AAVSO VSX (2026-12-27)"
  result: "All 25 positions were clear on TNS before filing. TNS now shows a later second report for six of them, and Skydex has an independent page for AT 2026aqrk (roman-j033124-525200, 2026-12-29)."
reported_to: "IAU TNS (Reports 302550, 302558, 302657, 2026-12-27)"
---

## Plain-language summary
NASA's Roman Space Telescope began taking test images in autumn 2026, and 25 points of light in them were either missing from older Euclid images or seen fading from one Roman visit to the next. Many sit in or beside distant galaxies and are probably exploding stars, but none has the spectrum needed to prove it.

## Introduction
Roman commissioning images overlap deep Euclid imaging taken more than a year earlier, so new sources can be found even in fields Roman visited only once. This entry combines three TNS reports into one list. It is separate from the 25 objects in `roman-wfi-25-vetted-tns-transients`, and no object appears in both.

## Methods
For 22 objects we compared Roman images with Euclid DR1 at the same position. The three North Ecliptic Pole objects have no earlier infrared image and were identified by fading in two or more Roman filters. Each object was checked in single exposures at different detector positions to reject hot pixels, cosmic rays and persistence, and for motion against SkyBoT and Gaia DR4.

## Results
The brightest is AT 2026aqrg, a blue source of 20.93 ± 0.03 mag (F062) lying 1.5" from the nucleus of a spiral galaxy. The three North Ecliptic Pole objects fade by 0.84 to 1.10 mag over about eight weeks, each at 5σ or more. AT 2026aqsf brightens by 0.40 ± 0.15 mag in 16 days (2.7σ).

| Object | Field | RA (deg) | Dec (deg) | Discovery (UTC) | Filter | AB mag | TNS type |
| --- | --- | ---: | ---: | --- | --- | ---: | --- |
| AT 2026aqrg† | Abell 3128 | 52.94090 | -53.01632 | 2026-10-27 | F062 | 20.93 ± 0.03 | PSN |
| AT 2026aqrh | Fornax | 50.60777 | -37.52961 | 2026-11-10 | F062 | 25.00 ± 0.03 | Other |
| AT 2026aqri | Abell 3128 | 52.75685 | -52.37897 | 2026-10-27 | F106 | 24.90 ± 0.04 | Other |
| AT 2026aqrj† | Abell 3128 | 52.38310 | -52.57346 | 2026-10-26 | F062 | 23.49 ± 0.03 | Other |
| AT 2026aqrk† | Abell 3128 | 52.85181 | -52.86681 | 2026-10-26 | F062 | 23.44 ± 0.03 | Other |
| AT 2026aqrl† | Fornax | 50.79270 | -36.83408 | 2026-11-10 | F062 | 25.65 ± 0.04 | Other |
| AT 2026aqrm† | Abell 3128 | 52.58035 | -53.04111 | 2026-10-26 | F062 | 24.93 ± 0.05 | PSN |
| AT 2026aqrn† | Fornax | 50.63417 | -37.47795 | 2026-11-10 | F062 | 24.41 ± 0.05 | PSN |
| AT 2026aqsf | EDF-N | 268.78191 | +65.22203 | 2026-10-14 | F146 | 23.82 ± 0.11 | PSN |
| AT 2026aqsg | EDF-N | 268.76072 | +65.22452 | 2026-10-22 | F146 | 25.29 ± 0.19 | PSN |
| AT 2026aqsh | EDF-N | 269.17059 | +65.42346 | 2026-10-14 | F146 | 25.14 ± 0.17 | PSN |
| AT 2026aqsi | EDF-N | 269.48378 | +65.41891 | 2026-10-14 | F146 | 25.47 ± 0.13 | PSN |
| AT 2026aqsj | EDF-N | 269.71336 | +65.33561 | 2026-10-14 | F146 | 25.05 ± 0.15 | PSN |
| AT 2026aqsk | EDF-N | 268.85817 | +65.44023 | 2026-10-14 | F146 | 25.48 ± 0.18 | PSN |
| AT 2026aqsl | EDF-N | 268.05784 | +65.14104 | 2026-10-18 | F146 | 25.25 ± 0.17 | PSN |
| AT 2026aqsm | EDF-N | 269.13068 | +65.72288 | 2026-10-25 | F158 | 23.78 ± 0.13 | PSN |
| AT 2026aqsn | EDF-N | 267.26616 | +65.10590 | 2026-10-25 | F158 | 24.86 ± 0.22 | PSN |
| AT 2026aqso | EDF-N | 268.54266 | +65.01977 | 2026-10-25 | F158 | 24.92 ± 0.29 | PSN |
| AT 2026aqsp | COSMOS | 150.52750 | +2.23378 | 2026-10-24 | F062 | 23.96 ± 0.11 | PSN |
| AT 2026aqsq | EDF-N | 269.03473 | +65.63491 | 2026-10-25 | F158 | 24.27 ± 0.18 | PSN |
| AT 2026aqsr | COSMOS | 150.16349 | +2.15621 | 2026-10-24 | F062 | 23.41 ± 0.10 | PSN |
| AT 2026arca | EDF-N | 269.18565 | +65.52100 | 2026-10-01 | F146 | 24.95 ± 0.20 | PSN |
| AT 2026arcb | North Ecliptic Pole | 265.09668 | +72.79950 | 2026-10-01 | F184 | 24.92 ± 0.09 | PSN |
| AT 2026arcc | North Ecliptic Pole | 265.30996 | +73.28021 | 2026-10-01 | F184 | 26.16 ± 0.19 | PSN |
| AT 2026arcd | North Ecliptic Pole | 262.65965 | +73.35390 | 2026-10-05 | F158 | 25.04 ± 0.09 | PSN |

† Also reported independently by another team. PSN means possible supernova. The magnitude is the first reported point, not the peak.

## Discussion
- **Not proven supernovae.** Active galactic nuclei and Galactic variables are not excluded, especially for AT 2026aqsj, 0.17" from its galaxy's centre. A spectrum, or later Roman images showing a supernova-like decline, would settle most cases.
- **Short coverage.** The eight Abell 3128 and Fornax objects have a single Roman visit. AT 2026aqsm, aqsn, aqsq and arca show no significant change between Roman dates and are called new only because Euclid does not show them.
- **Magnitudes.** Values for the eight Abell 3128 and Fornax objects use a 0.4" radius aperture with no total-flux correction. The second team's TNS values for six of them are 0.01 to 0.37 mag brighter.
- **Shared credit.** Six objects were later reported to TNS by another team, and Kevin (@kevingil) independently posted AT 2026aqrk here on 2026-12-29.
- **Left out.** Weaker candidates remain unreported. The supernova ROMAN-COSMOS-SN2 was recovered but belongs to Wilson Fung (`roman-1049-cosmos-sne`). These objects were partly picked by eye, so the list gives no supernova rate.
