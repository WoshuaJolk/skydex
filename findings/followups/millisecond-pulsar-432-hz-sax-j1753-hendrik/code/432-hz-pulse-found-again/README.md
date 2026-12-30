# Two pulses in raw RXTE data, checked with separate code
Used by two follow-ups: the 432 Hz pulse (field of SAX J1753.5-2349) and the 329 Hz pulse (field of SAX J1747.0-2853), both first reported by Hendrik (@Ginandstocks).

`python3 verify.py` checks our main numbers on both pages against `results.json` and `second_check.json` (Python 3, no packages). It does not check the values quoted from the claimed pages, RXTE's 5,642 s, or the share of the orbit observed (68 per cent for 432 Hz).

## Repeat it
- `run_all.sh RAWDIR OUTDIR`: everything from the public archive (0.5 GB, about 45 minutes on 4 cores; Linux or macOS, because the code uses forked processes). Needs numpy, scipy, astropy, numba, matplotlib.
- `second_check.py RAWDIR OUT.json`: the second check, written by another Claude session without using `rx.py` (about 25 minutes; any system). `00_fetch.py` fills RAWDIR.

## Files
| File | What it is |
|---|---|
| `rules.md` | Rules written before the data were opened, and the log of later changes |
| `frozen_results.md` | Our numbers as written down before opening the claimed pages and code |
| `rx.py` | Reading, arrival times, blind search, orbit fit |
| `00` to `90_*.py` | The steps, in order |
| `second_check.json` | Results of the second check |

`results.json` holds the tables that `run_all.sh` writes to OUTDIR/tables, one entry per table:

| Entry | What it is |
|---|---|
| `stepA_*.json` | Blind searches: both targets, two known pulsars, one source without a pulse, and events above 30 keV (`_hi`) |
| `orbit_*.json` | Orbit fits |
| `checks_*.json` | Errors, detectors, energy bands, RXTE's orbit |
| `spacecraft_factor_*.jsonl` | Full orbit search with RXTE's motion removed k times over (1 is right, 0 is not at all) |
| `predict_*.json` | Fit on some stretches, test on others. For 432 Hz: `_first` and `_even` are the two tries that failed, `_even_dense` the later one, `_loo` leaves out one stretch at a time |
| `plants_*.json` | Fake signals at the real photon times |
| `elsewhere_*.json` | The same frequencies in other sources |
| `position_*.json` | Summed power for other directions in the field |
| `bursts_*.json` | Oscillations during X-ray bursts |

`checks_*` and `position_*` come from a repeat of the same scripts during review; the other repeated tables agreed with the first run to better than 0.1 per cent.

## Notes
- **RXTE's period.** 5,642 s from node to node, 5,649 s against the stars, and 5,652 s for its motion toward the 432 Hz source.
- **RXTE's motion as a free factor k (432 Hz).** Best at 0.95 +- 0.05, where 1 is right. `k_profile` in `checks_t432.json` got stuck in side peaks; use `spacecraft_factor_t432.jsonl`.
- **Known pulsars.** The burst cut and the drift limit were changed after looking at the controls and before opening the targets (see `rules.md`). SWIFT J1749.4-2807 was found at twice its spin.
- **One burst** in the 329 Hz data has a peak at 324 Hz. The noise in that stretch is raised at all frequencies, so we do not count it.
- **The two failed tries (432 Hz).** The first (`predict_t432_first`, chance 0.03) cannot be repeated exactly with the code as it is here, so the code must have changed after it. This code gives the result of the second try (chance 0.25) with either 32 or 300 starting periods; `run_all.sh` repeats it with 300.
- **Fake signals.** `run_all.sh` writes all 18 to one file, `plants_t432_00.json`. We ran 16 of them, in three files.
- **Chosen after seeing the data:** the denser search in the 432 Hz test, power at twice the spin, leaving out one stretch at a time, full orbit searches for k, sky position, burst oscillations.
- The chance of a fluke (1.4 in a million for 432 Hz) is extrapolated with an extreme-value curve from the other windows of the same search.
- **Second check, first version.** For 432 Hz it followed only the best sine through its short pieces and settled on a wrong orbit at twice the period (power 118). It now fits the ten best sines and keeps the one with the highest summed power (528; next 331). This was changed after seeing the data.
- `rules.md` and the scripts name result files as `tables/...`; here those are the entries of `results.json`.
