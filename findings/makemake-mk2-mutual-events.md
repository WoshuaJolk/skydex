---
id: makemake-mk2-mutual-events
name: "(136472) Makemake binary (candidate mutual events, 2011–2014)"
short_description: "Makemake looked about 3% fainter on six nights when MK2, which orbits it, should have crossed its disk"
claim: "(136472) Makemake, a hot classical Kuiper belt object with barycentric a = 45.50 au, e = 0.160 and i = 29.0°, was on average 31 ± 8 mmag (about 3%) fainter than expected on the six nights of 2011–2014 when S/2015 (136472) 1 (MK2) should have passed in front of it, by its published 18.043-day orbit: candidate mutual events of the binary. The dip is 0.84 ± 0.18 times the predicted depth (4.6σ), but the three events that we had not seen when we set up the fit give only 2.3σ by themselves."
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
  - "Trans-Neptunian objects"
  - "Classical Kuiper belt objects"
  - "Binary small Solar System bodies"
  - "Orbit determination"
moving: true
discoverer: "Ba Cong Vu (@souhhcong)"
affiliation: "Independent researcher"
discovered_date: "2026-12-31"
viewer: data-plot
images:
  cutout: findings/assets/makemake-mk2-mutual-events/2014-05-14.webp
  cutout_label: "Makemake during a predicted event · Palomar 48-inch R · 2014-05-14 05:24 UTC, north up, east left"
  crosshair: [0.50, 0.50]
  fov_arcsec: 61.6
coords:
  ra_deg: 191.32599
  dec_deg: 26.81194
  epoch_mjd: 56791.22491
identifiers:
  - "(136472) Makemake"
  - "2005 FY9"
  - "S/2015 (136472) 1"
  - "MK2"
summary_rows:
  - label: "Class"
    value: "hot classical"
    dim: "no Neptune resonance within 10 Myr in all 11 test orbits"
  - label: "Orbit"
    value: "a 45.4986 ± 0.0001 au · e 0.160 · i 29.00°"
    dim: "Makemake around the Sun · barycentric, JPL solution 130, November 2025"
  - label: "Perihelion and aphelion"
    value: "q 38.20 au · Q 52.80 au"
    dim: "52.4 au from the Sun in May 2014"
  - label: "Orbital period"
    value: "307 years"
    dim: "MK2 circles Makemake in 18.0432 days (orbit by Wentao Li)"
  - label: "Observation arc"
    value: "photometry May 2009 to December 2019"
    dim: "158 nightly averages on 126 dates: 64 Gaia, 62 Palomar, 29 Pan-STARRS, 3 CFHT"
  - label: "Brightness and size"
    value: "R ≈ 17.0 · H_V = −0.25 (MPC)"
    dim: "Makemake about 1,430 km across; MK2 estimated at 175 km for an albedo of 0.04 (Parker et al. 2016)"
  - label: "Dip during events"
    value: "0.84 ± 0.18 of the predicted depth"
    dim: "4.6σ with all six events, 2.3σ with the three not seen when the fit was set up"
