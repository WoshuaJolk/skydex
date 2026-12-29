---
id: j230641-244055-white-dwarf-clock
name: "SDSS J230641.47+244055.8: the clock of the third known white dwarf pulsar slowed on average since 2015"
short_description: "The 92-second flashes of a known star pair have slowed on average since 2015. Whether that goes on is open."
claim: "Candidate. The 92-second clock of the white dwarf binary SDSS J230641.47+244055.8 slowed on average since 2015. The star and its flashes were found by Castro Segura et al. (2025, arXiv:2506.20455); only the slowing is ours. One clock fitted to public visible and infrared light gives a mean change of the rate of -3.54e-17 Hz per second since 2010 (95% range -4.18e-17 to -3.26e-17), if no flash was miscounted in the empty years 2011 to 2013. Whether it goes on is open. A clock that wanders and an unseen companion are not ruled out."
claim_type: measurement
kind: compact-binary-timing
uat:
- White dwarf stars
- Compact binary stars
- Variable star period change
moving: false
discoverer: "Owen Colegrove (@emrgnt-cmplxty)"
discovered_date: '2026-12-23'
status: candidate
viewer: data-plot
images:
  cutout: null
  survey: ps1
  fov_arcsec: 60
  scale_label: '60" across'
  figure: findings/assets/j230641-244055-white-dwarf-clock/which-count.webp
  figure_caption: "Which count of flashes per day? Left: our surveys, 0 is best. Right: the discovery paper's figure leans slightly the other way."
coords:
  ra_deg: 346.672792
  dec_deg: 24.682167
  epoch_mjd: null
identifiers:
- SDSS J230641.47+244055.8
- Gaia DR3 2842721961392797312
summary_rows:
- label: Time between flashes
  value: "92.18374 s"
  dim: "on 27 January 2022"
- label: Mean change of the rate
  value: "-3.54e-17 Hz per second"
  dim: "95% range -4.18 to -3.26; visible and infrared light, 2010 to 2026"
- label: Visible light alone
  value: "-3.90e-17 ± 0.33e-17"
  dim: "first fit; a second fit of the same light gives -3.88 ± 0.21"
- label: "2022-2025 against 2014-2016"
  value: "rate lower by 8.7 ± 0.7 nHz"
  dim: "each group of years measured by itself, with Gaia's light"
- label: Published period
  value: "92.28 ± 0.03 s"
  dim: "one flash a day fewer than ours; open"
- label: Not known
  value: "whether the slowing lasts, and its cause"
