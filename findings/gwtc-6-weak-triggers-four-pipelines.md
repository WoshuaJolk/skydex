---
id: gwtc-6-weak-triggers-four-pipelines
name: 'Four gravitational-wave searches read together single out no new merger among 1,322 weak triggers of 2025'
short_description: Of 1,322 weak gravitational-wave triggers an estimated 29 are real; four searches read together cannot say which
claim: 'Reading the four search pipelines together singles out no new merger among the 1,322 below-threshold triggers of GWTC-6.0 (observing run O4c, 2025). If about 29 of them are real, as LVK estimates, and behave like LVK''s simulated signals, our best 13 should hold about 2 to 6, and we cannot say which. In the simulations this reading sorts weak signals better than the highest p_astro does: about 30% of them (21 to 40%, depending on the model) score as high as our best 40 triggers, against 15%, or 20% for simply adding up log(1/FAR). In a test fixed beforehand, on 36 O4a events that others judged from the strain (29 pass, 7 noise or glitch), our earlier models were no better than the highest p_astro: AUC 0.70 and 0.64 against 0.71, where 1 is perfect order and 0.5 is chance. The final models were no better either (0.63 to 0.67). Malz et al. (2026) had combined the pipelines for O3, O4a and O4b.'
claim_type: null-result
kind: gravitational-wave-candidate-ranking
hunt: public-igwn-missed-bbh-mergers
uat:
- Gravitational wave sources
- Gravitational wave astronomy
- Stellar mass black holes
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  survey: auto
  figure: findings/assets/gwtc-6-weak-triggers-four-pipelines/figure.webp
  figure_caption: 'Left: the share of LVK''s simulated weak signals that score at least as high as the best-ranked real triggers. Right: the number of real mergers that implies if 29 of the 1,322 are real. The blue band spans five trained scores and is not an error bar; other models and inputs, not drawn, reach 21 to 40% at the best 40 and 2 to 6 mergers at the best 13.'
identifiers:
- GW250813_063746
- GW250726_141553
- GW251014_102243
- GW251011_213636
- GW251017_063031
- GW251011_094556
summary_rows:
- label: Simulated weak signals scoring as high as the best 40
  value: about 30%
  dim: 21 to 40% by model; highest p_astro 15%, sum of log(1/FAR) 20%
- label: Simulated weak signals scoring as high as the best 13
  value: 7 to 21%
  dim: highest p_astro 5%, sum of log(1/FAR) 9%
