---
id: j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik
name: 'J144352-761146 and TYC 4479-3-1 brightened in visible light when hot dust appeared; J135917-513701 had dust for two years'
short_description: 'Gaia shows a 14 percent flash in 2018 as dust appeared, a similar case, and a star with short-lived dust'
claim: 'The K dwarf J144352-761146 is known for hot dust that appeared in 2018, described with no optical change. Gaia DR4 epoch photometry shows that it was 14 percent brighter on 13 June 2018, equally in blue and red, 23 days after a normal measurement, and faded to 3 percent by the end of 2019. The color fits starlight scattered by fresh dust. TYC 4479-3-1, a star with known extreme debris dust, was 2.9 percent brighter in late 2015 and 1.3 percent in mid 2019, again without a change of color, while its infrared light rose. The young red dwarf J135917-513701 brightened by up to 0.45 mag at 4.6 micrometers between early 2019 and early 2021 and returned to normal, which points to short-lived warm dust. A collision of planetary bodies is possible in all cases but not proven.'
claim_type: discovery
status: candidate
kind: 'dust suddenly formed around stars'
uat:
- Debris disks
- Circumstellar dust
- Infrared excess
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/context.jpg
  figure: findings/assets/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/j144352.webp
  cutouts:
  - src: findings/assets/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/j135917.webp
    label: 'J135917-513701: infrared brightness, infrared color and visible light'
  - src: findings/assets/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/tyc4479.webp
    label: 'TYC 4479-3-1: visible and infrared light'
  cutout_label: 'J144352-761146 in the box, 2MASS near infrared, north up'
  fov_arcsec: 60
coords:
  ra_deg: 220.96636
  dec_deg: -76.19611
  epoch_mjd: 58282
identifiers:
- 'Gaia DR3 5792808347020475136'
- '2MASS J14435201-7611457'
- 'WISE J144352-761146'
- 'WISE J135917-513701'
- 'UCAC4 192-082893'
- 'TYC 4479-3-1'
summary_rows:
- label: 'J144352-761146, visible flash'
  value: '+13.9 % in G, +14.5 % in BP, +13.8 % in RP on 2018-06-13'
  dim: '+0.2 % on 21 May 2018'
- label: 'J144352-761146, fading'
  value: '+8 % in late July 2018, +4 to 5 % until early 2019, +3 % at the end of 2019'
  dim: 'Gaia DR4 epoch photometry ends there'
- label: 'J144352-761146, infrared'
  value: '4.6 micrometers from 11.26 to 10.82 mag between February and August 2018, still 10.89 in 2024'
  dim: 'NEOWISE; known since 2026'
- label: 'J144352-761146, star'
  value: 'K dwarf, G = 13.53, 248 pc'
  dim: 'Gaia'
- label: 'TYC 4479-3-1 (358.21130 +67.51030), visible'
  value: '+2.9 % in G, +2.8 % in BP and RP in late 2015; +1.3 % in mid 2019'
  dim: 'otherwise steady to 0.1 to 0.2 percent in Gaia DR4'
- label: 'TYC 4479-3-1, infrared'
  value: '4.6 micrometers from 9.47 (August 2015) to 9.30 mag (January 2016)'
  dim: 'NEOWISE; rise known since Moor et al. 2021'
- label: 'J135917-513701 (209.82154 -51.61701), infrared'
  value: '4.6 micrometers from 10.63 (mid 2018) to 10.22 (early 2019), 10.16 (mid 2019) and 10.65 mag (mid 2021)'
  dim: 'NEOWISE'
- label: 'J135917-513701, star'
  value: 'red dwarf, G = 15.03, 109 pc, probably 10 to 20 million years old'
  dim: 'listed as a member of Scorpius-Centaurus'
- label: 'dust temperature'
  value: 'about 1000 K, and 700 to 1000 K for the second star'
  dim: 'estimated by the search from two infrared bands'
