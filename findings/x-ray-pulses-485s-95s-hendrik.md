---
id: x-ray-pulses-485s-95s-hendrik
name: 'Two X-ray periods from old archives (lead: 2CXO J174806.6-290728)'
batch_count: 2
short_description: A probable white dwarf blinking every 8 minutes, and the exact place of a lost 95-second pulsar
claim: (1) The catalogued X-ray source 2CXO J174806.6-290728, towards the Galactic centre, varies with a period of 484.83 s in Suzaku, XMM-Newton and Chandra data from 2006 to 2024; no earlier report of this period was found. (2) The catalogued Be/X-ray binary XMMU J005341.7-725310 in the Small Magellanic Cloud pulses at 95.27 s in Suzaku (2005) and XMM-Newton (2003) data, which probably makes it the counterpart of the pulsar XTE SMC95, known since 1999 only within a region of about 5 x 41 arcmin.
claim_type: new discovery
status: candidate
kind: x-ray-periodicity
uat:
- X-ray sources
- Compact objects
- Period determination
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/x-ray-pulses-485s-95s-hendrik/profile_485s.webp
  cutouts:
  - src: findings/assets/x-ray-pulses-485s-95s-hendrik/profile_485s.webp
    label: '2CXO J174806.6-290728: Chandra pulse profiles at 484.83 s (own figure, not a sky image)'
  - src: findings/assets/x-ray-pulses-485s-95s-hendrik/profile_95s.webp
    label: 'XMMU J005341.7-725310: pulse profiles at 95.27 s (own figure, not a sky image)'
  cutout_label: Own figure from public Chandra, XMM-Newton and Suzaku data (not a sky image)
  crosshair: false
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 267.02757
  dec_deg: -29.12473
  epoch_mjd: null
identifiers:
- 2CXO J174806.6-290728
- 5XMM J174806.6-290729
- XMMU J005341.7-725310
- XTE SMC95
- SXP95.2
summary_rows:
- label: 'lead: period'
  value: 484.83 s
  dim: '13 Chandra observations of 2024 joined: 484.833 s; July 2017: 484.9 s'
- label: 'lead: Chandra'
  value: 16 of 17 observations
  dim: 'each < 5% by chance in the 465-508 s window; all 17 summed: power 312, about 34 expected from noise'
- label: 'lead: independent data'
  value: Suzaku 2012, XMM-Newton 2006 and 2008
  dim: Suzaku power 54.5; XMM 3 of 4 observations; one short XMM observation shows nothing
- label: 'lead: nature'
  value: open, white dwarf more likely
  dim: stable period, hard spectrum, excess at 6.2-7.1 keV
- label: '2nd: period'
  value: 95.27 ± 0.05 s (Suzaku)
  dim: 'XMM-Newton MOS1: 95.2-95.3 s'
- label: '2nd: position'
  value: RA 13.42413, Dec -72.88613
  dim: 4.1 arcmin from the centre of the RXTE region of XTE SMC95; Be star V = 14.66
- label: null control
  value: 6 896 shuffled runs
  dim: none below 1e-4, 10 below 1e-3 (6.9 expected)
- label: not checked
  value: ATel, SIMBAD main site, TNS
  dim: not reachable from the analysis environment
viewer_data:
  plot:
    mode: phase
    x_label: Pulse phase
    y_label: Relative brightness
    series:
    - label: 2CXO J174806.6-290728, 484.83 s, Chandra 2024
      style: points
      points:
      - - 0.05
        - 1.299
        - 0.122
      - - 0.15
        - 1.502
        - 0.13
      - - 0.25
        - 1.056
        - 0.111
      - - 0.35
        - 0.477
        - 0.081
      - - 0.45
        - 0.487
        - 0.081
      - - 0.55
        - 0.396
        - 0.075
      - - 0.65
        - 0.569
        - 0.086
      - - 0.75
        - 0.833
        - 0.1
      - - 0.85
        - 1.462
        - 0.128
      - - 0.95
        - 1.919
        - 0.145
    - label: 2CXO J174806.6-290728, 484.83 s, Chandra 2017
      style: points
      points:
      - - 0.05
        - 1.603
        - 0.224
      - - 0.15
        - 1.548
        - 0.221
      - - 0.25
        - 1.0
        - 0.184
      - - 0.35
        - 0.479
        - 0.14
      - - 0.45
        - 0.287
        - 0.119
      - - 0.55
        - 0.534
        - 0.145
      - - 0.65
        - 0.507
        - 0.142
      - - 0.75
        - 0.836
        - 0.171
      - - 0.85
        - 1.521
        - 0.219
      - - 0.95
        - 1.685
        - 0.229
    - label: XMMU J005341.7-725310, 95.27 s, Suzaku 2005
      style: points
      points:
      - - 0.05
        - 1.377
        - 0.159
      - - 0.15
        - 1.559
        - 0.165
      - - 0.25
        - 0.82
        - 0.137
      - - 0.35
        - 0.65
        - 0.13
      - - 0.45
        - 0.639
        - 0.13
      - - 0.55
        - 0.514
        - 0.124
      - - 0.65
        - 0.843
        - 0.138
      - - 0.75
        - 1.105
        - 0.149
      - - 0.85
        - 1.093
        - 0.148
      - - 0.95
        - 1.4
        - 0.159
