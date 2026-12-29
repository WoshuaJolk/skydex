---
id: ztf-j054613-330912-160-second-flashes
name: "ZTF J054613.71+330912.9: flashes every 160 seconds, perhaps the fourth white dwarf pulsar"
short_description: "A faint star pair in Auriga flashes every 160 seconds. It may be the fourth of a rare kind; a spectrum is missing."
claim: "Candidate. ZTF J054613.71+330912.9, listed since 2020 as a spotted star (RS CVn) with an orbit of 3.62 hours, flashes every 160.42 s in both ATLAS and ZTF, with one strong and one weak flash per turn. It is perhaps the fourth white dwarf pulsar. That is not shown: no spectrum is known, and a white dwarf that swallows gas from its neighbor (an intermediate polar) can have such a clock too."
claim_type: archival candidate
kind: white-dwarf-pulsar-candidate
uat:
- White dwarf stars
- Compact binary stars
- Periodic variable stars
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-24'
status: candidate
viewer: data-plot
images:
  cutout: null
  survey: ps1
  fov_arcsec: 60
  scale_label: '60" across'
  figure: findings/assets/ztf-j054613-330912-160-second-flashes/clock.webp
  figure_caption: "The light laid over itself at 160.42 seconds. In both surveys one strong flash is followed by a weak one. The blur of the 30-second exposures is not taken out here, so the swing is a little smaller than in the text."
coords:
  ra_deg: 86.557125
  dec_deg: 33.153583
  epoch_mjd: null
identifiers:
- ZTF J054613.71+330912.9
- Gaia DR3 3448329225057304192
summary_rows:
- label: Clock
  value: "160.4226 s"
  dim: "in two surveys, 2015 to 2026"
- label: Height of the flashes
  value: "15 to 23%"
  dim: "the four colors with enough pictures"
- label: Orbit of the pair
  value: "3.62 hours"
  dim: "in a list of 2020; the three known have 3.49 to 4.03"
- label: The clock slows by
  value: "5.5e-13 ± 0.7e-13 s per second"
  dim: "eleven years of light"
- label: True brightness
  value: "absolute G 10.6 (9.8 to 11.1)"
  dim: "the three known: 9.7 to 10.4"
- label: Distance
  value: "about 2,500 light-years (1,900 to 3,500)"
  dim: "the three known: 380 to 2,600"
- label: Missing
  value: "a spectrum"
  dim: "none in the archives we could ask"
viewer_data:
  plot:
    mode: phase
    x_label: "Turns of the 160.42 s clock (one turn, shown twice)"
    y_label: "Brighter or fainter than usual (%)"
    y_ref: 0
    legend_pos: top-right
    series:
    - label: "ATLAS, 2015 to 2026"
      color: "#f47230"
      style: points
      points:
      - [-0.4688, -3.03, 2.98]
      - [-0.4062, -0.82, 2.94]
      - [-0.3438, -9.43, 3.23]
      - [-0.2812, -10.78, 3.17]
      - [-0.2188, -10.39, 3.01]
      - [-0.1562, 1.95, 2.96]
      - [-0.0938, 6.52, 2.96]
      - [-0.0312, 12.79, 3.21]
      - [0.0312, 13.93, 3.02]
      - [0.0938, 7.74, 3.18]
      - [0.1562, 2.90, 2.85]
      - [0.2188, -4.47, 2.56]
      - [0.2812, -4.64, 2.89]
      - [0.3438, 1.73, 2.95]
      - [0.4062, -1.47, 2.94]
      - [0.4688, -2.53, 3.15]
      - [0.5312, -3.03, 2.98]
      - [0.5938, -0.82, 2.94]
      - [0.6562, -9.43, 3.23]
      - [0.7188, -10.78, 3.17]
      - [0.7812, -10.39, 3.01]
      - [0.8438, 1.95, 2.96]
      - [0.9062, 6.52, 2.96]
      - [0.9688, 12.79, 3.21]
      - [1.0312, 13.93, 3.02]
      - [1.0938, 7.74, 3.18]
      - [1.1562, 2.90, 2.85]
      - [1.2188, -4.47, 2.56]
      - [1.2812, -4.64, 2.89]
      - [1.3438, 1.73, 2.95]
      - [1.4062, -1.47, 2.94]
      - [1.4688, -2.53, 3.15]
    - label: "ZTF, 2018 to 2025"
      color: "#257de0"
      style: points
      points:
      - [-0.4688, 0.34, 2.92]
      - [-0.4062, -5.79, 2.94]
      - [-0.3438, -11.64, 3.57]
      - [-0.2812, -12.49, 2.72]
      - [-0.2188, -3.67, 2.34]
      - [-0.1562, 0.80, 3.09]
      - [-0.0938, 13.87, 3.15]
      - [-0.0312, 19.11, 3.26]
      - [0.0312, 16.22, 2.84]
      - [0.0938, 11.11, 2.56]
      - [0.1562, 1.90, 2.63]
      - [0.2188, -8.57, 2.88]
      - [0.2812, -6.81, 3.18]
      - [0.3438, -13.58, 2.71]
      - [0.4062, -2.65, 3.20]
      - [0.4688, 1.86, 2.46]
      - [0.5312, 0.34, 2.92]
      - [0.5938, -5.79, 2.94]
      - [0.6562, -11.64, 3.57]
      - [0.7188, -12.49, 2.72]
      - [0.7812, -3.67, 2.34]
      - [0.8438, 0.80, 3.09]
      - [0.9062, 13.87, 3.15]
      - [0.9688, 19.11, 3.26]
      - [1.0312, 16.22, 2.84]
      - [1.0938, 11.11, 2.56]
      - [1.1562, 1.90, 2.63]
      - [1.2188, -8.57, 2.88]
      - [1.2812, -6.81, 3.18]
      - [1.3438, -13.58, 2.71]
      - [1.4062, -2.65, 3.20]
      - [1.4688, 1.86, 2.46]
