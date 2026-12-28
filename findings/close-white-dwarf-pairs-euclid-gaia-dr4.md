---
id: close-white-dwarf-pairs-euclid-gaia-dr4
name: 'Close pairs of white dwarfs: 69 pairs and candidates split in Euclid pictures, 605 candidates in Gaia DR4'
short_description: 69 close white dwarf pairs and candidates split in Euclid pictures; 605 candidates picked from Gaia DR4
claim: "Euclid DR1 pictures split 69 white dwarf pairs and pair candidates, 0.14 to 0.59 arcsec apart. The 62 with a usable distance are 23 to 294 au apart as seen on the sky (median 80 au); the other 7 rest on colour and motion. Gaia DR4's main source table lists no second star for 32 of the 69, and a few of the faintest may be unrelated neighbours. Separately, cuts on brightness, distance, motion and colour in Gaia DR4's source table give 605 candidate pairs 0.15 to 0.65 arcsec apart, more than 15 degrees from the plane of the Milky Way; 24 pairs are in both lists. 450 of the 605 are not in ESA's DR4 table of resolved pairs, in El-Badry et al. (2021) or among SIMBAD's doubles. As a group the pairs behave as orbiting stars do: relative speed falls with separation. For most we found no spectrum, and about 10 red dwarf partners probably remain."
claim_type: 'candidate list: pairs measured in public pictures or selected in a public table'
kind: close pairs of white dwarfs (candidates where no spectrum exists)
uat:
- White dwarf stars
- Visual binary stars
- Surveys
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/close-white-dwarf-pairs-euclid-gaia-dr4/figure.webp
  figure_caption: "Top: six of the 69 pairs, north up, east left. Bottom left: relative speed against separation for pairs chosen in Gaia DR4 (four with no speed above the noise are not drawn). Bottom right: Euclid's place of the second star against Gaia's place of 2017, as it was and moved on by Gaia's relative motion; mas = 0.001 arcsec. Euclid pictures: ESA Euclid/Euclid Consortium/NASA/DR1-2026, CC BY-NC 3.0 IGO."
batch_count: 650
identifiers:
- Gaia DR4 4816850803659294464
- Gaia DR4 4726004170808899456
- Gaia DR4 4724415135987593984
- Gaia DR4 4790830208152037376
- Gaia DR4 2904907800738418432
- Gaia DR4 4735313490948718208
summary_rows:
- label: Split in Euclid pictures
  value: 69 pairs and candidates, 0.14-0.59 arcsec
  dim: 32 have no second star in Gaia DR4's main table; 9 are in ESA's resolved-pair table
- label: Selected in Gaia DR4
  value: 605 candidate pairs, 0.15-0.65 arcsec
  dim: after removing 46 with a red dwarf partner and 4 false or repeated ones; 450 in none of three lists
- label: Selected pairs that Euclid also sees as two
  value: 34 of 37 measured
  dim: 44 lie inside the Euclid DR1 tiles; 7 could not be or were not measured
- label: Speed against separation
  value: power -0.52 ± 0.05 (362 pairs)
  dim: "orbits: -0.5; the 265 pairs not flagged by Gaia: -0.58 ± 0.06; a second analysis: -0.57 ± 0.06 and -0.62 ± 0.07"
reproduce:
  command: 'cd findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/ && uv run --with numpy --with pandas python check_numbers.py'
  files:
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/README.md
    label: What each file is, definitions, controls, failed test, second analysis
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/euclid_pairs.csv
    label: The 69 pairs split in Euclid pictures
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/gaia_pairs.csv
    label: The 605 pairs selected in Gaia DR4, and the 50 taken out
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/check_numbers.py
    label: Recomputes the quoted numbers
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/queries.adql
    label: Gaia queries
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/select_pairs.py
    label: Selection rule (needs the query results)
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/orbit_sample.csv
    label: Pairs of the speed test
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/motion_test.csv
    label: Euclid place against Gaia place
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/image_angle_test.csv
    label: Direction of Gaia's stretched image against a moving and a still second star
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/chance_neighbours.py
    label: Expected number of unrelated neighbours among the Euclid pairs
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/known_pairs.csv
    label: Known pairs measured as a control
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/stamps.csv
    label: The six cut-outs in the figure
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/make_figure.py
    label: Draws the figure
  - path: findings/code/close-white-dwarf-pairs-euclid-gaia-dr4/second_analysis/PLAN.md
    label: Plan of the second analysis (scripts in the same folder)
  repo: null
  data_inputs: Euclid DR1 pictures, the Gaia DR4 source table and the white dwarf catalogue of Gentile Fusillo et al. 2021. Only six small cut-outs are attached.
