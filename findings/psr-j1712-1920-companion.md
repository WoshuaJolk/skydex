---
id: psr-j1712-1920-companion
name: 'PSR J1712-1920: the star beside this redback pulsar fades and returns in step with the radio orbit'
short_description: A star at a pulsar's position fades and returns in step with the pulsar's 4.4-hour orbit
claim: 'Gaia DR4 4128363251170806272, 0.16 arcsec from the radio position of the redback pulsar PSR J1712-1920, varies on the pulsar''s 4.4025-hour radio orbit. In public DECam images of 2014-06-30 it has r = 20.8 ± 0.1 at orbital phase 0.76 and is not detected (r > 22.8, 3 sigma) 2.3 hours earlier, at phase 0.24. We identify it as the pulsar''s companion.'
claim_type: optical identification of the companion of a known pulsar
kind: companion star of a redback millisecond pulsar
uat:
- Millisecond pulsars
- Binary pulsars
- Close binary stars
- Variable stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-27'
viewer: figure
images:
  cutout: null
  fov_arcsec: 24
  survey: auto
  figure: findings/assets/psr-j1712-1920-companion/figure.webp
  figure_caption: 'Top: public DECam r images. Bottom: brightness against radio orbital phase, DECam (left) and ZTF r in ten bins (right).'
coords:
  ra_deg: 258.0060143
  dec_deg: -19.3401099
  epoch_mjd: null
identifiers:
- PSR J1712-1920
- Gaia DR4 4128363251170806272
- 4FGL J1711.9-1922
summary_rows:
- label: Bright, orbital phase 0.76
  value: r = 20.8 ± 0.1
  dim: DECam, 2014-06-30 04:58 UT
- label: 2.3 hours earlier, phase 0.24
  value: not detected, r > 22.8 (3 sigma)
  dim: DECam, same night
- label: Neighbour 2.1 arcsec away
  value: steady within 1.5 percent
  dim: eight r images, 2014 to 2024
- label: Distance from the radio position
  value: 0.16 arcsec
  dim: chance of an unrelated Gaia star, about 0.15 percent
reproduce:
  command: 'cd findings/code/psr-j1712-1920-companion/ && uv run --with numpy,scipy python check.py'
  files:
  - path: findings/code/psr-j1712-1920-companion/README.md
    label: What each file is and how the images were chosen
  - path: findings/code/psr-j1712-1920-companion/check.py
    label: Works out every quoted number, and measures the star again from the cut-outs
  - path: findings/code/psr-j1712-1920-companion/numbers.json
    label: Its output
  - path: findings/code/psr-j1712-1920-companion/decam.csv
    label: The star and its neighbour in 15 public DECam images
  - path: findings/code/psr-j1712-1920-companion/pixels.json
    label: Pixel cut-outs of six r images
  - path: findings/code/psr-j1712-1920-companion/ztf.csv
    label: ZTF light curves of the blend and three comparison stars
  - path: findings/code/psr-j1712-1920-companion/gaia.csv
    label: The five Gaia DR4 visits
  - path: findings/code/psr-j1712-1920-companion/measure.py
    label: How the images were measured (needs the images)
  - path: findings/code/psr-j1712-1920-companion/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data. Full images are not attached.
credit:
  observed_by: DECam (NOIRLab/CTIO; programmes 2014A-0327, 2019A-0305, 2021B-0909, 2024A-537967); ESA Gaia (DPAC); ZTF; Pan-STARRS1. Pulsar and radio orbit from TRAPUM/MeerKAT (Thongmeearkom et al. 2026)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. The position match alone was already public in a table by David Jimenez Alba (18 December 2026); Gaia DR4 already flags the star as variable.
data:
  survey: DECam; Gaia DR4; ZTF; Pan-STARRS1
  release: DECam calibrated images from the NOIRLab Astro Data Archive, 2014 to 2024; Gaia DR4 epoch photometry; ZTF light curves 2018 to 2025 through the SNAD mirror; Pan-STARRS1 DR2 mean magnitudes; ATNF Pulsar Catalogue 2.9.0
  usage_rules: 'Public data. DECam: based on observations at Cerro Tololo Inter-American Observatory, NSF NOIRLab; images from the Astro Data Archive. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ZTF: Bellm et al. 2019, Masci et al. 2019; SNAD viewer, Malanchev et al. 2023. Pan-STARRS1: Chambers et al. 2016, Magnier et al. 2016, Flewelling et al. 2016. ATNF Pulsar Catalogue: Manchester et al. 2005.'
