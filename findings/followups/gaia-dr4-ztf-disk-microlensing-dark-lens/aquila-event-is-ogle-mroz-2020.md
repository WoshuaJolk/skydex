---
parent: gaia-dr4-ztf-disk-microlensing-dark-lens
id: aquila-event-is-ogle-mroz-2020
title: 'One of the four is already published: OGLE DG1145.15.5613 (Mroz et al. 2020)'
kind: correction
author: Hendrik (@Ginandstocks)
date: '2026-12-29'
summary: 'Event 2 of this batch, Gaia DR4 4310383754692968832, is DG1145.15.5613 in the OGLE Galactic-plane microlensing catalogue (Mroz et al. 2020), 0.1 arcsec away with the same 2019 maximum. The other three are not in that catalogue.'
images:
  figure: findings/followups/gaia-dr4-ztf-disk-microlensing-dark-lens/assets/aquila-event-is-ogle-mroz-2020/lightcurve.png
  figure_caption: OGLE I-band photometry and the ZTF r-band table of the entry, each with its own point-lens fit
reproduce:
  command: python3 findings/followups/gaia-dr4-ztf-disk-microlensing-dark-lens/code/aquila-event-is-ogle-mroz-2020/audit.py 4310383754692968832 DG1145.15.5613 findings/code/gaia-dr4-ztf-disk-microlensing-dark-lens/ztf_aquila_peak.csv
  files:
    - path: findings/followups/gaia-dr4-ztf-disk-microlensing-dark-lens/code/aquila-event-is-ogle-mroz-2020/audit.py
      label: Position match and point-lens fits
    - path: findings/followups/gaia-dr4-ztf-disk-microlensing-dark-lens/code/aquila-event-is-ogle-mroz-2020/events.csv
      label: Event parameters side by side
  data_inputs: 'OGLE Galactic-plane microlensing events, table B1 and photometry (Mroz et al. 2020; also VizieR J/ApJS/249/16); ZTF table of the entry'
evidence:
  - label: Prior publication
    value: 'Mroz et al. 2020, ApJS 249, 16 (doi:10.3847/1538-4365/ab9366, arXiv:2004.07289), table B1: DG1145.15.5613, 0.1 arcsec from the Gaia DR4 position'
  - label: Einstein time
    value: 'Mroz et al.: 164 (+22, -15) d; our unblended OGLE fit: 156 +/- 13 d; our fit to the ZTF table of the entry: 143 +/- 4 d; entry: 143.6 +/- 4.6 d'
  - label: Time of maximum
    value: 'OGLE: JD 2458522 +/- 4; ZTF table of the entry: JD 2458539 +/- 2; Gaia DR4 in the entry: JD 2458537.7'
  - label: Chance-match check
    value: 'No OGLE event within 3 arcsec at any of 120 shifted positions'
---

## Findings
- Gaia DR4 4310383754692968832 (the "Aquila disk, full ZTF peak" event) is the published OGLE event DG1145.15.5613. The entry describes all four events as having no literature match; for this one, credit for the discovery goes to Mroz et al. (2020).
- The two light curves show the same single brightening. The fitted maxima differ by 17 d, more than the formal errors. OGLE has no data between JD 2458412 and 2458569, so its fit has to bridge the peak, and a simple point-lens model ignores parallax. A second event at the same place and within the same months is not a realistic alternative.
- Two of the leads listed under "Left out" as uncatalogued are in the same paper: Gaia DR4 5944287514233111296 is GD1112.22.37868 (table B1), and Gaia DR4 4253080988228992768 is DG1002.11.1109 (table B2, possible events).
- What stands: the ZTF confirmation of the Aquila event, whose values we reproduce from the entry's own table. The other three events, including the lead dark-lens candidate Gaia DR4 4205736017534832896, are not in tables B1 or B2 of that paper. We did not test them further.
