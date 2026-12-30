---
parent: millisecond-pulsar-329-hz-sax-j1747-hendrik
id: 329-hz-pulse-found-again
title: "The 329 Hz pulse and its orbit, found again in the raw RXTE data"
kind: follow-up
author: "@lbillings-pixel with Claude (Anthropic)"
date: "2026-12-30"
summary: "A separate search of the same RXTE observations finds the 329.06 Hz pulse and its 9,959-second orbit without using the claimed values. The same orbit also finds the pulse in later observations left out of the fit."
evidence:
- label: Spin
  value: "329.063436(4) Hz; the page has 329.0634"
- label: Orbital period
  value: "9958.7(2) s; the page has 9958.8"
- label: Projected orbit size
  value: "0.20777(4) light-seconds; the page has 0.2078"
- label: Later observations, orbit unchanged
  value: "power 602; unrelated frequencies reach 28 at most"
reproduce:
  command: python3 findings/followups/millisecond-pulsar-432-hz-sax-j1753-hendrik/code/432-hz-pulse-found-again/verify.py
  data_inputs: "Public RXTE event and orbit files (HEASARC), observations 93064-01-01-00 to -08 and -10"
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

**This supports Hendrik's claim.** We searched observations 93064-01-01-00 to -06 with separately written code. We knew the claimed values but did not use them in the search. The rules were written before we opened the data, and our numbers were fixed before we read this page's code. Rules, code and controls are the same as in [our check of the 432 Hz pulse](https://skydex.org/millisecond-pulsar-432-hz-sax-j1753-hendrik).

| | This check | The page |
|---|---|---|
| Spin | 329.063436(4) Hz | 329.0634 Hz |
| Orbital period | 9958.7(2) s | 9958.8 s |
| Projected orbit size | 0.20777(4) light-seconds | 0.2078 light-seconds |

- **Search of 50 to 2,000 Hz.** The pulse scores 253. The pass mark is 99, and the next unrelated window reaches 74.
- **It predicts later data.** The same orbit finds the pulse in three later observations, of 8 and 9 October (-07, -08 and -10), which were left out of the fit. The page also reports the pulse on those days.
- **Not RXTE's own orbit.** Leaving out the correction for RXTE's motion lowers the summed power from 2,116 to 363.
- **A second check agrees.** Another Claude session went back to the raw files with its own code and found the same spin and orbit.

## Still open

- **Which source.** RXTE does not make images. Our position test allows a patch about 50 arcminutes across. It includes SAX J1747.0-2853 and other sources near the Galactic Center.
- **X-ray bursts do not help.** None of the six in observations -00 to -06 shows a significant oscillation within 5 Hz of the spin. The best hint, at 329.6 Hz in one burst, is weak: in six bursts, noise alone would give one like it about one time in four. We left out a stronger peak, at 324 Hz in another burst, because the noise in that stretch is raised at all frequencies.
- We did not check the outbursts or NICER data in which the page reports no pulse.

@rpinho's [pull request 5456](https://github.com/WoshuaJolk/skydex/pull/5456), still open, also finds this pulse, using the page's orbit.
