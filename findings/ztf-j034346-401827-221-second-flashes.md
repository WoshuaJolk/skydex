---
id: ztf-j034346-401827-221-second-flashes
name: "ZTF J034346.21+401827.0: flashes every 221 seconds, perhaps a white dwarf pulsar, perhaps one that swallows gas"
short_description: "A faint star pair in Perseus flashes every 221 seconds: perhaps a white dwarf pulsar, perhaps one that swallows gas."
claim: "Candidate. The very faint star ZTF J034346.21+401827.0 flashes every 221.446 s in both ATLAS and ZTF, and the flashes slow down by (1.3 ± 0.1) × 10⁻¹² s per second. It may be a white dwarf pulsar, of which three are known, or a white dwarf that swallows gas from its neighbour. Our light can't tell the two apart, and we found no spectrum. A different star of this sort, with a clock of 244 s, was published first by R. S. Waleed (25 December 2026, doi:10.5281/zenodo.25634976)."
claim_type: archival candidate
kind: white-dwarf-variable-candidate
uat:
- White dwarf stars
- Compact binary stars
- Periodic variable stars
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-26'
status: candidate
viewer: data-plot
images:
  cutout: null
  survey: ps1
  fov_arcsec: 60
  scale_label: '60" across'
  figure: findings/assets/ztf-j034346-401827-221-second-flashes/clock.webp
  figure_caption: "The light laid over itself at 221.45 seconds. In both surveys it has one broad flash per turn."
coords:
  ra_deg: 55.942542
  dec_deg: 40.3075
  epoch_mjd: null
identifiers:
- ZTF J034346.21+401827.0
summary_rows:
- label: Clock
  value: "221.4457 s"
  dim: "on 16 May 2021; in two surveys, 2015 to 2026"
- label: The clock slows by
  value: "1.3e-12 ± 0.1e-12 s per second"
- label: Height of the flashes
  value: "about 24 to 42%"
  dim: "above and below the usual light; uncertain, probably too small"
- label: Orbit of the pair
  value: "most likely 3.187 hours"
  dim: "the three known: 3.49 to 4.03"
- label: Speaks against a pulsar
  value: "colour BP-RP 1.79, infrared W1-W2 0.40"
  dim: "the three known: 1.20 to 1.53; an earlier search asked for more than 0.5"
- label: True brightness
  value: "absolute G 11.0 (10.3 to 11.5)"
  dim: "the three known: 9.7 to 10.4"
- label: Missing
  value: "a spectrum"
  dim: "none in the archives we could ask"
viewer_data:
  plot:
    mode: phase
    x_label: "Turns of the 221.45 s clock (one turn, shown twice)"
    y_label: "Brighter or fainter than usual (%)"
    y_ref: 0
    legend_pos: top-right
    series:
    - label: "ATLAS, 2015 to 2026"
      color: "#f47230"
      style: points
      points:
      - [-0.4688, -13.82, 3.00]
      - [-0.4062, -20.06, 2.83]
      - [-0.3438, -13.94, 2.82]
      - [-0.2812, -15.99, 2.96]
      - [-0.2188, -7.11, 2.83]
      - [-0.1562, 9.40, 3.19]
      - [-0.0938, 20.21, 3.00]
      - [-0.0312, 25.01, 3.07]
      - [0.0312, 28.44, 2.94]
      - [0.0938, 24.66, 3.45]
      - [0.1562, 7.93, 2.99]
      - [0.2188, 1.06, 2.82]
      - [0.2812, -9.17, 2.74]
      - [0.3438, -12.20, 2.89]
      - [0.4062, -13.05, 2.46]
      - [0.4688, -11.38, 2.75]
      - [0.5312, -13.82, 3.00]
      - [0.5938, -20.06, 2.83]
      - [0.6562, -13.94, 2.82]
      - [0.7188, -15.99, 2.96]
      - [0.7812, -7.11, 2.83]
      - [0.8438, 9.40, 3.19]
      - [0.9062, 20.21, 3.00]
      - [0.9688, 25.01, 3.07]
      - [1.0312, 28.44, 2.94]
      - [1.0938, 24.66, 3.45]
      - [1.1562, 7.93, 2.99]
      - [1.2188, 1.06, 2.82]
      - [1.2812, -9.17, 2.74]
      - [1.3438, -12.20, 2.89]
      - [1.4062, -13.05, 2.46]
      - [1.4688, -11.38, 2.75]
    - label: "ZTF, 2018 to 2025"
      color: "#257de0"
      style: points
      points:
      - [-0.4688, -16.26, 3.37]
      - [-0.4062, -5.21, 6.52]
      - [-0.3438, -24.36, 3.01]
      - [-0.2812, -16.07, 3.70]
      - [-0.2188, -8.54, 3.22]
      - [-0.1562, 10.37, 2.75]
      - [-0.0938, 22.69, 2.53]
      - [-0.0312, 26.48, 2.16]
      - [0.0312, 30.66, 2.16]
      - [0.0938, 27.07, 2.00]
      - [0.1562, 11.77, 3.57]
      - [0.2188, 1.43, 2.45]
      - [0.2812, -8.28, 2.26]
      - [0.3438, -17.98, 3.46]
      - [0.4062, -18.34, 2.90]
      - [0.4688, -15.43, 3.03]
      - [0.5312, -16.26, 3.37]
      - [0.5938, -5.21, 6.52]
      - [0.6562, -24.36, 3.01]
      - [0.7188, -16.07, 3.70]
      - [0.7812, -8.54, 3.22]
      - [0.8438, 10.37, 2.75]
      - [0.9062, 22.69, 2.53]
      - [0.9688, 26.48, 2.16]
      - [1.0312, 30.66, 2.16]
      - [1.0938, 27.07, 2.00]
      - [1.1562, 11.77, 3.57]
      - [1.2188, 1.43, 2.45]
      - [1.2812, -8.28, 2.26]
      - [1.3438, -17.98, 3.46]
      - [1.4062, -18.34, 2.90]
      - [1.4688, -15.43, 3.03]
