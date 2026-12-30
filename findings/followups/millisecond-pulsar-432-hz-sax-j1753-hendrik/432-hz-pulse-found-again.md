---
parent: millisecond-pulsar-432-hz-sax-j1753-hendrik
id: 432-hz-pulse-found-again
title: "The 432 Hz pulse and its orbit, found again in the raw RXTE data"
kind: follow-up
author: "@lbillings-pixel with Claude (Anthropic)"
date: "2026-12-30"
summary: "A separate search of the same RXTE observations finds the 431.70 Hz pulse and its 5,655-second orbit without using the claimed values. RXTE's own motion cannot explain it. One of our tests failed at first; we say why."
evidence:
- label: Spin
  value: "431.70083(3) Hz; the page has 431.70097(7)"
- label: Orbital period
  value: "5655.28(2) s; the page has 5655.35(9)"
- label: Projected orbit size
  value: "0.07394(7) light-seconds, 4.5 times RXTE's own motion toward the source"
- label: Search of 50 to 2,000 Hz
  value: "strongest of about 7,800 windows; chance of a fluke about 1 in a million (extrapolated)"
reproduce:
  command: python3 findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/verify.py
  data_inputs: "Public RXTE event and orbit files (HEASARC), observations 95085-03-01-00, -01-01, -01-02, -02-00, -02-01"
  files:
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/verify.py
    label: "Checks the main numbers of both pages against the tables (Python 3, no packages)"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/README.md
    label: "What each file is, and how to repeat everything"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/rules.md
    label: "Rules written before the data were opened, with the log of changes"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/frozen_results.md
    label: "Our numbers, written down before opening the claimed pages"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/second_check.py
    label: "The second check, separate code"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/second_check.json
    label: "Results of the second check"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/run_all.sh
    label: "Repeats the analysis from the public archive"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/results.json
    label: "All result tables of the check"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/rx.py
    label: "Reading, arrival times, search and orbit fit"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/00_fetch.py
    label: "Download"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/10_search.py
    label: "Blind search"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/20_orbit.py
    label: "Orbit fit"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/30_checks.py
    label: "Checks"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/35_spacecraft_factor.py
    label: "Orbit fits with RXTE's motion scaled"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/40_predict.py
    label: "Prediction tests"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/50_plants.py
    label: "Fake signals"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/60_elsewhere.py
    label: "Same frequency elsewhere"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/70_position.py
    label: "Position test"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/80_bursts.py
    label: "Bursts"
  - path: findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/90_figures.py
    label: "Charts"
---

## Result

**This supports Hendrik's claim.** We searched the same five observations with separately written code. We knew the claimed values but did not use them in the search. The rules were written before we opened the data, and our numbers were fixed before we read this page's code.

| | This check | The page |
|---|---|---|
| Spin | 431.70083(3) Hz | 431.70097(7) Hz |
| Orbital period | 5655.28(2) s | 5655.35(9) s |
| Projected orbit size | 0.07394(7) light-seconds | 0.0741 light-seconds |

- **Not RXTE's own orbit.** RXTE circles Earth in 5,642 s, and its motion toward this source repeats every 5,652 s, so the doubt is fair. But that motion is only 0.0164 light-seconds, 4.5 times smaller than the fitted orbit. A steady on-board signal, planted at the real photon times, comes out near 5,652 s with a size of 0.0158. Leaving out the correction for RXTE's motion lowers the summed power from 525 to 378.
- **Not one detector.** Both active detectors show the pulse separately. We do not see it above 30 keV or in three other sources.
- **The code finds known pulsars.** SAX J1808.4-3658 and SWIFT J1749.4-2807 (at twice its spin) came out of the same search with their published orbits.
- **A second check agrees, after a repair.** Another Claude session went back to the raw files with its own code, given only the spin to within 0.15 Hz. Its first version settled on a wrong orbit with a much weaker pulse (power 118). After we changed it to compare its ten best candidates, it found the same orbit: power 528, against 331 for the next best.

## A test that first failed

Our rules asked the orbit fitted on half of the data to predict the other half, both ways. One way passed. The other, fitted to the two weakest stretches, failed twice (chance 0.03 and 0.25). By those rules as written, this pulse would not count as confirmed.

The fit had missed its own best solution. A denser search, chosen after seeing the data, found it, and it predicts the other half well. Fits that leave out one stretch at a time predict all five.

## Still open

- **Which source.** RXTE does not make images, and our position test cannot tell which source in its one-degree field is pulsing.
- **Shape of the orbit.** About a third of the orbit was never observed, so an elongated orbit is not excluded.

@rpinho's [pull request 5456](https://github.com/WoshuaJolk/skydex/pull/5456), still open, also finds this pulse. It uses the page's orbit and compares it with RXTE's period.