viewer_data:
  plot:
    made_from: {"file": "findings/code/makemake-mk2-mutual-events/makemake_brightness.csv", "x": "days_from_crossing", "y": ["crossing_nights", "older_orbit", "other_nights"], "err": "error_percent"}
    mode: "scatter"
    x_label: "Days from the predicted middle of an event"
    y_label: "Brighter or fainter than expected (%)"
    series:
      - label: "The six event nights"
        style: points
        points:
          [[0.009, -4.29, 2.87], [0.019, -2.28, 1.22], [-0.006, -3.62, 1.41], [0.023, -2.32, 1.2], [-0.012, -3.3, 2.2], [-0.052, -2.75, 0.97]]
      - label: "The same nights, timed by the older orbit"
        style: points
        points:
          [[-2.896, -4.29], [-2.826, -2.28], [-2.43, -3.62], [-2.001, -2.32], [-1.574, -3.3], [-1.594, -2.75]]
      - label: "Other nights"
        style: points
        points:
          [[2.049, -2.73], [0.165, -0.95], [3.212, 0.46], [3.954, 0.59], [4.155, -1.53], [0.663, 1.12], [0.686, -1.92], [3.045, -0.42],
           [3.071, 1.25], [2.16, 0.46], [-3.568, -1.13], [-3.827, -3.01], [-1.767, -1.25], [-0.612, 1.4], [1.409, -0.29], [4.09, 0.22],
           [-3.825, 4.97], [-1.992, 1.38], [-0.983, 0.34], [-1.918, 1.46], [1.086, 0], [-0.143, -4.24], [0.857, -3.42], [2.982, 1.63],
           [3.981, -2.01], [-4.132, 1.6], [-3.09, 0.48], [-2.079, 0.35], [1.839, -3.05], [2.828, -1.57], [-3.274, 0.28], [-3.439, 0.36],
           [1.326, 1.82], [-2.033, -0.69], [-1.016, 0.08], [0.993, 0.69], [4.018, 0.69], [-4.047, -0.06], [-2.115, -0.71], [-1.158, -0.17],
           [-0.16, 1.3], [2.895, -0.2], [3.899, 0.57], [-1.505, 0.81], [-1.431, 0.01], [-0.432, 0.6], [-1.311, -1.13], [-1.237, -1.55],
           [-3.515, 0.48], [0.432, 1.57], [-3.69, -0.39], [-3.615, -0.22]]
reproduce:
  command: python3 findings/code/makemake-mk2-mutual-events/check.py
  files:
    - path: findings/code/makemake-mk2-mutual-events/makemake_brightness.csv
      label: The numbers in the chart
    - path: findings/code/makemake-mk2-mutual-events/check.py
      label: "Recalculates the results from the tables"
    - path: findings/code/makemake-mk2-mutual-events/nights.csv
      label: "158 nightly averages and predicted dips, with corrected distances"
    - path: findings/code/makemake-mk2-mutual-events/nights_as_tested.csv
      label: "The same table before the correction, as used in the test"
    - path: findings/code/makemake-mk2-mutual-events/plan.md
      label: "Test plan, fixed before the last Palomar data were downloaded"
    - path: findings/code/makemake-mk2-mutual-events/notes.md
      label: "Details of the method, checks, left-out data and limits"
    - path: findings/code/makemake-mk2-mutual-events/predicted_events.csv
      label: "149 predicted passages of 2009 to 2018, to check against other images"
    - path: findings/code/makemake-mk2-mutual-events/periods.csv
      label: "Strength of the dip for each trial period of MK2"
    - path: findings/code/makemake-mk2-mutual-events/trial_periods.csv
      label: "Predicted dips for each trial period"
    - path: findings/code/makemake-mk2-mutual-events/wrong_places.csv
      label: "Predicted dips with MK2 placed wrongly on its orbit"
  repo: null
  data_inputs: "Public Gaia DR4, Pan-STARRS 1 (MAST), Palomar Transient Factory (IRSA) and CFHT (CADC) data; geometry from JPL Horizons"
credit:
  observed_by: "Palomar Transient Factory (PI S. Kulkarni); Pan-STARRS 1; ESA Gaia (DPAC); CFHT MegaCam programme 13BC01 (PI W. Fraser)"
  measured_by: "Ba Cong Vu, with AI assistance. The Hubble positions of MK2 are by Wentao Li and by Bamberger."
  found_by: "Ba Cong Vu, with AI assistance. MK2 was discovered by Parker et al. (2016), who noted that mutual events were near. The orbit that times the events is by Wentao Li (@VictorLiwentao, makemake-mk2-orbit)."
data:
  survey: "Palomar Transient Factory, Pan-STARRS 1, Gaia, CFHT MegaCam"
  release: "PTF public release at IRSA, Pan-STARRS1 DR2, Gaia DR4, public CFHT images of June 2014"
  usage_rules: "Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC, credit required."