credit:
  observed_by: ESA Euclid and the Euclid Consortium; ESA Gaia (DPAC)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. The second stars in the Gaia list are entries of Gaia's own DR4 source table. 29 of the 69 stars come from the white dwarf catalogue of Gentile Fusillo et al. (2021).
data:
  survey: Euclid; Gaia; Pan-STARRS; 2MASS; SDSS; DESI
  release: Euclid DR1 (VIS mosaics, single exposures, merged catalogue); Gaia DR4 source table; Pan-STARRS1; 2MASS; SDSS DR20 and DESI DR1 spectra
  usage_rules: 'Public data. This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026, https://doi.org/10.57780/esa-d079c51 (CC BY-NC 3.0 IGO). Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO), read through Gaia@AIP, Leibniz Institute for Astrophysics Potsdam. Pan-STARRS1: Chambers et al. 2016. 2MASS: Skrutskie et al. 2006. SDSS and SDSS-V (www.sdss.org). DESI DR1: DESI Collaboration et al. 2026, AJ 171, 285 (CC BY 4.0), read through SPARCL, NSF NOIRLab. White dwarf catalogue: Gentile Fusillo et al. 2021, MNRAS 508, 3877. SIMBAD and VizieR, CDS, Strasbourg. VSX, AAVSO: Watson et al. 2006. ZTF: Bellm et al. 2019, read through the SNAD mirror. Washington Double Star Catalog, U.S. Naval Observatory.'
known_check:
  date: '2026-12-26'
  sources:
  - "By Gaia number, every pair: ESA's Gaia DR4 tables nss_resolved_pair, nss_resolved_pair_supp (no match) and optical_pair, ADS full text, all Skydex entries and their files, Zenodo files of December 2026 on Gaia DR4 and white dwarfs"
  - "By position, every pair: El-Badry et al. 2021, Heyl 2024 (Zenodo 12803292; two of the pairs, both also in El-Badry et al.), Heintz et al. 2022, Farihi et al. 2005, Washington Double Star Catalog, VSX, coordinates of all Skydex entries"
  - "SIMBAD: a mirror, on 2026-12-24; SIMBAD was offline on 2026-12-26"
  - "By topic: arXiv, ADS, Zenodo, GitHub, Skydex pull requests"
  result: "Our own entry j1946-2708, posted the same day, lists 42 pairs this close out of ESA's table of resolved pairs. One of them, Gaia DR4 4816850803659294464, is among the 69, and 21 are among the 605 (numbers at the end). Apart from that we found no list of white dwarf pairs this close, from Euclid pictures or from Gaia DR4's source table. Single pairs were known. Of the 605, 148 are in ESA's table of resolved pairs (Dsilva et al. 2026, arXiv:2612.05719; as pairs, without a type), 11 in El-Badry et al. 2021 (six of them, with ages, in Heintz et al. 2022), and 11 are double or composite in SIMBAD. ESA's table of chance neighbours, optical_pair, holds two others, Gaia DR4 1356629746168028544 and 3164438380782589568; their two stars agree in parallax (1.6 and 1.4 sigma) and differ in motion by 0.9 and 3.1 mas per year, no more than an orbit allows, so we keep them as candidates. LSPM J2059+1334, in none of these, is published by Kilic et al. 2026 (arXiv:2612.07721). Tim Lantin noted Gaia DR4 836327993361167488 as a split or close double (Skydex gaia-dr4-ucac4-692-013003-b). VSX lists a star of three pairs (Gaia DR4 4940766863620990976, 659730654820390144 and 686640171118003968) as a cataclysmic variable, under its Gaia DR3 number, with a range of 1.6 to 1.9 mag. The bright end is close to the light of both stars together, so the range is probably an effect of blending in Gaia; ZTF, which covers the last two, stays within 0.6 mag of their median. At least 177 of the 605 were known as one white dwarf candidate (Gentile Fusillo et al. 2021). Of the 69, 9 are in ESA's table, 2QZ J234800.2-284857 is a double in SIMBAD, and WDJ094928.79+630245.76 is in Pérez-Couto et al. 2026 (arXiv:2611.36036) as an infrared-excess candidate with an ambiguous neighbour. VizieR was searched only in single catalogues, so more pairs may be known elsewhere. The 21 pairs shared with j1946-2708, by the number it gives first: Gaia DR4 2612787318084350336, 3686830094737135104, 2973397582623796992, 26113779117304960, 88155032680237440, 6631259944016104320, 4784697304091341184, 1021269731805320448, 2896635723787975296, 502654767276165760, 1587939436142648448, 6405737430413681792, 218147440575772288, 6424057424433721728, 6103322460907747328, 108959819902448640, 1343370151335463936, 5764051414963993856, 6364428091361853440, 6519688307257795840 and 6460149099772545664. It calls 1343370151335463936, 6405737430413681792, 6519688307257795840 and 4816850803659294464 doubtful."
