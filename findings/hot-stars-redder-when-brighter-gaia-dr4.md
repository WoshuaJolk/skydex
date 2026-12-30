---
id: hot-stars-redder-when-brighter-gaia-dr4
name: '352 hot Milky Way stars that turn redder as they brighten, in none of the Be-star lists we checked'
short_description: 352 hot stars turn redder as they brighten; 40 of the 64 with good SDSS spectra show H-alpha in emission
claim: 'One rule applied to 2.67 million Gaia DR4 light curves finds 2,851 hot stars (types O, B and A) whose colour turns redder when they brighten. After stricter cuts, 352 Milky Way stars of types O and B remain that are in none of the lists of Be stars and H-alpha emission stars we could check. SDSS DR20 has good spectra of 64 of them: 40 (62%) show H-alpha in net emission, against 6 of 56 (11%) stars of similar brightness and colour that do not pass the rule. Those are cooler on average; above 13,000 K it is 31 of 50 (62%) against 5 of 28 (18%). A growing gas disc, as in Be stars, would explain both; that is not proven here for any single star.'
claim_type: 'measurement: list from a search of public light curves, tested with public spectra (none of these stars found in a published list of Be or H-alpha emission stars as of 2026-12-29, though two public tables of line widths show emission in 91 of them; SIMBAD was not checked)'
kind: hot stars that redden as they brighten
batch_count: 352
uat:
- Be stars
- Emission line stars
- Variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-28'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/hot-stars-redder-when-brighter-gaia-dr4/figure.webp
  figure_caption: 'Top: Gaia DR4 brightness of three stars from the list; the colour of each point runs from the bluest (blue) to the reddest (red) of that star. Bottom: H-alpha in their SDSS spectra, taken about four to five years after the Gaia data end. Right: H-alpha in all stars with a good SDSS spectrum; points above zero are in emission.'
coords:
  ra_deg: 183.70859
  dec_deg: -65.578464
  epoch_mjd: null
identifiers:
- Gaia DR4 5860828981041042048
- Gaia DR4 5712132956946963328
- Gaia DR4 2198100421699632128
summary_rows:
- label: Hot stars that turn redder when brighter
  value: '2,851'
  dim: 1,683 in the Milky Way, 1,168 in the Magellanic Clouds
- label: In no list we checked
  value: 352
  dim: Milky Way, types O and B, stricter cuts; all in stars.csv
- label: H-alpha in emission
  value: 40 of 64
  dim: SDSS DR20 spectra; 6 of 56 comparison stars (above 13,000 K, 31 of 50 against 5 of 28)
- label: False alarms from noise
  value: 1 of 107,124 curves
  dim: colours shuffled; 138 stars pass in the same files with true colours
reproduce:
  command: 'cd findings/code/hot-stars-redder-when-brighter-gaia-dr4/ && uv run --with numpy,pandas,scipy python check_numbers.py && uv run --with numpy,pandas,matplotlib,pillow python make_figure.py'
  files:
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/README.md
    label: The rule, the cuts, and what each file and column is
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/stars.csv
    label: The 352 stars
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/visits_1.csv
    label: Their Gaia DR4 light curves (stars 1 to 177)
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/visits_2.csv
    label: Stars 178 to 352
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/sdss_halpha.csv
    label: H-alpha in every SDSS spectrum, list and comparison stars
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/all_2851.csv
    label: All 2,851 stars, and why each is or is not on the list
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/ztf.csv
    label: Comparison with ZTF
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/spectra_figure.csv
    label: The three spectra of the figure
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/rule.py
    label: The rule
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/measure_halpha.py
    label: The H-alpha measurement
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/check_numbers.py
    label: Applies the rule again and recomputes the counts (seconds)
  - path: findings/code/hot-stars-redder-when-brighter-gaia-dr4/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public Gaia, SDSS and ZTF data. The full set of 2.67 million light curves is not attached.