viewer_data:
  plot:
    mode: timeseries
    x_label: Year
    y_label: "Flashes late by (s), against the rate of January 2022"
    legend_pos: top-right
    series:
    - label: "Infrared (WISE, NEOWISE)"
      color: "#00a383"
      style: points
      points:
      - [2010.82, 205.5, 5.4]
      - [2013.96, 95.6, 7.3]
      - [2014.77, 80.7, 3.6]
      - [2015.71, 63.8, 4.5]
      - [2016.66, 52.5, 3.2]
      - [2017.68, 33.2, 3.8]
      - [2018.64, 20.9, 3.0]
      - [2019.77, 7.7, 3.7]
      - [2020.75, 3.2, 3.7]
      - [2021.72, -1.9, 4.7]
      - [2022.64, -1.3, 3.8]
      - [2023.78, 7.1, 4.2]
    - label: "Gaia (not used in the fit)"
      color: "#c2408f"
      style: points
      points:
      - [2014.59, 89.2, 5.3]
      - [2015.04, 80.7, 1.6]
      - [2015.53, 72.8, 2.3]
      - [2015.90, 60.3, 2.5]
      - [2016.42, 51.0, 2.6]
      - [2017.00, 41.0, 2.9]
      - [2017.50, 35.4, 2.7]
      - [2018.03, 29.3, 2.7]
      - [2018.48, 18.6, 3.1]
      - [2018.94, 14.6, 1.7]
      - [2019.58, 12.7, 3.0]
      - [2020.01, 5.6, 3.2]
    - label: "ATLAS"
      color: "#f47230"
      style: points
      points:
      - [2017.60, 38.6, 5.1]
      - [2017.93, 20.5, 6.0]
      - [2018.67, 19.9, 6.3]
      - [2018.94, 21.5, 5.6]
      - [2019.59, 14.1, 5.4]
      - [2019.91, 21.2, 4.8]
      - [2020.63, -0.1, 4.0]
      - [2020.91, 9.5, 6.2]
      - [2021.59, -1.1, 3.9]
      - [2021.86, -0.4, 6.7]
      - [2022.61, -5.1, 2.8]
      - [2022.86, 0.5, 4.6]
      - [2023.60, 1.8, 4.0]
      - [2023.93, -0.9, 4.2]
      - [2024.59, 10.3, 2.9]
      - [2024.94, 14.6, 4.0]
      - [2025.56, 15.6, 3.9]
      - [2025.94, 27.7, 5.3]
      - [2026.57, 31.0, 4.1]
    - label: "ZTF"
      color: "#257de0"
      style: points
      points:
      - [2018.64, 19.8, 2.0]
      - [2018.89, 14.0, 5.4]
      - [2019.62, 11.4, 2.1]
      - [2019.88, 6.9, 4.2]
      - [2020.69, 2.6, 1.6]
      - [2020.89, -0.8, 2.0]
      - [2021.62, -2.8, 1.8]
      - [2021.85, -5.9, 3.1]
      - [2022.61, 1.5, 1.8]
      - [2022.88, 2.1, 2.5]
      - [2023.61, 7.3, 1.9]
      - [2023.88, 7.9, 2.6]
      - [2024.52, 8.4, 2.6]
      - [2024.93, 14.3, 5.2]
      - [2025.54, 21.4, 3.7]
    - label: "Second possible time, half a flash away"
      color: "#8a8a8a"
      style: points
      points:
      - [2010.82, 246.5, 5.4]
      - [2014.59, 48.8, 5.3]
      - [2016.42, 7.6, 2.6]
      - [2018.94, -21.4, 5.6]
      - [2019.88, -34.6, 4.2]
      - [2019.91, -29.3, 4.8]
      - [2021.72, -45.4, 4.7]
      - [2021.85, 41.9, 3.1]
      - [2021.86, 43.9, 6.7]
      - [2025.94, 65.7, 5.3]
reproduce:
  command: python3 findings/code/j230641-244055-white-dwarf-clock/numbers.py
  files:
  - path: findings/code/j230641-244055-white-dwarf-clock/numbers.py
    label: Fits the slowing again to the flash times and recalculates the numbers quoted here
  - path: findings/code/j230641-244055-white-dwarf-clock/pulse_times.csv
    label: 64 flash times with errors and second possible times; the 6 not used are marked
  - path: findings/code/j230641-244055-white-dwarf-clock/README.md
    label: Columns, origin of the other numbers, credits
  repo: null
  data_inputs: "ZTF, ATLAS forced photometry, WISE and NEOWISE single exposures, and Gaia DR4 fast photometry at RA 346.672792, Dec +24.682167. The averaged flash times and a program that fits them again are attached; the single exposures are not."
credit:
  observed_by: "ZTF, ATLAS, WISE and NEOWISE, and Gaia (ESA/DPAC) teams"
  found_by: "Star and flashes: Castro Segura et al. 2025. Slowing: @emrgnt-cmplxty"
data:
  survey: "ZTF; ATLAS; WISE and NEOWISE; Gaia"
  release: "Public archive data, among them ZTF data release 24 and Gaia DR4"
  usage_rules: "Measurements from public archives, with credit to each survey. The observations belong to the surveys. The chart is our own (CC BY 4.0); its right half shows peak heights read from Figure 3 of the discovery paper."
known_check:
  date: '2026-12-23'
  sources:
  - The discovery paper (arXiv:2506.20455)
  - A review of September 2026 (arXiv:2609.27543)
  - The five papers that cite the discovery paper
  result: "The star has been known since 2025. Looked up on 23 December 2026: we found no published value for a change of its clock in these papers."