reported_to: not yet
---

## Plain-language summary
White dwarfs are the small, hot remains of stars like the Sun. Some travel in pairs so tight that they look like one star from the ground. Euclid's sharp pictures split 69 such pairs, some of them still candidates. Gaia's newest catalogue lists hundreds more, mostly without marking them as pairs.

## Results
**Euclid.** We fitted one and two star images to white-dwarf-like stars, and kept only pairs whose joint colour out to 1.8 microns is that of white dwarfs. A second fitting code, run on 46 pairs, gives the same separation within 0.03 arcsec for 45; the other one was dropped. Gaia DR4's main table has no second star for 32 of the 69. Its table gaia_source_environment has one for Gaia DR4 4790830208152037376, at the place Euclid shows.

**Gaia.** The two stars of each of the 605 pairs agree in distance and move together closely enough to be bound, within the errors. Each is as faint as a white dwarf, and their joint light has the colour of two; for 239 second stars Gaia gives no colour. Our entry [j1946-2708](https://skydex.org/j1946-2708) already lists 21 of these pairs and one of the 69, and calls four of them doubtful. 44 pairs lie inside Euclid's DR1 tiles. We measured 37, and 34 show the second star at Gaia's place.

**Orbits.** In 362 well-measured pairs (343 are on the list), chosen without a cut on relative speed, speed falls with separation to the power -0.52 ± 0.05, or -0.58 ± 0.06 for the 265 that Gaia does not flag as unreliable; orbits require -0.5. In 29 of the 37 Euclid pairs that have a second star in Gaia's main table, Euclid sees it nearer to the place predicted by Gaia's relative motion than to its place of 2017.

## Ruled out

| Other explanation | Why not |
|---|---|
| Chance neighbours (Gaia list) | With one star's motion turned by 90, 180 or 270 degrees, 3 to 9 pairs pass instead of 1,373 (before the colour cut) |
| Flaws in the pictures | 50 of 51 pairs repeat in single exposures; the other 18 have a second Gaia star at the same place |
| Quasars | All 69 move, by more than 10 times the error |

## Limits
- **32 Euclid pairs rest on less.** Gaia's main table has no second star there, so its distance is unknown. The direction of Gaia's stretched image of about 2017 fits a second star that moves along, not one that stands still, in 9 of the 9 pairs we could test, or in 13 of 14 without a limit on the strength of the stretch that we set after looking. For 22 of the 32 we have no good evidence that the two stars belong together, only colour and rarity. We expect one to six unrelated neighbours among the 69, most of them under a fifth as bright as the star; 12 of the 32 are that faint.
- **Red partners.** 46 were found and removed. 204 of the 605 lack the Pan-STARRS test; by its rate about 10 red dwarfs remain among them.
- **Spectra.** SDSS or DESI has a usable one for 121 of the 605, of both stars together: 119 show no bands of a red dwarf, two are doubtful. Take a single row as a candidate, not as proven.
- **Gaia's errors.** ESA warns that they are underestimated for many second stars. In 52 of the 605 pairs the two parallaxes (distances) differ by 3 to 4 times the quoted error; chance alone would give about two. 294 pairs contain a flagged star; for flagged pairs the speed trend is weak (-0.29 ± 0.11). We give no masses.
- **False Gaia entries.** 13 of the 605 have a third Gaia source close by, probably false in most cases. Their separations may be wrong; they are marked.
- **A failed test.** Our first fitting rule recovered 34 of 51 known pairs; we had asked for 80%. The widened rule recovers 47, including 21 of 23 not read before the change.
- The colour cut was tuned on Euclid pairs from the same list. Neither list is complete.

## Corrections
- 2026-12-27: The title now says, as the claim did, that some of the 69 are candidates. The measurements are unchanged.
