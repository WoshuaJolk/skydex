---
id: fast-white-dwarf-speeds
name: '52 white dwarfs of 0.75 to 1.05 solar masses that vary within 3 hours move about as fast as matched quiet ones'
short_description: 'Heavy white dwarfs that vary within 3 hours move about as fast as matched quiet ones (mean speed rank 0.51 ± 0.04)'
claim: '52 white dwarfs of about 0.75 to 1.05 solar masses whose brightness rises and falls within 3 hours are not clearly faster across the sky than quiet white dwarfs of the same mass, temperature and distance: their mean speed rank is 0.51 ± 0.04, where 0.5 means no difference (0.57 ± 0.05 for the 42 hydrogen stars against quiet hydrogen stars). White dwarfs made when two old ones merged should be faster, because older stars move faster, but how many of the 52 are merged pairs is not decided: that depends on when pairs merge and on how fast stars of a given age move. The upper mass limit was set after the planned sample (0.75 to 1.35 solar masses) had looked slower than quiet stars (0.40 ± 0.04), which a fresh sample did not confirm (0.55 ± 0.05). Moss et al. (2025) looked at the speeds of 15 heavy, magnetic, fast-spinning white dwarfs before us and concluded that speeds cannot pick out merged ones.'
claim_type: null-result
kind: speeds of fast periodic white dwarfs
uat:
- White dwarf stars
- Stellar rotation
- Stellar kinematics
- Stellar mergers
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/fast-white-dwarf-speeds/figure.webp
  figure_caption: 'Top: speeds of the 52 stars, of matched quiet stars, and of simulated samples made only of old merged pairs. Bottom left: mean speed rank of the measured stars (blue) and of the simulated merged pairs (orange; merger times of Cheng et al. 2020, with and without a speed law). Bottom right: largest share of old merged pairs in a fit to all speeds and directions (end of the 95% range), for three assumptions about when pairs merge. "Fitted law": how speed grows with age, fitted to ordinary white dwarfs. "Law 10% lower": the printed law with all speeds 10% lower.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Speed rank among matched quiet stars
  value: 0.51 ± 0.04
  dim: 0.5 means no difference; 52 stars
- label: The same, hydrogen stars only
  value: 0.57 ± 0.05
  dim: 42 stars; if all were old merged pairs, 0.65 to 0.70
- label: Median speed
  value: 27.1 km/s, matched quiet stars 27.6
  dim: simulated, all old merged pairs, 33 to 38 (merger times of Cheng et al. 2020)
- label: Largest share of old merged pairs
  value: not decided
  dim: 0.3 to 0.6 in a fit to speeds and directions, merger times of Cheng et al. 2020, speed law right to 10%; 0.7 or more from the speed ranks alone; no useful limit if the law is 20% too fast or nearly all pairs merge within 3 billion years
reproduce:
  command: 'cd findings/code/fast-white-dwarf-speeds/ && uv run --with numpy python check_speeds.py'
  files:
  - path: findings/code/fast-white-dwarf-speeds/README.md
    label: What each file is, how the stars were chosen, what was planned beforehand
  - path: findings/code/fast-white-dwarf-speeds/check_speeds.py
    label: Speeds, ranks, simulated samples and limits (a few minutes)
  - path: findings/code/fast-white-dwarf-speeds/make_figure.py
    label: Draws the figure
  - path: findings/code/fast-white-dwarf-speeds/stars.csv
    label: The 52 stars, with who reported each period
  - path: findings/code/fast-white-dwarf-speeds/quiet.csv
    label: 4,270 quiet stars for the matching
  - path: findings/code/fast-white-dwarf-speeds/quiet_sample.csv
    label: 291 of them with positions and motions, for the same fit
  - path: findings/code/fast-white-dwarf-speeds/ordinary.csv
    label: Ages, motions and speeds of 2,028 ordinary hydrogen white dwarfs
  - path: findings/code/fast-white-dwarf-speeds/delays.csv
    label: Merger times read from figure A1 of Cheng et al. (2020)
  - path: findings/code/fast-white-dwarf-speeds/control_carbon.csv
    label: The 16 warm carbon white dwarfs of the control
  - path: findings/code/fast-white-dwarf-speeds/second_analysis.csv
    label: The 61 stars of the second analysis
  repo: null
  data_inputs: Gaia DR4 positions, motions and epoch photometry; ZTF light curves; published periods. The tables hold the results, not the light curves.
