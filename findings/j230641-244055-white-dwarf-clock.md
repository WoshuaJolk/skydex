---
id: j230641-244055-white-dwarf-clock
name: "SDSS J230641.47+244055.8: the 92-second clock of a white dwarf binary slowed on average since 2015"
short_description: "The 92-second flashes of a known star pair have slowed on average since 2015. Whether that goes on is open."
claim: "Candidate. The 92-second clock of the white dwarf binary SDSS J230641.47+244055.8 slowed on average since 2015. The star and its flashes were found by Castro Segura et al. (2025, arXiv:2506.20455); only the slowing is ours. Measured in separate blocks of years, with no flashes counted from one block to the next, its rate fell by (3.1 ± 0.6)e-17 Hz per second. Without Gaia's light the blocks give (2.8 ± 1.3)e-17, much less firmly. One clock fitted to all years, Gaia's light left out, gives 3.54e-17 (95% range 3.26e-17 to 4.18e-17). Weaker side waves point to a beat between spin and orbit; the white dwarf would then turn in 91.51 s. Whether the slowing goes on is open: such clocks can wander, and an unseen companion is not ruled out."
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
  figure: findings/assets/j230641-244055-white-dwarf-clock/rate-in-blocks.webp
  figure_caption: "Rate of the flashes in blocks of two years, each measured by itself. In most other ways to cut the years the points fit a straight line less well. The line is one clock fitted to all years, not to these points."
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
- label: Fall of the rate, blocks of years
  value: "(3.1 ± 0.6)e-17 Hz per second"
  dim: "no flash counted across the blocks; without Gaia's light 2.8 ± 1.3"
- label: One clock for all years
  value: "3.54e-17 Hz per second"
  dim: "95% range 3.26 to 4.18; ZTF, ATLAS and infrared light, 2010 to 2026, without Gaia"
- label: "2022-2025 against 2014-2016"
  value: "rate lower by 8.7 ± 0.7 nHz"
  dim: "each group of years measured by itself, with Gaia's light"
- label: Published period
  value: "92.28 ± 0.03 s"
  dim: "one flash a day fewer than ours; Gaia's light decides for ours"
- label: Turn of the white dwarf
  value: "91.51 s, if the clock is a beat"
  dim: "the side waves point to it; not shown"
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
    label: Recalculates the numbers quoted here from the tables below
  - path: findings/code/j230641-244055-white-dwarf-clock/rates.csv
    label: The rate in blocks of two years, with and without Gaia's light (the picture)
  - path: findings/code/j230641-244055-white-dwarf-clock/rate_cuts.csv
    label: The fall of the rate for 24 ways to cut the years
  - path: findings/code/j230641-244055-white-dwarf-clock/side_waves.csv
    label: Twelve side waves of the clock and what each adds to the fit
  - path: findings/code/j230641-244055-white-dwarf-clock/nameless_test.csv
    label: The nameless test of the side waves, eight light curves with key and answers
  - path: findings/code/j230641-244055-white-dwarf-clock/pulse_times.csv
    label: 64 flash times with errors and second possible times; the 6 not used are marked
  - path: findings/code/j230641-244055-white-dwarf-clock/README.md
    label: Columns, origin of the other numbers, smaller tests, credits
  repo: null
  data_inputs: "ZTF, ATLAS forced photometry, WISE and NEOWISE single exposures, and Gaia DR4 fast photometry at RA 346.672792, Dec +24.682167. The averaged flash times, the rates of all blocks and a program that counts them again are attached; the single exposures are not."
credit:
  observed_by: "ZTF, ATLAS, WISE and NEOWISE, and Gaia (ESA/DPAC) teams"
  found_by: "Star and flashes: Castro Segura et al. 2025. Slowing: @emrgnt-cmplxty"
data:
  survey: "ZTF; ATLAS; WISE and NEOWISE; Gaia"
  release: "Public archive data, among them ZTF data release 24 and Gaia DR4"
  usage_rules: "Measurements from public archives, with credit to each survey. The observations belong to the surveys. The chart, the picture and the tables are our own (CC BY 4.0)."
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

The star pair SDSS J230641.47+244055.8 flashes about every 92 seconds, and from 2015 to 2026 this clock slowed on average. The rate fell by only about a millionth, but it adds up: after 11 years the flashes come about three minutes late. We see it in two ways. The newer one counts no flashes across the years, but it leans on the light of the Gaia satellite. The older one works without that light, but it has to count every flash.

