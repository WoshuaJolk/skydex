---
id: gaia-dr4-dark-companions-third-stars
name: 'Stars with a low-mass dark companion in Gaia DR4 have a distant third star more often than ordinary pairs do'
short_description: 'Stars with a dark partner below 0.8 Suns have a distant third star 1.5-1.6 times as often as ordinary pairs, in two sets'
claim: 'In two separate sets of Gaia DR4 orbits with a dark companion below 0.8 solar masses (GAMS catalogue), 300 and 205 have a distant third star (1.5 arcsec to 20,000 au), against 196 and 125 expected from matched ordinary binaries: ratios 1.53 (1.36-1.72) and 1.63 (1.42-1.87). The surplus lies beyond 1,000 au (ratios 1.79 and 1.86); closer in, the counts agree with ordinary binaries. For companions of 0.85-2.5 solar masses the sets disagree: 9 seen against 30 expected in the strict set, but 25 against 27 in the looser one, where we had predicted a shortage. Hallakoun et al. (2024) counted third stars beside Gaia orbits with white dwarfs before us (44 of 314), without a comparison sample.'
claim_type: population comparison
kind: distant third stars beside dark companions in Gaia orbits
uat:
- Astrometric binary stars
- Trinary stars
- White dwarf stars
- Wide binary stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-dr4-dark-companions-third-stars/figure.webp
  figure_caption: 'Third stars seen, divided by the number expected from matched ordinary binaries. Left: by mass of the dark companion. Right: only companions below 0.8 solar masses, by projected distance of the third star, from 1.5 arcsec outwards. Bars are 95% ranges from the counts of third stars alone.'
summary_rows:
- label: Below 0.8 solar masses, strict set
  value: 300 third stars, 196 expected
  dim: 3,328 orbits; ratio 1.53 (1.36-1.72)
- label: Below 0.8 solar masses, looser set
  value: 205 third stars, 125 expected
  dim: 2,775 other orbits; ratio 1.63 (1.42-1.87)
- label: Third stars beyond 1,000 au only
  value: 249 against 139, 179 against 96
  dim: strict set, looser set; below 0.8 solar masses
- label: 0.85-2.5 solar masses
  value: 9 against 30, 25 against 27
  dim: strict set, looser set; the two disagree
reproduce:
  command: 'cd findings/code/gaia-dr4-dark-companions-third-stars/ && uv run --with scipy python verify.py'
  files:
  - path: findings/code/gaia-dr4-dark-companions-third-stars/README.md
    label: What each file is, the exact limits, and further checks
  - path: findings/code/gaia-dr4-dark-companions-third-stars/verify.py
    label: Recounts the numbers
  - path: findings/code/gaia-dr4-dark-companions-third-stars/strict_list.csv
    label: The 4,008 orbits of the strict set and the third stars found
  - path: findings/code/gaia-dr4-dark-companions-third-stars/looser_orbits.csv
    label: The 3,759 orbits of the looser set
  - path: findings/code/gaia-dr4-dark-companions-third-stars/light_by_separation.csv
    label: Counts by distance of the third star
  - path: findings/code/gaia-dr4-dark-companions-third-stars/second_analysis.csv
    label: Counts of the second analysis
  - path: findings/code/gaia-dr4-dark-companions-third-stars/other_counts.csv
    label: Counts behind the checks (unrelated stars, hidden ordinary pairs)
  - path: findings/code/gaia-dr4-dark-companions-third-stars/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public data, listed under data. The matched ordinary binaries are attached as counts, not one by one.
credit:
  observed_by: ESA Gaia (DPAC)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The orbits and their sorting are the work of Shahaf et al. 2026 (GAMS). Hallakoun et al. 2024 counted third stars beside Gaia orbits with white dwarfs (44 of 314) before us. Hwang 2023 measured the share of distant third stars beside Gaia astrometric binaries. The three third stars at 1.2-2.5 solar masses in the strict set are ELG-67A, B and C, found by Farouk Elghamry (@pharaouk).'
