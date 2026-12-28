---
id: white-dwarf-slow-waves-cooling-age
name: 'White dwarfs of 0.50 to 0.95 Suns: slow light waves in 1.6% of those that cooled for 1.1 to 2.5 billion years, in 0.1% of younger ones'
short_description: 'Slow light waves: in 1.6% of hydrogen white dwarfs that cooled for 1.12-2.5 billion years, in 0.1% of younger ones'
claim: 'Among 37,977 hydrogen white dwarfs of 0.50 to 0.95 solar masses, a steady brightness wave of 72 minutes to 6.7 days, seen by both Gaia DR4 and ZTF, is found in 101 of 6,251 stars that have cooled for 1.12 to 2.5 billion years (1.62%), in 14 of 13,643 at 0.3 to 1.12 billion years (0.10%) and in 4 of 4,053 above 3 billion years (0.10%). At equal mass and brightness the first share is 20 times the second (95% range 11 to 34). A blind recount of the brighter stars gives 17 times, and Gaia alone gives 12 times on 16,195 other stars in the southern sky. The rise comes at nearly the same cooling age, 1.1 to 1.2 billion years, in three mass groups, while models let the core begin to freeze later in lighter stars. The cause is open.'
claim_type: population measurement
kind: share of white dwarfs with slow light waves against cooling age
uat:
- White dwarf stars
- Periodic variable stars
- Stellar evolution
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/white-dwarf-slow-waves-cooling-age/figure.webp
  figure_caption: 'Share of hydrogen white dwarfs with a slow light wave against cooling age. Top: three searches. They reach different depths, so compare the shapes, not the heights. Bottom: the first search by mass; grey is the range of ages at which model cores of these masses begin to freeze.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- 54,172 stars by Gaia DR4 number in the attached tables; the 215 with a wave in any search are in waves.csv
summary_rows:
- label: Cooled for 1.12 to 2.5 billion years
  value: 101 of 6,251 stars with a wave (1.62%)
- label: 0.3 to 1.12 billion years
  value: 14 of 13,643 (0.10%)
- label: Over 3 billion years
  value: 4 of 4,053 (0.10%)
- label: Rise at equal mass and brightness
  value: 20, 17 and 12 times in three searches
  dim: Gaia and ZTF; blind recount; Gaia alone on other stars
reproduce:
  command: uv run --with numpy,pandas,scipy python findings/code/white-dwarf-slow-waves-cooling-age/check.py
  files:
  - path: findings/code/white-dwarf-slow-waves-cooling-age/README.md
    label: How the three searches work and what each column means
  - path: findings/code/white-dwarf-slow-waves-cooling-age/check.py
    label: Works out every number of this page from the tables (one to three minutes)
  - path: findings/code/white-dwarf-slow-waves-cooling-age/waves.csv
    label: The 215 stars with a wave in any search (not a list of new periods)
  - path: findings/code/white-dwarf-slow-waves-cooling-age/north_1.csv
    label: Every northern star searched, part 1 of 6
  - path: findings/code/white-dwarf-slow-waves-cooling-age/north_2.csv
    label: Every northern star searched, part 2 of 6
  - path: findings/code/white-dwarf-slow-waves-cooling-age/north_3.csv
    label: Every northern star searched, part 3 of 6
  - path: findings/code/white-dwarf-slow-waves-cooling-age/north_4.csv
    label: Every northern star searched, part 4 of 6
  - path: findings/code/white-dwarf-slow-waves-cooling-age/north_5.csv
    label: Every northern star searched, part 5 of 6
  - path: findings/code/white-dwarf-slow-waves-cooling-age/north_6.csv
    label: Every northern star searched, part 6 of 6
  - path: findings/code/white-dwarf-slow-waves-cooling-age/south_1.csv
    label: Every southern star searched, part 1 of 2
  - path: findings/code/white-dwarf-slow-waves-cooling-age/south_2.csv
    label: Every southern star searched, part 2 of 2
  - path: findings/code/white-dwarf-slow-waves-cooling-age/desi.csv
    label: The stars with temperature and mass from DESI spectra
  - path: findings/code/white-dwarf-slow-waves-cooling-age/tess.csv
    label: The comparison with published TESS periods
  - path: findings/code/white-dwarf-slow-waves-cooling-age/freezing.csv
    label: When model cores begin to freeze, by mass
  - path: findings/code/white-dwarf-slow-waves-cooling-age/make_figure.py
    label: Draws the figure
  data_inputs: Gaia DR4 epoch photometry; ZTF light curves through the SNAD viewer. The tables hold the search results, not the light curves.