reproduce:
  command: python3 findings/code/x-ray-pulses-485s-95s-hendrik/reproduce.py
  files:
  - path: findings/code/x-ray-pulses-485s-95s-hendrik/reproduce.py
    label: Downloads the public event files and re-measures every period
  - path: findings/code/x-ray-pulses-485s-95s-hendrik/measurements.csv
    label: Every single measurement, including the non-detections
  - path: findings/code/x-ray-pulses-485s-95s-hendrik/profiles.csv
    label: Pulse profiles
  repo: null
  data_inputs: Public event files of Suzaku, XMM-Newton and Chandra (ObsIDs in the script), HEASARC mirror on AWS
credit:
  observed_by: Suzaku (JAXA/NASA), XMM-Newton (ESA/NASA), Chandra (NASA/CXC)
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic); XTE SMC95 itself was discovered with RXTE by others
data:
  survey: Suzaku XIS, XMM-Newton EPIC, Chandra ACIS
  release: Public archives, December 2026
  usage_rules: Derived tables from public data; no raw event files included
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main branch and retrievable open pull requests
  - 'VizieR mirrors: Muno 2003, 2006, 2009; Wang 2006; Zhu 2018; Hong 2009, 2016; Jonker 2014; Ritter & Kolb; VSX'
  - Koji Mukai's catalogue of intermediate polars
  - arXiv, OpenAlex
  - Full text of ten papers on periodic X-ray sources near the Galactic centre
  - 'For XTE SMC95: Haberl & Sturm 2016, Yang et al. 2017, Treiber et al. 2025'
  result: Both X-ray sources are catalogued. No earlier report of the 484.83 s period was found; the VizieR catalogues above have no entry within 15 arcsec, and the deep Galactic-centre surveys do not cover the position. Hong 2012 was not available as a table. For the second source, the pulsar and the Be star were both known, but no earlier link between them was found. ATel and the SIMBAD main site were not reachable. An index miss is not proof of priority.
reported_to: not yet
---

## Plain-language summary

A faint X-ray source towards the centre of the Milky Way brightens and fades every 8 minutes and 5 seconds, and it has done so for at least 18 years. A second old signal, a neutron star turning every 95 seconds that had been lost since 1999, can now be pinned to one particular star in the Small Magellanic Cloud.

## Introduction

Old X-ray archives hold many weak periodic signals that were not convincing alone. A second telescope that looked at the same place, often for another reason, can confirm or reject them.

## Methods

I searched Suzaku XIS sources blindly for periods and re-measured weak candidates in public XMM-Newton and Chandra data at the exact position. Photon times were moved to the Solar System barycentre and the local background was subtracted (Z² statistic). Shuffled photon times gave the false-alarm rate, and known pulsars were recovered blindly.

## Results

| Source | Data | Period (s) | Power | Chance in window |
|---|---|---:|---:|---:|
| 2CXO J174806.6-290728 | Suzaku 2012 | 484.88 | 54.5 | 6e-11 |
| | Chandra, July 2017 | 484.47 | 59.9 | 8e-13 |
| | Chandra, 17 observations summed | 484.8 | 312 | < 1e-40 |
| XMMU J005341.7-725310 | Suzaku 2005 | 95.27 | 50.4 | 1e-8 |
| | XMM-Newton 2003 | 95.25 | 28.8 | 1e-4 |

The windows are 465-508 s and 92-98 s. Half and double the period show no comparable signal. The brightness of the first source changes by 53-69% (semi-amplitude), and its period agrees between 2017 and 2024.

## Discussion

The nature of the first source is open. The stable period, the hard spectrum and the excess at the iron lines favour a spinning magnetic white dwarf (intermediate polar). A slow neutron star is not excluded: an infrared star (VVV, Ks = 14.05) lies 0.5″ away and could be a distant massive companion, though a chance match is possible (about 5%). The 484.83 s could also be an orbit, but only of two white dwarfs in an extremely tight pair; such systems usually emit soft X-rays without strong iron lines, so this is less likely. An infrared spectrum of the star would decide between these cases.

For the second source, XMM-Newton saw the pulses with one camera only, and the link to XTE SMC95 rests on the matching period and the rough RXTE position. Two later observations were too faint to test it again.

## Corrections

- None yet.
