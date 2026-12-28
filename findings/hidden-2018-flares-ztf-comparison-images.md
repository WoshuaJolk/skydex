---
id: hidden-2018-flares-ztf-comparison-images
name: '338 short flares of 2018 are hidden in ZTF''s comparison images'
batch_count: 338
short_description: 'ZTF''s comparison images caught 338 flares of 2018, so its alerts say "fainter"; 303 are in no list we checked'
claim: 'At 338 places more than 10 degrees from the plane of the Milky Way, single ZTF images show a flare in 2018 that ZTF did not see again. ZTF''s comparison images were taken while it shone, so the public alerts have reported missing light there ever since (165,892 "fainter" detections, 15 "brighter"). At 368 of the 436 places compared, the light added in 2018 agrees within a factor of two with the light missing later; the middle ratio of all of them is 0.98. The factor of two alone is a loose test: with the missing light swapped between places at random, about 306 still agree (within 25 per cent: 139, against 262 real ones). The same test in the same weeks of 2020 to 2023 gave no match in 887 tries, at places chosen as steady since 2019. We found 303 of the 338 in no list we checked. Of 1,581 listed transients that shone while such images were taken, 538 also appear only as "fainter". We know of no spectrum of any of the 303.'
claim_type: archival discovery
kind: transients hidden in a survey's comparison images
uat:
- Transient sources
- Supernovae
- Sky surveys
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/hidden-2018-flares-ztf-comparison-images/figure.webp
  figure_caption: 'Top and middle left: ZTF18abomlyk in green light. Middle right: all places. Bottom: six more. Grey: dates of the comparison images.'
coords:
  ra_deg: 31.834267
  dec_deg: 29.775729
  epoch_mjd: null
identifiers:
- ZTF18abomlyk
- ZTF19aabhnmv
- ZTF19abfihss
summary_rows:
- label: Flares that pass every test
  value: '338'
  dim: 101 weaker cases and 4 known ones are in the table too
- label: In no list we checked
  value: 303 of 338
  dim: the other 35 are credited one by one in the table
- label: Light added in 2018 / light missing later
  value: 0.98 (middle value)
  dim: all 436 places compared; two thirds lie between 0.74 and 1.33
- label: False matches in other years
  value: 0 of 887
  dim: 258 of the 436 places, same weeks of 2020 to 2023
- label: Listed transients lost the same way
  value: 538 of 1,581
  dim: 196 of 328 if they shone on at least 75% of the dates
- label: Coordinates on this page
  value: ZTF18abomlyk
  dim: the example in the figure
reproduce:
  command: 'cd findings/code/hidden-2018-flares-ztf-comparison-images/ && uv run --with numpy,pandas python measure.py'
  files:
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/README.md
    label: What each file is, how the flares were found, all checks
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/catalog.csv
    label: The 443 places, with grade and earlier listings
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/measure.py
    label: Recomputes the quoted numbers from the tables
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/light_match.csv
    label: Light added and light missing, 2018 and 2020 to 2023
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/listed_transients.csv
    label: The 1,581 listed transients
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/light_curves_1.csv
    label: ZTF light curves, part 1 of 7
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/light_curves_2.csv
    label: ZTF light curves, part 2
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/light_curves_3.csv
    label: ZTF light curves, part 3
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/light_curves_4.csv
    label: ZTF light curves, part 4
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/light_curves_5.csv
    label: ZTF light curves, part 5
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/light_curves_6.csv
    label: ZTF light curves, part 6
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/light_curves_7.csv
    label: ZTF light curves, part 7
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/example_light_curve.csv
    label: Light curve of ZTF18abomlyk
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/example_alerts.csv
    label: Alerts of ZTF18abomlyk by half-year
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/example_images.csv
    label: ZTF images of ZTF18abomlyk, 2018 and later
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/numbers.json
    label: Output of measure.py
  - path: findings/code/hidden-2018-flares-ztf-comparison-images/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data.
credit:
  observed_by: Zwicky Transient Facility
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. 35 of the 338 were listed before by M. de Souza Meneguzzo, O. Colegrove, A. A. Fazal, Arcavi et al. (2022) or, as AT 2018mxs, on the Transient Name Server; see the table.'
data:
  survey: ZTF; Pan-STARRS1; Gaia DR4; DESI; SDSS
  release: 'ZTF public light curves, alerts, single images and reference-image dates; Pan-STARRS1 sources as given in the alerts; Gaia DR4; galaxy redshifts from DESI DR1, SDSS DR17 and NED'
  usage_rules: 'Public data. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; light curves through the SNAD ZTF viewer (Malanchev et al. 2023), alerts through ALeRCE (Förster et al. 2021), Transient Name Server names also through the Fink broker (Möller et al. 2021), images and reference dates from the NASA/IPAC Infrared Science Archive. Pan-STARRS1: Chambers et al. 2016. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). DESI DR1 (CC BY 4.0): DESI Collaboration. SDSS DR17. NASA/IPAC Extragalactic Database. WISE. Milliquas (Flesch 2023). Listed transients: Transient Name Server and D. Bishop''s Latest Supernovae pages, Rochester Academy of Science.'
