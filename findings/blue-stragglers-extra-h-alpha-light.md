---
id: blue-stragglers-extra-h-alpha-light
name: '112 DESI stars with extra H-alpha light: 54 of 98 tested vary on a steady cycle, against 15 of 207 similar stars'
short_description: DESI stars with extra H-alpha light vary on a steady cycle far more often (54 of 98) than similar stars (15 of 207)
claim: 'Among 15,182 DESI DR1 stars listed with the temperature, gravity and metallicity of metal-poor blue stragglers, 112 have more light in the core of H-alpha than their other lines predict. Eight of them were already published as H-alpha emission stars from LAMOST spectra (all in Zhang et al. 2022, two of them only as candidates; some in earlier lists); for the other 104 we found no earlier report. A second, separately written method could measure 108 of the 112 and scores 104 above 5 sigma. The light of a cool companion alone can cause this: by the tests of both methods it does not explain all of the extra light in 54 of the 108; in 15 neither method rules it out. Of 98 stars with enough ZTF data, 54 repeat in brightness, with cycles of 4.8 hours to 5.1 days (3 hours to 20 days were searched), against 15 of 207 similar stars without the extra light, and most of the 54 change more in red than in green. No orbit was measured here, and what makes the extra light is open.'
claim_type: 'measurement: list from a search of public spectra (8 of the 112 were already published as H-alpha emission stars or candidates; no earlier report found for the other 104 as of 2026-12-27; SIMBAD was offline)'
kind: stars with extra H-alpha light
batch_count: 112
uat:
- Blue straggler stars
- Emission line stars
- Close binary stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/blue-stragglers-extra-h-alpha-light/figure.webp
  figure_caption: 'Top: the H-alpha line of six stars, the strongest that pass both companion tests and are neither in earlier lists of H-alpha emission stars nor in the AAVSO variable star index. Blue: observed. Dashed: expected from the other lines of the same star. Bottom: stars whose brightness repeats in ZTF. Those with extra light (blue circles) change more in red than in green, as expected for a cool, stretched companion; similar stars without it (orange squares) mostly do not.'
coords:
  ra_deg: 249.627109
  dec_deg: 5.270227
  epoch_mjd: null
identifiers:
- Gaia DR3 4435199219463056896
- Gaia DR3 4555210089005805824
summary_rows:
- label: Extra light in H-alpha
  value: 112 of 15,182 stars
  dim: method 1; all in stars.csv
- label: Second method
  value: over 5 sigma in 104 of 108
  dim: own code; 93 of 97 if only good spectra count
- label: Not explained by a cool companion alone
  value: 54 of 108
  dim: companion test passed in both methods; 15 pass neither
- label: Repeating light curve in ZTF
  value: 54 of 98
  dim: 55%, against 15 of 207 (7%) similar stars without the extra light
- label: Already known
  value: 8 as H-alpha emission stars or candidates
  dim: LAMOST lists, Zhang et al. 2022 and earlier; 37 of the 112 are in the variable star index
reproduce:
  command: 'cd findings/code/blue-stragglers-extra-h-alpha-light/ && uv run --with numpy,pandas,scipy python check_numbers.py && uv run --with numpy,pandas,matplotlib,pillow python make_figure.py'
  files:
  - path: findings/code/blue-stragglers-extra-h-alpha-light/README.md
    label: What each file and column is
  - path: findings/code/blue-stragglers-extra-h-alpha-light/stars.csv
    label: The 112 stars with every measurement
  - path: findings/code/blue-stragglers-extra-h-alpha-light/profiles.csv
    label: H-alpha of all 112 stars, observed and expected
  - path: findings/code/blue-stragglers-extra-h-alpha-light/quiet_stars.csv
    label: The 207 similar stars without extra light, with the same period search
  - path: findings/code/blue-stragglers-extra-h-alpha-light/sample_1.csv
    label: All 21,666 stars measured, both methods (first half)
  - path: findings/code/blue-stragglers-extra-h-alpha-light/sample_2.csv
    label: Second half
  - path: findings/code/blue-stragglers-extra-h-alpha-light/check_numbers.py
    label: Recomputes the counts from the tables (seconds)
  - path: findings/code/blue-stragglers-extra-h-alpha-light/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data. The full spectra are not attached.