reproduce:
  command: python3 findings/code/ztf-j034346-401827-221-second-flashes/numbers.py
  files:
  - path: findings/code/ztf-j034346-401827-221-second-flashes/numbers.py
    label: Finds the clock, its slowing and its link to the orbit in the light again
  - path: findings/code/ztf-j034346-401827-221-second-flashes/light.csv
    label: 5,488 brightness measurements of ATLAS and ZTF
  - path: findings/code/ztf-j034346-401827-221-second-flashes/filters.csv
    label: What each filter number means
  - path: findings/code/ztf-j034346-401827-221-second-flashes/clock.csv
    label: The 32 averages in the plot
  - path: findings/code/ztf-j034346-401827-221-second-flashes/README.md
    label: Columns, origin of the other numbers, credits
  repo: null
  data_inputs: "ATLAS forced photometry and ZTF light curves (copy of the SNAD team) at RA 55.942542, Dec +40.3075; Gaia DR4 and CatWISE2020 values."
credit:
  observed_by: "ATLAS, ZTF, Gaia (ESA/DPAC) and WISE teams"
  found_by: "The 221-second clock: @emrgnt-cmplxty. The star with 244 seconds named in the text is R. S. Waleed's find"
data:
  survey: "ATLAS; ZTF; Gaia; CatWISE2020"
  release: "Public archive data, among them Gaia DR4"
  usage_rules: "Measurements from public archives, with credit to each survey. The observations belong to the surveys. The chart is our own (CC BY 4.0)."
known_check:
  date: '2026-12-26'
  sources:
  - Papers on the web
  - Skydex
  - Public files of R. S. Waleed
  - "Sean Russell's list (project Space Dealer) of possible white dwarf pulsars (doi:10.5281/zenodo.25081522)"
  - "SIMBAD (copy at Harvard, state of October 2026, asked by place on 28 December)"
  - "Richards et al. 2015 (arXiv:1507.07788), a list of known and likely quasars"
  - 24 public lists, for X-rays and radio waves among others
  - "Archives of spectra: SDSS, LAMOST, DESI, Keck, ESO, Hubble, Canadian archive"
  result: "Checked on 26 December 2026, the archives of spectra on 25 and 26 December. We found this star with a clock in none of the papers, lists and files, and SIMBAD has no entry for it. Richards et al. 2015 list it as a likely quasar, without a spectrum. A quasar doesn't flash every 221 seconds, so that label can't be right. No X-rays and no radio waves, but at this distance most of these lists would miss even AR Scorpii. No spectrum; DESI's first release did not look there. The archives of Gemini, Subaru, the large Spanish telescopes and La Palma could not be asked."
reported_to: "not yet"
---