Nobody knows whether the slowing goes on. The clocks of related stars wander, and an unseen companion could have the same effect. This is ordinary physics.

The pair is a white dwarf, the burnt-out core of a star, and a small red star, which circle each other every 3.5 hours. [Castro Segura et al. (2025)](https://arxiv.org/abs/2506.20455) found it and its flashes. Only the slowing is ours. AI agents of one model made and checked this. No astronomer has checked it.

**Paper (draft, not peer reviewed):** [The Pulse Frequency of the White Dwarf Binary SDSS J230641.47+244055.8 Fell between 2014 and 2026](https://setiswarm.com/research/third_pulsar_clock_paper/J2306-Clock.pdf), version 5 of 31 December 2026.

## Results

| What | Measured (the true value lies within ± in about two of three cases) |
|---|---|
| Time between flashes, 27 January 2022 | 92.18374 s |
| Fall of the rate, blocks of years | **(3.1 ± 0.6)e-17 Hz per second** |
| The same without Gaia's light | (2.8 ± 1.3)e-17 Hz per second |
| Fall of the rate, one clock for 2010 to 2026 | 3.54e-17 Hz per second, 95% range 3.26e-17 to 4.18e-17 |
| Rate in mid-2022 to mid-2025 against mid-2013 to mid-2016 | lower by 8.7 ± 0.7 nHz (billionths of a hertz) |

There is no light from 2011 to 2013. The one clock takes for granted that no flash was miscounted there; the blocks don't. The blocks and the last row lean on Gaia, because without it the early years are thin: the last row is then 7.0 nHz, less firmly. The one clock was fitted without Gaia.

The plot shows the one clock, the picture shows the blocks. Gray points in the plot are second possible times, half a flash away. In three cases they fit slightly better than the colored ones.

## What was known before

The discovery paper calls this pair the third known "white dwarf pulsar", because of its spectrum (a red dwarf with mostly narrow lines), its flashes and the missing signs of falling gas. The two others slow down at a similar pace: AR Scorpii by 4.74e-17 or 4.95e-17 Hz per second, depending on the method, and J1912-4410 by 4.05e-17. For the slowing of this star we found no published value on 23 December 2026.

## The light we used

| Source | Years | Used |
|---|---|---|
| ZTF, visible | 2018 to 2025 | 1,876 exposures |
| ATLAS, visible | 2015 to 2026 | 4,901 exposures |
| WISE and NEOWISE, infrared (3.4 and 4.6 µm) | 2010 to 2024 | 308 and 241 exposures in 24 visits |
| Gaia, fast light | 2014 to 2020 | 706 points in 81 passes |

All times are middles of exposures at the center of mass of the Solar System (BJD, TDB).

## First way: blocks of years

We cut the light into blocks and measured one rate in each. In every block each survey has its own flash heights and phases. So neither a miscounted flash between two blocks nor a clock fault between two surveys can make a trend. For seven blocks of two years a falling line has a misfit (chi-square) of about 6, where 5 is expected. A steady rate has 188.

**Where we cut matters more than the errors of the single rates.** So we cut in twelve ways: 1.5, 2 and 3 years long, with four starting dates each. We left out a block if its light allows a second rate: if more than 5 of 100 stars simulated at the block's own rate end at a wrong one.

| Light | Fall in the 12 cuts (1e-17 Hz per second) | Nights drawn anew and cut at random: middle 68 of 100 | Middle 95 of 100 (minus: speeding up) | Draws without a slowing |
|---|---|---|---|---|
| All | 2.61 to 3.53, mean 3.14 | 2.66 to 3.75 | 1.1 to 5.5 | 14 of 900 |
| Without Gaia | 2.18 to 3.24, mean 2.78 | 2.29 to 4.77 | -1.0 to 9.4 | 33 of 900 |

All 24 cuts fall, each by at least 4.8 of its errors. But they share the same light, so we also drew whole nights anew, 900 times (last three columns). That is where ± 0.6 and ± 1.3 come from. Measured by them, the fall is about five errors from zero with Gaia's light and about two without it. The 95 of 100 reach farther out than such errors suggest, because some draws end at a wrong rate.

A clock that never changes fits worse. With one common slowing for all blocks the misfit is smaller by 155 with Gaia's light and by 80 without; the best of 300 simulated steady stars reach 20.5 and 14.5. That lead depends on how the years are cut: without Gaia, with redrawn nights and random cuts, it is about 52 in the middle and 14.5 or less in 7 of 300 draws. The best clock slows in all 300.

- **Weak points.** Without Gaia the blocks fix the size of the slowing only to within about half of it. In 13 of the 24 cuts a straight line fits poorly. Either the errors of the single rates are too small, or the fall wasn't even; the blocks can't tell which. Blocks of one year are too short. From mid-2013 to mid-2016 Gaia gives a higher rate than ATLAS and infrared light together, by 2.1 errors.
- **Each survey alone.** ZTF, ATLAS and Gaia each prefer a falling rate by more than any of 300 simulated steady stars, ATLAS only just. Infrared light alone doesn't decide.
- **Added late,** on 30 December 2026, when the result was known. The rule for unclear blocks and the errors were changed on 31 December, with the cuts already seen (see Corrections).

## Second way: one clock for all years

- **The clock.** Its phase is φ = f·t + ½·d·t², with the rate f (0.01084789978 Hz), its change d, and the time t since BJD 2459607.3663794. One f and one d hold for ZTF, ATLAS and infrared light. The flash is a sum of sine waves, with free heights and phases in each survey (list in the README).
- **The fit.** Weighted least squares. The "gain" says how much better the light fits with a clock than without one: 513 for the best slowing clock, 253 for the best steady one.
- **The error.** We drew whole observing seasons anew, 1,000 times. Such ranges held the true value for 59 of 60 simulated stars with an even change, but for only 23 of 60 whose clock wanders mildly.
- **Parts of the light.** ZTF and ATLAS alone give 3.88e-17 (95% range 3.34 to 4.53), Gaia alone 3.37e-17 ± 0.68e-17.

## The published period is different

The discovery paper gives 92.28 ± 0.03 s, one flash a day fewer. That is 3.2 of its errors from ours, and 4.0 in the rate.

- **Gaia's light decides for ours.** A telescope on the ground looks at about the same hour each night and can miscount by one flash a day. Gaia looks by day and night. Its light has a single peak, at our rate: a gain of 293, against at most 102 at one or two flashes a day more or fewer.
- **The four rhythms listed in that paper don't decide.** One clock with a free rate fits them, too (misfit 8.3, where 3 is expected; chance alone gives as much in 4 of 100 cases). It lies 3.9 errors from ours and 4.7 from the other count. Perhaps the two strongest rhythms are off by one flash a day, or the published errors are too small by a factor of about two.
- **A figure in that paper leans slightly the other way.** Our simulations of those nights missed their mark: they don't look like the figure. A version changed afterwards leans against us, too. We can't explain it.
- **The slowing doesn't depend on this.** With each of the five nearest counts ZTF and ATLAS show a fall.

## Does the white dwarf turn every 92 seconds?

Perhaps a little faster. In AR Scorpii the strongest flashes are a *beat*: they come a bit more slowly than the white dwarf turns, because the small star moves on along its orbit meanwhile. Weaker rhythms, the *side waves*, stand on the faster side of that clock.

Here they do, too. The three on the faster side together have a gain of 235, their mirror images on the slower side 34. That is 6.6 errors apart. One of the slower three is just above what chance reaches.

We expected this, so another AI agent measured it blind, with marks fixed before. It got eight nameless light curves and wasn't told that one was real. It named all seven made-up ones correctly and called the real one "faster side", by 6.9 errors. The slower side together was not above chance.

**This points to the beat. The white dwarf would then turn once in 91.51 s.** It is not shown:

- J1912-4410 is the opposite case. Its strongest clock is read as the spin, with side waves mostly on the slower side ([Pelisoli et al. 2023](https://arxiv.org/abs/2306.09272)).
- Our own control on that star missed its mark in practice (24 of 100 simulated stars recognized, 80 asked), so its light is too weak to tell.
- A flash that changes in height and in arrival time along the orbit can have one-sided side waves, too.

The discovery paper reads the 92 s as the spin and mentions a beat as a possibility. The slowing is the same either way.

## How we tested it

This work was not blind: we saw the slowing in ZTF's light by accident. Tests and marks were written down before each run. More tests, and what came late or was changed, are in the README.

| Test | Mark | Outcome |
|---|---|---|
| Known star AR Scorpii in ATLAS's light, first plan | within 3 errors of 4.74e-17 | **Missed**, 3.9 errors: our model left out its second clock. We stopped before opening our star there |
| This star in ATLAS, opened once, against ZTF's prediction | within 3 errors, and ahead of the best steady clock by 5 | Passed: 0.4 errors apart, ahead by 30 |
| Blind second measurement: three nameless light curves, two of them invented | right for both invented ones, the real one within 0.7e-17 of ours | Passed: 3.86e-17 ± 0.43e-17 |
| Infrared light, with both clocks fixed from visible light | slowing ahead of steady by 10 | Passed: ahead by 54.5 |
| Gaia's light, with the clocks fixed without it | reached by fewer than 1 in 1,000 random shifts | Passed: gain 168, none of 10,000 shifts above 85 |
| Gaia: the flash comes when ZTF and ATLAS say | within 5 s | **Missed for one of two**: 5.9 ± 2.4 s after ZTF, 3.0 ± 2.6 s after ATLAS |
| AR Scorpii and AO Piscium in the final program, ATLAS alone | right count, within 25% | Passed: AR Scorpii falls by 5.01e-17 (published 4.95e-17), AO Piscium rises by 7.06e-17 (7.51e-17 from its published periods). No clock fault does both |
| Real steady white dwarfs | one complete pass | **Missed** with ZTF's light. At a second try, with Gaia's, one of four passed |
| Does the slowing last, if the clock wanders? | 3 errors from zero for both kinds of wandering | **Missed**: 3.2 and 1.7 errors. With Gaia 5.2 and 3.8, but we still don't claim it |

**Who measured blind.** AI agents of the same model as ours, who did not know the star. They had the same light, so they test our work, not the telescopes. In the test with three curves they could know that a slowing was expected, so only its size and the invented curves count.

## What speaks against it

- **The clock may be wandering.** The clocks of white dwarfs that swallow gas do. In five of them, about 13 of 100 stretches of eleven years would show as large a fall by wandering alone (0 to 27, as only five stars were asked). No falling gas has been shown here, and AR Scorpii kept a steady pace from 2005 to 2022. Of simulated wandering clocks that look as calm as this one, 1 in 100 to 1 in 30 imitate the slowing.
- **An unseen companion could imitate it.** It would need at least 19 Jupiter masses and an orbit of about 30 years. That fits a little better than an even slowing, but wandering clocks do that, too.
- **A slowing clock doesn't make a white dwarf pulsar certain.** [Gaia22ayj](https://arxiv.org/abs/2501.01490) slows at a similar pace, its light is polarized by up to 40%, and still it swallows gas.

## What would settle it

- **Nights timed to a few seconds.** For 1 September 2027 we expect a peak of the 92-second wave, as ZTF sees it, 13 s (between 6 and 21 s) after BJD 2461649.5 (TDB). A steady clock would miss it by 39 s. Another team filmed the star with a Gemini telescope on 14 November 2026 and may publish first. We haven't seen that light; [our forecast for that night](https://skydex.org/j230641-244055-white-dwarf-clock#followup-forecast-for-14-november-2026) stands on this page.
- **Polarized light or X-rays** can show whether the white dwarf turns every 91.51 or every 92.18 seconds.
- **The measurements behind the discovery paper** can show whose count is right.

## Sources

AR Scorpii: Pelisoli et al. 2022 (arXiv:2208.08450), its beat and spin: Stiller et al. 2018 (arXiv:1802.04323). J1912-4410: Hodge et al. 2026 (arXiv:2611.34642). AO Piscium: Patterson et al. 2020 (arXiv:2001.07288).

Made with AI agents. No journal has reviewed it.

## Corrections

- 2026-12-31: **The blocks of years show the slowing less firmly than this page said.** It gave 3.2 ± 0.4, and without Gaia the same with about twice the error. Our rule for leaving out unclear blocks used simulated stars on our own slowing clock, so it favored blocks that agree with it. With a rule that knows no clock they give 3.1 ± 0.6, and 2.8 ± 1.3 without Gaia. The clock still slowed on average, and the one clock for all years is unchanged. For some hours a line here said that the blocks show the slowing without Gaia, too. They do, but much less firmly.
- 2026-12-31: The error of ± 0.21e-17 for ZTF and ATLAS alone was too small. The 95% range is 3.34e-17 to 4.53e-17.
- 2026-12-31: The discovery paper's list of rhythms doesn't lean our way. It fits neither count well.
- 2026-12-31: The title called the star a white dwarf pulsar. That is the discovery paper's name for it, and the slowing doesn't prove it.
- 2026-12-27: The first fit of visible light gives 3.90e-17, not 3.91e-17, and 3.84e-17 with a better orbit, not 3.88e-17 (now in the README).