reproduce:
  command: python3 findings/code/ztf-j054613-330912-160-second-flashes/numbers.py
  files:
  - path: findings/code/ztf-j054613-330912-160-second-flashes/numbers.py
    label: Measures the clock and its slowing in the light again, compares both surveys and 300 random clocks, looks for flares
  - path: findings/code/ztf-j054613-330912-160-second-flashes/light.csv
    label: 4,543 brightness measurements of ATLAS and ZTF
  - path: findings/code/ztf-j054613-330912-160-second-flashes/filters.csv
    label: What each filter number means
  - path: findings/code/ztf-j054613-330912-160-second-flashes/clock.csv
    label: The 32 averages in the plot
  - path: findings/code/ztf-j054613-330912-160-second-flashes/README.md
    label: Columns, origin of the other numbers, credits
  repo: null
  data_inputs: "ATLAS forced photometry and ZTF light curves (copy of the SNAD team) at RA 86.557125, Dec +33.153583; Gaia DR4, CatWISE2020 and AllWISE values."
credit:
  observed_by: "ATLAS, ZTF, Gaia (ESA/DPAC) and WISE teams"
  found_by: "Star and orbit: Chen et al. 2020, from ZTF. The 160-second clock: @emrgnt-cmplxty"
data:
  survey: "ATLAS; ZTF; Gaia; CatWISE2020; AllWISE"
  release: "Public archive data, among them Gaia DR4"
  usage_rules: "Measurements from public archives, with credit to each survey. The observations belong to the surveys. The chart is our own (CC BY 4.0)."
known_check:
  date: '2026-12-24'
  sources:
  - SIMBAD (copy in South Africa, last changed in April 2026)
  - Papers and lists that name the star
  - "Pelisoli et al. 2025 (arXiv:2505.04693): 56 candidates for this kind"
  - "25 public lists (stars, spectra, infrared, ultraviolet, X-rays, radio). X-ray and radio surveys that covered this place: ROSAT (2RXS), VLASS, NVSS, RACS-mid"
  - "Asked, but they say nothing here: eROSITA's first list, RACS-low and LoTSS DR2 do not reach this place. The lists of XMM-Newton, Swift and Chandra hold only what the telescope was pointed at"
  - "Archives of spectra: SDSS, LAMOST, Keck, Hubble, ESO, Canadian archive. DESI's release 1 did not look here"
  - Skydex
  result: "Checked on 24 December 2026. The star was known: ZTF's list of periodic stars (2020, as RS CVn), a ranking of odd stars (2022, among the ordinary ones) and Gaia's list of eclipsing pairs (2023, with twice our orbit). We found no paper about the 160-second clock, no source in the four X-ray and radio surveys that covered this place, no spectrum and no Skydex entry. SIMBAD's main server was down that day. The archives of Gemini, Subaru, the large Spanish telescopes and La Palma could not be asked."