credit:
  observed_by: DESI; SDSS; ZTF; ESA Gaia (DPAC); WISE
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. Eight of the stars were published as H-alpha emission stars or candidates before, from LAMOST spectra: Hou et al. 2016, Skoda et al. 2020, Anusha et al. 2021, Shridharan et al. 2021 and Zhang et al. 2022 (stars.csv says which). 37 were already in the AAVSO variable star index, found by Gaia, ZTF, ASAS-SN, Catalina, LINEAR and others.'
data:
  survey: DESI DR1; SDSS; ZTF; Gaia DR3 and DR4; WISE
  release: DESI DR1 spectra and stellar catalogue (spectra partly through SPARCL); SDSS DR17 spectra; ZTF public light curves (through the SNAD viewer); Gaia DR3 catalogue and H-alpha widths, Gaia DR4 parallaxes, H-alpha widths, variability tables and epoch photometry; WISE 3.4 micron fluxes as listed in DESI DR1
  usage_rules: 'Public data. This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI), DR1 (CC BY 4.0): DESI Collaboration et al. 2026, AJ 171, 285; full acknowledgement text in README.md; stellar temperatures, gravities, metallicities and velocities from its stellar catalogue (Koposov et al. 2026, Open Journal of Astrophysics 9, arXiv:2505.14787); spectra processed by the DESI pipeline (Guy et al. 2023, AJ 165, 144); Milky Way Survey (Cooper et al. 2023, ApJ 947, 37); the attached profiles were averaged in steps of 2 angstroms and divided by the surrounding spectrum. SDSS, SDSS-II and SDSS-III (www.sdss.org), Data Release 17. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). WISE: Wright et al. 2010, fluxes from the DESI Legacy Imaging Surveys (Dey et al. 2019). SPARCL is run by the Astro Data Lab at NSF NOIRLab. This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, and of the AAVSO International Variable Star Index (Watson et al. 2006).'
known_check:
  date: '2026-12-27'
  sources:
  - 'Lists of H-alpha emission stars, all 112 by position (VizieR copy at Harvard; a known row came back from each): LAMOST low resolution (Hou et al. 2016; Skoda et al. 2020; Anusha et al. 2021; Shridharan et al. 2021; Zhang et al. 2022), LAMOST medium resolution (Tan et al. 2025; Yu et al. 2025), Gaia spectra (Malhotra et al. 2026)'
  - AAVSO VSX, all 112 stars by position (VizieR copy at Harvard; on 2026-12-26)
  - Gaia DR3 and DR4 emission-line classes and Gaia DR4 variability tables, all 112 stars by number
  - 'NASA ADS: abstracts by topic, full texts by all 112 Gaia numbers and by short names (this misses tables that are only online)'
  - arXiv, Crossref titles, web search (on 2026-12-26)
  - Skydex (2,900 entries with their code files, pull requests); tables in 4,409 Zenodo records (our own index, not all of Zenodo) by Gaia number; GitHub by topic and eight of the stars by number
  result: 'Eight of the 112 are in the LAMOST low-resolution lists, all eight in Zhang et al. 2022 (ApJS 259, 38). No earlier report of extra H-alpha light found for the other 104, and no list of field blue stragglers with it. None of the 112 has an emission-line class in Gaia DR3 or DR4. 37 are in VSX as variable stars; one of them, Gaia DR3 5751208358942892928, carries the group class BE|GCAS|SDOR|WR, which are emission-line stars (the name of a class in Gaia''s light-curve classifier, so probably not from a spectrum). Gaia DR4 lists eclipse periods for 15, two of them not in VSX (4427140348985408384 and 1090699630492561024). Two are in a table of periodic variables by Deepnil Ray (Zenodo 24867256), one, a known eclipsing star, in a table by Stuart Stahl (Zenodo 25159646), and one, a known RS CVn star, among the recovered controls of a Skydex entry by Brian Jordan (desi-dr1-gaia-dr4-compact-binary-survey). Not checked: SIMBAD (offline) and newer lists that we could not read (not in the VizieR copy, or its database was down): Edwin et al. 2024, An et al. 2026, He et al. 2026, Liu et al. 2026 and Tan et al. 2026. A paper by Lin et al., "Blue-straggler Binaries Caught Across Their Life Cycle" (ApJ), is not in ADS yet; its model files (Zenodo 24734856) are named HSC1224, so it is probably about that star cluster.'
reported_to: not yet
---

## Plain-language summary
Blue stragglers look too hot and blue for their age. Of 15,182 stars that look like them in the DESI tables, 112 are brighter in one hydrogen line, H-alpha, than their other lines predict; eight were already listed for it. About half of those we could test vary on a steady cycle, against 7 in 100 similar stars, and mostly the way a cool, stretched companion would cause. A companion's own light may explain the line in half of them.

