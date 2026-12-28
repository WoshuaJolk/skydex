---
id: hess-j1731-347-neutron-star-not-light
name: The lightest neutron star may be an ordinary one
short_description: "Its X-rays fit about 1.3 Suns, not 0.77. Whether it is truly light hangs on its distance, which is poorly known"
claim: "The published mass of 0.77 Suns for the neutron star in HESS J1731-347 is not robust, and archive data cannot settle whether the star is light. With dust, camera errors and distance free, a uniform carbon surface gives 1.32 Suns (68% range 1.08 to 1.51, 95% range 0.79 to 1.76); without the disputed camera and without an energy cut, 1.24 (0.94 to 1.43) at 2.5 kiloparsecs. Compared directly, a normal and a light star are about equally likely (between 3.4 to 1 and 1 to 1.5). The distance decides: near 1.8 kiloparsecs a small, light star wins, beyond about 2.9 a normal one. No pulses are seen (below 4.3% for periods of 0.15 to 1 second), which makes a normal star with one hot spot unlikely closer than 2 kiloparsecs."
claim_type: independent test of a published result
kind: compact-object
uat:
- Neutron stars
- Compact objects
- Supernova remnants
- Interstellar dust
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: '2026-12-25'
viewer: figure
images:
  cutouts:
  - src: findings/assets/hess-j1731-347-neutron-star-not-light/glow1_observed.webp
    label: "Chandra 2008 + 2021 · the real glow"
    crosshair: null
  - src: findings/assets/hess-j1731-347-neutron-star-not-light/glow2_paper.webp
    label: "Simulated · dust as in the 2022 paper"
    crosshair: null
  - src: findings/assets/hess-j1731-347-neutron-star-not-light/glow3_even.webp
    label: "Simulated · same dust, spread evenly"
    crosshair: null
  crosshair: false
  fov_arcsec: 144
  scale_label: '30" (1.2 light-years at 2.5 kpc)'
  figure: findings/assets/hess-j1731-347-neutron-star-not-light/why.webp
  figure_caption: "Move the dust, drop the soft light only one camera sees, and the lightest neutron star weighs about 1.4 Suns at the same distance. With the distance free as well: 1.32."
coords:
  ra_deg: 263.01421
  dec_deg: -34.75461
  epoch_mjd: null
identifiers:
- XMMU J173203.3-344518
- HESS J1731-347
- G353.6-0.7
summary_rows:
- label: mass, everything free
  value: "1.32 Suns"
  dim: "68% range 1.08 to 1.51, 95% range 0.79 to 1.76"
- label: without the disputed camera or any cut
  value: "1.24 Suns"
  dim: "68% range 0.94 to 1.43, at 2.5 kpc"
- label: published in 2022
  value: "0.77 Suns"
  dim: "68% range 0.60 to 0.97"
- label: normal against light star
  value: "about even"
  dim: "1 to 1.5 up to 3.4 to 1, depending on the radius allowed"
- label: pulses
  value: "none"
  dim: "below 4.3% for periods of 0.15 to 1 second (95%)"
- label: distance
  value: "2.6 kpc"
  dim: "68% range 2.35 to 3.3; no upper limit"