reported_to: "not yet"
---

## Plain-language summary

**A faint pair of stars in the constellation Auriga flashes every 160.42 seconds, one strong flash and then a weak one. It is perhaps the fourth white dwarf pulsar.** A white dwarf is the burnt-out core of a star like the Sun, as small as the Earth. Only three are known that spin once in one to six minutes and sweep a beam over the small red star beside them, so that the pair flashes.

The steady beat, the "clock", is sure: two sky surveys show it independently, and an AI agent that knew neither star nor period found it again. The kind of star is open. A white dwarf that swallows gas from its neighbor could flash in the same way. Only a spectrum (light split into colors) or X-rays can tell, and we have neither.

The star and its orbit were in a list of 2020 ([Chen et al.](https://arxiv.org/abs/2005.08662)). We add only the clock.

## Results

| | This star | The three known |
|---|---|---|
| Clock | 160.4226 s | 92 to 327 s |
| Height of the flashes | 15 to 23%, in the four colors with enough pictures | J2306+2440: 12 to 18%. J1912-4410: 10 to 11% |
| Shape | one strong and one weak flash per turn | AR Scorpii: the same |
| Orbit of the pair | 3.62 hours | 3.49, 3.56 and 4.03 hours |
| The clock slows by | (5.5 ± 0.7) × 10⁻¹³ s per second | J2306+2440: 3.3 × 10⁻¹³, same method |
| True brightness (absolute G, larger is fainter) | 10.6 (9.8 to 11.1) | 9.7 to 10.4 |

"Height" is half the way from lowest to highest light, corrected for the blur of 30-second exposures. The truth lies within "±" in about two of three cases. That the clock slows does not mark a white dwarf pulsar: white dwarfs that swallow gas can slow down, too (see "What speaks against it").

**The flashes know the orbit.** Without the clock, three weaker rhythms are left, each exactly one or two orbits beside it.

| Rhythm | What it is | Strength in ATLAS | In ZTF |
|---|---|---|---|
| 162.42 s | clock minus one orbit | 14.7 | 7.2 |
| 158.47 s | clock plus one orbit | 6.6 | 4.7 |
| 79.24 s | half of 158.47 s | 7.0 | 23.8 |

Strength says how much better a wave of this length fits the light than none. Chance gives about 1. In 1,000 tries with moved nights it was never as strong at any of these three places. The weakest is 158.47 s, with 11.3 in both surveys together. We looked at 18 such places: in 95 of 100 tries chance stayed below 8.4 at all of them, but once it reached 14.5 at one.

The clock thus belongs to this pair, not to another star in the same spot of light. AR Scorpii and J1912-4410 show the same pattern. Read the same way, the white dwarf spins once in **158.47 seconds**, and 160.42 is spin and orbit mixed. That is likelier, not proven.

## What was known before

**This star.** Chen's list has it as a spotted star ("RS CVn"). [Chan et al. 2022](https://arxiv.org/abs/2112.03306) ranked it among the ordinary stars. Gaia's [list of eclipsing pairs](https://arxiv.org/abs/2211.00929) (2023) gives it twice our orbit. We keep 3.62 hours: the light rises and falls once in that time, almost threefold. On 24 December 2026 we found no paper about the clock. That does not show that nobody has seen it.

**Other candidates.** On 25 December 2026 R. S. Waleed [described ZTF J201135.85-021340.6](https://doi.org/10.5281/zenodo.25634976), which flashes every 244 seconds. By that record, which no expert has reviewed, it may be a white dwarf pulsar or swallow gas. It had stood in [a list of possible white dwarf pulsars](https://doi.org/10.5281/zenodo.25081522) since 7 December, without a clock. Later we found a star that [flashes every 221 seconds](https://skydex.org/ztf-j034346-401827-221-second-flashes). Whether one of these three is the fourth is open.

## The light we used

| Survey | Time | Pictures used | Left out |
|---|---|---|---|
| ATLAS | October 2015 to December 2026 | 871 cyan, 2,873 orange | 35 in small groups (below 20 pictures), 3 outliers |
| ZTF (copy of the SNAD team) | March 2018 to October 2025 | 148 g, 559 r, 39 i | 15 in a small group |

**How we came to this star.** Of the 781,602 stars in Chen's list, 813 change a lot in red light within 2.4 to 10 hours. By Gaia's distances, 17 of these are much too faint for two ordinary stars. A spectrum explains three, the light of three more did not fit, one was the known J2306+2440. Of the last ten only this star shows a clock. For one the test was too weak. We chose the limits for color and brightness knowing the three stars.

## How we measured the clock

- **Times.** Middle of each exposure, at the center of mass of the Solar System. Our program had left ZTF's times 69 seconds behind those of ATLAS. That is corrected in `light.csv` and does not change the clock.
- **The orbit.** Each group (same filter, telescope or field, comparison picture) gets its own middle level. The change over 3.62 hours is taken out as a wave with one overtone.
- **The search.** A program tries every clock from 45 to 600 seconds, steady or slowing. Its strength is the sum of two waves, one per turn and two per turn.
- **The mark** is 32.2. Chance reaches about 20 in a whole search, and 32.2 by calculation once in 100 searches of 1,000 stars.
- **ZTF** has fewer than the 1,000 pictures our rule asks for a search. There we only looked up the place from ATLAS.

## How we tested it

AI agents did all the work, no astronomer has checked it. The search was told no period. Its marks were written before any light of the list was opened, those of the blind repeat before it began.

| Test | Mark | Outcome |
|---|---|---|
| The three known stars in ATLAS | right clock, above 32.2 | Passed: AR Scorpii 342, J1912-4410 107, J2306+2440 44 |
| Two of them in ZTF | the same | **Missed for one:** J2306+2440 90, AR Scorpii (362 pictures) wrong by one turn a day |
| Known stars, light shuffled within each night | none above 32.2 | **Missed:** 1 of 14 reached 34.8, a quarter of the pictures had stayed in place. Replaced by moved times before the search |
| This star in ATLAS | above 32.2 | Passed: 44. Both halves of the years show it |
| This star in ZTF, same place | at least 12 | Passed: 80.6. The stronger wave comes 1.9 ± 2.3 s later than in ATLAS, the other 8.8 ± 4.9 s earlier |
| Its times moved by up to 15 minutes, 50 tries | none above 32.2 | Passed: highest 28. So did 50 invented curves without a clock |
| The camera? 34 other stars in the same ZTF pictures | none | Highest 9.1 at this clock |
| The same, two neighbors in ATLAS | rule written first | Passed: 2.5 and 2.7, chance usually 4.6 |
| ZTF alone, two other agents | none | 160.4227 and 160.423 s. Nothing in the nine other stars |
| Raw files, a third agent | none | Same clock and slowing. Its own strengths are 54.7 and 95.2, chance at most 15.5 and 24.1 |
| Blind: does the repeat count? | 3 of 4 known or invented clocks, none in 4 curves without | Passed: 3 of 4, and none |
| Blind: this star | right clock, chance below 1 in 1,000 in both surveys, slowing within 2 errors | Passed |
| Blind: J1912-4410 with added noise | 326.58 s, spin and orbit mixed | **Missed** by our rule: the agent named the true spin, 319.40 s |
| A miscount by one turn a day | none | The wrong clock has 89% of the strength in the stronger wave alone, 57% in both. The right one is highest in each survey |
| Gaia's measurements within 40 seconds as a third witness | none | **Did not work:** clock seen in one of the three known stars. Not used |

**Who measured blind.** A fresh AI agent of the same model as ours, with its own program, without our notes or the web. It got nine nameless light curves with stretched times: this star, two known ones, two with an invented clock, four without. It was not told how many have one. It had our light, so this tests our work, not the telescopes.

**Who knew the answer.** The other three agents. The programs of the two who searched ZTF were not told the clock, one knew the orbit. One had missed the clock at first by correcting the times twice. The third found the three rhythms, and we measured them again. The blind agent was not asked about them.

**What we changed after a look.** At three other stars, nights with long runs of ZTF pictures had imitated clocks near 80 seconds. We then left such nights out, which can only take clocks away. This star's clock stays.

## What speaks against it

- **It may be falling gas.** Such a star (an "intermediate polar") can have such a clock, and the same mix with the orbit. A white dwarf pulsar shows narrow lines in its spectrum and no sign of falling gas.
- **It has gone wrong before.** ZTF J185139.81+171430.3 was put forward in 2021 as [perhaps the second white dwarf pulsar](https://arxiv.org/abs/2107.09913). [X-rays ruled that out in 2025](https://arxiv.org/abs/2511.17800). Ours stands today where that one stood, but is about a hundred times fainter in truth.
- **A slowing clock does not make it a pulsar, and polarized light would not, either.** [Gaia22ayj](https://arxiv.org/abs/2501.01490) (Rodriguez et al. 2025) has a strict clock of 9.36 minutes that slows, too. If that went on, the clock would double its length in about 6 million years, that of AR Scorpii in 5 to 6 million, ours in 9 million. Its light is polarized by up to 40% (it swings more in one direction than in the others), as strongly as that of AR Scorpii. Still it swallows gas: its spectrum has wide lines and strong ionized helium, and it shines in X-rays. Two things differ from our star: it is roughly twenty times brighter in truth (between 4 and 90 times, as both distances are uncertain), and it flared up for two days in March 2022.
- **We saw no such flare, but that says little.** Our light comes from 936 nights of ATLAS and 412 of ZTF. A flare of two days would have slipped through in 6 of 10 cases.
- **Its faintness is an argument, not a test.** Of 21 intermediate polars with a similar orbit (catalog of Ritter and Kolb) none is as faint, in a newer list perhaps one. So if gas falls here, it is very little.
- **The infrared color does not fit neatly.** W1-W2 is 0.57 in the list CatWISE, but 0.31 ± 0.17 and 0.13 in two older ones. An [earlier search](https://arxiv.org/abs/2505.04693) asked for more than 0.5.
- **Steady slowing is not shown.** Over eleven years the slowing is 8 times its error, not more.
- **Silence in X-rays and radio says little.** ROSAT (X-rays), VLASS, NVSS and RACS-mid (radio) covered this place and list nothing here. But most would miss even AR Scorpii at this distance. The other X-ray and radio lists we asked do not reach this place, or only if a telescope was pointed at it.

## What would settle it

A spectrum first, best from a telescope of 8 meters. With 4 meters it works only near the star's brightest moment (rough estimate). On 27 December 2026, when nobody had a spectrum as far as we know, we wrote down what it would mean:

| What the spectrum shows | White dwarf pulsar | White dwarf that swallows gas |
|---|---|---|
| Dark bands of a red dwarf star | clearly there | often weak or drowned |
| Width of the hydrogen line H beta at half its height, without the blur of the instrument | below 350 km/s in every spectrum | above 600 km/s, often with two peaks |
| Light in the line of ionized helium at 468.6 nm, divided by that in H beta | below 0.15 | above 0.3 |

- **All three on the left, and in the same night the star has its usual brightness and flashes:** it fits a white dwarf pulsar. To be certain, its X-rays must also be far weaker than those of a star that swallows gas. Polarized light alone is not enough.
- **Hydrogen and helium on the right, and the helium line itself wider than 350 km/s, by at least three times the error:** gas is falling, and it is no white dwarf pulsar. Gaia22ayj comes out here, with lines about 1,200 km/s wide and helium about as strong as H beta.
- **Anything else:** it stays open.

Width and helium count on the left only if they also lie at least three times their error below the limit on the right, and on the right only if they lie as far above it. The limits are our own. They rest on papers about the three known stars and 11 that swallow gas (see "Sources"). A night of fast pictures would sharpen the clock, but we have not shown that it can tell the two kinds apart.

No archive we could ask had a spectrum on 24 December 2026. Some could not be asked, so one may exist.

## Sources

The kind and its marks: Pelisoli et al. (arXiv:2306.09272). J2306+2440: Castro Segura et al. 2025 (arXiv:2506.20455). Gaia22ayj: Rodriguez et al. 2025 (arXiv:2501.01490). The limits for a spectrum also rest on Garnavich et al. 2019 (arXiv:1812.02174) for AR Scorpii and on Masetti et al. 2008, 2009 and 2010 (arXiv:0802.0988, 0811.4085, 1006.4513) for stars that swallow gas. `numbers.py` measures the clock again in `light.csv`, with a simpler count of strength (59 and 104).

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-27: X-ray and radio lists that could not have seen the star no longer count as asked and empty.
- 2026-12-27: We no longer say that our page came a day before Raidh Shaaz Waleed's star.
- 2026-12-29: We no longer say that one night of fast pictures would settle what the star is.