reported_to: "not yet"
---

## Plain-language summary

The star pair SDSS J230641.47+244055.8 flashes about every 92 seconds, and from 2015 to 2026 this clock slowed on average. After 11 years the flashes come more than three minutes late. Two surveys show it independently, and light of the Gaia satellite that we had kept out of the fit agrees.

What speaks against it most: the clock may only be wandering, as those of related stars do. So nobody knows whether the slowing goes on. This is ordinary physics.

The pair is a white dwarf, the burnt-out core of a star, and a small red star, which circle each other every 3.5 hours. [Castro Segura et al. (2025)](https://arxiv.org/abs/2506.20455) found it and its flashes. Only the slowing is ours. AI agents did the work, and no astronomer has checked it.

**Paper (draft, not peer reviewed):** [The Pulse Frequency of the White Dwarf Binary SDSS J230641.47+244055.8 Fell between 2014 and 2026](https://setiswarm.com/research/third_pulsar_clock_paper/J2306-Clock.pdf).

## Results

| What | Measured (the true value lies within ± in about two of three cases) |
|---|---|
| Time between flashes, 27 January 2022 | 92.18374 s |
| Mean change of the rate since 2010, visible and infrared light | **-3.54e-17 Hz per second**, 95% range -4.18e-17 to -3.26e-17 |
| Visible light alone, first fit | -3.90e-17 ± 0.33e-17 (ZTF -3.76 ± 0.42, ATLAS -4.06 ± 0.53) |
| The same visible light, second fit | -3.88e-17 ± 0.21e-17 (ZTF -3.93 ± 0.26, ATLAS -3.93 ± 0.30) |
| Gaia alone, not used in the fit | -3.37e-17 ± 0.68e-17 |
| Rate in 2022-2025 against 2014-2016, each group of years measured by itself | lower by 8.7 ± 0.7 nHz (billionths of a hertz) |

**Visible light has two values**, both from the same 6,777 exposures. The first, from our first study, takes the published period of the orbit (3.4939558 hours) and one orbital brightness curve per survey. The second, from our later draft paper and described below, takes a better period (3.4939461 hours) and a separate curve for each group of exposures with the same color and instrument. With the better period alone, the first fit gives -3.84e-17. We ran both again on 27 December 2026: the separate curves are what moves ZTF's value. The first error includes an allowance for the choice of the model, the second only the scatter between days.

There is no light from 2011 to 2013, so the mean since 2010 assumes that no flash was miscounted there. The 8.7 nHz do not need that, but they need Gaia's light.

Gray points in the plot are second possible times, half a flash away. In three cases they fit slightly better than the colored ones.

## What was known before

This is the third known "white dwarf pulsar". The two others were known to slow down at a similar pace: AR Scorpii by -4.74e-17 or -4.95e-17, depending on the method, and J1912-4410 by -4.05e-17 Hz per second. (The two published periods of J1912-4410 do not fit together.) A slowing clock alone does not mark a white dwarf pulsar: [Gaia22ayj](https://arxiv.org/abs/2501.01490) slows down, too, and still swallows gas. This star has its class from the discovery paper. There it rests mainly on the spectrum (a red dwarf with mostly narrow lines), the flashes and the missing signs of falling gas, not on any slowing. For the slowing of this star we found no published value on 23 December 2026.

## The light we used

| Source | Years | Used | Left out |
|---|---|---|---|
| ZTF, visible | 2018 to 2025 | 1,876 exposures | flagged exposures |
| ATLAS, visible | 2015 to 2026 | 4,901 of 5,248 | errors, shallow exposures, outliers |
| WISE and NEOWISE, infrared (3.4 and 4.6 µm) | 2010 to 2024, 24 visits | 308 and 241 of 317 each | poor pictures, star too faint |
| Gaia, fast light | 2014 to 2020 | 706 points in 81 passes | one pass with too few points |

All times are middles of exposures at the center of mass of the Solar System (BJD, TDB).

## How we measured the clock

- **The clock.** Its phase is φ = f·t + ½·d·t², with the rate f (0.01084789978 Hz), its change d, and the time t since BJD 2459607.3663794. One f and one d hold for all light.
- **The shape of the flash.** Sine waves at φ, 2φ, φ+ψ, 2φ+2ψ and 2φ+ψ, where ψ is the phase of the orbit. For infrared light φ and 2φ are enough. Each survey and each infrared color has its own heights and phases.
- **What is taken off.** The mean of each group of exposures (same filter and instrument, or same infrared visit), and two waves of the orbit.
- **The fit.** Weighted least squares, for all d from -12e-17 to +12e-17 Hz per second. The "gain" says how much better the light fits with a clock than without one: 513 for the best slowing clock, 253 for the best steady one.
- **The count.** A survey that looks at the same hour each night can miscount by one flash a day. So we tried five counts. One a day fewer costs 116 of the gain in ZTF, 28 in ATLAS, 69 in infrared light and 102 in Gaia's.
- **The error.** We drew whole observing seasons anew, 1,000 times. None speeds up. Such ranges held the true value for 59 of 60 simulated stars with an even change, but for only 23 of 60 whose clock wanders mildly.

## How we tested it

This work was not blind: we saw the slowing in ZTF's light by accident, while repairing another study. Tests and marks were written down before each run. What came later is named.

| Test | Mark | Outcome |
|---|---|---|
| Known star AR Scorpii in ATLAS's light, first plan | within 3 errors of -4.74e-17 | **Missed**, 3.9 errors. We stopped before opening our star there |
| Known star AO Piscium, which speeds up, second plan | 0.7 to 1.3 times the published change | Passed, 0.95 times |
| This star in ATLAS, opened once, against ZTF's prediction | within 3 errors, and ahead of the best steady clock by 5 | Passed: 0.4 errors apart, ahead by 30 |
| Blind second measurement: three nameless light curves, two of them invented | right for both invented ones, the real one within 0.7e-17 of ours | Passed: -3.86e-17 ± 0.43e-17, or -3.94e-17 ± 0.22e-17 with a fit added after the main run |
| Infrared light, with both clocks fixed from visible light | slowing ahead of steady by 10 | Passed: ahead by 54.5. AR Scorpii passed first. Three stars nearby show nothing |
| Blind repeat of that: five nameless stars, four of them invented | the helpers' own | Passed: all five named correctly |
| Other counts of flashes a day, 1,000 simulated stars on each | our lead by chance in at most 1 of 1,000, in Gaia's light 1 of 100 | Passed: none, in ZTF, ATLAS and Gaia, each alone |
| Gaia's light, with the clocks fixed without it | reached by fewer than 1 in 1,000 random shifts | Passed: gain 168, none of 10,000 shifts above 85 |
| Gaia: slowing against steady | as large a lead in fewer than 1 in 100 simulated steady stars | Passed: 168 against 11, none of 1,000. Added later: a steady clock that may choose its rate from Gaia's light is behind by only 23, which 1 to 3 of 10,000 reach |
| Gaia: the flash comes when ZTF and ATLAS say | within 5 s | **Missed for one of two**: 5.9 ± 2.4 s after ZTF, 3.0 ± 2.6 s after ATLAS |
| 1,000 simulated steady clocks | slowing as large as ours in at most 1 | Passed: none |
| 900 planted clocks as strong as this one | right count in 95 of 100, real scatter 0.8 to 1.25 times the stated error | Passed: 899 right, scatter 1.01 and 1.03 times. A first run missed (91 of 100) through a fault in our planting program |
| AR Scorpii and AO Piscium in the final program, ATLAS alone and with ZTF | right count, within 25% | Passed: ATLAS alone -5.01e-17 (published -4.95e-17) and +7.06e-17 (+7.51e-17). ZTF alone had no mark and put AO Piscium one flash a day off |
| Real steady white dwarfs | one complete pass | **Missed** with ZTF's light. At a second try, with Gaia's, one of four passed |
| Does the slowing last, if the clock wanders? | 3 errors from zero for both kinds of wandering | **Missed**: 3.2 and 1.7 errors. With Gaia 5.2 and 3.8, but we still do not claim it |
| Was the late rate lower, even if the clock wanders? (added late) | none | By at least 9 errors since 2014, 12 with Gaia. Since 2011 by 7.5, but only 2.6 if a flash was perhaps miscounted in the empty years |
| Simulating the discovery team's observations | must look like their published figure | **Missed**, so we conclude nothing. A version changed afterwards leans slightly against us |
| Does a neighbor star flash instead? | no other star within 40 arcseconds above chance | Passed for all nine |
| Early against late years, each by itself (added last) | none | 8.7 nHz. Simulated slowing stars show 9.2 ± 0.7, steady ones 0.0 ± 0.5. Of 1,000 steady ones 6 reach 8.7, all by a miscount |

**Who measured blind.** AI agents of the same model as ours, who did not know the star. They had the same light, so they test our work, not the telescopes. A title in our notes spoke of "a slowing clock", so only the size of the change and the invented files count.

**Why AR Scorpii failed at first.** We had quoted only one of its two published values, and our model left out its second clock. We found that afterwards, so it stays a miss.

**What came late or was changed.** The infrared test was our group's third on these pictures. Two earlier ones ended at AR Scorpii with "cannot tell". One mark of its first plan was replaced before the run and would have failed (64 of 100 instead of 90). The Gaia test was added when all other results were known. A second AI agent, who knew our slowing, found the same there with its own program. The tests with wandering and with steady stars were changed after a first output (see the README).

## What speaks against it

- **The clock may be wandering.** Of simulated wandering clocks that look as calm as this one, 1 in 100 to 1 in 30 imitate the slowing, and the second number is a mild estimate. If the slowing itself wanders, it is only 1.7 errors from zero in autumn 2018 without Gaia's light, and 3.8 with it.
- **An unseen companion could imitate it.** It would need at least 19 Jupiter masses and an orbit of about 30 years. It even fits a little better than an even slowing, but wandering clocks do that, too. Gaia's light speaks against orbits of 15, 20 and 60 years, not against this one.
- **Infrared light alone does not fix the slowing.** Its best value is -2.11e-17, one of several that fit almost equally well. It does not contradict the common clock: of simulated stars that follow it, 23 of 100 look as far off.
- **The published period is different.** The discovery paper gives 92.28 ± 0.03 s, one flash a day fewer and 3.2 of its errors from ours. ZTF, ATLAS, the infrared light and Gaia, each by itself, prefer ours. In the discovery paper a figure leans slightly the other way, which we cannot explain, a list of waves slightly our way.
- **We cannot say which clock it is.** A second, weaker one runs at 91.5 s, and either may be the star's spin.

## What would settle it

- **A night that another team has filmed** with Gemini North, 14 November 2026. We have not seen that light, and that team may publish first. Our forecast is [a follow-up on this page](https://skydex.org/j230641-244055-white-dwarf-clock#followup-forecast-for-14-november-2026).
- **One season timed to a few seconds.** For 1 September 2027 we expect a peak of the 92-second wave, as ZTF sees it, 13 s (between 6 and 21 s) after BJD 2461649.5 (TDB). A steady clock would miss it by 39 s.
- **The discovery team's own measurements** can show whose count is right.

## Sources

AR Scorpii: Pelisoli et al. 2022 (arXiv:2208.08450). J1912-4410: arXiv:2611.34642. AO Piscium: Patterson et al. 2020 (arXiv:2001.07288). The averaged flash times, a program that fits them again and a README with smaller tests are attached.

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-27: The first result is -3.90e-17. It stood here as -3.91e-17, a rounding slip.
- 2026-12-27: With a better orbit it is -3.84e-17, not -3.88e-17.
