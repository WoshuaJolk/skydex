---
id: first-j0849-4755-faded-radio-source
name: "FIRST J0849+4755: a radio source that faded in a massive galaxy"
short_description: "Radio source at the center of a galaxy lost about 80% of its light between 1997 and 2021"
claim: "The compact source FIRST J084950.4+475552 (5.54 mJy at 1.4 GHz in 1997), at the center of an SDSS galaxy at z = 0.0924, is a candidate slow radio transient: RACS-mid measured 1.14 +/- 0.35 mJy at 1.37 GHz in 2021, while 39 comparable neighbours stayed steady."
claim_type: new discovery
kind: radio-transient
uat:
  - Radio transient sources
  - Extragalactic radio sources
  - Tidal disruption
  - Active galactic nuclei
moving: false
discoverer: "Nicolas Primeau (@NicolasPrimeau)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 40
  survey: auto
  blink_surveys: [dss2, ps1, unwise]
coords:
  ra_deg: 132.460221
  dec_deg: 47.931150
  epoch_mjd: null
identifiers:
  - FIRST J084950.4+475552
  - WISEA J084950.44+475552.2
  - ILTJ084950.45+475552.4
  - RACS-MID J084950.5+475548
summary_rows:
  - label: 1997 flux
    value: "5.54 mJy"
    dim: "FIRST, 1.4 GHz, noise 0.14 mJy per beam"
  - label: 2021 flux
    value: "1.14 ± 0.35 mJy"
    dim: "RACS-mid, 1.37 GHz"
  - label: Fade
    value: "about 5x"
    dim: "3.7 to 7.0 at 1 sigma; more than 2.5 at 3 sigma"
  - label: Steady neighbours
    value: "39 of 39"
    dim: "RACS-mid to FIRST ratio 0.80 or higher; here 0.21"
  - label: Galaxy
    value: "z = 0.0924"
    dim: "SDSS; about 440 Mpc; log stellar mass 11.0"
  - label: 1997 luminosity
    value: "1.2e30 erg/s/Hz"
    dim: "1.4 GHz, assuming a flat spectrum"
viewer_data:
  plot:
    made_from: {"file": "findings/code/first-j0849-4755-faded-radio-source/chart.csv", "x": "year", "y": ["flux_1p4", "flux_3"], "err": "err"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Radio brightness (mJy)"
    series:
      - label: "1.4 GHz"
        style: points
        points:
          [[1995.6, 5.2, 0.4], [1997.26, 5.54, 0.144], [2021.11, 1.143, 0.348]]
      - label: "3 GHz"
        style: points
        points:
          [[2019.39, 0.763], [2021.82, 0.185], [2024.44, 0.248]]
reproduce:
  command: python3 findings/code/first-j0849-4755-faded-radio-source/verify.py
  files:
    - path: findings/code/first-j0849-4755-faded-radio-source/chart.csv
      label: The numbers in the chart
    - path: findings/code/first-j0849-4755-faded-radio-source/verify.py
      label: Recomputes every quoted number (standard library only)
    - path: findings/code/first-j0849-4755-faded-radio-source/measurements.csv
      label: Radio measurements of the source, 1995 to 2024
    - path: findings/code/first-j0849-4755-faded-radio-source/neighbours.csv
      label: Compact FIRST sources within 1.3 degrees, with their RACS-mid fluxes
  data_inputs: "FIRST and NVSS catalogues, NVSS and FIRST epochs (Ofek & Frail 2011), VLASS epoch 1 components, LoTSS DR3 (VizieR); RACS-mid components (CASDA); VLASS Quick Look images (CADC); SDSS DR17 spectrum 764-52238-348"
credit:
  observed_by: "VLA (FIRST, NVSS, VLASS), ASKAP (RACS), LOFAR (LoTSS), SDSS"
  measured_by: "Survey catalogues; VLASS values measured by Nicolas Primeau with Claude"
  found_by: "Nicolas Primeau (@NicolasPrimeau), with Claude"
data:
  survey: "FIRST, NVSS, RACS-mid, VLASS Quick Look, LoTSS, SDSS"
  release: "FIRST 14Dec17, RACS-mid DR1, VLASS epochs 1.2, 2.2 and 3.2, LoTSS DR3, SDSS DR17"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-29"
  sources:
    - NED
    - VizieR (radio catalogues within 5 arcsec)
    - Transient Name Server (local copy)
    - ATNF pulsar catalogue
    - OpenAlex
    - arXiv
    - Skydex index
  result: "No report of the fade found. The galaxy and the radio source are catalogued. AT 2021abje, unclassified, was reported 3.9 arcsec away in October 2021. SIMBAD was offline and could not be checked."
reported_to: "not yet"
---

## Plain-language summary
In the 1990s, a point of radio light shone at the center of a galaxy about 1.3 billion light-years away. By 2021 it had lost about four fifths of its brightness, perhaps the end of a flare from a star torn apart by a black hole, or a black hole that ran low on fuel.

## Introduction
Radio surveys made decades apart can catch slow events that no one saw start. The same kind of comparison led to FIRST J1533+2727 (arXiv:2102.05795), read as the afterglow of a decades-old tidal disruption, and to FIRST J0911+5158 on Skydex.

## Methods
We matched 138,638 compact FIRST sources brighter than 5 mJy to the VLASS epoch 1 catalogue, then measured the VLASS images for the 44 missing sources whose neighbours were detected. As a control added afterwards, we compared FIRST with RACS-mid at nearly the same frequency for 39 compact, isolated sources within 1.3 degrees. The search also recovered known cases without being told where they were: FIRST J1419+3940, FIRST J1533+2727, FIRST J0911+5158, SN 1979C and four pulsars.

## Results
The source was steady at 5.2 ± 0.4 mJy (NVSS, mean epoch 1995) and 5.54 mJy (FIRST, 1997), then fell to 1.14 ± 0.35 mJy at 1.37 GHz in February 2021. Its RACS-mid to FIRST ratio is 0.21, against 0.80 to 1.76 for the 39 neighbours. At 3 GHz, VLASS gives 0.76 ± 0.19, 0.19 ± 0.16 and 0.25 ± 0.17 mJy in 2019, 2021 and 2024, where a steady source would show about 3.3 mJy for a spectral index of -0.7.

| Year | Survey | Frequency | Flux (mJy) |
|---|---|---|---|
| 1995.6 | NVSS | 1.4 GHz | 5.2 ± 0.4 |
| 1997.3 | FIRST | 1.4 GHz | 5.54 ± 0.14 |
| 2021.1 | RACS-mid | 1.37 GHz | 1.14 ± 0.35 |
| 2019.4 to 2024.4 | VLASS (3 epochs) | 3 GHz | 0.76, 0.19, 0.25 |

## Discussion
A variable active nucleus is the main ordinary explanation. The WISE color (W1 - W2 = 0.23) shows no strong one, but the SDSS line ratio [N II]/H-alpha = 0.62 leaves room for a weak one. The radio light that remains may simply be star formation, since LoTSS sees extended emission at 144 MHz that would give about 0.4 mJy at 1.4 GHz. The 1997 luminosity is within reach of a jetted tidal disruption, but nothing here singles that out, and the 2021 RACS-mid detection is faint. A deep VLA image at 1.4 GHz would show whether a compact source remains, and a new optical spectrum would test for an active nucleus.