viewer_data: {}
reproduce:
  command: python3 findings/code/hess-j1731-347-neutron-star-not-light/reproduce.py
  files:
  - path: findings/code/hess-j1731-347-neutron-star-not-light/README.md
    label: What each file is, and the choices that matter
  - path: findings/code/hess-j1731-347-neutron-star-not-light/reproduce.py
    label: Glow test, masses and telescope comparison, from the tables
  - path: findings/code/hess-j1731-347-neutron-star-not-light/reproduce_output.txt
    label: Everything it prints
  - path: findings/code/hess-j1731-347-neutron-star-not-light/reproduce_second_round.py
    label: The mass with everything free, the dust cloud and the lamp
  - path: findings/code/hess-j1731-347-neutron-star-not-light/results_second_round.json
    label: What it prints
  - path: findings/code/hess-j1731-347-neutron-star-not-light/reproduce_third_round.py
    label: Odds of a normal against a light star
  - path: findings/code/hess-j1731-347-neutron-star-not-light/third_round/PLAN3.md
    label: The third round's tests, written before they were run
  - path: findings/code/hess-j1731-347-neutron-star-not-light/tables/odds_vs_distance.csv
    label: Odds against distance
  - path: findings/code/hess-j1731-347-neutron-star-not-light/tables/pulse_limits.csv
    label: Limits on pulses
  - path: findings/code/hess-j1731-347-neutron-star-not-light/tables/masses_third_round.csv
    label: All masses of the third round
  - path: findings/code/hess-j1731-347-neutron-star-not-light/tables/masses_free.csv
    label: All masses of the second round
  - path: findings/code/hess-j1731-347-neutron-star-not-light/second_round/PLAN2.md
    label: The second round's tests, written before they were run
  - path: findings/code/hess-j1731-347-neutron-star-not-light/PLAN.md
    label: The plan written before any mass was fitted
  - path: findings/code/hess-j1731-347-neutron-star-not-light/DEVIATIONS.md
    label: What was done differently, why, and what speaks against us
  - path: findings/code/hess-j1731-347-neutron-star-not-light/DECISION.md
    label: The second analysis, method fixed beforehand
  - path: findings/code/hess-j1731-347-neutron-star-not-light/fit_mass.py
    label: The second analysis (needs the archive data and XSPEC)
  - path: findings/code/hess-j1731-347-neutron-star-not-light/fit_xspec.py
    label: The 2022 recipe and the new dust in XSPEC
  - path: findings/code/hess-j1731-347-neutron-star-not-light/extract_xmm.sh
    label: How the spectra were taken from the public data
  - path: findings/code/hess-j1731-347-neutron-star-not-light/fit_rivals.py
    label: Rival models
  - path: findings/code/hess-j1731-347-neutron-star-not-light/rivals.csv
    label: How well the rivals fit
  - path: findings/code/hess-j1731-347-neutron-star-not-light/tables/masses.csv
    label: All masses
  - path: findings/code/hess-j1731-347-neutron-star-not-light/tables/telescope_bands.csv
    label: Soft light in each telescope
  repo: null
  data_inputs: "XMM-Newton 0405680201, 0694030101, 0722090101, 0722190201; XMM-Newton 0673930101 (pulses); Chandra 9139, 11234, 22423, 22968, 23146; Suzaku 401099010; XMM-Newton lamp exposure 0102641701; Swift 00037740001, 00037740002, 00037740003, 00043473001, 00043474001. All public."
credit:
  observed_by: "ESA XMM-Newton, NASA Chandra, JAXA/NASA Suzaku, NASA Swift, ESA Gaia, ESO VISTA (VVV)"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic). The first mass is by Doroshenko et al. (2022)."
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: XMM-Newton
  release: XMM-Newton Science Archive, Chandra Data Archive, HEASARC
  usage_rules: "Public archive data. The 2022 mass and radius samples in one picture are from Zenodo 8232233 (CC BY 4.0)."
known_check:
  date: '2026-12-25'
  sources:
  - OpenAlex, the 472 works listed as citing the 2022 paper, by title and abstract, and the arXiv full text of 356 of them
  - The works citing the paper on the star's dust glow, and those citing Alford & Halpern (2023)
  - arXiv and general web searches
  - Skydex, all entries, searched by name
  result: "Nobody has published that the place of the dust, or the disagreement between the cameras, lowers this mass. Closest is Alford & Halpern (2023), who note that the effect of the dust depends on where it is, and who blame the low mass on the distance and on the uniform carbon atmosphere. Landstorfer et al. (2022) had already found that the glow does not tell a thin sheet from evenly spread dust; what is new is the test of its strength and what that does to the mass. That the dust cloud lies in front of the remnant was said before (H.E.S.S. 2011, Cui et al. 2019); its distance from Gaia DR4 stars is new. XMM-Newton's calibration notes of 2025 already mention errors in the energy response below 2 keV; we found no published lamp measurement of this one. Suleimanov et al. (2017) had asked how well hot spots could hide on this star, with a pulse limit of 7 to 8%; the tighter limit and the direct odds between a normal and a light star are new."
reported_to: not yet
---

## Plain-language summary

In 2022 a neutron star was weighed at only 0.77 Suns, lighter than supernova theory allows, and well over a hundred papers have since used it to discuss exotic matter. We tested that weighing with all the X-ray data in the archives. Our best fit is about 1.3 Suns, but the more useful answer is this: the X-rays alone cannot say whether the star is light. Its distance can. If it is about 6,000 light-years away it is probably light and small. If it is 9,500 or more it is probably normal. In between, where it most likely is, both fit.

**Updates.** First version, 25 December 2026: 1.42 Suns at a fixed distance. Second, the same day: 1.26 with the distance free. This third version, 27 December: 1.32 with a better distance curve, plus three new tests.

## Introduction

