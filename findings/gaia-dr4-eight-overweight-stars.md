---
id: gaia-dr4-eight-overweight-stars
name: 'Eight close double stars where one star pulls harder than a normal star of its brightness would'
short_description: Eight stars within 131 parsecs each pull harder than one normal star as bright as the whole pair; one is a known double
claim: 'In eight close pairs within 131 parsecs (stars 12 to 32 au apart as seen on the sky), the path of one star curves more in Gaia DR4 than a single normal star beside it could cause, even if that star gave all the visible light of the pair. The excess is 3.5 to 6.4 sigma in visible light and 2.6 to 4.1 sigma in infrared light. Two ordinary stars in its place are enough within 2.5 sigma in all eight; no dark companion is shown. One of the eight, HD 29125 A, was already known as two stars: Jenkins et al. (2011) saw two sets of lines in its spectrum, which we learned only after weighing it. Inside the other seven we found no extra body listed. The same rule also picked six known close pairs and one outlier that Babusiaux et al. (2026) had published. CD-27 1462 and HD 30289 have a known third star farther out. Gaia DR4 itself lists these pulls and the masses they imply; only for CD-27 1462 did we find somebody who had set them against the light.'
claim_type: 'measurement: least masses in close pairs against their light'
kind: close pairs with one star too heavy for its light
uat:
- Trinary stars
- Astrometric binary stars
- Stellar masses
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-dr4-eight-overweight-stars/figure.webp
  figure_caption: 'Top: the least mass that explains the pull of each star (blue), against one normal star giving all the light of the pair (grey bars) and two equal normal stars sharing the visible light of this star alone (black ticks; pale where that light is uncertain). Open circles: stars already in the literature. Bottom: the shift of each star of BD+70 720 toward the other, from Gaia single visits averaged over about five months. The heavier star bends less.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- CD-27 1462
- HD 29125
- BD+70 720
- HD 30289
- TYC 7218-732-1
- PM J18496+2731
- Gaia DR4 4890157064949852672
- Gaia DR4 3178300370550313600
- Gaia DR4 113302684673481216
- Gaia DR4 1685886440206635136
- Gaia DR4 3174658066485610496
- Gaia DR4 3467652317283143808
- Gaia DR4 4538286917125625216
- Gaia DR4 1288443395137652864
summary_rows:
- label: Stars that pull harder than one normal star
  value: 7, plus 8 already in the literature
  dim: more than 3 sigma above one star with all the visible light
- label: Least masses
  value: 0.71 to 1.70 Suns
  dim: one normal star would have 0.51 to 1.26 (visible to infrared light)
- label: Older positions
  value: at least 2.2, and 2.3 to 3.0 Suns in total
  dim: HD 29125 (2007 to 2024) and BD+70 720 (1905 to 2014); two normal stars have 1.6 and 1.9; errors of the old positions are our estimates
reproduce:
  command: 'cd findings/code/gaia-dr4-eight-overweight-stars/ && uv run --with numpy python weigh.py && uv run --with numpy python old_positions.py'
  files:
  - path: findings/code/gaia-dr4-eight-overweight-stars/README.md
    label: What each file is, how the stars were chosen, what to watch out for
  - path: findings/code/gaia-dr4-eight-overweight-stars/weigh.py
    label: Weighs both stars of each pair from Gaia's single visits (under a minute)
  - path: findings/code/gaia-dr4-eight-overweight-stars/old_positions.py
    label: Total mass of two pairs from older positions
  - path: findings/code/gaia-dr4-eight-overweight-stars/make_figure.py
    label: Draws the figure
  - path: findings/code/gaia-dr4-eight-overweight-stars/get_visits.py
    label: How the table of visits was made
  - path: findings/code/gaia-dr4-eight-overweight-stars/pairs.csv
    label: The 15 pairs with their brightness
  - path: findings/code/gaia-dr4-eight-overweight-stars/visits.csv
    label: Gaia positions, one line per visit and star
  - path: findings/code/gaia-dr4-eight-overweight-stars/dwarf_table.csv
    label: Brightness and mass of normal dwarfs (Pecaut & Mamajek 2013, version of 2022)
  - path: findings/code/gaia-dr4-eight-overweight-stars/results.csv
    label: The masses, limits and visit counts quoted
  - path: findings/code/gaia-dr4-eight-overweight-stars/gaia_pair_table.csv
    label: What Gaia DR4's own table of pairs says about the eight
  repo: null
  data_inputs: Gaia DR4 single-visit positions (golden sample) and magnitudes; 2MASS magnitudes; positions from double star catalogues, typed into the script.
