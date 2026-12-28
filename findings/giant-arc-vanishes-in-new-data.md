---
id: giant-arc-vanishes-in-new-data
name: The Giant Arc vanishes in new data
short_description: The extra matter claimed for a 3.3-billion-light-year arc is absent from new quasar light, galaxy maps and gravity
claim: >-
  Quasars that were not searched for the Giant Arc show 73 gas clouds in its volume where 75 are expected (about 174 if
  the claim held). Our own search of DESI's public spectra gives 68 for 66, and DESI's red galaxies there are 4.5 ± 7.8%
  above average against a claimed 130%. Weighed by the
  bending of the cosmic microwave background, six claimed giants together hold 11 ± 8% of the extra matter that their
  clouds and quasars suggest. The Giant Ring, announced in December 2026, is missing too: clouds that its authors never
  used number 74 where 83 are expected and 107 if it were real.
claim_type: null-result
kind: large-scale structure, tests of the cosmological principle
uat:
  - Large-scale structure of the universe
  - Quasar absorption line spectroscopy
  - Cosmic microwave background radiation
  - Cosmological principle
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"
viewer: figure
images:
  cutouts:
    - src: findings/assets/giant-arc-vanishes-in-new-data/reported.webp
      label: "As reported in 2022: 55 gas clouds in a chain (N up, E left)"
    - src: findings/assets/giant-arc-vanishes-in-new-data/if_real_simulated.webp
      label: "Simulation: what new quasars would show if the arc were real"
    - src: findings/assets/giant-arc-vanishes-in-new-data/new_light.webp
      label: "What new quasars do show: 73 clouds, 75 expected"
    - src: findings/assets/giant-arc-vanishes-in-new-data/own_search.webp
      label: "Our own search of DESI's public spectra: 68 clouds, 66 expected"
    - src: findings/assets/giant-arc-vanishes-in-new-data/desi_galaxies.webp
      label: "DESI's red galaxies in the same slice, arc volume outlined"
    - src: findings/assets/giant-arc-vanishes-in-new-data/ring_reported.webp
      label: "The Giant Ring as reported in December 2026: 94 gas clouds"
    - src: findings/assets/giant-arc-vanishes-in-new-data/ring_new_light.webp
      label: "The same ring in clouds its authors never used: 74, with 83 expected and 107 if real"
    - src: findings/assets/giant-arc-vanishes-in-new-data/mass_if_real_simulated.webp
      label: "Simulation: 140 giants stacked, with the extra mass their first light suggests"
    - src: findings/assets/giant-arc-vanishes-in-new-data/mass_observed.webp
      label: "The same 140 stacked in Planck's map of all matter, same colours"
  crosshair: false
  survey: auto
  fov_arcsec: 75600
  scale_label: "bar: 1 billion light-years"
  figure: findings/assets/giant-arc-vanishes-in-new-data/figure.svg
  figure_caption: "Left: six giants, claimed and measured. Right: 140 groups found by the arc's recipe fall close to average in new light."
coords:
  ra_deg: 213.681
  dec_deg: 39.381
  epoch_mjd: null
identifiers:
  - Giant Arc
  - Big Ring
  - Giant Ring
  - Huge Large Quasar Group (U1.27)
  - Clowes-Campusano LQG (U1.28)
summary_rows:
  - label: arc, gas in new light
    value: 73 clouds, expected 75
    dim: "about 174 if the claim held"
  - label: arc, our own search
    value: 68 clouds, expected 66
    dim: "public DESI spectra; about 130 if the claim held"
  - label: arc, DESI red galaxies
    value: "+4.5 ± 7.8%"
    dim: "claimed +130 ± 30%"
  - label: arc, gravity
    value: "+39 ± 23%"
    dim: "extra matter; claimed +130%"
  - label: six giants, gravity
    value: "11 ± 8%"
    dim: "of the extra matter their clouds and quasars suggest"
  - label: 140 groups, same recipe
    value: "+67%, then +4%"
    dim: "original light, then new light (± 1.5%)"
  - label: Big Ring, SDSS galaxies
    value: "+4 ± 10%"
    dim: "claimed +75%"
  - label: planted arcs found
    value: "> 99.9%"
    dim: "at the claimed strength, in gas and in galaxies"
  - label: Giant Ring, unused clouds
    value: 74 clouds, expected 83
    dim: "about 107 if the claim held"
  - label: control, known dense regions
    value: 22 sigma
    dim: "1,237 clouds where 662 are expected"
  - label: undecided
    value: Big Ring in gas
    dim: "28 unused clouds, 23 expected, 36 if real; also gravity at the Giant Ring"