credit:
  observed_by: ESA Gaia (DPAC); ZTF; DESI; TESS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Counts against cooling age: Haden Wasserbaech, working with Claude AI agents. Before us: Gänsicke et al. (2020) saw that three magnetic white dwarfs with glowing hydrogen crowd in cooling age and proposed that the glow switches on at about 1.5 billion years and off again; Walters et al. (2021) and Manser et al. (2023) confirmed the crowding with more stars, and Elms et al. (2023) and Steen et al. (2024) found variable white dwarfs there. Reding, Hermes & Clemens (2018) studied spotted white dwarfs in Kepler data by temperature. White dwarf list, temperatures and masses: Gentile Fusillo et al. (2021); hydrogen class: Vincent et al. (2024); cooling tables: Bédard et al. (2020).'
data:
  survey: Gaia DR4; ZTF; DESI; TESS
  release: Gaia DR4 epoch photometry; ZTF public light curves (through the SNAD viewer); DESI DR1 white dwarf catalogue (Swan et al. 2026, arXiv:2609.04314); TESS periods of Oliveira da Rosa et al. (2024, arXiv:2407.05214)
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). DESI DR1. TESS: NASA, through the published list only.'
known_check:
  date: '2026-12-27'
  sources:
  - 'ADS (17 searches, with the papers that cite Steen et al. 2024 and Elms et al. 2023) and arXiv (6 searches)'
  - 'Texts of Maoz et al. 2015 (arXiv:1409.5129), Hermes et al. 2017 (arXiv:1703.02048), Gänsicke et al. 2020 (arXiv:2009.11925), Walters et al. 2021 (arXiv:2103.01993), Bagnulo & Landstreet 2022 (arXiv:2208.02655), Manser et al. 2023 (arXiv:2302.01335), Elms et al. 2023 (arXiv:2307.09186) and 2026 (arXiv:2603.12048), Steen et al. 2024 (arXiv:2404.02201), Oliveira da Rosa et al. 2024 (arXiv:2407.05214), Moss et al. 2025 (arXiv:2507.06102) and 2026 (arXiv:2609.31565), Jestin et al. 2026 (arXiv:2509.15133); of Reding et al. 2018 (doi:10.26153/tsw/967) only the summary'
  - Zenodo records that mention Gaia DR4 (10 searches of a local index, up to 2026-12-26); SCI archive (17 records that mention white dwarfs); GitHub (4 searches)
  - Skydex entries and pull requests; AAVSO VSX for each star with a wave
  result: 'We found no earlier count of slow light waves against cooling age. That magnetic white dwarfs with glowing hydrogen sit at cooling ages above about 1 billion years was known (see Earlier work). At least 28 of the 149 waves of the first search belong to stars already listed as variable in VSX or by Oliveira da Rosa et al. (2024); no wave is claimed as new here.'
reported_to: not yet
---

## Plain-language summary
White dwarfs are burnt-out stars that only cool. Most shine steadily; a few brighten and fade every few hours or days, often because a spotted star turns. Such waves are rare in young ones, over ten times more common after about 1.1 billion years of cooling, and rare again in the coolest.

## Earlier work
Gänsicke et al. (2020) saw that the three magnetic white dwarfs with glowing hydrogen known then had cooled for 1.1 to 1.9 billion years. They argued that something switches the glow on at about 1.5 billion years, for 0.5 to 1 billion years. Walters et al. (2021) noted how alike these stars are. Manser et al. (2023), with over 20, put the start above about 1 billion years; they are about 1 in 100 there, and only ten lay where cores are freezing. Elms et al. (2023) called the place a "variability strip" and found that at least two of 28 had not begun to freeze. Hermes et al. (2017) noted that most strongly magnetic white dwarfs known to vary over hours to days are cooler than 10,000 K. Reding, Hermes & Clemens (2018) looked at spotted white dwarfs in Kepler data by temperature and found them among hot stars too; we could read only the summary, so the paper may already hold a count by temperature. Of 17 new likely spotted white dwarfs of Steen et al. (2024), 12 have 6,500 to 10,000 K. We add a count of slow waves among hydrogen white dwarfs by cooling age and mass.