known_check:
  date: '2026-12-27'
  sources:
  - 'Transient Name Server: a public copy of March 2026 (193,098 names), with D. Bishop''s Latest Supernovae page for 2018 (fetched on 2026-12-27), by position; together 9,416 of the 9,423 names of 2018 up to 2018mxk'
  - 'Transient Name Server: the whole copy held by the Fink broker (221,346 entries, newest discovery 25 December 2026, names of 2018 up to 2018mxz; fetched on 2026-12-27), by position'
  - Gaia Photometric Science Alerts, ZTF Bright Transient Survey, Open Supernova Catalog, SNAD catalogue and NED, by position
  - 'Skydex: tables of 3,096 entries (copy of 2026-12-28 05:57 UTC) by position and Gaia number; pull requests up to 4619 by title and topic'
  - 'Zenodo: tables of 2,321 records by position, a local index to 2026-12-26 by topic; Meneguzzo (2026) and Fazal''s list by Gaia number'
  - 'NASA ADS full text (all 443 names), arXiv, 29 papers on ZTF transients (among them Pruzhinskaya et al. 2026, arXiv:2603.29511; its 33 supernova candidates, compared by name and position, include none of our 443 places), a copy of the SCI archive (github.com/ag8/sci-archive), web and GitHub searches'
  result: 'Of the 338, 31 are in Meneguzzo (doi:10.5281/zenodo.25661024), one of them also in Fazal''s Gaia DR4 list; two are in Colegrove''s Skydex tables; one is an untyped alert object in Arcavi et al. (2022); one, ZTF18abaqmhh, is AT 2018mxs on the Transient Name Server, entered under its Gaia DR4 number. Four more places are known (Myers et al. 2024; Zhang et al. 2025; Gathright, Skydex; our own J1716+2202) and are not counted. The other 303 are in none of these lists. Not checked: a position search at the Transient Name Server itself (we used copies held by others), the WISE transient release of De et al. (arXiv:2611.38160), SIMBAD (offline).'
reported_to: not yet
---

## Plain-language summary
The ZTF survey finds new lights by comparing each picture of the sky with an older one, often taken in 2018. If a star exploded in those weeks, its light can stay in the comparison picture, and ZTF's alerts then only say that the place got fainter. We found 338 such flares. Most look like supernovae, but none of the unlisted ones has a spectrum that we know of.

## Earlier work
The effect is known. [Aleo et al. (2022)](https://arxiv.org/abs/2111.11555) named it as a possible reason why three transients had gone unreported. [Dhawan et al. (2022)](https://arxiv.org/abs/2110.07256) rebuilt comparison images for supernovae, [Pomeroy & Norris (2024)](https://arxiv.org/abs/2404.09144) set such objects aside, and [Myers et al. (2024)](https://arxiv.org/abs/2405.14663) studied one. [Pruzhinskaya et al. (2023)](https://arxiv.org/abs/2208.09053) found 104 supernova-like flares of 2018 in ZTF light curves. [Meneguzzo (2026)](https://doi.org/10.5281/zenodo.25661024) lists 31 of our 338, from Gaia. [Pruzhinskaya et al. (2026)](https://arxiv.org/abs/2603.29511) found 29 flares by this very sign, steady "fainter" alerts in the Fink broker, and reported the new ones as supernova candidates. We add a wider search for this sign and a count of listed transients lost this way.

## Method
We took objects whose alerts almost only say "fainter" and whose comparison images were finished before 8 November 2018. We looked for one flare in their single images, then compared the light added during the comparison dates with the light missing later.

## Results
- **Match:** 368 of 436 places agree within a factor of two, a loose test (see Limits). Leaving out 25 with a doubtful light curve, one active nucleus and four known cases gives 338.
- **Shape:** nine in ten show the fall. Most lack the rise; ZTF's public light curves start only on 17 March 2018.
- **Power:** 104 lie by a galaxy of known distance. Most peaked between absolute magnitude -17.2 and -19.7, as supernovae do.
- **Two at once:** ZTF19aabhnmv and ZTF19abfihss shone 14.4 arcsec apart beside the galaxy CGCG 538-059.

## Ruled out
| Idea | Evidence |
|---|---|
| Noise or bad pictures | 0 of 887 matches in other years; five hidden flares (three of the 338) checked in subtracted images, all real |
| Asteroids | Comparison images made in one night were left out |
| Fading stars | At 323 of the 338 the missing light has been steady since 2019; 14 had too few alerts to tell, one slightly more scatter than we allowed |

## Limits
- No type is certain. 172 of the 338 lie on a galaxy-like source, and some of those may be active nuclei: 12 of 165 catalogued ones passed our flare steps. A few flares may be outbursts of faint stars.
- The factor of two alone is a loose test: with the missing light swapped between places at random, about 306 of the 436 still pass, against 368 real ones (within 25 per cent: 139 against 262). The stronger evidence is the flare itself, on the comparison dates.
- We set the match limits after seeing light curves. Our places had been chosen as steady in the other years, so that test rules out noise, not slowly varying sources. A wider test: of all 2,054 places whose light curves we tested, nearly all chosen for steady missing light, 521 passed our flare steps in 2018; moved to 2020, 2021 and 2022, the steps passed 19 times in 6,162.
- The table is incomplete: our steps found 47 of 120 listed transients hidden this way.
- Some of the 303 may be on the Transient Name Server but not in the copies we used. Flares found in Gaia DR4 are being added there this month.
- Some host galaxies may be wrong.

**If you use ZTF alerts:** an object that has only been "fainter" since 2018 need not be fading. First check when its comparison image was taken.