viewer_data: {}
reproduce:
  command: python3 findings/code/giant-arc-vanishes-in-new-data/quoted_numbers.py
  files:
    - path: findings/code/giant-arc-vanishes-in-new-data/quoted_numbers.py
      label: Prints every number of this entry from the tables
    - path: findings/code/giant-arc-vanishes-in-new-data/README.md
      label: What each file does, rules set in advance, mistakes found, loose ends
    - path: findings/code/giant-arc-vanishes-in-new-data/plan_1.md
      label: Plan for the Giant Arc
    - path: findings/code/giant-arc-vanishes-in-new-data/plan_2.md
      label: Plan for the quasar groups and the control
    - path: findings/code/giant-arc-vanishes-in-new-data/plan_3.md
      label: Plan for the Giant Ring in DESI's galaxies
    - path: findings/code/giant-arc-vanishes-in-new-data/plan_4.md
      label: Plan for the weighing and for SDSS galaxies
    - path: findings/code/giant-arc-vanishes-in-new-data/plan_5.md
      label: Plan for the second round
    - path: findings/code/giant-arc-vanishes-in-new-data/plan_6.md
      label: Plan for the third round
    - path: findings/code/giant-arc-vanishes-in-new-data/run_all.sh
      label: Everything from the public catalogues to the pictures
    - path: findings/code/giant-arc-vanishes-in-new-data/lib.py
      label: Volumes, expected numbers, galaxy counts
    - path: findings/code/giant-arc-vanishes-in-new-data/arc_tests.py
      label: Tests on the Giant Arc
    - path: findings/code/giant-arc-vanishes-in-new-data/other_groups.py
      label: The same recipe elsewhere, and skies of random clouds
    - path: findings/code/giant-arc-vanishes-in-new-data/weigh.py
      label: Weighing with the cosmic microwave background
    - path: findings/code/giant-arc-vanishes-in-new-data/sdss_galaxies.py
      label: SDSS galaxies in the arc and both rings
    - path: findings/code/giant-arc-vanishes-in-new-data/giant_ring.py
      label: DESI galaxies in the Giant Ring, and the rings in their own discovery list
    - path: findings/code/giant-arc-vanishes-in-new-data/lensing_checks.py
      label: Is the gravity seen toward the Giant Ring really in the ring?
    - path: findings/code/giant-arc-vanishes-in-new-data/finder.py
      label: Our own search for magnesium clouds in DESI's public spectra
    - path: findings/code/giant-arc-vanishes-in-new-data/own_gas.py
      label: The arc's volume in our own list, with controls
    - path: findings/code/giant-arc-vanishes-in-new-data/own_statistics.py
      label: The discoverers' three statistics on old and new light
    - path: findings/code/giant-arc-vanishes-in-new-data/universes.py
      label: Gas clouds in 25 simulated universes
    - path: findings/code/giant-arc-vanishes-in-new-data/second_analysis/results.txt
      label: Main tests repeated by separately written code
    - path: findings/code/giant-arc-vanishes-in-new-data/fresh.py
      label: Clouds in DESI's spectra that no older list holds
    - path: findings/code/giant-arc-vanishes-in-new-data/leftout.py
      label: Catalogued clouds that the rings' authors cut away
    - path: findings/code/giant-arc-vanishes-in-new-data/rings.py
      label: Both rings in those clouds, and how often gravity reads this high by chance
    - path: findings/code/giant-arc-vanishes-in-new-data/control.py
      label: Controls, known dense regions, and the richest SDSS superclusters
    - path: findings/code/giant-arc-vanishes-in-new-data/scale350.py
      label: The one high reading at 350 Mpc
    - path: findings/code/giant-arc-vanishes-in-new-data/tables/members.csv
      label: The arc's 55 clouds, with line strengths from DESI spectra
    - path: findings/code/giant-arc-vanishes-in-new-data/tables/groups.csv
      label: The 140 groups in original and new light
  repo: null
  data_inputs: >-
    DESI DR1 quasars and spectra, SDSS-V DR20 quasars, magnesium absorbers (Napolitano et al. 2023), clustering catalogues v1.5 and AbacusSummit mocks; SDSS
    DR7 and DR16 quasars and eBOSS galaxies; absorbers of Zhu & Menard 2013 and Anand et al. 2021; Planck PR3 and PR4
    lensing maps; DESI Legacy imaging galaxies (Zhou et al. 2023); SDSS DR12 CMASS galaxies; Quaia
    quasars (Storey-Fisher et al. 2024)