The mass of the neutron star in the supernova remnant HESS J1731-347 comes from the colours of its X-ray light and its distance, assuming a surface of pure carbon ([Doroshenko et al. 2022](https://doi.org/10.1038/s41550-022-01800-1)). Theory makes nothing below about 1.17 Suns ([Suwa et al. 2018](https://arxiv.org/abs/1808.02328)).

## Methods

We refitted the XMM-Newton spectra together with XMM-Newton and Chandra images of the dust glow around the star. Mass, radius, distance, dust and camera errors were free, with two carbon atmosphere models. The new tests were fixed in writing first. We searched six observations for pulses. We refitted without XMM-Newton's disputed pn camera and without our energy cut. And we compared a normal star (1.17 to 2 Suns) directly with a light one (0.6 to 1), with uniform and patchy surfaces.

## Results

- **Why it looked light.** The 2022 dust sheet predicts 3,581 photons of glow; Chandra sees 1,117 ± 41. Around 1 keV the pn camera sees 1.37 times the light its MOS cameras predict, and [lamp exposures](findings/assets/hess-j1731-347-neutron-star-not-light/lamp.webp) show a flaw in its response file that explains a quarter to a half of that.

![Blue and orange rows: counting errors only. Green rows: camera errors included.](findings/assets/hess-j1731-347-neutron-star-not-light/steps.webp)

- **Without that camera and without our cut** MOS and Chandra give 1.24 Suns (0.94 to 1.43) at 2.5 kiloparsecs. So the cut did not make the star heavy. But these data alone favour neither 1.4 nor 0.77 Suns.
- **No hot spot in sight.** Closer than 2 kiloparsecs a normal star fits only with a hot or hydrogen patch. As the star turns, a hot patch must blink, typically by tens of percent. We find no pulses: below 4.3% for periods of 0.15 to 1 second. In our models one hot patch stays hidden in at most 7% of orientations. Two opposite patches hide more easily, on average in up to 15%.

![One hot patch that would fit a normal star at 1.8 kiloparsecs, seen from a typical direction.](findings/assets/hess-j1731-347-neutron-star-not-light/hot-patch.webp)

- **Normal or light?** Averaged over distance the odds are 1.4 to 1 for a normal star if both kinds have normal radii, 1 to 1.5 if light stars are small like quark stars, and 3.4 to 1 if any radius is allowed. The data cannot tell. At 1.8 kiloparsecs a small, light star wins by 450 to 1, or by 5 to 1 if the pulse searches are ignored. At 2.9 a normal star wins by 6 or 44 to 1.

![Odds against distance. Grey band: too close to call.](findings/assets/hess-j1731-347-neutron-star-not-light/odds.webp)

- **The distance.** A [dust cloud at 1.96 ± 0.08 kiloparsecs](findings/assets/hess-j1731-347-neutron-star-not-light/dust-wall.webp) lies in front of the remnant or touches it. A massive star 24 arcseconds away sits at 2.50 (+0.14, -0.12). We put the chance that the two stars belong together at about one half (0.2 to 0.96 for reasonable choices), lower than we first thought. A recent study argues for 1.81 ([Liu et al. 2026](https://arxiv.org/abs/2607.01886)). Nothing sets an upper limit.

![Mass and size in the 2022 paper (samples: Zenodo 8232233, CC BY 4.0) and with everything free.](findings/assets/hess-j1731-347-neutron-star-not-light/mass_radius.webp)

## Discussion

What speaks against us:

- **One planned check just failed.** With the distance free, the fit without pn gives 1.14 Suns over all energies and 1.30 from 1 to 5 keV. We had allowed a difference of 0.15 and got 0.153.
- **Our choices matter.** With only the pn flaw and the dust repaired, all light kept and the small 2022 errors, the star stays at 1.01 or 0.73 Suns, depending on the atmosphere model.
- **The fits lean heavy.** In the fit without pn, made-up stars of 0.77 Suns come out at about 1.0 on average.
- **The size is odd.** At 2.5 kiloparsecs uniform carbon wants 9 km. The usual 12 needs about 3 kiloparsecs.
- **Hidden patches.** A spot on the spin axis never blinks, and a strong magnetic field would change our prediction.
- **The odds are bare.** They do not count that light neutron stars would be rare, and they weigh all surfaces equally.

A distance good to 5% is worth more than new spectra if it comes out below 2 or above 2.9 kiloparsecs. At 2.5 it would leave the question open, and 200 ks of XMM-Newton pointed straight at the star would be needed too. We read the 2022 paper as a preprint.
