---
parent: gaia-dr4-at2017kjq-microlensing
id: known-ogle-event-mroz-2020
title: 'AT 2017kjq is the published OGLE microlensing event GD1112.22.37868 (Mroz et al. 2020)'
kind: correction
author: Hendrik (@Ginandstocks)
date: '2026-12-29'
summary: 'This event is GD1112.22.37868 in the OGLE Galactic-plane microlensing catalogue (Mroz et al. 2020), 0.1 arcsec away and with its maximum in August 2017. The public OGLE light curve confirms the event and gives the same Einstein time.'
images:
  figure: findings/followups/gaia-dr4-at2017kjq-microlensing/assets/known-ogle-event-mroz-2020/lightcurve.png
  figure_caption: Public OGLE I-band photometry with a point-lens fit; the dotted line is the time of maximum from Gaia DR4
reproduce:
  command: python3 findings/followups/gaia-dr4-at2017kjq-microlensing/code/known-ogle-event-mroz-2020/audit.py 5944287514233111296 GD1112.22.37868
  files:
    - path: findings/followups/gaia-dr4-at2017kjq-microlensing/code/known-ogle-event-mroz-2020/audit.py
      label: Position match and point-lens fit of the OGLE photometry
    - path: findings/followups/gaia-dr4-at2017kjq-microlensing/code/known-ogle-event-mroz-2020/events.csv
      label: Event parameters side by side
  data_inputs: 'OGLE Galactic-plane microlensing events, table B1 and photometry (Mroz et al. 2020; also VizieR J/ApJS/249/16)'
evidence:
  - label: Prior publication
    value: 'Mroz et al. 2020, ApJS 249, 16 (doi:10.3847/1538-4365/ab9366, arXiv:2004.07289), table B1: GD1112.22.37868, 0.1 arcsec from the entry coordinates'
  - label: Time of maximum
    value: 'OGLE: JD 2457979.0 (+5.0, -5.3); Gaia DR4: JD 2457958.3 +/- 21.1'
  - label: Einstein time without blending
    value: 'Our fit to 147 OGLE points: 237 +/- 10 d; entry (Gaia DR4): 239 +/- 18 d'
  - label: Blended fit in Mroz et al.
    value: 't_E = 407 (+127, -92) d with a source fraction of 0.31 (+0.20, -0.11) in I'
  - label: Chance-match check
    value: 'No OGLE event within 3 arcsec at any of 120 shifted positions'
---

## Findings
- The brightening is a published microlensing event: OGLE GD1112.22.37868, found by Mroz et al. (2020) in the OGLE-IV Galactic-plane fields. Position, time of maximum and duration agree. The entry reports no SIMBAD match within 15 arcsec; The VizieR copy of the catalogue (J/ApJS/249/16) links the SIMBAD name "OGLE GD1112.22.37868" to it.
- "Previously unalerted" may still be literally true, because OGLE published the event in a catalogue and we found no real-time alert. Credit for the discovery as a microlensing event goes to Mroz et al. (2020).
- The OGLE data add one point of caution. Gaia G suggests almost no blended light (0.994 +/- 0.101), while the published OGLE fit prefers a source fraction of about 0.31 in I. An unblended fit describes the OGLE points nearly as well (chi2 162.0 against 155.1 for 147 points), so OGLE does not settle the question.
- What stands: the event is real, and OGLE data that the entry did not use confirm it. The Gaia DR4 astrometry and parallax terms are newer than the OGLE paper. We did not test the lens mass, which the entry itself describes as very uncertain.