credit:
  observed_by: ESA Gaia (DPAC); SDSS; ZTF
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The behaviour is known from Be stars (Keller et al. 2002; de Wit et al. 2006; Gaia Collaboration, Eyer et al. 2019, A&A 623, A110; Figueiredo et al. 2025). Marino Kühne''s GitHub project gaia-dr4-anomaly-search (December 2026) named Be stars that redden when brighter as the main class in its Gaia DR4 ranking. H-alpha widths for 50 of the 64 stars with good SDSS spectra are in the catalogue of Rix et al. 2026.'
data:
  survey: Gaia DR4 and DR3; SDSS; ZTF; 2MASS
  release: Gaia DR4 epoch photometry, spectral types, H-alpha widths and variability classes; Gaia DR3 emission-line classes; SDSS DR20 BOSS spectra (v6_2_1); ZTF public light curves through the SNAD viewer
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). SDSS-V, Data Release 20 (www.sdss.org; arXiv:2607.26149). H-alpha widths and temperatures: Rix et al. 2026 (arXiv:2611.35632, Zenodo 23913922, CC BY 4.0). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). 2MASS (University of Massachusetts and IPAC/Caltech). This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, and of the AAVSO International Variable Star Index (Watson et al. 2006).'
known_check:
  date: '2026-12-29'
  sources:
  - 'Lists of Be, Herbig and H-alpha emission stars, all stars by position (VizieR copies): Malhotra et al. 2026 (Gaia-HELIX), Jia et al. 2026, Jian et al. 2024, Carrasco et al. 2026, Tan et al. 2025, Yu et al. 2025, Zhang et al. 2022, Wang et al. 2022, Shridharan et al. 2021, Fratta et al. 2021, Anusha et al. 2021, Skoda et al. 2020, Vioque et al. 2020, Labadie-Bartz et al. 2017 and 2018, Bernhard et al. 2018, Mohr-Smith et al. 2015 and 2017, Chen et al. 2016, Hou et al. 2016, Gkouvelis et al. 2016, Lin et al. 2015, Pettersson et al. 2014, Witham et al. 2008, Monguió et al. 2020 (H-alpha flag of IGAPS), McSwain and Gies 2005, Kohoutek and Wehmeyer 1999 and 2003, MacConnell 1981'
  - Gaia DR3 and DR4 emission-line classes and Be variability class; AAVSO VSX; Skiff's spectral types
  - 'NASA ADS and arXiv by topic; Skydex (3,312 entries with their code files, pull requests); tables in 4,409 Zenodo records (our own index, not all of Zenodo) and public Gaia DR4 result archives on GitHub by Gaia number'
  result: 'None of the 352 is in these lists of Be or emission stars. 152 are in VSX as variable stars of other or unknown kinds, and Gaia DR4 gives 141 an automatic class (126 as long-period variables). A few are in automatic candidate lists of other Gaia DR4 searches (Ryze-ai, Frostbyrne, carson-olaf, YourKey, Krausch), none named there as a Be star. Not checked: SIMBAD, BeSS, and the tables of An et al. 2026 and Tan et al. 2026 (LAMOST Be stars), which we could not read; some of the 353 may be named there.'
reported_to: not yet
viewer_data:
  # Gaia DR4 5860828981041042048, from findings/code/hot-stars-redder-when-brighter-gaia-dr4/visits_1.csv and visits_2.csv
  plot:
    mode: "scatter"
    x_label: "Brightness in G (mag; brighter to the left)"
    y_label: "Colour BP-RP (mag; redder upwards)"
    series:
    - label: "Visits of Gaia DR4 5860828981041042048"
      color: "#1d4ed8"
      style: "points"
      points: [[14.209, 0.565, 0.004], [14.207, 0.553, 0.005], [14.21, 0.551, 0.003], [14.209, 0.544, 0.005], [14.208, 0.559, 0.005], [14.211, 0.556, 0.004], [14.211, 0.561, 0.005], [14.21, 0.55, 0.005], [14.209, 0.548, 0.005], [14.202, 0.549, 0.004], [14.211, 0.544, 0.003], [14.209, 0.541, 0.005], [14.205, 0.545, 0.005], [14.204, 0.556, 0.005], [14.174, 0.558, 0.004], [14.133, 0.569, 0.003], [13.972, 0.599, 0.003], [13.909, 0.638, 0.003], [13.881, 0.644, 0.003], [13.919, 0.645, 0.003], [14.091, 0.574, 0.003], [14.126, 0.562, 0.003], [14.164, 0.542, 0.003], [14.175, 0.552, 0.005], [14.192, 0.558, 0.005], [14.191, 0.544, 0.003], [14.197, 0.545, 0.004], [14.201, 0.547, 0.002], [14.202, 0.542, 0.005], [14.205, 0.559, 0.005], [14.21, 0.546, 0.004], [14.204, 0.498, 0.005], [14.207, 0.553, 0.003], [14.202, 0.378, 0.005], [14.206, 0.545, 0.003], [14.211, 0.554, 0.005], [14.208, 0.552, 0.003], [14.209, 0.549, 0.003], [14.201, 0.544, 0.005], [14.203, 0.544, 0.005], [14.106, 0.562, 0.003], [14.112, 0.611, 0.004], [13.853, 0.617, 0.003], [13.719, 0.705, 0.003], [13.736, 0.715, 0.003], [13.712, 0.712, 0.002], [13.801, 0.691, 0.004], [13.905, 0.674, 0.003], [14.029, 0.626, 0.005], [14.117, 0.589, 0.003], [14.148, 0.571, 0.004], [14.157, 0.561, 0.005], [14.177, 0.569, 0.005]]
    - label: "Straight line"
      color: "#c83232"
      style: "line"
      points: [[13.712, 0.707], [14.211, 0.546]]