**Somebody else was first with another such star.** On 25 December 2026 R. S. Waleed [described ZTF J201135.85-021340.6](https://doi.org/10.5281/zenodo.25634976) (Gaia DR4 4223502720986764672), which flashes every 244 seconds and seems to slow down. By that record it may be a white dwarf pulsar, or a white dwarf onto which gas falls. That star was in our search, too, and ATLAS and ZTF show us the same clock. The clock and its slowing are Waleed's find, not ours. The star itself had stood, without a clock, in [a list of Sean Russell's project Space Dealer](https://doi.org/10.5281/zenodo.25081522) since the beginning of December.

## Plain-language summary

This very faint pair of stars in the constellation Perseus brightens and fades every 221.446 seconds, and the flashes slow down a little every year. It may be a white dwarf pulsar, a burnt-out star that spins fast and sweeps a beam over a red companion, or a white dwarf that swallows gas from its neighbour; only a spectrum or X-rays can tell.

## Introduction

Three white dwarf pulsars are known: AR Scorpii, J1912-4410 and J2306+2440. On 24 December 2026 we described [a star with a clock of 160 seconds](https://skydex.org/ztf-j054613-330912-160-second-flashes) that is perhaps of this kind.

## Methods

Among 448 faint stars that look like the three and have no published type, 94 change within 40 seconds in Gaia's data. We search the best twelve with enough pictures for a clock in ATLAS and ZTF. By 26 December ten were done, and two had one: this star and Waleed's. A second agent found this clock in the raw light with its own program. Two steady neighbour stars show nothing at it, and clocks a turn a day beside it are clearly weaker in each survey.

**The blind repeat.** A helper got eleven nameless light curves. It found this clock with the right slowing, gave none to the four without one, and named three of four strong test clocks. By our plan that counts as "repeated". The word is worth less than it looks: the helper took the orbit three times too long. With the right one, its own rule says **"cannot tell"**, because the flashes are tied to the orbit. It then says the same about J2306+2440, a known white dwarf pulsar, so the rule was too strict.

## Results

| | This star | The three known |
|---|---|---|
| Clock | 221.4457 s | 92 to 327 s |
| Strength (our mark: 32; spoiled light gave up to 23) | 231 in ATLAS, 209 in ZTF | |
| Shape | one broad flash per turn | AR Scorpii: one strong, one weak |
| Slowing, 10⁻¹² s per second | 1.3 ± 0.1 | 0.33 to 4.13 |
| Orbit | most likely 3.187 hours | 3.49 to 4.03 hours |
| Colour BP-RP | 1.79, redder | 1.20 to 1.53 |
| Absolute G | 11.0 (10.3 to 11.5) | 9.7 to 10.4 |

The flashes are about twice as high when the slow wave of 3.187 hours is brightest as when it is faintest, so both come from the same pair. **We saw this only in a look after the result.** By the plan fixed beforehand the answer is "we saw no such link", because the helper found none.

## Discussion

**What speaks against a pulsar.** The star is redder than the three known ones, and its infrared colour W1-W2 is 0.40, where an earlier search for such stars asked for more than 0.5. A white dwarf that swallows gas can have such a clock and slow down, too.

**The slowing decides nothing.** The clock slows down, as in all three known pulsars. But [Gaia22ayj](https://arxiv.org/abs/2501.01490) (Rodriguez et al. 2025) has a strict clock of 9.36 minutes that slows, too. If that went on, the clock would double its length in about 6 million years, ours in 5 million. Its light is even polarized by up to 40% (it swings more in one direction than in the others), as strongly as that of the pulsar AR Scorpii. Still it swallows gas: its spectrum has wide lines and strong ionized helium, and it shines in X-rays. So neither a slowing clock nor polarized light makes a white dwarf pulsar certain. Two things differ from our star: Gaia22ayj is roughly thirty times brighter in truth (between 6 and 130 times, as both distances are uncertain), and it flared up for two days in March 2022.

**What fits a pulsar, but proves nothing.** We saw no outburst, but weak or short ones could hide. One of two days would have slipped through in 6 of 10 cases. If the white dwarf has an ordinary mass and spins with this clock, the slowing frees more than enough power for the pair's light. But the pulsar J1912-4410 slows three times as fast, and its spin alone [probably doesn't power it](https://arxiv.org/abs/2611.34642).

**A warning.** A star with a clock of 12 minutes was put forward in 2021 as [perhaps the second white dwarf pulsar](https://arxiv.org/abs/2107.09913), and [X-rays ruled that out in 2025](https://arxiv.org/abs/2511.17800).

**One older list has it under a wrong label.** [Richards and others 2015](https://arxiv.org/abs/1507.07788) name it as a likely quasar, the bright center of a far galaxy ([table 1](https://doi.org/10.26093/cds/vizier.22190039)). They took that from an automatic search by Bovy and others, which had only the star's brightness in a few filters to go by. No spectrum is named there. A quasar doesn't flash every 221 seconds, so the label can't be right. Of a clock the list says nothing.

**What could settle it:** first a spectrum, with a telescope of 8 metres, as the star has only magnitude 20.1. Our limits for it are those we wrote down for [the star with 160 seconds](https://skydex.org/ztf-j054613-330912-160-second-flashes). That page also says how small the errors have to be.

- It fits a white dwarf pulsar if the bands of a red dwarf are clearly there, the hydrogen line H beta is narrower than 350 km/s at half its height and ionized helium is weaker than 0.15 of H beta, in a night in which the star has its usual brightness and flashes. To be certain, its X-rays must also be far weaker than those of a star that swallows gas.
- Gas is falling if H beta is wider than 600 km/s and ionized helium stronger than 0.3 of it, in a line that is itself wider than 350 km/s. Gaia22ayj comes out here.
- Anything else leaves it open.

All our measuring and checking agents are AI programs.

**Sources.** The light and a program that finds the clock in it again are attached. Slowing of J1912-4410: Hodge et al. 2026 (arXiv:2611.34642). Gaia22ayj: Rodriguez et al. 2025 (arXiv:2501.01490).

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-29: The slowing no longer counts as a point for a pulsar, because Gaia22ayj slows down, too, and swallows gas.
