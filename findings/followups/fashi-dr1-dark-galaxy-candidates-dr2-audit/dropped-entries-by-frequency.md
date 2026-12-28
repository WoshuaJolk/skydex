---
parent: fashi-dr1-dark-galaxy-candidates-dr2-audit
id: dropped-entries-by-frequency
title: "Entries dropped from FASHI pile up at seven frequencies; 7 of the 60 missing dark-galaxy candidates sit at one of them"
kind: follow-up
author: Haden Wasserbaech (@spartanhaden)
date: '2026-12-28'
summary: "FASHI DR1 entries that DR2 no longer lists crowd at seven narrow frequencies: 182 within 0.2 MHz, 46 expected. Seven of the 60 missing dark-galaxy candidates lie at one of them, 1415.2 MHz, where one or two are expected. Cause open; no single candidate is shown to be false."
reproduce:
  command: cd findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/dropped-entries-by-frequency/ && uv run --with numpy,pandas,scipy python check.py
  files:
  - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/dropped-entries-by-frequency/README.md
    label: What each file is, and where the catalogues come from
  - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/dropped-entries-by-frequency/check.py
    label: The numbers on this page, from the tables
  - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/dropped-entries-by-frequency/dropped.csv
    label: The 1,551 dropped entries with frequency, candidate flag and galaxy match
  - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/dropped-entries-by-frequency/kept_by_frequency.csv
    label: Kept entries and expected drops in steps of 0.05 MHz
  - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/dropped-entries-by-frequency/returned_candidates.csv
    label: The ten candidates that DR2 lists
  - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/dropped-entries-by-frequency/build.json
    label: Totals and false-alarm rates
  - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/dropped-entries-by-frequency/build.py
    label: Makes the tables from the public catalogues
  - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/dropped-entries-by-frequency/lines.py
    label: The search for pile-ups
  - path: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/code/dropped-entries-by-frequency/make_figure.py
    label: Draws the figure
  data_inputs: "FASHI DR1 Table 2 and DR2 Table 2 (zcp521.github.io/fashi); candidate IDs of Monaci et al. 2026 from the parent entry; galaxy redshifts of DESI DR1 and SDSS DR17 (Astro Data Lab)"
images:
  figure: findings/followups/fashi-dr1-dark-galaxy-candidates-dr2-audit/assets/dropped-entries-by-frequency/figure.webp
  figure_caption: "Entries within 0.2 MHz of each frequency. Top: dropped entries without the candidates; the unlabelled peaks near 1360 and 1370 MHz stay below our limit, because more losses are expected there. Bottom: the 60 missing candidates."
evidence:
- label: Dropped entries at the seven frequencies
  value: 182 of 1,491, 46 expected
- label: False pile-ups in the same search on matched kept entries
  value: 0.01 per search, in 500 searches
- label: Missing candidates at 1415.2 MHz
  value: 7 of 60, one or two expected (p = 0.002)
- label: Dropped entries at the seven without a known galaxy at their velocity (moved entries and faulty strips left out; areas rich in redshifts)
  value: 74 of 84
---

FASHI maps hydrogen gas with China's FAST radio telescope; [DR1](https://arxiv.org/abs/2312.06097) and DR2 are its first two catalogues. Hydrogen emits at 1420.4 MHz, and the farther away a galaxy is, the lower the frequency at which we receive it. The parent entry by Ruturaj Bhosale shows that most dark-galaxy candidates (hydrogen clouds with no visible galaxy) of [Monaci et al. 2026](https://arxiv.org/abs/2604.14699) are missing from DR2: 58 of the 68 tested there, 60 of all 70 by the same rule. It leaves interference (radio signals from human technology) at their frequencies untested. Monaci et al. expected little of it in their range (1403 to 1419.5 MHz, protected for radio astronomy), but removed 15 suspect entries, some as possible interference, and warned that others may remain. The [DR2 authors](https://arxiv.org/abs/2606.31539) call the roughly 1,500 DR1 entries they did not recover most likely spurious, from position errors or leftover interference. A [follow-up by uson1x](https://skydex.org/fashi-dr1-dark-galaxy-candidates-dr2-audit#followup-returned-source-flux) asked whether the missing candidates sit at velocities (which here means frequencies) where other entries far away on the sky are lost too; the small excess depended on the comparison chosen and stayed inconclusive. We ask at which frequencies all the dropped entries lie. If frequency played no part in the losses, they would follow the other DR1 entries and not crowd at a few values.