credit:
  observed_by: ESA Gaia (DPAC); 2MASS; Hipparcos; speckle observers listed in the double star catalogues; ESO FEROS (programme 082.C-0446(A), Jenkins et al. 2011)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The accelerations of both stars, with a total mass and a mass share for each pair, were first published by the Gaia team in the DR4 table of resolved pairs (Dsilva et al. 2026, arXiv:2612.05719). Its table of orbits (Babusiaux et al. 2026, arXiv:2612.03650) already gives CD-27 1462 B 1.01 Suns and its brighter partner 0.68, a ratio of 1.480 ± 0.010, with the flag MROnly (only the ratio is to be trusted). Comparing pull with light to find hidden companions is a standard method; Babusiaux et al. already use it on Gaia DR4 pairs and call the fainter star of GJ 3697 too massive to be a single star. HD 29125 A (HIP 21329) was found to be a double-lined binary by Jenkins et al. (2011, A&A 531, A8, Table 1).'
data:
  survey: Gaia DR4; 2MASS; Hipparcos; WDS and related double star catalogues
  release: Gaia DR4 resolved pairs, golden-sample epoch astrometry and magnitudes; 2MASS point source catalogue; Fourth Interferometric Catalog; Sixth Orbit Catalog; Washington Double Star Catalog of 2026-12-10; Multiple Star Catalog of June 2026; Tokovinin et al. 2020
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). 2MASS: Skrutskie et al. 2006, University of Massachusetts and IPAC/Caltech, funded by NASA and NSF. Hipparcos: ESA 1997. This research has made use of the Washington Double Star Catalog maintained at the U.S. Naval Observatory, and of SIMBAD and VizieR, CDS, Strasbourg. Multiple Star Catalog: Tokovinin 2018; Merle & Tokovinin 2026. Dwarf masses: Pecaut & Mamajek 2013, table version 2022.04.16. Based on data obtained from the ESO Science Archive Facility, programme 082.C-0446(A) (CC BY 4.0).'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex, all entries and attached tables (copy of 26 December, 2,701 entries) by name, Gaia number and position; pull requests up to 3952 by title and Gaia number
  - ADS full text by star name, HIP and WDS number and Gaia number of both stars; arXiv by topic
  - Zenodo tables of December 2026 (our index, not complete, plus lists of triple stars posted up to 26 December) and GitHub code, by Gaia number; a web search by name
  - VizieR (Harvard mirror), 8 arcseconds around each pair, in 2MASS, WDS, VSX, Hipparcos, Tycho-2, SB9 and the Multiple Star Catalog of 2018
  - SIMBAD on 23 December; it was offline on 26 December
  - VizieR, a search over all its tables within 4 arcseconds of CD-27 1462, HD 29125, BD+70 720, HD 30289, TYC 7218-732-1 and PM J18496+2731; Jenkins et al. 2011 (arXiv:1103.0584); one FEROS spectrum of HD 29125 from the ESO archive
  - SB9 (spectroscopic binaries), the Sixth Orbit Catalog, and the Multiple Star Catalog of June 2026 (6,080 systems, Merle & Tokovinin 2026, arXiv:2612.15874)
  - Gaia DR4 tables of pairs, orbits and masses, and the list of close pairs in Gaia images by Marquart (2026, arXiv:2612.32202)
  - Texts of arXiv:2612.05719, 2612.03650, 2612.17811 and nine papers on speckle measures and orbits by Tokovinin (2018 to 2026)
  result: 'HD 29125 A is a known double-lined binary (Jenkins et al. 2011, Table 1, as HIP 21329). None of these sources lists an extra body inside the other seven heavy stars. Known stars farther out: CD-27 1462 C (105 arcseconds; WDS and the Multiple Star Catalog) and HD 30289 B (1.7 arcseconds; same sources). Already published: the masses of CD-27 1462 (Babusiaux et al. 2026, see credit), and in github.com/BroadbandBug/astronomy a calibration table that gives this pair 1.71 Suns from its orbit against 1.16 from its light, 1.48 times more, without comment; in the Gaia DR4 table of masses 1.33 Suns for Gaia DR4 113302684673481216 against 0.66 for its brighter partner; a visual orbit of HD 29125 (Sixth Orbit Catalog, code Tok2024e), which with the Gaia distance implies 2.4 Suns; an old orbit of BD+70 720 (Baize 1959), which implies only 1.7. BD+70 720 is an X-ray source whose light varies every 4.02 days (Kiraga & Stepien 2013; listed in VSX); the bright star of HD 30289 shows calcium emission (Angelo et al. 2024). Russell (2026, Zenodo 25082098) ties impossible masses in the Gaia table to blended images. Not checked: most of the papers that SIMBAD ties to these stars.'
reported_to: not yet
---

## Plain-language summary
When two stars circle each other, each bends the other's path; the heavier the star, the sharper the bend it causes. In eight close pairs one star pulls harder than a single normal star could, even if it gave all the visible light of the pair. For one of the eight, HD 29125, an older spectrum had already shown why: it is two stars. Hidden second bodies would also explain the other seven, but that is not shown.

