---
id: h-alpha-side-of-close-pairs-gaia-dr4
name: 'H-alpha in close pairs of stars: the side with the stronger line for 111 pairs in Gaia DR4'
short_description: Gaia's own spectra show which side of over 100 very close star pairs has more hydrogen glow for its brightness
claim: "In 112 of 251 close star pairs with H-alpha emission, selected from the list of Marquart (2026), the H-alpha feature in Gaia DR4's per-visit red spectra moves with the scan angle along the line joining the two stars. Most of the 112 are 40 to 146 mas apart. For 111 this shows on which side the star with more H-alpha light for its brightness lies; for V1016 Cyg it is not certain. We kept only pairs in which three separately written analyses of the same spectra find the same side; 99 of the 112 are above 3 sigma in both re-measurements. In all 84 pairs listed 0.6 mag or more apart, the stronger line is on the star listed as brighter (not certain for one of them, V1016 Cyg). Seven pairs point to the star listed as fainter. Their stars are close in brightness, so that order is not certain; the best case is Gaia DR4 5864320033538103808 ([SLN74] 949). The other star may have a weaker line."
claim_type: measurement of known close pairs in public data
kind: close pairs of stars with H-alpha emission
uat:
- Emission line stars
- Visual binary stars
- Be stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/h-alpha-side-of-close-pairs-gaia-dr4/figure.webp
  figure_caption: "Top: shift of H-alpha (times line height) on each Gaia visit against how far the fainter star leads along the scan, for two pairs. The points flatten toward the ends, where the straight line is only approximate. Bottom left: the slopes of all pairs in two of the analyses (axes linear inside ±0.01, logarithmic outside); V1016 Cyg, at -0.54 and -0.51, lies outside the frame. Bottom right: four systems whose emitting star was known. Analysis 4 misses the widest one. mas = 0.001 arcsec."
identifiers:
- Gaia DR4 5864320033538103808
- Gaia DR4 511918290185716992
summary_rows:
- label: Pairs with a measured side
  value: 111 of 251 selected, most 40-146 mas apart
  dim: a 112th, V1016 Cyg, is not certain; 7 are listed at 35-38 mas, where the separation is uncertain
- label: Shift along the pair above 4 sigma
  value: 159 of 251 with emission, 6 of 234 without
  dim: first analysis; the 112 also pass a size limit
- label: Two re-measurements
  value: same side in all 112
  dim: 99 above 3 sigma in both; same spectra, separate programs; two pairs that failed here were taken out
- label: Listed 0.6 mag or more apart
  value: 84 pairs, always the brighter star
  dim: one of them, V1016 Cyg, is not certain; in the other 28 only the direction on the sky is firm
- label: nu Gem, emitting star known
  value: measured 114 to 117°, published 115 to 129°
  dim: errors 3 to 10°; the only test of the full direction with real H-alpha
reproduce:
  command: 'cd findings/code/h-alpha-side-of-close-pairs-gaia-dr4/ && uv run --with numpy --with pandas python check_numbers.py'
  files:
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/README.md
    label: What each file is, selection, method, rules, known systems
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/emission_pairs.csv
    label: All 251 emission pairs, three analyses, the 112 marked
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/control_pairs.csv
    label: The control pairs, one Be star among them marked
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/check_numbers.py
    label: Recomputes the quoted numbers
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/visits_emission.csv
    label: H-alpha shift on every visit, emission pairs (second analysis)
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/visits_control.csv
    label: The same for the control pairs
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/truth_cases.csv
    label: The four known systems in all analyses
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/single_stars.csv
    label: 260 emission-line stars without a listed pair
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/order_test/resolved_pairs.csv
    label: Test of which star is brighter, 71 pairs that Gaia resolves (planted pairs in the same folder)
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/make_figure.py
    label: Draws the figure
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/first_analysis/lsffit.py
    label: First analysis, the fit (other scripts in the same folder)
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/second_analysis/my.py
    label: Second analysis, from spectra to shifts (needs the Gaia files)
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/third_analysis/seven_pairs.csv
    label: Third analysis of seven pairs (scripts in the same folder)
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/fourth_analysis/measure.py
    label: Fourth analysis, all pairs, and a simulation of wide pairs in the same folder
  - path: findings/code/h-alpha-side-of-close-pairs-gaia-dr4/equal_lines/twins2.csv
    label: Test with the same line on both stars, analyses 1 and 2 (analysis 4 in twins.csv, scripts in the same folder)
  repo: null
  data_inputs: Gaia DR4 per-visit prism spectra and scan law from ESA's file server, and the pair catalogue of Marquart (2026). The spectra are not attached.
credit:
  observed_by: ESA Gaia (DPAC)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. The pairs, their separations, angles and brightness ratios are from Marquart (2026, arXiv:2612.32202). Finding companions from the position of H-alpha is an established ground-based method, spectro-astrometry (Bailey 1998). The emitting stars of the test systems are from Niemela et al. 1998 and Lepine et al. 2001 (WR 146, WR 86), Klement et al. 2021 (nu Gem), Schnerr et al. 2006 and Wheelwright et al. 2009 (beta Cep).
