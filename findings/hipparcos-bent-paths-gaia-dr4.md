---
id: hipparcos-bent-paths-gaia-dr4
name: "Gaia DR4 Shows Signs of a Companion for 1,464 of 2,604 Stars Whose Paths Hipparcos Saw Bend"
short_description: "Most DR4 orbits of these stars, run back to 1991, bend the path the way Hipparcos published"
claim: "The Hipparcos catalogue (1997) lists 2,622 stars with a bent path across the sky, a sign of an unseen companion, and 1,561 whose positions scattered too much for any model. Gaia DR4 can test 2,604 and 1,528 of them. It gives an orbit, a bent path or a close neighbour at the same distance for 1,464 of the bent ones (56%), against 609 of 2,488 ordinary Hipparcos stars of like brightness, colour and distance (24%). For 716 of the 1,464, Gaia DR3 had no orbit, acceleration or velocity solution. Of 878 DR4 orbits that can be run back to 1991, 757 (86%) bend the path within 45 degrees of the direction Hipparcos published, where chance gives 25%. For the noisy stars the share with a sign is 468 (31%) against 255 of 1,228 (21%), and fainter than magnitude 10 they show no excess (1.8 +- 3.3 percentage points). No sign in DR4 does not prove a star single."
claim_type: audit
kind: catalogue-test
batch_count: 716
uat:
  - "Astrometric binary stars"
  - "Binary stars"
  - "Proper motions"
  - "Catalogs"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "Hipparcos Double and Multiple Systems Annex, part G (acceleration solutions)"
  - "Hipparcos Double and Multiple Systems Annex, part X (stochastic solutions)"
summary_rows:
  - label: "Bent path in 1997"
    value: "1,464 of 2,604 with a sign"
    dim: "56%; ordinary stars 24%"
  - label: "Noisy in 1997"
    value: "468 of 1,528 with a sign"
    dim: "31%; ordinary stars 21%"
  - label: "Noisy, fainter than magnitude 10"
    value: "no excess: 1.8 +- 3.3 points"
    dim: "505 stars in a second matching"
  - label: "Sign in DR4, no solution in DR3"
    value: "716 of the 1,464"
    dim: "the number this entry counts"
  - label: "DR4 orbit run back to 1991"
    value: "757 of 878 match the bend"
    dim: "direction within 45 degrees; chance 25%"
  - label: "No sign in any source we opened"
    value: "450 bent, 666 noisy"
    dim: "no sign is not proof of a single star"
reproduce:
  command: "python3 findings/code/hipparcos-bent-paths-gaia-dr4/check.py"
  files:
    - path: findings/code/hipparcos-bent-paths-gaia-dr4/stars.csv
      label: "All 4,183 stars of the two lists with each sign"
    - path: findings/code/hipparcos-bent-paths-gaia-dr4/controls.csv
      label: "3,716 ordinary Hipparcos stars with each sign"
    - path: findings/code/hipparcos-bent-paths-gaia-dr4/no_sign.csv
      label: "The 450 bent-path and 666 noisy stars with no sign in any source"
    - path: findings/code/hipparcos-bent-paths-gaia-dr4/orbits.csv
      label: "1,146 DR4 orbits with the bend Hipparcos published"
    - path: findings/code/hipparcos-bent-paths-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/hipparcos-bent-paths-gaia-dr4/check.py
      label: "Recomputes every count and runs the orbits back (numpy, a few seconds)"
  data_inputs: "Hipparcos catalogue and annex (VizieR I/239, ESA archive); Gaia DR4 source table, two-body orbits, accelerations and velocity orbits, and Gaia DR3 (ESA Gaia archive); Hipparcos-Gaia Catalog of Accelerations (VizieR J/ApJS/254/42); J/A+A/657/A7 for the DR3 numbers; SIMBAD; Washington Double Star Catalog (B/wds)"
credit:
  observed_by: "ESA Hipparcos and ESA Gaia"
  measured_by: "Hipparcos consortia (1997), ESA Gaia DPAC"
  found_by: "The two lists are by the Hipparcos team. Test by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Hipparcos, Gaia"
  release: "Hipparcos 1997; Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC. This research used SIMBAD (CDS) and the Washington Double Star Catalog maintained at the U.S. Naval Observatory."
known_check:
  date: "2027-01-02"
  sources:
    - "Frankowski, Jancart and Jorissen (2007, arXiv:astro-ph/0612449), full text"
    - "Kervella et al. (2019, arXiv:1811.08902; 2022, arXiv:2109.10912) and Brandt (2018, arXiv:1811.07283; 2021, arXiv:2105.11662), searched for the two lists"
    - "Gaia papers on binaries: arXiv:2206.05595, 2206.05726 and 2206.05439 (DR3), 2612.04623 (DR4), searched for the two lists"
    - "arXiv:2611.12841 and arXiv:2508.08374 (orbits from Hipparcos and Gaia), HipTyc (Zenodo 25732223), searched for the two lists"
    - "Zenodo, arXiv, DataCite, Crossref, three web searches and the Skydex index"
  result: "We found no count of how many stars of either list Gaia supports, and no comparison of DR4 orbits with the published bends. Frankowski et al. (2007) compared Hipparcos with the older Tycho-2 motions: 729 of 2,560 bent-path stars stood out. Kervella et al. mark the annex stars in their tables without scoring them. arXiv:2611.12841 remarks that the flagged stars appear well recovered. The entry gaia-dr4-long-orbits-hipparcos-test compared DR4 orbits of bright stars with the mean motion since 1991 and found that many listed periods of 1,500 to 2,200 days are probably too short. The entry hipparcos-orbits-against-gaia-dr4 tested Hipparcos orbits; 101 of its stars are in the noisy list here. NASA ADS asked for a human check and was not searched, OpenAlex refused our requests, and no open copy of Makarov and Kaplan (2005, AJ 129, 2420) could be read."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hipparcos-bent-paths-gaia-dr4/chart.csv", "x": "V", "y": ["percent_with_sign"], "err": "error", "by": "group"}
    mode: "scatter"
    x_label: "Brightness (V magnitude, fainter to the right)"
    y_label: "Stars with a sign of a companion in DR4 (%)"
    series:
      - label: "bent path"
        style: points
        points:
          [[5.32, 25, 2.8], [6.57, 68.3, 2.5], [7.52, 67, 1.8], [8.45, 62.3, 1.8], [9.42, 48.6, 2.6], [10.66, 33.5, 3.7]]
      - label: "noisy"
        style: points
        points:
          [[5.2, 30.2, 7], [6.6, 65.3, 5.6], [7.5, 59.1, 4.7], [8.51, 40.6, 3.5], [9.54, 30.3, 2.4], [10.77, 20.8, 1.6]]
      - label: "ordinary stars"
        style: points
        points:
          [[5.35, 5.2, 1.4], [6.58, 27.9, 2.2], [7.52, 29.7, 1.6], [8.46, 25.7, 1.5], [9.48, 21.7, 1.6], [10.68, 19.1, 1.6]]