## Methods
DESI stars listed at 6,800 to 9,500 K with high gravity and [Fe/H] below -1. Each star's other lines predict its H-alpha line (method 1). Six bad spectra were removed by eye. A star passes the companion test if the added light of a cool star could not by itself explain the extra light. The test is not perfect: of the made-up companions that method 2 flagged, up to about 1 in 7 also passed its companion test (6 of 25 in one small set).

Method 2, with its own code, was run blind on objects DESI labels as stars. DESI labels 79 of the 112 as galaxies, so we then ran it unchanged on such objects too.

## Results
Share with extra light, without Gaia DR3 variables (horizontal-branch stars are as hot, with lower gravity; "chance" is how often luck alone would give such a difference):

| | Blue stragglers | Horizontal branch | Chance |
| --- | --- | --- | --- |
| Method 1 | 79 of 13,474 (0.59%) | 2 of 4,513 (0.04%) | 4e-8 |
| Method 2, blind run | 51 of 12,325 (0.41%) | 10 of 4,244 (0.24%) | 0.11 |
| Method 2, all objects | 129 of 12,903 (1.00%) | 20 of 4,346 (0.46%) | 0.0006 |
| Same, companion test passed | 69 (0.53%) | 11 (0.25%) | 0.02 |

Method 2 finds clearly more among blue stragglers only with the "galaxies" added, and not significantly among stars that move like the halo (0.72%, chance 0.08).

- **ZTF cycles** (3 hours to 20 days searched): 54 of 98 repeat, against 15 of 207 similar stars; 52 of the 54 change over 10% more in red than in green. The orbit is probably twice the cycle: 1 to 5 days for 46. A second search, on 69 stars that method 2 flagged (28 of them on this list) and its own comparison stars, finds a cycle in 35 of 64 against 37 of 140; 18 of those 37 are pulsators faster than 0.1 day, which the first search does not cover.
- **Gaia DR4** calls 100 of the 112 variable, against 92 of the 207, and shows our cycle in 21 of the 22 stars tested.
- **Infrared:** 62 of 75 are over 0.25 magnitudes too bright, against 1,218 of 12,291 other blue stragglers.

Cycles and infrared are signs of companions, not of gas: stars that pass both companion tests have them no more often than the rest.

## Ruled out

| Other explanation | Test |
| --- | --- |
| Error of one method | method 2 scores 104 of 108 above 5 sigma (93 of 97 good spectra), a simpler third one 108 of 112; method 2 also flags 77 stars not on this list |
| Chance | a line that is too deep instead occurs 6 times in 15,182 |
| One bad night | 29 have older SDSS spectra: 21 above 5 sigma |
| Galaxies | DESI's redshifts for the 79 are near zero and match the stars |
| Gas cloud in front | the light is centred nearer the star's velocity than zero in 45 of the 46 stars faster than 100 km/s |

## Limits
- Gas is not proven: a cool or magnetically active companion (RS CVn type; VSX lists 5) can also fill in the line. Any gas may be the hot star's own disc and not come from a companion: Zhang et al. call five of the eight candidate classical Ae/Be stars.
- Gaia's own H-alpha widths disagree: weaker than in similar stars in DR3 (chance 0.0004), not in DR4 (0.4). For the first, second and fourth stars of the figure DR4 even gives a stronger dark line than its model (by 1.8, 3.3 and 2.1 times the error), where DESI shows a bright peak. We cannot explain that.
- "Metal-poor" is DESI's listing. All 112 are hotter than the 6,600 K up to which its catalogue paper corrects [Fe/H]. 2.9% of disk-like stars are flagged against 0.45% of halo-like ones: some are probably ordinary pairs.

## Earlier work
Eight of the 112 are on LAMOST lists of H-alpha emission stars: all in Zhang et al. (2022, ApJS 259, 38), two of them only as candidates (Gaia DR3 3432018141858485248 and 4014634819245531008), some already in Hou et al. (2016), Skoda et al. (2020), Anusha et al. (2021) or Shridharan et al. (2021). For one of them, Gaia DR3 3809137431748826240, Hou et al. already quote SIMBAD's class "blue straggler". Zhuang et al. (2025, arXiv:2504.10818) found 23 eclipsing pairs with gas discs. Carney et al. (2005, arXiv:astro-ph/0412110) found signs of past mass transfer in metal-poor field blue stragglers, in wider pairs.

## Corrections
- 2026-12-27: Title, short description, claim and kind now state only what was measured. They no longer call the 112 stars candidate blue stragglers or probable close pairs; what makes the extra light is left open. Added: the range of cycles searched, and a second search with a smaller contrast (35 of 64 against 37 of 140), which only the attached README had given. The measurements are unchanged.