data:
  survey: Gaia
  release: Gaia DR4 per-visit BP/RP spectra, scan law and H-alpha widths, Gaia DR3 H-alpha widths; Marquart (2026) catalogue of close pairs and its test fits
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Close pairs: Marquart 2026, doi:10.5281/zenodo.25374000 (CC BY-NC 3.0 IGO). Washington Double Star Catalog, U.S. Naval Observatory. Star names through VizieR, CDS, Strasbourg.'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries (copy of 2026-12-27, 2,920 entries) and pull requests
  - ADS abstracts and full text, arXiv, GitHub, a local index of Zenodo records
  - VizieR (spectral types, H-alpha star lists, variable stars, double stars) for the seven pairs on the fainter side and the five brightest pairs
  - ADS for Z CMa, HD 50820, HD 54309, HD 59281, HD 172579 and V1016 Cyg
  result: "We found no earlier use of Gaia's per-visit spectra to locate an emission line in a pair, and no paper that says which star emits in [SLN74] 949 (type B5/8) or [B60] +63 358 (type B, an H-alpha star in Kohoutek & Wehmeyer 1997). Among the 112 are known emission-line systems: Z CMa (the north-west star is a Herbig Be star, Bonnefoy et al. 2017; our side agrees, but we used this star to develop the method), HD 54309 (Be star with a speckle companion, Mason et al. 1997), HD 50820 (Be star and K giant, Hendry 1982), HD 59281 and HD 172579 (Be stars in visual pairs, emitting star not known to us) and V1016 Cyg (symbiotic star). SIMBAD was offline and the other names were not searched one by one, so more may be known."
reported_to: not yet
---

## Plain-language summary
Two stars very close together look like one point to Gaia. In some pairs a star glows in a red line of hydrogen, H-alpha. Gaia scans each pair in many directions, and its prism spreads the light along the scan. The line then shifts slightly toward the star that has more of this glow for its brightness. For 111 pairs this shows on which side that star lies; for one more it is not certain.

## Results
We selected 251 pairs with H-alpha emission from Marquart (2026) and compared the place of the line with the rest of the red spectrum on each visit. 114 pairs pass 4 sigma and a size limit (see the README). We took out two that later analyses did not confirm: HD 87643 (shift across the pair) and Hen 3-1121 (no shift). That leaves 112.

"Stronger" means relative to each star's own light. In all 84 pairs listed 0.6 mag or more apart, the stronger line is on the star listed as brighter (V1016 Cyg is not certain, see Limits). Seven pairs point to the star listed as fainter. There both stars may emit; in [SLN74] 949 they may give about equal H-alpha light.

| Gaia DR4 | Name | Separation (mas) | Direction | Fainter star? |
|---|---|---|---|---|
| 5864320033538103808 | [SLN74] 949 | 86 | 25-28° | probably |
| 511918290185716992 | [B60] +63 358 | 49 | 189-194° | perhaps |
| 523332079875560192 | BD+62 196 | 46 | 124-126° | open |
| 5854521048469582208 | Hen 3-986 | 42 | 108-110° | open |
| 465170418726583296 | GGA 185 | 49 | 104-113° | open |
| 2057727249651548544 | none found | 42 | 62-71° | open |
| 425274403098086528 | VES 693 | 95 | 116-125° | open |

The direction is where the star with the stronger line lies as seen from the other, from north through east. It is the range of our analyses, each with an error of 2 to 9°. Marquart's order is not always right: in 71 wider pairs that Gaia itself resolves, it is the reverse of Gaia's in 1 of 48 listed 0.6 mag or more apart, and in 4 of 23 closer ones.

## Ruled out

| Other explanation | Why not |
|---|---|
| Different colours of the stars | 159 of 251 pairs pass 4 sigma, but 6 of 234 without emission |
| Instrument effects | Pair turned by 90°: 2 of 251. Two places beside H-alpha: 7 and 2 |
| Wrong sign | Right for 50 of 55 stars with a neighbour that Gaia resolves, and for nu Gem |
| An error in one program | Two more programs agree on all 112, not on the two taken out. A fourth agrees on all seven it was given (four in the table) |

## Limits
- nu Gem is the only test of the full direction with real H-alpha. In WR 146 and WR 86 the feature is helium and carbon. One of four analyses misses WR 86 by 85°. A simulation shows why: that simple fit fails at 240 mas and works at 120.
- In 23 pairs with small shifts, a deeper absorption line in the other star may contribute.
- Emission from a much fainter star is diluted, so 84 to 0 is not a rate.
- In wide pairs, equal lines on both stars also give a small shift, mostly toward the brighter star. We simulated this for all 112, with the pair's own joint spectrum on both stars. In 106 it explains less than a quarter of the measured shift in all three analyses, and in five more up to 0.56 of it in one analysis. For V1016 Cyg it is 0.7 to 2 times the measured shift, so its side is not certain. Its listed companion is also not the one Hubble saw (Brocksopp et al. 2002).
- Five of the 112 are red (BP-RP above 1.7); molecular bands can imitate a line.
- Companions beyond about 0.3 arcsec are out of reach.

## Corrections
- 2026-12-27: The title counted 112 pairs. It now says 111, because the side is not certain for one of them, V1016 Cyg. The claim now says that the pairs come from the list of Marquart (2026). The measurements are unchanged.