---

## Plain-language summary
A star with an unseen companion does not move in a straight line. In the 1990s the Hipparcos satellite flagged 2,622 stars whose paths seemed to bend, and 1,561 more whose positions jumped about too much to explain. Gaia has now measured almost all of them. More than half of the bent paths come with a sign of a companion, over twice the share among ordinary stars. Where Gaia gives an orbit, running it back to 1991 usually bends the path the way Hipparcos saw. The jumpy stars are a weaker lot: the faint ones are no more often double than any other star.

## Methods
We matched each star to Gaia DR4 by moving its 1991 position to 2017, with limits on brightness and distance. A star has a sign of a companion if DR4 gives an astrometric orbit, a bent path at 5 errors or more, a velocity orbit, or a neighbour within 2 arcsec at the same distance and with the same motion. This rule was written before the DR4 data were opened. One clause on matching was changed before the results were counted, because DR4 leaves the fit quality (RUWE) blank for stars with an orbit, and the first version dropped them. Under that version the shares are 20 against 6 per cent (bent) and 10 against 6 (noisy).

A poor single-star fit (RUWE above 1.4, or none given) is kept apart and not counted as a sign.

The controls are stars that Hipparcos called single, each matched to a list star in brightness, colour, distance and number of Hipparcos visits. A second matching used Gaia's own values and the distance from the ecliptic.

## Results

| | Bent path | Ordinary | Noisy | Ordinary |
|---|---|---|---|---|
| Tested | 2,604 | 2,488 | 1,528 | 1,228 |
| Any sign | 1,464 | 609 | 468 | 255 |
| Astrometric orbit | 1,146 | 296 | 262 | 114 |
| Velocity orbit | 846 | 152 | 178 | 67 |
| Bent path in DR4 | 172 | 238 | 113 | 107 |
| Close neighbour | 62 | 63 | 77 | 30 |
| No sign, poor fit | 541 | 191 | 205 | 112 |
| No sign, good fit | 599 | 1,688 | 855 | 861 |

The excess comes from orbits. In the second matching it is 34.8 +- 1.6 percentage points for the bent paths and 10.9 +- 2.0 for the noisy stars. For the noisy stars it depends on brightness: 34.8 +- 5.5 points at magnitudes 6 to 8, 11.8 +- 3.2 at 8 to 10, and 1.8 +- 3.3 beyond 10, where almost half of them lie. This split was made after the counts were known.

**Is it the same companion?** We ran each DR4 orbit back to 1989.9-1993.2, fitted the path as Hipparcos did, and compared the direction of the bend with the published one. Of 1,146 orbits, 878 have periods above 600 days and are good enough to keep the phase within a tenth of a turn. For 757 of them (86 per cent) the directions agree within 45 degrees, and for half within 15. With the published bends shuffled among these stars it is 25 per cent. The share is 80 per cent for bends below 4 errors and 94 above 7. The published bends are typically 1.4 times larger than the orbits predict. A list of significant bends favours large ones. This test, with its rule, was added after the counts were known.

**What is new in DR4.** Of the 1,464 stars, 748 already had an orbit, acceleration or velocity solution in DR3. The other 716 have none there; this entry counts those.

**Stars without a sign.** DR4 fits 599 bent-path and 855 noisy stars well as single stars. For 450 and 666 of these we also found no hint elsewhere: no changed motion in the catalogue of Brandt (2021), no double-star type in SIMBAD, no partner within 5 arcsec in the Washington catalogue. They are listed in `no_sign.csv` for anyone who uses the Hipparcos flag to pick or drop binaries. Of the 599, 555 had weak bends in 1997, below 5 errors.

## Limits
- No sign in DR4 does not make a star single. Gamma Cephei, a known double, has none.
- DR4 says almost nothing about the brightest stars. Among stars brighter than magnitude 4, one of 37 list stars and none of 25 controls has a sign.
- A bend in the 1990s can come from an orbit of decades that looks straight to Gaia for five years.
- About a quarter of ordinary stars have a sign too. The direction test covers 878 stars; for the others a sign does not show that the companion caused the bend of 1997.
- 124 bent-path and 332 noisy stars have no control in the first matching. 51 stars were not matched in DR4 and are not tested.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic, and Freebuff, which ran the first count) under the author's direction; the author takes responsibility for all claims.*