credit:
  observed_by: "DESI, SDSS and Planck collaborations"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic). The arc was reported by Lopez, Clowes & Williger; the first test with DESI spectra is by R. Ou."
data:
  survey: DESI, SDSS, Planck
  release: DESI DR1; SDSS DR7, DR12, DR16 and DR20; Planck PR3 and PR4
  usage_rules: "Public data. Cite DESI DR1 (arXiv:2503.14745, with the acknowledgement text given in the README), SDSS, Planck and the absorber catalogues."
known_check:
  date: "2026-12-27"
  sources:
    - "Lopez, Clowes & Williger 2022, MNRAS 516, 1557 (arXiv:2201.06875): the claim"
    - "R. Ou, September 2026, Zenodo 23043057 to 23053471: pre-registered DESI DR1 test of the arc. No excess in 6 new clouds, galaxies like any group of clouds, claimed strength disfavoured at 3.5 to 6 sigma, formally inconclusive"
    - "Sawala et al. 2025, MNRAS Letters 541, L22, and Sawala & Teeriaho 2025 (arXiv:2505.11072); R. Ou, December 2026, Zenodo 25121449: such patterns also appear in random skies. Reply to the first: Lopez & Clowes, arXiv:2504.14940"
    - "Lopez, Clowes & Williger 2024 (arXiv:2402.07591): the Big Ring, and the arc found again in the newer SDSS catalogue"
    - "Lopez & Clowes, MNRAS stag2450, 21 December 2026 (arXiv:2604.17534): the Giant Ring. Prashanth BN, Zenodo 25501314: imaging and SDSS galaxies there, +1.8 ± 3.5% and +7.6 ± 5.9%"
    - "Nadathur 2013 (arXiv:1306.1700) and Park et al. 2015 (arXiv:1502.03563) on the Huge-LQG; Romano et al. 2015 (arXiv:1509.01879) and Friday 2020 (arXiv:2009.01637), first looks at quasar groups in the microwave background"
  result: "The debate, one DESI test of the arc and two galaxy counts of the Giant Ring are known. New here as far as we found: a decisive gas test, gas in new light for the 139 sister groups, galaxies counted at the Big Ring's own place, and lensing masses for all six."
reported_to: "not yet"
---

## Plain-language summary
In 2022 astronomers reported the Giant Arc, a chain of gas clouds said to span 3.3 billion light-years and to test the idea that the universe looks alike everywhere on large scales. We looked at the same place with quasars that were not searched for the discovery, with galaxy maps and with gravity, and the extra matter claimed for it is not there.

## Introduction
The arc was drawn from 55 magnesium clouds, seen as shadows in quasar light, at 2.3 times the usual density. Others find similar arcs in random skies, and R. Ou's DESI test in September 2026 saw no excess in six new clouds, too few to settle it. On 21 December 2026 the discoverers added a Giant Ring built on the arc.

## Methods
If the arc is real, every quasar behind it must show it. We rebuilt its volume with the authors' recipe, wrote down our rules, and counted clouds toward 10,573 DESI and SDSS quasars outside the original search. Each spectrum's quality gives the number to expect. Then we counted galaxies, and weighed the volume with Planck's map of how all matter bends the oldest light. Random places and simulated universes give the usual scatter.

In a second round on the same day we searched 824,000 public DESI spectra ourselves, hid fake clouds in them to measure what we miss, ran the discoverers' own three tests on the new light, and drew clouds in 25 simulated universes.

In a third round, on 27 December, we took up the loose ends. For the two rings we used clouds that their authors had not: new ones from DESI's spectra, and catalogued ones that they had cut away. As a control we let half of DESI's galaxies pick out dense regions, and counted gas there with the same code.

