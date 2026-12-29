---
id: j1929-49-minute-cycle
name: A 49.78-minute cycle in a faint red star 180 pc away
short_description: Gaia and ZTF agree on a 49.78-minute cycle. Does its amplitude change with colour, time or both?
claim: I identify a 49.784-minute photometric period in Gaia DR4 4316641938676081280. Independent searches of Gaia G and ZTF r agree to about 0.0045 seconds. I found no earlier report of this period in the records checked.
claim_type: recovery
kind: Photometric period measurement of a known variable
uat:
  - Variable stars
  - Stellar photometry
moving: false
discoverer: Xinghang Yu (@bestdo77)
discovered_date: '2026-12-28'
coords:
  ra_deg: 292.4558764568784
  dec_deg: 13.887328400125403
identifiers:
  - Gaia DR4 4316641938676081280
  - Gaia DR3 4316641938676081280
  - TIC 355193250
  - 2MASS J19294937+1353124
  - ZTF OID 540214300040029
  - ZTF OID 540314300152594
summary_rows:
  - label: Photometric period
    value: 49.784 minutes
    dim: Strongest peak in both Gaia G and ZTF r
  - label: Distance
    value: 180.5 pc
    dim: Gaia parallax of 5.54 ± 0.17 mas
  - label: Peak-to-peak variation
    value: 0.088 mag in r and 0.204 mag in i
    dim: The redder band covers a shorter time span
viewer: figure
images:
  fov_arcsec: 45
  survey: auto
  figure: findings/assets/j1929-49-minute-cycle/fold.webp
  figure_caption: One cycle of J1929+1353 using the Gaia period and phase origin in all bands. The r points are means in 20 phase bins. Gaia G and ZTF i show individual measurements. The curves fit unbinned data. Brighter is up.
reproduce:
  command: python3 findings/code/j1929-49-minute-cycle/verify.py
  files:
    - path: findings/code/j1929-49-minute-cycle/verify.py
      label: Independent searches, amplitude tests and figure
    - path: findings/code/j1929-49-minute-cycle/README.md
      label: Archive links, data selection and methods
    - path: findings/code/j1929-49-minute-cycle/gaia.csv
      label: Gaia G transits
    - path: findings/code/j1929-49-minute-cycle/ztf.csv
      label: ZTF r and i detections with exposure IDs
    - path: findings/code/j1929-49-minute-cycle/source.csv
      label: Gaia astrometry and classification features
  data_inputs: Gaia DR4 G epoch photometry and classification features, ZTF r and i light curves from IRSA.
credit:
  observed_by: ESA Gaia / DPAC and the Zwicky Transient Facility
  measured_by: Xinghang Yu
  found_by: Xinghang Yu (@bestdo77)
data:
  survey: Gaia and ZTF
  release: Gaia DR4 and public ZTF photometry at NASA/IPAC IRSA
  usage_rules: Derived tables with attribution to Gaia, ZTF and IRSA. Archive links are in the README.
known_check:
  date: '2026-12-28'
  sources:
    - Gaia DR2, DR3 and DR4, VSX, GCVS and Chen et al. 2020 via VizieR
    - Fratta et al. 2021, Kim et al. 2022 and Medan et al. 2021 by Gaia source ID
    - TIC, 2MASS, ExoFOP, arXiv and Zenodo
    - Skydex entries and GitHub pull requests
  result: Gaia flags the star as variable. Fratta et al. and Kim et al. catalog it without listing a period. Gaia classification features correspond to 84.92 minutes. I found no earlier report of 49.784 minutes in the records checked. SIMBAD and NED were unavailable and OpenAlex rate-limited the queries.
reported_to: not yet
---
## Plain-language summary

J1929+1353 brightens and fades every 49 minutes and 47 seconds. Its largest fitted swing appears in the ZTF i band, but this filter covers only a small part of the observing span.

## Introduction

[Gaia DR4](https://gea.esac.esa.int/archive/) flags this G = 19.10 star as variable without a preferred class. Its classification features point to 84.92 minutes. The same Gaia ID appears in the [Fratta et al. Gaia/IPHAS parent sample](https://doi.org/10.1093/mnras/stab1258) with flagCAMD and flagPOS both zero and in [Kim et al. Table 6](https://doi.org/10.1093/mnras/stab3671) as a thick-disc or halo candidate. Neither catalog entry provides a period.

## Methods

I ran separate weighted Lomb–Scargle searches from 0.01 to 100 cycles per day on 122 Gaia G transits and on 1,156 r and 52 i measurements from [ZTF](https://irsa.ipac.caltech.edu/Missions/ztf.html). After propagating the Gaia position to each exposure, I found a median offset of 0.14 arcsec in r. I then fitted each band at the Gaia frequency and resampled whole observing days to estimate amplitude intervals.

## Results

The strongest peaks in G and r correspond to 49.784165 and 49.784239 minutes. Both halves of G independently recover the cycle, while i places it second behind a 51.57-minute peak separated by about one cycle per day. The fitted peak-to-peak amplitudes are 0.150 mag in G, 0.088 mag in r and 0.204 mag in i, with 95% bootstrap intervals of 0.068–0.106 mag in r and 0.173–0.241 mag in i.

## Discussion

At BP−RP = 1.96, the uncorrected absolute G magnitude of 12.81 should be interpreted in light of the low photometric metallicity estimated by Kim et al. The i data span just 166 days of the 7.5-year r baseline. Fitting only the 58 red measurements inside that interval raises the r amplitude from 0.088 to 0.138 mag. Changes over time could account for part of the contrast. A 99.57-minute double wave is sensitive to the Gaia weights and disfavored in r. Simultaneous multicolor photometry and radial velocities could distinguish surface variability from orbital modulation.

## Corrections

2026-12-29. Compared the bands over the same date range and left the physical classification open.