known_check:
  date: "2026-12-31"
  sources:
    - "SkyDex findings and pull requests, by name"
    - "arXiv and OpenAlex, by name"
    - "Web search"
  result: "No report of a mutual event of Makemake and MK2 found. Li's orbit page covers 2023–27 and predicts no crossing then. Proudfoot et al. (2026, arXiv:2603.05394) predict mutual events for five other binaries. ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary
MK2 is a small, dark body that circles the dwarf planet Makemake every 18 days. When it passes in front (a "mutual event"), MK2 and its shadow should hide a few per cent of Makemake's light. Old images from three telescopes show Makemake about that much too faint on six such nights.

## Introduction
[Parker et al. (2016)](https://doi.org/10.3847/2041-8205/825/1/L9) saw MK2's orbit nearly edge-on and noted that mutual events could be near. From the [orbit by Wentao Li](https://skydex.org/makemake-mk2-orbit) we find that they happened from about 2010 to 2016, so only old images can show them.

## Methods
We averaged Makemake's brightness for each night and telescope: 158 values from Palomar, Pan-STARRS, CFHT and Gaia. One fit accounts for its distance, its phase angle, its 11.41-hour rotation and the differences between telescopes. The same fit measures the dip as a fraction of the predicted one: 1 means as deep as predicted, 0 means no dip.

We set up this fit, including how to correct the brightness and estimate the errors, while looking at data with three events. Its result for those three could therefore be biased. Then, before looking at any more data, we wrote down what would count as success: a dip of at least 4σ in all events together and at least 2σ in the new ones alone, and no comparable dip when MK2 is behind Makemake or placed wrongly on its orbit. Only then did we measure 58 more Palomar frames, which hold three more events. We call these the new events.

## Results
The dip is 0.84 ± 0.18 of the predicted depth (4.6σ), and 2.3σ for the new events alone. Both are above the limits we had set. Later we found wrong distances for 19 Gaia points of 2019, none near an event. With these corrected, the dip is 0.85 ± 0.18 (4.6σ), or 0.96 ± 0.39 (2.5σ) for the new events. The table and chart use the corrected values.

| Event (UTC) | Telescope | Seen when the fit was set up? | Predicted dip (mmag) | Measured dip (mmag) |
|---|---|---|---:|---:|
| 2011-01-21 | Palomar | no, new | 29 | 48 ± 31 |
| 2011-03-16 | Palomar | no, new | 23 | 25 ± 13 |
| 2012-03-29 | Pan-STARRS | yes | 43 | 40 ± 15 |
| 2013-03-25 | Palomar | yes | 46 | 26 ± 13 |
| 2014-05-14 | Palomar | no, new | 43 | 37 ± 24 |
| 2014-06-01 | CFHT | yes | 34 | 30 ± 11 |

We made three checks:
- **MK2 behind Makemake:** nothing should dim, and the dip is 0.31 ± 0.30, consistent with none.
- **MK2 placed wrongly on its orbit, 49 ways:** no dip is stronger than 2.5σ.
- **Other orbital periods (not planned beforehand):** the dip is strongest at 18.0425 days, close to the 18.0432 days from Hubble. With the older period of 18.023 ± 0.017 days ([Bamberger 2025](https://arxiv.org/abs/2509.05880)), the six nights fall 1.6 to 2.9 days before an event.

## Discussion
The new events are the fairest test, and they are weak. In 1,000 simulations without MK2, chance alone did as well 11 times. The new events drop below 2σ without 16 March 2011 or 14 May 2014. They drop to 1.6σ if rotation and phase angle are fitted separately for Palomar. They are also not fully independent, because the same fit uses the older nights. Two earlier tests, of the March 2013 and June 2014 events alone, were inconclusive.

One night does not fit. On 30 April 2013 Makemake was observed 3.4 hours before the middle of an event, when MK2 should have barely begun to cover it. The orbit predicts a dip of only 2.5 mmag then, but Makemake was 35 ± 13 mmag too faint. We also left out a Gaia measurement of 10 May 2015 that is 12% too faint, more than MK2 can explain. The images of all six events show nothing else on Makemake.

The next events begin about 2174. The best test is therefore any unpublished image taken during one of the other 107 likely events listed in `predicted_events.csv`.