data:
  survey: Gaia DR4; GAMS; OpenOrbit
  release: 'Gaia DR4 gaia_source and nss_two_body_orbit; GAMS catalogue (gams-triage.org, release label dr4-dev, read 2026-12-23); OpenOrbit (El-Badry et al. 2026)'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required), read through Gaia@AIP (Leibniz Institute for Astrophysics Potsdam) and the GAVO data centre (Heidelberg). GAMS: Shahaf et al. 2026, arXiv:2612.15890. This research has made use of the gams-triage catalog service (https://gams-triage.org). OpenOrbit: El-Badry et al. 2026, arXiv:2612.30798.'
known_check:
  date: '2026-12-27'
  sources:
  - ADS (abstracts, full texts, and papers citing Hallakoun et al. 2024, Hwang 2023, Hwang & Zakamska 2025 and Shahaf et al. 2026), 2026-12-27
  - arXiv, Zenodo record list and GitHub code, 2026-12-27
  - Skydex entries (2,920) and pull requests, 2026-12-27
  result: 'We found no earlier comparison of distant third stars beside dark companions and beside matched ordinary binaries. Closest work: Igoshev et al. 2020 (arXiv:1907.10068; Gaia DR2, distant companions beside 4.2% of 998 pairs of a white dwarf and an ordinary star, and beside 5.0% of 9,934 ordinary stars of 2-3 solar masses; not compared with ordinary binaries), Shariat et al. 2025 (arXiv:2501.14025; at least 10% of cataclysmic variables have a distant third star, on average farther out than in normal wide binaries), Hallakoun et al. 2024 (arXiv:2311.17145; third stars within 1 pc beside about 14% of 314 Gaia white dwarf binaries, no comparison sample), Hwang 2023 (arXiv:2208.02257; ordinary astrometric binaries, 4.5% at 1,000-10,000 au), Hwang & Zakamska 2025 (arXiv:2508.08364; single white dwarfs), Shariat et al. 2026 (arXiv:2610.04005; model for neutron stars). Not checked: SIMBAD (offline).'
reported_to: not yet
---

## Plain-language summary
Some stars circle a companion that gives no light, and some of these pairs have a third star far away. Below 0.8 solar masses the unseen companions are consistent with white dwarfs. Beside those pairs we found distant third stars about one and a half times as often as beside ordinary pairs, in two separate sets of orbits. For heavier companions the two sets disagree.

## Methods
Both sets come from GAMS (Shahaf et al. 2026), a catalogue that sorts the Gaia DR4 orbits. In the strict set (4,008 orbits) GAMS puts the chance that a close pair of ordinary stars could be the unseen companion below 1%. The looser set (3,759 other orbits) allows up to 10%, and also orbits that fail the GAMS quality flag, but only where OpenOrbit (El-Badry et al. 2026), a separate fit to the same Gaia data, finds the same period. Each orbit was matched with ordinary binaries (GAMS orbits whose companion can be one ordinary star) of similar distance, brightness, colour, galactic latitude and period. A third star is a Gaia source with the same parallax and a motion that a bound orbit allows.

## Results

| Dark companion (solar masses) | Set | Orbits | Third star seen | Expected | Ratio (95%) |
|---|---|---|---|---|---|
| below 0.8 | strict | 3,328 | 300 | 196 | 1.53 (1.36-1.72) |
| below 0.8 | looser | 2,775 | 205 | 125 | 1.63 (1.42-1.87) |
| 0.85-2.5 | strict | 631 | 9 | 30 | 0.30 (0.14-0.57) |
| 0.85-2.5 | looser | 859 | 25 | 27 | 0.94 (0.61-1.39) |

| Third star, companions below 0.8 | Strict: seen, expected | Looser: seen, expected |
|---|---|---|
| under 1,000 au | 52, 57 (0.91, 0.68-1.19) | 26, 29 (0.88, 0.58-1.29) |
| 1,000-20,000 au | 249, 139 (1.79, 1.57-2.02) | 179, 96 (1.86, 1.60-2.15) |

Not shown (both sets together): 0.8-0.85 solar masses, 5 seen, 6.5 expected; above 2.5, 1 seen, 0.5 expected.

Predicted for the looser set before its neighbours were looked up: a ratio of 1.2-1.9 below 0.8 solar masses (met), below 0.6 for heavy companions and below 0.35 for those with eccentricity above 0.5 (both failed: 0.94 and 0.70).

A second analysis of mostly the same strict orbits, with separate code and limits and made without seeing the first, finds 188 against 106 expected at 1,000-10,000 au and 0.5-0.85 solar masses.

Why there is a surplus is open, and it need not mean that anything happened to these systems: the parent of a white dwarf was heavier than the star we see, and heavier stars have more companions from birth (Moe & Di Stefano 2017). Against this, many single white dwarfs appear to have lost their distant partners when they formed (Hwang & Zakamska 2025). We did not model either effect.

## Ruled out

| Other explanation for the surplus | Why not |
|---|---|
| Glare hides more stars beside ordinary binaries | Unrelated stars at 1.5-4 arcsec are as frequent: 337 seen, 343 expected (strict) |
| Chance neighbours | The same search at two shifted places finds 0 and 0 (strict), 1 and 1 (looser) |
| The unseen companions are close pairs of ordinary stars, which more often have a distant third star (Hwang 2023) | The surplus remains in the 1,735 strict orbits where GAMS puts the chance that such a pair could be the companion below one in a million: 177 seen, 121 expected |
| Unequal matching | A model fitted to the ordinary binaries at the same brightness, distance, colour, latitude and period expects 196-200 (strict) and 103-112 (looser), so the surplus stays |

## Limits
- **Heavy companions stay open.** The shortage rests on one set and 9 stars. The second analysis also finds few at 0.85-1.4 solar masses (8 seen, 22 expected), but not above 1.4 if hosts of poorly known mass are kept in (10 seen, 12 expected). In the looser set 820 of the 859 heavy orbits have a 1-10% chance of an ordinary close pair or fail the quality flag, so hidden pairs may mask a shortage (an idea that came afterwards).
- Both sets and the second analysis rest on GAMS, still a development release, and on the errors it states.
- The split at 1,000 au was chosen after counting; the growth with distance had been noted in the strict set first.
- About half of the ordinary binaries of the looser set also serve the strict set. All pass the GAMS quality flag, but 1,640 of the 2,775 looser orbits below 0.8 solar masses fail it; the ratio is about the same for those (1.66) and the rest (1.59).
- Below 0.8 solar masses, pairs with a dark companion move faster across the sky than their ordinary binaries (median about 50 against 39 km/s), and their visible stars are lighter (0.52 against 0.59 solar masses strict, 0.55 against 0.61 looser). Allowing for both leaves ratios of about 1.5-1.65 (strict) and 1.6-2.0 (looser), depending on the method (not in `verify.py`).
- Our limits for a third star, the same for both groups, are narrow: we recover 10 of the 14 that Hallakoun et al. 2024 list within 20,000 au of orbits in our sets.

## Corrections
- 2026-12-27: The claim now names the earlier count by Hallakoun et al. (2024), which the page named only further down. The title now says what the stars are compared with. The measurements are unchanged.