credit:
  observed_by: ESA Gaia (DPAC); ZTF
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. Closest earlier work: Moss et al. (2025), who looked at the speeds of 15 heavy, magnetic, fast-spinning white dwarfs. The use of speeds to find merged pairs, the age-speed law and the merger times are from Cheng et al. (2019, 2020), after Wegg & Phinney (2012) and Holmberg et al. (2009). White dwarf list, masses and temperatures: Gentile Fusillo et al. (2021). Cooling ages: Bédard et al. (2020). Lives of the parent stars: Cummings et al. (2018) and Hurley et al. (2000). Hydrogen classes: Vincent et al. (2024). Spectral types: Montreal White Dwarf Database (Dufour et al. 2017). `stars.csv` names who reported each period.'
data:
  survey: Gaia DR4; ZTF
  release: Gaia DR4 astrometry and epoch photometry; ZTF public light curves (through the SNAD viewer); hydrogen classes from Gaia DR3 low-resolution spectra (Vincent et al. 2024, through VizieR); spectral types from the Montreal White Dwarf Database; white dwarf masses of Gentile Fusillo et al. 2021
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). VizieR, CDS, Strasbourg. Montreal White Dwarf Database: Dufour et al. 2017.'
known_check:
  date: '2026-12-26'
  sources:
  - ADS abstracts and full text, and arXiv, for speeds of fast-spinning or periodic white dwarfs as a group
  - Texts of Moss et al. 2025, Jewett et al. 2024 and 2026, Oliveira da Rosa et al. 2024, Ould Rouis et al. 2026, Caliskan et al. 2026, Cheng et al. 2019 and 2020
  - Period tables of Oliveira da Rosa et al. 2024, Moss et al. 2025, Jewett et al. 2024, Hernandez et al. 2024, Bagnulo & Landstreet 2024, Steen et al. 2024, Lin et al. 2026, Xiang & Li 2026, Bustabad Alonso 2026 (Zenodo 25522074, 25522086 and 25558495), for periods of the stars used
  - Skydex entries and pull requests; Zenodo; GitHub repositories
  result: 'No comparison of the speeds of fast periodic white dwarfs, as a group, with matched quiet ones was found. Nearest: Moss et al. (2025, arXiv:2507.06102, section 4.5) note that only 4 of 15 magnetic white dwarfs above 0.9 solar masses with periods below 6 hours move faster than 50 km/s. Jewett et al. (2024, arXiv:2407.04827) find that most magnetic white dwarfs above 0.9 solar masses move like the others. Ould Rouis et al. (2026, arXiv:2602.02670) find their five fast rotators only among the slower stars of the "Q branch". Not checked: SIMBAD, which was offline.'
reported_to: not yet
---

## Plain-language summary
Some heavy white dwarfs change in brightness every few minutes or hours, probably because they spin fast. Perhaps each formed when two older ones merged; such a star would look young but move fast, as old stars do. The 52 stars here move about as fast as quiet white dwarfs of the same kind. Their speeds do not decide how many of them are merged pairs.

## Introduction
Moss et al. (2025) looked at 15 magnetic white dwarfs above 0.9 solar masses with periods below 6 hours, of which only 4 move faster than 50 km/s. They still call the 15 "extremely likely merger products" and conclude that speeds cannot pick out merged stars in such a sample. That holds star by star, but a group can be compared with matched quiet stars and with simulated merged pairs.