- label: Real mergers expected among the best 13
  value: about 2 to 6
  dim: if 29 of the 1,322 are real (LVK's estimate) and behave like the simulated ones
- label: Test on 36 O4a events
  value: not better than p_astro
  dim: AUC 0.70 and 0.64, against 0.71; only 7 bad events
- label: New mergers singled out
  value: '0'
reproduce:
  command: 'python3 findings/code/gwtc-6-weak-triggers-four-pipelines/check_numbers.py'
  files:
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/README.md
    label: What each file is, and how to rebuild from the start
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/check_numbers.py
    label: Recomputes the numbers that rest on the attached tables; the others are in results.txt
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/o4c_triggers.csv
    label: The 1,322 O4c triggers with every score and chirp mass
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/all_triggers.csv
    label: All 4,363 below-threshold triggers of O4a, O4b and O4c
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/outside_test.csv
    label: 42 O4a events with the verdicts of Williams and Williams and our scores
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/strain_check.csv
    label: Strain check of 15 high-scoring and 15 random triggers
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/combine.py
    label: The three models and their tests
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/stability.py
    label: How far the order moves, a run without the detector balance, and the repeat of the outside test
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/transfer_test.py
    label: Compares 259 clear real events with simulated ones
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/fresh_check.py
    label: The ranking repeated in new code, with three sets of inputs
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/read_injections.py
    label: Reads LVK's simulated signals
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/gstlal_snr_check.py
    label: Compares GstLAL's network SNR with the sum over its detectors
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/make_figure.py
    label: Makes the figure
  - path: findings/code/gwtc-6-weak-triggers-four-pipelines/results.txt
    label: What the scripts printed on 2026-12-26 and 2026-12-27
  repo: null
  data_inputs: Public LVK candidate tables and injection file on Zenodo, listed under data.
credit:
  observed_by: LIGO Scientific Collaboration, Virgo Collaboration and KAGRA Collaboration
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. The triggers are LVK's. Three of the six named here were examined on Skydex before, two by Karan Singh (@krn17) and one by @SinatrasC, with Paradigma Discovery Well.
data:
  survey: LIGO-Virgo-KAGRA, observing runs O4a, O4b and O4c
  release: Search summary tables of GWTC-4.1, GWTC-5.0 and GWTC-6.0 (Zenodo 20276095, 20348004, 24406545); O4a+O4b+O4c search sensitivity estimates (Zenodo 22286580); O4c strain from GWOSC
  usage_rules: 'Public data, CC BY 4.0. GWTC-6.0: arXiv:2612.23563; GWTC-5.0: arXiv:2605.27225; injections: Essick et al. 2025, arXiv:2508.10638. This work uses data from the Gravitational Wave Open Science Center (gwosc.org), a service of the LIGO Scientific Collaboration, the Virgo Collaboration and KAGRA.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex (2,903 entries, and pull requests by topic and by name)
  - ADS full text and citations, arXiv
  - Local index of recent Zenodo records, GitHub code
  - GWTC-6.0 paper, section 2.1.4, and methods paper (arXiv:2612.29074), section 3.8
  result: 'No earlier combination of the four pipelines for the O4c list found. The closest work is Malz et al. (arXiv:2607.07272), who did this for O3, O4a and O4b, following Ashton et al. (arXiv:2504.17587) for O3.'
reported_to: not yet
---

## Plain-language summary
Four computer searches comb the LIGO and Virgo data for merging black holes and neutron stars. In 2025 (observing run O4c) they left 1,322 weak triggers that none of them, in the final analysis, called more likely real than not. The LIGO-Virgo-KAGRA collaboration (LVK) expects about 29 to be real. Reading the four searches together sorts simulated signals better, but it did no better on 36 events from the real data, and no single trigger can be called real.

## Methods
Three models learned the difference between LVK's simulated weak signals and the real list from the false-alarm rates (FAR), signal-to-noise ratios (SNR), masses and spins given by cWB, GstLAL, MBTA and PyCBC. None of them scored a trigger from a 10-day stretch it had trained on. Two separately written analyses repeated the ranking, the first partly without that split.

## Results
About 30% of the simulated signals (21 to 40%, depending on the model and the assumed masses) score as high as our best 40 triggers. Ranking by the highest p_astro (a search's own chance that a trigger is real) gives 15%, adding up log(1/FAR) 20%. For the best 13 it is 7 to 21%, against 5% and 9%, so there the gain over the simple sum is not clear. If 29 are real and behave like the simulated ones, the best 13 should hold about 2 to 6.

These six are for follow-up, not detections:

| Trigger | Superevent | Pipelines | Highest p_astro | Chirp mass (Suns, as detected) | Place in O4c (worst in tests) |
|---|---|---|---|---|---|
| GW250813_063746 | S250813ak | 3 | 0.40 | 45 to 49 | 1 to 4 (12) |
| GW250726_141553 | S250726cb | 3 | 0.15 | 28 to 51 | 1 to 9 (18) |
| GW251014_102243 | S251014cd | 2 | 0.30 | 51 | 2 to 11 (15) |
| GW251011_213636 | S251011cy | 3 | 0.43 | 26 to 39 | 3 to 12 (29) |
| GW251017_063031 | S251017at | 2 | 0.25 | 58 to 63 | 1 to 13 (26) |
| GW251011_094556 | S251011ax | 4 | 0.42 | 46 to 49 (cWB: 23) | 1 to 18 (34) |

The first five are in the best 13 of all eight attached scorings; the sixth comes first when all 4,363 O4 triggers are scored together. In brackets: the worst place in 36 reruns of our three models with other random splits, mass mixes or inputs; a hand-made score (code not attached) put one at 45th. All six are heavy, and short glitches imitate heavy mergers. Their strain shows no data-quality flag, and no chirp visible in both detectors.

## Ruled out
| Worry | Check | Result |
|---|---|---|
| Real mergers may differ from simulated ones | 259 clear real events, scored only on spin, masses and detector balance | 34% (29 to 39%) pass a level that 10% of the list passes; equally clear simulated ones 38% |
| O4c's list may differ from earlier ones | Triggers seen by two or more pipelines | It does: 150, against 98 expected from O4a+O4b. So we calibrate on O4c itself |
| GstLAL's network SNR | Against the sum over its detectors | Typically 3% high in the O4b and O4c tables, not in the simulations. Left in, it raises our simulated share at the best 13 by 30 to 43%. Removed |

## Limits
- The gain comes mostly from spin, mass ratio and the balance between the two LIGO detectors: without them new code gives 21 to 25% for the best 40, with them 33 to 39%. The balance is suspect: 15% of MBTA's weak O4c triggers list a second LIGO SNR below 3.5, under 1% of the simulated ones do.
- LVK ran GstLAL and PyCBC on its simulated signals with only part of their templates, chosen from each signal's known chirp mass, and GstLAL's real list, unlike its simulated one, reuses triggers from its online search (arXiv:2612.29074, section 3.8). So simulated weak signals may look tidier than real ones. In the hand-made score the gain over the simple sum comes from the template values of these two: with MBTA's alone it finds 19 to 21% for the best 40, against 20%.
- A test on real events, written down beforehand, failed: for 36 O4a events judged from strain by Williams and Williams (arXiv:2611.16985; 29 pass, 7 noise or glitch), our earlier models reached an AUC (1 is perfect order, 0.5 is chance) of 0.70 and 0.64, the highest p_astro 0.71. The final models, tried afterwards, reached 0.63 to 0.67 (`results.txt`). Seven bad events decide little, and all 36 lie above the p_astro threshold.
- At the very top the scorings disagree. For the best 3, if 29 are real, our three models expect 0.7 to 1.3 real mergers, the two scores of the first separate analysis 1.8 and 2.4, above the figure's "half" line. But no trigger is among the best 3 of all five (GW250813_063746 is in four), and with 43 real signals, our own estimate, the same sum gives up to an impossible 3.5 of 3. So we draw no conclusion on single triggers.
- The method was corrected after we had seen O4c. The planned version put 15 triggers above one half if 43 signals are real, none with 29.
- The simulations lack PyCBC's p_astro. We used a stand-in; the conclusion holds with it on both sides.

## Prior work
Banagiri et al. (arXiv:2305.00071), Tsukamoto et al. (arXiv:2508.14242), Ashton, Malz and Colombo (arXiv:2504.17587), Malz et al. (arXiv:2607.07272, 2609.11401) and Moustakidis et al. (arXiv:2609.35049) combined pipelines before. On Skydex, @krn17 examined S251011ax and S251017at (igwn-o4bc-113h-multiphysics-bbh-null-and-s240813d-audit) and @SinatrasC, with Paradigma Discovery Well, S250813ak (gwosc-o4c-multiday-coherent-bbh-null). Neither claims a detection.

## Corrections
- 2026-12-27: Title, short description and claim now lead with the null result. The claim now also gives the failed test on 36 events of O4a, which stood only in the summary table and under "Limits", with the values of the final models added, and names Malz et al. (2026). The measurements are unchanged.
