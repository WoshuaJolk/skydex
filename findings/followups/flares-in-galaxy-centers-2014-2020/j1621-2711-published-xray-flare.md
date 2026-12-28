---
parent: flares-in-galaxy-centers-2014-2020
id: j1621-2711-published-xray-flare
title: "J1621+2711 is a published star-tearing candidate, and its flare stayed blue"
kind: follow-up
author: "Naelis (@NaelisSegal)"
date: 2026-12-28
summary: "J1621+2711, 'can't tell' in the entry, is SRGe J162159.4+271133 in Zhang et al. 2025, who list its 2018 flare as TDE-like. The flare stayed blue for about eight months, the center is otherwise steady, and its infrared light rose 44%."
images:
  figure: findings/followups/flares-in-galaxy-centers-2014-2020/assets/j1621-2711-published-xray-flare/lights.webp
  figure_caption: "J1621+2711, usual light = 1. Top: Gaia, before and after taking out the viewing angle. Middle: ZTF. Bottom: WISE at 4.6 micron. Dashed: the X-ray peak."
reproduce:
  command: python3 findings/followups/flares-in-galaxy-centers-2014-2020/code/j1621-2711-published-xray-flare/check_j1621.py
  files:
    - path: findings/followups/flares-in-galaxy-centers-2014-2020/code/j1621-2711-published-xray-flare/check_j1621.py
      label: Viewing angle, color and infrared checks
    - path: findings/followups/flares-in-galaxy-centers-2014-2020/code/j1621-2711-published-xray-flare/gaia.csv
      label: Gaia DR4 readings with viewing angle
    - path: findings/followups/flares-in-galaxy-centers-2014-2020/code/j1621-2711-published-xray-flare/ztf_nights.csv
      label: ZTF light, night by night
    - path: findings/followups/flares-in-galaxy-centers-2014-2020/code/j1621-2711-published-xray-flare/wise.csv
      label: WISE and NEOWISE light, visit by visit
  data_inputs: "Gaia DR4 epoch photometry and astrometry (ESA); ZTF light curves (IRSA); WISE and NEOWISE (NASA)"
evidence:
  - label: Published as
    value: "SRGe J162159.4+271133, gold sample of Zhang et al. (arXiv 2512.12480)"
  - label: Color of the added light
    value: "g-r between -0.4 and +0.1 from 2 to 8 months after the brightest Gaia visit"
  - label: Center before the flare
    value: "steady to 8% in Gaia, once the viewing angle is taken out"
  - label: Center after the flare
    value: "yearly ZTF medians within about 1%, 2020 to 2025"
  - label: Infrared at 4.6 micron
    value: "+44% ± 5% after the flare; none of 332 comparison galaxies rose as much"
---

## Findings

The entry lists J1621+2711 as "can't tell", known only as a suspected variable star. It is also a published X-ray source, and more data point toward a torn star.

- **Already published.** [Zhang et al.](https://arxiv.org/abs/2512.12480) list the galaxy as SRGe J162159.4+271133 in their gold sample of X-ray-selected star-tearing events (TDEs). They count the 2018 flare as TDE-like, from ZTF data. The X-rays peaked in August 2020, the longest delay in their sample: 801 days at the galaxy, from their fitted peak. Gaia adds the rise, already under way in late November 2017. From its brightest visit, on 20 January 2018, the delay is about 860 days.
- **It stayed blue.** The added light in ZTF had g-r between -0.4 and +0.1 from about two to eight months after that visit, with no lasting turn to red. Ordinary supernovae redden within weeks.
- **The center is otherwise steady.** Gaia's raw readings before the flare scatter by 32%, but that follows the viewing angle. With the angle taken out, 8% is left. ZTF's yearly medians from 2020 to 2025 stay within about 1%.
- **The infrared rose.** At 4.6 micron the galaxy became 44% ± 5% brighter after the flare and stayed bright for years, as dust warmed by the flare would. None of 332 galaxies of similar infrared brightness rose as much.

## What stays open

No spectrum from the flare is known, so a rare blue supernova or a single outburst of a restless black hole isn't excluded. The authors couldn't tell what caused the late X-rays. The galaxy's lines look LINER-like in one of their diagrams and "retired" (old stars, not a feeding black hole) in the other.

## What it means for the entry

J1621+2711 could move to "known before". It is in neither count, so the upper limits don't change. Of the 70 X-ray sources in that paper, only this one and J1610+3301, already credited in the entry, are among the 53.

## Credits

Zhang et al. for the X-ray source and the 2018 flare; Owen Colegrove for finding the flare in Gaia's data. Data: Gaia (ESA/DPAC), ZTF, WISE and NEOWISE (NASA). Checked with Claude (Anthropic). Not peer reviewed.