---

## Plain-language summary
Most variable stars turn bluer when they brighten. Some hot stars do the opposite: they throw out gas, and the disc it forms adds red light. These are the Be stars, and their gas also glows in the hydrogen line H-alpha. We searched Gaia light curves for this. Most of the Milky Way stars found are already listed as emission stars or candidates; we list 352 that are in none of the lists we could check.

## Methods
Over at least 10 visits, colour (BP-RP) must get redder with brightness (G) at 5 errors, the range must reach 0.04 mag, and red light (RP) must change more than G. The rule was set on 2,304 stars, then applied, behind a quick first cut for speed, to the 2.67 million light curves our wider Gaia search had kept. The cuts leading to the 352 were chosen later (README.md).

## Results
- 2,851 hot stars pass. Of 1,573 in the Milky Way with smooth light curves, 1,085 (69%) are listed as emission stars or candidates.
- After stricter cuts 352 unlisted stars remain (magnitude 12.4 to 17.6).
- **H-alpha:** 40 of 64 with good SDSS spectra show net emission, against 6 of 56 comparison stars of similar brightness and colour (chance 3e-9). The comparison stars are cooler on average; above 13,000 K (temperatures of Rix et al. 2026) it is 31 of 50 against 5 of 28 (chance 3e-4).

## Ruled out

| Other explanation | Test |
| --- | --- |
| Noise | colours shuffled: 1 of 107,124 curves passes; true colours: 138 in the same files |
| Gaia brightness errors | ZTF follows the Gaia changes closely in 39 of 50 stars, against 13 of 50 paired with another star's curve |
| Light of a neighbour | steady light from beside the star makes RP change less than G, not more; a hot star blended with a cool variable star could still pass, so stars with the 2MASS colours of a cool star were removed; 17 of the 352, and one of the 40 emission stars (5336593283048527744), have a similarly bright star within 5 arcsec |
| Cool stars taken for hot ones | Rix et al. (2026) give temperatures for 54: all above 13,000 K |
| Glowing clouds, not the star | 38 of the 40 lines are wider than 230 km/s (the instrument alone gives 155 to 195); a clear cloud line ([N II]) appears in one |

## Limits
- A disc is likely for many, proven for none. 24 of the 64 show no net emission, the spectra (2021 to 2024) are later than the Gaia data (to January 2020), and some blue supergiants also redden as they brighten.
- The rule alone does not show that a star is hot: 246 cool Milky Way stars pass it too.
- The list is not complete: the full run found again only 129 of the 154 stars that had passed in the first sample. SIMBAD, BeSS and two new LAMOST tables were not checked.

## Earlier work
Keller et al. (2002, AJ 124, 2039) studied 1,279 blue variable stars in the Large Magellanic Cloud that are typically reddest when brightest; 91% of the 102 they observed with a spectrograph showed hydrogen emission. De Wit et al. (2006, A&A 456, 1027) and Figueiredo et al. (2025, ApJ 994, 58) describe this behaviour in Be stars of the Magellanic Clouds, the Gaia team in Gaia DR2 (Eyer et al. 2019, A&A 623, A110), and Marino Kühne in Gaia DR4 (December 2026). The largest lists checked: Malhotra et al. (2026, A&A 714, A90), Jia et al. (2026, MNRAS 553).

Two public tables already hold H-alpha widths in emission for 91 of the 352, without calling them Be stars: Gaia DR4 for 63 (at 3 errors) and Rix et al. (2026) for 37 (below -0.5 angstrom). For the 50 of our 64 stars that Rix et al. cover, our widths agree with theirs (correlation 0.995). What this page adds is the search by colour in Gaia DR4 and the list.