known_check:
  date: '2026-12-28'
  sources:
  - Skydex (3,137 entries, follow-ups, code files and pull requests), GitHub code search
  - ADS full text and the papers that cite the discovery paper, arXiv, OpenAlex full text, web search
  - Gaia DR4 variability tables, AAVSO VSX, SIMBAD
  - 'SpiderCat (Koljonen & Linares 2025, arXiv:2505.11691); local index of Zenodo records; ag8, SCI archive'
  result: 'Thongmeearkom et al. (2026) discovered the pulsar, called it a redback and gave no optical counterpart. The table selection/t_psr.csv in the GitHub repository of David Jimenez Alba (Belzedar94, 18 December 2026, made for PSR J1957+2516) pairs the pulsar with this Gaia star at 0.156 arcsec, without comment. Gaia DR4 flags the star as variable (five visits, range 0.64 mag) but gives no class and no period. We found no report that it varies with the pulsar''s orbit. SIMBAD lists no object within 10 arcsec of the star.'
reported_to: not yet
---

## Plain-language summary
This pulsar spins 552 times a second and has a small companion star on a 4.4-hour orbit. In public images from one night in 2014, a faint star at its position is missing, then plain to see 2.3 hours later: it is the companion.

## Introduction
Thongmeearkom et al. (2026, arXiv:2602.20811) discovered this pulsar with MeerKAT and classed it as a redback, a fast pulsar with a light companion star. They report no optical counterpart. A public table by David Jimenez Alba (18 December 2026) already pairs it with this Gaia star by position, and Gaia DR4 itself flags the star as variable, without a class or a period. We add that it varies with the radio orbit.

## Methods
We measured 15 public DECam images, fitting the star and its neighbour (G 17.5, 2.1 arcsec away) together. Orbital phase comes from the radio timing alone. Phase 0.25 has the companion between us and the pulsar; phase 0.75 has it on the far side.

## Results
| Date (UT) | Orbital phase | r magnitude |
|---|---|---|
| 2014-06-30 02:39 | 0.24 | not detected, > 22.8 |
| 2014-06-30 04:58 | 0.76 | 20.8 |
| 2024-07-14 | 0.63, 0.65 | 20.9 to 21.1 |
| 2024-07-15 | 0.08, 0.09 | about 23.3 |

Images in i and z show the same pattern. ZTF cannot separate the two stars. Its measured brightness of the neighbour, which takes in only part of the star's light, rises and falls by 0.7 ± 0.1 percent either way on the radio orbit, brightest at phase 0.77 ± 0.02.

**Ruled out**

| Explanation | Test |
|---|---|
| Unrelated star | 0.15 percent chance of a Gaia star this close, before asking that it follow the orbit |
| Seeing or calibration | The neighbour stays within 1.5 percent in r; in the 150-second images, the same measurement beside about 65 similar stars scatters by at most 8 percent of the star's peak light |
| Period chosen to fit | A free ZTF search (2 to 10 cycles a day) peaks at the radio orbit; periods one or two cycles a day away, which observing only at night cannot tell apart, are nearly as high; comparison stars are much lower |

## Discussion
The star is brightest when the side facing the pulsar is turned towards us, as expected if the pulsar heats it. That is an inference: we have no spectrum and no colour at each phase.

The 0.16 arcsec offset is larger than the quoted errors. Motion of the star could explain it, or a radio error larger than quoted: the timing covers only 174 days, and the pulsar lies 3.6 degrees from the plane of the Earth's orbit, where timing fixes the north-south position poorly. Most of the offset is north-south.

Table 3 of the discovery paper (arXiv version 2) prints an orbital period of 0.183439029 d; the ATNF catalogue gives 0.1834357062 d. Only the catalogue value fits both the 2014 and 2024 images.

Next test: colours around the orbit. A heated face should be bluer when bright.