## Results
Stars with a steady wave of 72 minutes to 6.7 days, by cooling age (billion years):

| Search | 0.3–1.12 | 1.12–2.5 | 2.5–3 | over 3 | Rise* |
| --- | --- | --- | --- | --- | --- |
| Gaia and ZTF, north | 14 of 13,643 (0.10%) | 101 of 6,251 (1.62%) | 12 of 1,286 (0.93%) | 4 of 4,053 (0.10%) | 20 (11–34) |
| Blind recount, same sky, brighter than G 19 | 18 of 9,372 (0.19%) | 88 of 2,940 (2.99%) | 9 of 508 (1.8%) | 9 of 1,234 (0.73%) | 17 (10–30) |
| Gaia alone, south (other stars) | 6 of 5,693 (0.11%) | 17 of 2,631 (0.65%) | 1 of 568 (0.2%) | 0 of 1,785 | 12 (4–38) |

*Share at 1.12–2.5 over share at 0.3–1.12, at equal mass and brightness, with 95% range. Gaia is a space telescope, ZTF a survey telescope in California; G is Gaia's brightness scale (larger is fainter). A second AI agent, with its own code and without sight of the first result, made the blind recount from the same light curves; only the southern row shows other stars. Pulsations take minutes and lie outside the search.

The rise comes at nearly the same cooling age at each mass. Freezing cores have been proposed as a source of magnetic fields in white dwarfs (Isern et al. 2017; Schreiber et al. 2021). If the rise came with freezing, it would come later in lighter stars:

| Mass (Suns) | Rise, first search / recount | Model core begins to freeze | Surface at 1.1 billion years |
| --- | --- | --- | --- |
| 0.50–0.65 | 1.08 / 1.12 | 2.3–3.5 | 7,400–8,500 K |
| 0.65–0.80 | 1.10 / 1.20 | 1.5–2.3 | 8,500–9,700 K |
| 0.80–0.95 | 1.14 / 1.14 | 1.0–1.5 | 9,700–11,300 K |

In the heaviest group freezing begins at about the age of the rise; only the two lighter groups tell them apart.

Past 1.12 billion years, 116 of 6,966 stars above 6,400 K have a wave, but 1 of 4,624 cooler ones (recount: 101 of 3,161 and 5 of 1,521).

## Ruled out
| Doubt | Check |
| --- | --- |
| Age limits chosen to fit | Read off a third of the stars, then fixed; the other 25,416 give 22 times (9–53) |
| Chance | At random frequencies 5 of 2,391 candidates pass, so about 5 of the 149 waves. The recount is looser: about 14 of its 145, half of them among its 18 younger stars, so its rise is more likely too low than too high |
| Freezing starts the waves | One age fits far better, by 115 in ln L (a score of how well a model fits; 5 is already strong). In 40 invented samples where freezing did it (with mass errors), one age won by 19 at most |
| Wrong temperatures | With temperatures and masses from DESI: 31 of 1,651 against 5 of 3,665 |
| Our own searches | Published TESS periods (Oliveira da Rosa et al. 2024): 22 of 446 against 5 of 1,501 |

## Limits
- The smallest wave we find is 0.24% in stars brighter than G 17 and 1.65% in stars fainter than G 19; the shares are not corrected for missed ones.
- Age and core temperature (about 6.5 million K) fit equally well. One surface temperature fits worse, by 11 to 32 in ln L in the three searches; the southern stars alone cannot tell.
- The fall above 3 billion years was written down as a test and held in the stars searched later (44 of 4,497 at 1.12–2.5 against 2 of 3,021). Its place near 6,300 to 6,800 K was noticed afterwards, not tested. Masses and ages come from one set of models.
- The cause is open. Magnetic fields also become more common with age (Bagnulo & Landstreet 2022; Moss et al. 2026). Some waves come from close pairs; without the known pairs EF Eri and CP Tuc the rise is slightly larger.
