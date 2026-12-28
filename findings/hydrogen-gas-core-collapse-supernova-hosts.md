---
id: hydrogen-gas-core-collapse-supernova-hosts
name: "Hydrogen gas helps predict where massive stars explode"
short_description: "Gas-rich galaxies host more core-collapse supernovae than their mass and measured star formation predict"
claim: "Among 22,420 ALFALFA galaxies, the rate of core-collapse supernovae in the ZTF Bright Transient Survey rises by a factor of 4.4 (95 % range 3.1-6.3) for ten times more atomic hydrogen, at fixed stellar mass, infrared star formation rate, distance and inclination. Adding ultraviolet star formation and colour lowers the factor to 2.1 (1.3-3.2). The excess comes from supernovae more than 4 kpc from the galaxy centre. For type Ia supernovae the factor is 1.3 (0.7-2.4)."
claim_type: measurement
kind: multiwavelength coupling
hunt: multiwavelength-galaxy-connections
uat:
  - Core-collapse supernovae
  - H I line emission
  - Star formation
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-27"
viewer: data-plot
summary_rows:
  - label: Core-collapse supernovae
    value: "2.1 times as many for ten times more gas"
    dim: "95 % range 1.3-3.2; 322 supernovae, full model"
  - label: Infrared star formation only
    value: "4.4 times as many"
    dim: "95 % range 3.1-6.3; 429 supernovae"
  - label: Type Ia supernovae
    value: "1.3 times as many, consistent with no effect"
    dim: "95 % range 0.7-2.4; 181 supernovae, full model"
  - label: Random test
    value: "3 of 4,000 random exchanges are as strong"
    dim: "full model"
viewer_data:
  plot:
    mode: scatter
    title: "Observed over expected number of supernovae"
    x_label: "Gas excess of the galaxy group (log10; 0 = normal for its type)"
    y_label: "Observed / expected (1 = gas plays no role)"
    series:
      - label: "Core collapse, infrared star formation only"
        points: [[-0.34, 0.55], [-0.11, 0.75], [0, 0.76], [0.12, 1.27], [0.33, 1.55]]
      - label: "Core collapse, infrared + ultraviolet + colour"
        points: [[-0.33, 0.75], [-0.11, 0.87], [0, 0.8], [0.12, 1.28], [0.32, 1.21]]
      - label: "Type Ia, infrared + ultraviolet + colour"
        points: [[-0.33, 0.95], [-0.11, 0.78], [0, 1.14], [0.12, 0.82], [0.32, 1.29]]
reproduce:
  command: "python findings/code/hydrogen-gas-core-collapse-supernova-hosts/build_galaxies.py && python findings/code/hydrogen-gas-core-collapse-supernova-hosts/analyze.py"
  files:
    - path: findings/code/hydrogen-gas-core-collapse-supernova-hosts/analyze.py
      label: "Repeats the main fits, the counts and the random test"
    - path: findings/code/hydrogen-gas-core-collapse-supernova-hosts/build_galaxies.py
      label: "Rebuilds the table of 22,420 galaxies from the public catalogue and checks its checksum"
    - path: findings/code/hydrogen-gas-core-collapse-supernova-hosts/supernovae.csv
      label: "680 supernovae with host galaxy and distance from its centre"
  data_inputs: "ALFALFA-SDSS galaxy catalogue (VizieR J/AJ/160/271); ALFALFA alpha.100; FASHI DR2; ZTF Bright Transient Survey explorer, redshift up to 0.065"
credit:
  observed_by: "Arecibo (ALFALFA), FAST (FASHI), Zwicky Transient Facility, SDSS, GALEX, WISE"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance"
  found_by: "SputnikKaputtnik"
data:
  survey: "ALFALFA, ZTF Bright Transient Survey, FASHI"
  release: "Durbala et al. 2020; ZTF BTS list of 2026-12-27; FASHI DR2"
  usage_rules: "Public catalogue data; credit ALFALFA, SDSS, FASHI and the ZTF Bright Transient Survey."
known_check:
  date: "2026-12-27"
  sources: ["Skydex", "arXiv"]
  result: "Searches of Skydex findings and follow-ups and of arXiv abstracts found no earlier test of the supernova rate against atomic gas at fixed stellar mass and star formation. That gas and star formation are linked is long known."
reported_to: "not yet"
---

## Plain-language summary

Massive stars live only briefly and then explode. Counting these explosions shows how many massive stars a galaxy forms. We found that galaxies with more hydrogen gas host more such explosions, even when their mass and measured star formation are the same. Radio waves from cold gas therefore help predict where bright supernovae appear. One likely reason is that common methods miss part of the star formation in gas-rich galaxies.

## Introduction

Two main kinds of supernova trace different stars. Core-collapse supernovae come from young, massive stars. Type Ia supernovae come from white dwarfs, which are mostly much older. If hydrogen gas carries extra information about recent star formation, it should matter mainly for the first kind.

## Methods

We used galaxies from [Durbala et al. (2020)](https://arxiv.org/abs/2011.02588), who combined ALFALFA gas masses with SDSS, WISE and GALEX data. We kept 22,420 galaxies with recession velocities of 1,000-17,000 km/s.

Supernovae came from the [ZTF Bright Transient Survey](https://sites.astro.caltech.edu/ztf/bts/bts.php). We assigned each one to the nearest galaxy within 30 kiloparsecs and at matching redshift. Shifting all supernovae on the sky gave only 0-6 accidental matches, against 788 real ones before the galaxy cuts.

We then fitted the number of supernovae per galaxy. The model includes stellar mass, star formation, distance and inclination, with curved terms. The last step adds the gas mass. The full model uses infrared and ultraviolet star formation and the galaxy colour. It covers 15,454 galaxies.

## Results

| Supernovae | Model | Number | Factor in rate for ten times more gas |
|---|---|---|---|
| Core collapse | infrared only | 429 | 4.4 (3.1-6.3) |
| Core collapse | full | 322 | 2.1 (1.3-3.2) |
| Type Ia | infrared only | 251 | 1.6 (1.0-2.7) |
| Type Ia | full | 181 | 1.3 (0.7-2.4) |

**Gas adds information.** In the full model, the two most gas-rich fifths of the galaxies host 182 core-collapse supernovae, where 147 are expected without gas. The other three fifths host 140 instead of 175.

**Better star formation data halve the effect.** For the same galaxies, the factor falls from 3.9 to 2.1 when ultraviolet light and colour are added. Infrared light alone therefore misses star formation in gas-rich galaxies.

**The excess lies in the outer parts.** Beyond 4 kiloparsecs the factor is 4.2 (2.3-7.9). Closer in it is 1.0 (0.6-1.9). Gas-rich galaxies also tend to have larger discs, which may explain part of this.

**A second telescope agrees.** With gas masses from FAST, the factor is 1.8 (1.2-2.7). The effect also has the same sign in both halves of the sky, before and after 2022, and for galaxies without close gas-rich neighbours.

## Discussion

The simplest explanation is that gas helps to correct imperfect star formation rates. Infrared light needs dust, which is scarce in gas-rich outer discs. The remaining factor of 2.1 could have the same cause, because ultraviolet rates have errors too. It does not show that gas directly raises the supernova rate.

Hidden supernovae are another possibility: dust in gas-poor, dense centres can block them. This should affect type Ia supernovae as well. In the infrared model the two kinds differ by 3.2 sigma. In the full model the difference is only 1.2 sigma, so it is not established there.

The full model gives 3.3 sigma and was chosen after the first result. The sample contains only galaxies detected in hydrogen. A larger supernova sample from Rubin could settle whether the remaining effect is real.