reproduce:
  command: uv run --with numpy python findings/code/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/reproduce.py
  files:
  - path: findings/code/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/reproduce.py
    label: 'Prints the brightness of the three stars for every visit'
  - path: findings/code/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/j144352_gaia.csv
    label: 'J144352-761146, Gaia DR4 epoch photometry'
  - path: findings/code/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/j144352_neowise.csv
    label: 'J144352-761146, NEOWISE single exposures'
  - path: findings/code/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/j135917_gaia.csv
    label: 'J135917-513701, Gaia DR4 epoch photometry'
  - path: findings/code/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/j135917_neowise.csv
    label: 'J135917-513701, NEOWISE single exposures'
  - path: findings/code/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/tyc4479_gaia.csv
    label: 'TYC 4479-3-1, Gaia DR4 epoch photometry'
  - path: findings/code/j144352-761146-visible-flash-before-dust-j135917-513701-transient-dust-hendrik/tyc4479_neowise.csv
    label: 'TYC 4479-3-1, NEOWISE single exposures'
  repo: null
  data_inputs: 'Gaia DR4 epoch photometry; NEOWISE single exposures from IRSA'
credit:
  observed_by: 'ESA/Gaia/DPAC; NASA/JPL-Caltech/NEOWISE; 2MASS (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while searching infrared light curves of 53.8 million stars for dust that comes or goes'
data:
  survey: 'NEOWISE'
  release: 'NEOWISE'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'NED and VSX'
  - 'OpenAlex and arXiv'
  - 'Zenodo, record 23907718 (landing page only)'
  result: 'The infrared rise of J144352-761146 was published by Michael Daintith on Zenodo (10.5281/zenodo.23907718, 2026) with the statement that there was no optical change. The visible flash was not found there. The dust of TYC 4479-3-1 and its infrared rise are known (Moor et al. 2021), its brightenings in visible light were not found anywhere. A faint rise at ASASSN-21qj before its dust was noted by Marshall et al. 2023. J135917-513701 is listed as a young star; nothing was found on its dust.'
reported_to: not yet
---

## Plain-language summary

Hot dust close to a star disappears quickly. If it suddenly turns up, something must have been ground up shortly before, perhaps two young planets that collided. One star, already known for such dust, turns out to have flashed in visible light at the same time. Another star with known dust brightened twice for about half a year, more weakly. A third, young star was surrounded by dust for only about two years.

## Methods

The search went through the infrared light curves of 53.8 million stars. I downloaded the NEOWISE exposures and the Gaia DR4 epoch photometry of the stars again and compared every visit with the quiet years before.

## Results

- **The flash is real.** Three Gaia passages on 13 June 2018 agree, blue and red rise alike, and later visits show it fading. According to the search, 901 quiet neighbors changed by at most 1.5 percent at the same times.
- **It comes with the dust.** The infrared was normal in February 2018 and at its highest in August.
- **TYC 4479-3-1 repeats the pattern.** Both brightenings fall into the half year in which the infrared light rose. In a separate check 27 quiet neighbors stayed below 0.5 percent, and NEOWISE shows another rise of the dust by 7 percent in January 2024.
- **J135917-513701 is back to normal.** All visits from mid 2021 to 2024 agree with those before 2019.

## Discussion

- **Not only dust.** A star that swells for a short time, for example after swallowing a planet, could also brighten without a change of color.
- **Probably no impact flash at TYC 4479-3-1.** The extra light has the color of the star (5640 +- 160 K). Models of giant impacts (arXiv 2606.26026) expect 2000 to 3000 K, and it happened twice. Starlight scattered by dust fits, but the star itself could also have become brighter.
- **Thin sampling.** Gaia saw the peak on one day only. ASAS-SN is too noisy to settle it: one camera shows about 10 percent, another 4.5 +- 2.4 percent, diluted by a bright neighbor.
- **Not a law yet.** Among 16 other stars with new dust, two flashed, no more than chance allows (p = 0.15) with the test fixed beforehand. Moor et al. 2021 call TYC 4479-3-1 flat in ASAS-SN (scatter below 2 percent), which is close to the stronger brightening. At TYC 4479-3-1 only Gaia sees the brightenings, and infrared visits every six months do not show whether flash or dust came first.
- **J135917-513701 is young.** A remnant of its birth disk is not ruled out, there is only an upper limit at 22 micrometers. Its visible light varies by a few percent anyway.
- **No spectra** of J144352-761146 or J135917-513701 were found.

Spectra in the mid infrared would show whether the dust is made of freshly crushed rock.