## Methods
We compared pull and light for 1,563 pairs within 250 parsecs in Gaia DR4's table of resolved pairs, then measured the odd ones again from single visits. A star passes if its least mass is more than 3 sigma above one normal (main-sequence) star with all the pair's visible light, and its partner is not too heavy. A second, separate program, working from the same Gaia visits, gave the same eight masses within 0.07 Suns.

To see how often chance does this, we turned the bends in Gaia's table by 90, 180 and 270 degrees, before the fits to single visits. Then 0, 0 and 3 stars pass a strict cut that 21 real ones pass (0, 2 and 4 if we add the pairs that Gaia's team had already set apart). The cut leaves out pairs wider than 60 au. We set that limit after seeing that false bends are common there: without it, 21, 0 and 24 pass against 29 real ones.

## Results
Fifteen stars pass. Six are known close pairs (listed in SB9). HD 29125 A is a known double too: Jenkins et al. (2011, as HIP 21329) saw two sets of lines in its spectrum, which we learned only after weighing it. In their public spectrum the sets stand 12 km/s apart, and the second is far too strong to come from the faint partner. RX J1216.2+5053 Aa is an outlier published by Babusiaux et al. (2026), still unexplained. For the other seven we found no extra body listed. Here they are with HD 29125 A, masses in Suns:

| Star | Parsecs | Least mass | Gaia's table | One normal star | Two equal ones |
| --- | --- | --- | --- | --- | --- |
| CD-27 1462 B† | 36 | 1.05±0.08 | 1.00 | 0.69–0.80 | 0.91 |
| HD 29125 A† (known double) | 60 | 1.63±0.16 | 1.73 | 1.02–1.14 | 1.81 |
| Gaia DR4 113302684673481216† | 76 | 0.71±0.03 | 0.74 | 0.51–0.56 | (0.74) |
| BD+70 720, one star | 82 | 1.70±0.06 | 2.03 | 1.08–1.26 | 1.69 |
| HD 30289 Ab† | 85 | 1.21±0.03 | 1.27 | 0.95–0.99 | 1.15 |
| TYC 7218-732-1 | 97 | 1.34±0.08 | 1.47 | 0.78–0.94 | 1.33 |
| PM J18496+2731 | 110 | 1.28±0.06 | 1.33 | 0.81–0.97 | (1.42) |
| Gaia DR4 1288443395137652864 | 131 | 1.07±0.12 | 1.24 | 0.57–0.68 | 0.81 |

"Gaia's table": published total mass times mass share. "One normal star" gives all the light of the pair, visible to infrared. "Two equal ones" share the visible light of the heavy star alone (brackets: uncertain). Masses from light scatter by about 7%. † At most 3 sigma above one normal star in infrared light.

Older positions, used with Gaia's place and motion but not the bends, need at least 2.2 Suns in total for HD 29125 (2007 to 2024) and 2.3 to 3.0 for BD+70 720 (1905 to 2014); two normal stars have 1.6 and 1.9. The errors of the old positions are our estimates.

**Ruled out or disfavoured**

| Explanation | Why |
| --- | --- |
| One normal star | too light by 3.5 to 6.4 sigma (visible), 3.1 to 4.1 (infrared); only disfavoured for the four marked †, 2.6 to 3.0 in infrared |
| Light spilling over from the partner | fits with terms for it still give too much mass |
| An extra body beside the partner instead | it could bend the partner's path in any direction, but in all eight the bend points at the heavy star within 7 degrees (errors 2 to 19). The pairs were picked for facing bends, but a rough count finds 72 such pairs where chance gives about 1 (README) |
| Wrong distance | the partner would be too heavy as well |

## Limits
- Why the other seven are so heavy is open: a second ordinary star or a white dwarf beside them could do it, and we have no spectrum that settles any case. For most of the eight, two ordinary stars are enough only if the pair lies nearly flat against the sky.
- Gaia DR4 1288443395137652864 is the weakest: other fits give 0.94 to 1.17, and 0.94 is only 2 sigma above one star in infrared light.
- HD 29125 A rests on 42 visits of its faint partner (the others have 67 or more). With the second program's larger error, 0.21, its excess is about 3 sigma in visible light and 2.5 in infrared. The older positions and the double lines support it.
- Six of the other seven rest on Gaia alone; only BD+70 720 has a check from other telescopes.
- Our first searches missed the paper on HD 29125 A. Most papers on these stars are still unread, so another of the seven may be a known double too.
- Gaia DR4 lists a weak 7.39-day orbit (4.2 sigma) for the brighter star of CD-27 1462; we do not see it.
- Parts of the rule were set after seeing data, so this is no census.

## Corrections
- 2026-12-27: The title, short description and claim now state only what was measured; that the heavy stars are two bodies is left open, except for HD 29125 A. The test for chance, until now only in the README, is on the page. The measurements are unchanged.