## Result

By the parent's rule (nothing in DR2 within 3′ and 150 km/s) 1,551 DR1 entries are dropped. The 1,491 that are not candidates pile up at seven frequencies:

| MHz | cz (km/s) | Dropped within 0.2 MHz | Expected | Share of DR1 entries dropped: there / beside |
|---|---|---|---|---|
| 1323.6 | 21,900 | 19 | 1.6 | 30% / 4% |
| 1328.65 | 20,700 | 25 | 6.8 | 15% / 4% |
| 1346.55 | 16,400 | 37 | 10.2 | 16% / 3% |
| 1375.0 | 9,900 | 32 | 12.3 | 7% / 3% |
| 1398.0 | 4,800 | 37 | 9.2 | 9% / 2% |
| 1402.1 | 3,900 | 19 | 3.5 | 13% / 3% |
| 1415.2 | 1,100 | 13 | 2.3 | 17% / 3% |

Expected: from the entries 0.5 to 4 MHz away ("beside"), allowing for signal strength, width and flux. cz: the speed at which a galaxy seen at that frequency moves away from us. Candidates are left out of all columns.

**Candidates.** Seven of the 60 missing ones lie within 0.2 MHz of 1415.2 MHz, where one or two are expected (p = 0.002, from random shifts of each scan track in frequency): DR1 IDs 20230004501, 20230011600, 20230023133, 20230024458, 20230025619, 20230025624, 20230027144. [Nazarova et al. 2026](https://arxiv.org/abs/2604.09082) had already called five of them wrong detections (not 20230023133 and 20230024458).

## Checks

| Other explanation | Test |
|---|---|
| Weak entries are common there | Allowed for (see above); the same search on 500 matched sets of kept entries finds 0.01 pile-ups per set |
| Entries that only moved, or strips of sky with known faults | Without them: same seven, 159 dropped, 33 expected |
| Real galaxies lost by DR2 | Of these 159, 84 lie in areas rich in redshifts (where the velocities of many galaxies are measured), and 74 of the 84 have no known galaxy at their place and velocity; 61% of similar kept entries have one |
| One bad scan | Each pile-up spans 10 to 33 scan tracks. Without dates, one bad season is not excluded: at 1402.1 MHz, 15 of 19 entries lie north of Dec +52°; at 1415.2 MHz, 12 of 20 (candidates included) lie between Dec +42° and +49° |

A second AI agent, not shown our result, found the same seven (within 0.25 MHz), and a weaker one near 1369.7 MHz.

## Limits
- The cause is open: we have no observing dates or spectra. Three of the seven, but not 1415.2, lie within 0.2 MHz of interference lines that [Shu et al. 2026](https://arxiv.org/abs/2603.19777) list for FAST (0.5 expected by chance). Over their whole list, the excess of dropped entries is not significant (1.22 times expected, 6% by chance).
- No single entry or candidate is shown to be false. Of the full 182, 100 lie in areas rich in redshifts, and 18 of those do have a galaxy.
- The pile-ups account for only 6 to 11% of the dropped entries, depending on the method, and 53 missing candidates lie elsewhere. Nine of these crowd near 1411.9 MHz (1.4% by chance), where other entries show no pile-up.
- 1415.2 MHz rests on the fewest entries (13), and we made the search stricter after a first trial gave too many false pile-ups (see the README).
- Frequencies are corrected to the Sun; the telescope's own differ by up to 0.14 MHz. Whether DR2 still holds such entries is open.

Apart from the velocity check by uson1x, we found no earlier test of this (28 December 2026: Skydex, ADS, arXiv, GitHub, part of Zenodo).

Measured by Haden Wasserbaech, working with Claude AI agents. This work has used the data from the Five-hundred-meter Aperture Spherical radio Telescope (FAST). FAST is a Chinese national mega-science facility, operated by the National Astronomical Observatories of Chinese Academy of Sciences (NAOC). Redshifts: DESI DR1 (CC BY 4.0) and SDSS (www.sdss.org), through NOIRLab's Astro Data Lab.