## Results

| Volume and tracer | excess found | claimed |
|---|---|---|
| Arc, original quasars (57 clouds, 23.9 expected) | +138 ± 32% | +130 ± 30% |
| **Arc, new quasars (73 clouds, 75.4 expected)** | −3 ± 14% | |
| **Arc, our own search (68 clouds, 66.1 expected; false ones, about a quarter, allowed for)** | +4 ± 15% | |
| Our own search, slices in front and behind | +12 ± 19%, +17 ± 14% | none |
| **Arc, DESI red galaxies** | +4.5 ± 7.8% | |
| **Arc, gravity** | +39 ± 23% | |
| Big Ring, SDSS galaxies | +4 ± 10% | +75% |
| Giant Ring, SDSS galaxies | +10 ± 7% | +40%, from its clouds |
| **Giant Ring, unused clouds (74 clouds, 83.0 expected, 107 if real)** | −15 ± 17% | +40% |
| Big Ring, unused clouds (28 clouds, 22.8 expected, 36 if real) | +29 ± 27% | +75% |
| **Control: regions with 162% more galaxies (1,237 clouds, 662 expected)** | +87 ± 4% | known to be dense |
| Same control, regions from simulated maps (5,299 clouds, 5,302 expected) | 0 ± 1% | none |
| Huge Large Quasar Group, new quasars | 0 ± 8% | +112% |
| 140 groups by the arc's recipe, original quasars | +67 ± 5% | |
| The same groups, new quasars | +3.9 ± 1.5% | |

The clouds themselves are real: DESI sees both magnesium lines in 40 of 42 spectra. Random clouds on the original sightlines make a group as rich and as dense in 1 of 17 slices of the sky, one that is also as long in about 1 of 250. Simulated universes make them no more often, and their groups fade in new light much as the real ones do. The discoverers found the arc again in a newer SDSS catalogue; so do we, but only through the old quasars.

The discoverers' three tests return nearly their published numbers on the old light. On the new light the first, linking clouds into groups, finds nothing at the arc, where it would catch an arc of the claimed strength in 92 to 95% of trials. The other two find nothing significant either, but could miss a real arc more easily. By gravity, six giants hold 11 ± 8% of the extra matter that their clouds and quasars suggest. The 140 groups keep a few percent, as places picked for their clouds should.

The ring's claim is ruled out by our rule at about 3 sigma, for its predicted outline and for the three variants we tried; only about 1 in 400 real rings of the claimed strength would show so few clouds. If galaxies trace matter, the ring holds 5 ± 3% more than average.

The control now passes: ten patchworks, each made to hold as many clouds as the arc's volume, stand out at 7 sigma apiece and 22 together. So the method sees real matter of the claimed density. A second control did not pass: all five of the richest SDSS superclusters that DESI covers are denser than average (+69 to +199%), but only one reaches 5 sigma, since volumes that small vary a lot.

## Discussion
The claimed strength is ruled out by our rules. Up to 17% more galaxies could still hide in the arc's volume, or 40% in a narrow tube along the chain (95% limits).

What became of the loose ends of the first two rounds:
- **Gravity at the Giant Ring** still reads high (+54 ± 23%). When all eight volumes are turned together to 400 random places, one of them reads as high in 3.5% of cases. We had asked for 5% to call it chance, so it stays unexplained.
- **The high reading at 350 million parsecs** in one of the discoverers' tests came mostly from DESI's patchy coverage. With that taken out, 9% of random skies read as high, and a sample without a cloud in common reads average. The clouds do follow DESI's galaxies on that scale, as they do in simulated universes, so our rule calls it undecided rather than chance.
- **The Big Ring** cannot be tested with DESI yet: its first release has no quasars behind it.

A check by a second AI run found that 23 of our first 97 "unused" clouds in the Giant Ring had been used by its authors. We took them out and lowered the expected number to match; the verdict held, the margin fell from 3.6 to 3.2 sigma. If clouds gather more strongly than matter, gravity alone cannot exclude the arc. Our other mistakes are listed in the README; no verdict on the arc changed. DESI's second release can settle the rest. AI-assisted analysis, not peer reviewed; the authors of the original studies have not been contacted.