## Methods
- **Stars:** 52 white dwarfs with a period below 3 hours that Gaia DR4 and ZTF both show in our searches, or that others published (ten are in the table of Moss et al.). No period is new (`stars.csv`). The period is that of the strongest wave; the full turn can be longer (6.66 hours in WDJ0006+0755).
- **Comparison:** quiet white dwarfs (no repeating variation known) of the same mass, temperature and distance, and simulated merged pairs. The simulated speeds follow from age: 25 km/s at 1.5 billion years rising to 55 at about 7 (the "printed law", Cheng et al. 2019).
- **Control:** 16 warm carbon white dwarfs move faster than matched stars (47 against 25 km/s). Such stars can stay warm for billions of years longer than others (Cheng et al. 2019), so this only shows that the method sees old stars.

## Results
Ranked by speed among matched quiet stars, the 52 average 0.51 ± 0.04 (0.5 means no difference). The 42 with a hydrogen type average 0.57 ± 0.05 among quiet hydrogen stars, faster by 1.6 sigma. Largest share of merged pairs in a fit to all speeds and directions (end of the 95% range):

| Time from birth to merger | All 52 | 42 hydrogen stars | All, speed law fitted to ordinary white dwarfs | All, printed law 10% lower |
| --- | --- | --- | --- | --- |
| Cheng et al. (2020) | 0.29 | 0.36 | 0.35 | 0.54 |
| falling as 1/t, 0.1 to 10 billion years | 0.46 | 0.55 | 0.56 | 0.80 |
| the same, all within 3 billion years | 0.89 | 0.91 | 0.90 | 0.98 |

With speeds 20% lower the 0.29 becomes 0.91. With the flatter speed law of Caliskan et al. (2026, arXiv:2610.10675; thin-disc white dwarfs of all masses) it becomes 0.60; our ordinary heavy stars follow a steeper one. Matched quiet stars put through the same fit give a share of 0.06 to 0.27. A second analysis (own code, 61 stars, 42 shared) gives 0.47 instead of 0.29.

**Ruled out**

| Explanation | Why |
| --- | --- |
| All 52 are merged pairs (merger times of Cheng et al.) | simulated samples rank this low in at most 0.5% of runs, 4% for hydrogen stars only |
| Doubtful periods hide an excess | without the four doubtful ones (README) the rank is 0.50 and the 0.29 becomes 0.30 |
| Wrong masses for the ten stars without a hydrogen type | with masses for mixed atmospheres the 0.29 becomes 0.30 |

## Discussion
Not ruled out: early mergers, mergers inside a giant star, single stars born with about 3 to 5.5 solar masses, or the roughly 20% of merged pairs estimated among heavy white dwarfs (Cheng et al. 2020).

Limits:
- The planned sample (54 stars, 0.75 to 1.35 solar masses) looked slower than quiet stars, rank 0.40 ± 0.04; a fresh sample did not confirm that. The upper mass limit and the restriction to sure periods came later. Above 1.05 we cannot tell.
- Simulated samples made only of single stars rank lower (0.45 ± 0.04 with the printed law) and reach the observed 0.51 in 4% of runs (12% with the fitted law), so some of the 52 may well be merged pairs.
- Masses come from Gaia colours. Sixteen stars are lighter than the range of Cheng et al. (below 0.8).
- The speed ranks alone say less than the fit. With the merger times of Cheng et al. they allow up to 0.7 for all and 0.8 for hydrogen stars (fitted law: 0.8 and 0.9), and 0.3 to 0.4 matches them best; the fit prefers none. With the law 10% lower they do not exclude that all hydrogen stars are merged pairs, nor, with 1/t merger times, that all 52 are (5 to 15% of runs).
- In simulated samples the fit usually gives about 0.27 when there are no merged pairs and about 0.6 when their share is 0.3.

## Corrections
- 2026-12-27: Title, short description and claim now state only the measured comparison of speeds. Claim and summary no longer say that probably not all of the 52 are merged pairs, because that depends on when pairs merge and on the assumed speeds. The largest share of merged pairs is called not decided, because it runs from 0.3 to no limit at all, depending on the assumptions; the numbers stay in the results. The claim now says that the upper mass limit was set after the planned sample had been seen, and names Moss et al. (2025). The measurements are unchanged.
