---
id: kepler-sunlike-superflares-double-cosmic-ray-hits
name: "Superflares on Sun-like stars: most of the 2,889 listed are double cosmic-ray hits"
short_description: "The 'one superflare per century' on stars like the Sun is mostly particles hitting one camera pixel twice"
claim: "About five in six of the 2,889 Kepler superflares behind the rate of one per century on Sun-like stars (Vasilyev et al. 2024) are two cosmic rays striking the same detector pixel in consecutive half-hour readings. For 5500 to 6000 K stars with low variability, 1e34 to 1e35 erg flares counted the same way fall from 9.3 to 1.06 ± 0.18 per 1,000 years. Allowing for real flares that the search misses, the rate is about 2.7 (1.8 to 4.8) per 1,000 years. A third round places each flare on the sky: 98 of 318 come from beside the star. On quiet stars with no sign of a companion it leaves 4.9 (1.5 to 14) per 1,000 years where a rotation of 20 days or more is seen, and 0.3 (0.03 to 1.8) where no period is seen. Unseen red dwarf companions could make all of these, so they are upper limits for single stars."
claim_type: refutation
kind: superflare-rate-audit
uat:
  - Stellar flares
  - Solar analogs
  - Cosmic rays
  - Astronomy data analysis
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"
viewer: figure
images:
  cutout: findings/assets/kepler-sunlike-superflares-double-cosmic-ray-hits/flare_or_hit.webp
  cutout_label: "Animation: a listed superflare (top) and a real flare (bottom), pixel by pixel"
  crosshair: false
  figure: findings/assets/kepler-sunlike-superflares-double-cosmic-ray-hits/solar_storms.webp
  figure_caption: "Days with many particle hits (blue) are the days with many candidate flares (orange), and they follow eruptions on our own Sun. Bottom left: the flares per day in the published list and on the 11 days the study dropped, against particle hits. The line is not a fit; it assumes 16% real flares and double hits for the rest."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
  - "KIC 1849398"
  - "KIC 3525734"
summary_rows:
  - label: Real flares in the list
    value: "16 ± 2%, about 470 of 2,889"
    dim: "14 ± 1% if planted flares set the scale; repeats with other code: 10 to 25%"
  - label: Rate, 5500 to 6000 K, quiet
    value: "9.3 becomes 1.06 ± 0.18 per 1,000 yr"
    dim: "1e34 to 1e35 erg, counted as in the paper"
  - label: Same, with missed flares added
    value: "about 2.7 (1.8 to 4.8) per 1,000 yr"
    dim: "one per 200 to 600 yr; the search finds about 4 in 10 realistic flares"
  - label: Same, new search of all light curves
    value: "2.5 (1.3 to 4.4) per 1,000 yr"
    dim: "27 flares on 24 stars; separate code, does not use the published list"
  - label: Flares beside the star, not on it
    value: "98 of 318"
    dim: "quiet stars, placed with Kepler's own star images; 67 fall on a fainter star seen by Gaia"
  - label: "Rate on the star, period of 20 days or more"
    value: "4.9 (1.5 to 14) per 1,000 yr"
    dim: "12 flares on 7 stars with no sign of a companion; upper limit for single stars"
  - label: "Rate on the star, no period seen"
    value: "0.3 (0.03 to 1.8) per 1,000 yr"
    dim: "1 flare in 50,000 star-years; the Sun's own period would often be missed"
  - label: Expected from red dwarfs too close to see
    value: "8 (4 to 17) per 1,000 yr"
    dim: "from flares seen on 12 wide partners in TESS and simulated Gaia data"
  - label: "TESS and Kepler, no companion sign, any rotation (round 2)"
    value: "6.2 and 5.4 per 1,000 yr"
    dim: "95% ranges 2.5 to 13.8 and 3.1 to 9.1"
  - label: Stars that Gaia DR4 lists as double
    value: "24 ± 3% with real flares"
    dim: "10.1 ± 0.8% with only false flares, 9.9 ± 0.1% with none"
  - label: 46 kept days with 1.25 to 2.5 times normal hits
    value: "177 listed flares"
    dim: "96 expected"
viewer_data: {}
reproduce:
  command: "python3 findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/analyze.py"
  files:
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/analyze.py
      label: Recomputes every share, rate and fit quoted here
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/flares.csv
      label: Verdict for each flare, by its row in Data S2 of the paper
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/days.csv
      label: Particle hits, candidates, listed and dropped flares per day
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/inputs.json
      label: Templates, histograms and star counts
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/planted_flares.csv
      label: Share of planted flares that the search finds
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/planted_flares.go
      label: Plants flares in real light curves and searches them
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/results.json
      label: Output of analyze.py
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/notes.md
      label: Methods in detail, limits, changes to the plan
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/plan.md
      label: Plan for the companion test, written before it was run
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/second_round_rates.py
      label: "Second round: recomputes every rate"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/second_round.json
      label: "Second round: flares per star, star-years, share of planted flares found"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/second_round_results.json
      label: "Second round: output of second_round_rates.py"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/second_round_figure.py
      label: "Draws the second-round figure"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/kepler_search_2.go
      label: "New Kepler search with real flare shapes"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/kepler_fit.py
      label: "Fits every Kepler candidate"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/kepler_templates.py
      label: "Flare templates and event reader for kepler_fit.py"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/flare_rules.py
      label: "All rules a Kepler or TESS candidate must pass"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/pixel_position.py
      label: "Position and shape of the flare light in the raw pixels"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/period_search.py
      label: "One search for short periods in flaring and ordinary stars"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/tess_search_2min.go
      label: "TESS search, 2-minute light curves"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/tess_search_200s.go
      label: "TESS search, 200-second light curves"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/tess_fit.py
      label: "Fits every TESS candidate"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/tess_events.py
      label: "Event reader for tess_fit.py"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/third_round_rates.py
      label: "Third round: recomputes every rate and the companion forecast"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/third_round.json
      label: "Third round: flares per star, positions, planted flares, controls"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/third_round_results.json
      label: "Third round: output of third_round_rates.py"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/third_round_figure.py
      label: "Third round: draws the sky map"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/flare_position.py
      label: "Third round: places the light of a flare on the sky"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/companion_simulation.py
      label: "Third round: companions that Gaia would miss"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/cleaner_copy.py
      label: "Third round: learns what Kepler's cosmic-ray cleaner removes"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/third_round_plan.md
      label: "Third round: plan and pass criteria, written before the tests"
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/star_shape_fit.py
      label: Star image against one lit pixel, with planted flares
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/star_image_model.py
      label: Kepler star image and cutout reader
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/two_template_share.py
      label: Share of real flares from the pixel test
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/rates.py
      label: Shares and rates for each group of stars
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/est.py
      label: Reads the pixel-test results
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/event_classes.py
      label: Sorts single events by shape
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/position_step_copy.py
      label: Copy of the paper's position step, after LOSE v1.0.2 (CC BY)
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/evio.py
      label: Reads the search output
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/flare_search.go
      label: Copy of the published light-curve search
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/double_hit_forecast.go
      label: Pairs measured cosmic-ray hits to predict double hits
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/daily_hits.go
      label: Counts hits reading by reading
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/gaia_binaries.py
      label: Gaia DR4 binaries among the stars
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/companion_forecast.py
      label: Flares expected from hidden small companions
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/animation.py
      label: Draws the animation
    - path: findings/code/kepler-sunlike-superflares-double-cosmic-ray-hits/storm_figure.py
      label: Draws the storm figure
  repo: null
  data_inputs: "Kepler DR25 light curves and target pixel files (MAST); Data S1 and S2 of Vasilyev et al. 2024; Gaia DR4 nss_two_body_orbit, nss_acceleration_astro, gaia_source; Berger et al. 2020; CDAW list of solar energetic particle events. Second round: TESS 2-minute and TESS-SPOC 200-second light curves (MAST); Gaia DR4 nss_non_linear_spectro, nss_multiple_orbits, nss_resolved_pair; rotation periods of McQuillan et al. 2014, Santos et al. 2021, Reinhold et al. 2023 and Table S1 of Vasilyev et al. 2024. Third round: Kepler pixel response functions and 1-minute light curves (MAST); Gaia DR4 gaia_source and ap_emission; wide binaries of El-Badry et al. 2021; 2MASS; AllWISE; LAMOST DR7."
credit:
  observed_by: "NASA Kepler; NASA TESS; ESA Gaia"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic). Flare and star lists: Vasilyev et al. 2024"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "Kepler, TESS, Gaia"
  release: "Kepler DR25, TESS sectors 1 to 108, Gaia DR4"
  usage_rules: "Public NASA/MAST and ESA data. The star numbers, times and energies of the published list are not repeated here"
known_check:
  date: "2026-12-27"
  sources:
    - "Skydex findings"
    - "Works citing doi:10.1126/science.adl5441 in OpenAlex and Semantic Scholar; arXiv, DataCite and web search"
    - "arXiv:2412.12265, 2209.13903, 2602.10243, 1308.1480, 1804.02621, 1903.01056, 2507.08911; Okamoto et al. 2021 (doi:10.3847/1538-4357/abc8f5); Zenodo 10.5281/zenodo.25599353"
  result: "No earlier test of these flares against double cosmic-ray hits found. Yang et al. 2018 already found only 141 of 332 two-reading Kepler candidates to be true flares. A Zenodo record of 24 Dec 2026 compares the same stars with Gaia DR4 binaries and stays undecided. The journal's online comments could not be opened."
reported_to: "not yet"
---

## Plain-language summary
In 2024 a study of 56,450 stars found that stars like the Sun let off a giant flare about once a century, which would be alarming news for us. About five in six of those flares turn out to be cosmic rays that happened to hit the same spot of the Kepler telescope's camera twice in a row. Real ones still happen, but many of them come from a small, faint star next to the one we were watching. Stars that look as calm as the Sun, with no visible rotation, gave one flare in 50,000 years of data. Stars whose slow spin can be seen flare more often, but hidden red dwarfs could be behind all of those.

## Introduction
Kepler's software removes a cosmic ray by comparing each reading with its neighbours, so a pixel hit twice in a row keeps most of the false light. NASA's early software description called such pairs "extremely unlikely". The study asked for at least two bright readings in a row, which is what those pairs look like. It did fit the position of the light in both images, and warned that contamination "might strongly affect the flare statistics", but it did not test whether the light has the shape of a star. Earlier work had found far rarer flares (Okamoto et al. 2021: about one per 3,000 years at 7e33 erg).

## Methods
For all 2,889 listed flares we compared the extra light with the star's own image in Kepler's raw pixels, and measured whether the light fades afterwards. Listed flares with a third bright reading and chance pairs of real cosmic-ray hits calibrate the pixel test; its clear cases calibrate the fading test, so the two are not independent. We planted realistic flares in 3,187 light curves to see how many the search finds. Gaia DR4 shows which stars have a companion. Four AI-run repeats and one blind attempt to disprove the result used separate code.

**Second round (26 December 2026).** To get a rate that does not lean on the published list, we wrote new code and searched all 681,000 Kepler light curves of 46,000 stars at 5500 to 6000 K, and 144,000 TESS light curves of 42,000 stars. TESS reads every 2 minutes or 200 seconds, so two particle hits cannot pass for a flare. Every star gets the same labels whether it flared or not: a companion mark (any sign in Gaia DR4) and "fast" (a known period under 20 days, or a signal under 10 days in our own search). Two AI-run reviews with separate code tried to break the numbers. The first found fast rotators in our main group and changed the rate; the second confirmed the final one and widened its range.

**Third round (27 December 2026).** Tests and pass criteria were written down first (third_round_plan.md). Every flare was placed on the sky by fitting the star and the extra light with Kepler's own star images. On active stars this is good to about 0.2 arcseconds; the older method let flares of neighbours pass and lost some real ones. We then forecast flares from unseen companions, compared flares with 1-minute data, copied Kepler's cosmic-ray cleaner, and checked the ten flaring stars of round two against ordinary ones.

## Results
- **Shape (animation):** a listed flare typically lights one pixel for two readings and then stops. A real one brightens the whole star image and fades over hours. We find 16 ± 2% real flares; the blind test also gives 16% (range 13 to 21%).
- **The paper's own average flare** (its Figure S5) is two equal readings, 1.00 and 0.97, followed by 0.02. Most real flares fade over several readings.
- **Solar storms (figure):** the study dropped its 11 busiest days as instrument trouble. All 11 follow eruptions on our own Sun. On 46 days it kept, with 1.25 to 2.5 times the normal particle hits, it lists 177 flares where 96 are expected. Double hits predict about 210, since pairs grow with the square of the hits.
- **Numbers fit:** pairing measured hits at random predicts 1,300 to 3,900 double hits in the list, depending on the method; about 2,400 are needed.
- **Companions:** Gaia DR4 lists 24 ± 3% of the stars with real flares as double, against 10% of all others, including those with only false flares.
- **Missed flares:** the search finds only 4 in 10 realistic flares of 1e34 to 1e35 erg. The study measured this with its own average profile, which is easier to find.

| Flares per 1,000 years | Published | Real, counted the same way | Real, with missed flares added |
| :--- | :--- | :--- | :--- |
| 5500 to 6000 K, low variability, 1e34 to 1e35 erg | 9.3 | 1.06 ± 0.18 | 2.7 (1.8 to 4.8) |
| Same, no companion in Gaia DR4 | not given | 0.73 ± 0.13 | 1.9 (1.2 to 3.3) |
| Stars of the first row, 3e34 to 1e35 erg | 3.3 | 0.34 ± 0.09 | 0.5 (0.3 to 1.1) |
| All 56,450 stars, 1e34 to 1e35 erg | 8.6 | 1.43 ± 0.16 | 3.3 (2.2 to 5.7) |
| 5500 to 6000 K, low variability, rotation 20 to 30 days | 7.7 | 1.9 ± 0.5 | |

### Third round: is there a rate for stars like the Sun?

![Sky map of 318 flares around their stars, with 98 of them beside the star, and flare rates for five groups of stars.](findings/assets/kepler-sunlike-superflares-double-cosmic-ray-hits/third_round.webp)

| Quiet stars, 5500 to 6000 K, flares on the star itself | Flares / stars | 1e34 to 1e35 erg, per 1,000 years | Without the 1-minute correction |
| :--- | :--- | :--- | :--- |
| No companion mark, period of 20 days or more | 12 / 7 | **4.9 (1.5 to 14)** | 3.2 (1.2 to 7.1) |
| No companion mark, no period known | 1 / 1 | **0.3 (0.03 to 1.8)** | 0.2 (0.02 to 1.0) |
| Both together | 13 / 8 | 2.4 (0.7 to 6.9) | 1.6 (0.6 to 3.5) |
| Companion mark, not fast | 29 / 17 | 17 (7 to 44) | 11 (6 to 21) |
| No companion mark, fast | 50 / 24 | 47 (19 to 112) | 31 (17 to 52) |

- **The wrong star:** 98 of 318 flares lie 0.6 to 4.5 arcseconds from the star. Two of the ten stars in the main group of round two, KIC 7946652 and KIC 8640107, only had flares of fainter neighbours. Of 40 neighbours checked, 9 move with the star; most are chance red dwarfs.
- **Hidden companions can explain the rest:** partners of 0.3 to 0.75 solar masses flare about 51 (27 to 89) times per 1,000 years, from 12 flares on wide partners in TESS. Simulated Gaia data leave 0.16 such companions per unmarked star unseen. That predicts 8 (4 to 17) flares per 1,000 years. The same forecast gives 21 for stars with a companion mark, where we see 17.
- **But not on the calmest stars:** the forecast expects about 28 seen flares on stars with no known period, and there is one. Flares of neighbours show up on both kinds of star alike (4 and 6 stars), so this is not a blind spot.
- **Length:** in 1-minute data 12 real flares pass our half-hour rules where 18.4 were expected, a ratio of 0.65 (0.28 to 1.09). This missed our 25% goal, and the main column corrects for it. Without stars with repeated dips the ratio is 0.98.
- **Cleaner:** Kepler's cosmic-ray cleaner removes about 17% of a real flare's light, but only 3% of planted flares are lost because of it.
- **Activity, undecided:** the rate rises with the star's own variability as a power of 0.8 (-0.2 to 1.8). In TESS, quiet flaring stars rank slightly high in Gaia's calcium index (0.62 where 0.50 means no link, chance 3%).
- **Star by star, a hint:** of the other eight stars of round two, KIC 8958017 and KIC 9944991 have a larger velocity error in Gaia DR4 than 99 in 100 ordinary stars of the same kind, which can mean a companion. The plan expected at least three of ten. No other sign passes that limit.

### Second round: how often are the real ones?

![Mean light of published flares over four readings, and flare rates with 95% ranges for eight groups of stars.](findings/assets/kepler-sunlike-superflares-double-cosmic-ray-hits/second_round.webp)

| Quiet stars, 5500 to 6000 K, per 1,000 years | Flares / stars | 1e34 to 1e35 erg | 3e34 to 1e35 erg |
| :--- | :--- | :--- | :--- |
| Published | | 9.3 | 3.3 |
| Kepler, stars of the published sample | 27 / 24 | 2.5 (1.3 to 4.4) | 0.5 (0.3 to 0.9) |
| **Kepler, no companion mark, not fast** | 16 / 10 | **1.5 (0.4 to 3.6)** | 0.4 (0.1 to 1.3) |
| of these, period of 20 days or more | 14 / 8 | 4.5 (1.7 to 10.1) | 1.2 (0.4 to 3.4) |
| of these, no known period | 2 / 2 | 0.25 (0.06 to 0.8) | 0.1 (0.03 to 0.4) |
| Kepler, companion mark, not fast | 28 / 17 | 10 (5 to 19) | 3.2 (1.5 to 6.3) |
| Kepler, no mark, fast | 55 / 26 | 32 (17 to 58) | 12 (7 to 21) |
| Kepler, no mark, any rotation | 73 / 37 | 5.4 (3.1 to 9.1) | 1.9 (1.2 to 3.2) |
| TESS, no mark, any rotation | 18 / 9 | 6.2 (2.5 to 13.8) | 1.9 (0.6 to 4.8) |

- **Double hits, seen again:** the 470 clearest "one pixel" events have 0.00 ± 0.01 of their peak light left at the third reading; the 99 star-like ones have 0.22 ± 0.02.
- **Published sample:** on the same stars, counted the same way, the new search gives a rate 3.7 times lower than published (2 to 7).
- **Companions:** at equal brightness, quiet stars with a companion mark flare about 5 times (Kepler) and 15 times (TESS) as often as stars without one.

## Discussion
The share of false flares is firm; the first corrected rate was not. It leans on the assumed length of real flares and on how their number falls with energy, and correcting flare by flare gives up to twice as many. Between 3e34 and 1e35 erg, where the search finds most flares, the correction is small. Sixty-one stars with three or more listed flares supply about two thirds of the real ones. Hidden red dwarf companions could account for most of the real flares. The verdict on a single flare is only "likely", above all for faint ones. The authors have not been contacted.

The second round agrees with it but has limits of its own. The rate of 1.5 is an average over two unlike groups and not a rate for the Sun, whose period would often be missed at Kepler's precision. It rests on ten stars: without KIC 4555021 it is 1.2, and with a period limit of 22 instead of 20 days it is 1.0. TESS and Kepler agree only within a factor of about three. The groups were settled after some flares had been seen. Raw Gaia images showed a second light beside 15 of the first 25 flaring TESS stars, but only 3 of 33 in a fresh sample, so we do not claim hidden companions beyond the catalogue marks.

The third round narrows this but does not give a rate for single stars like the Sun, only upper limits. The low rate for stars without a visible period rests on one flare, and about one of the 13 may be a false alarm: with time running backwards, one event passes every test. The split by rotation was already known from round two, so it is not an independent test. KIC 4555021 made four of the 12 flares of the slow rotators; without it their rate is 3.6 (1.0 to 11). The rows of round two are kept for the record. Repeated velocities, first of KIC 8958017 and KIC 9944991, and sharp images would show whether any of these stars is a single superflare star.

## Corrections
- 2026-12-27: Added a third round. The position test of round two let some flares of neighbouring stars pass and lost some real ones. With the new one the rate for quiet stars with no companion mark and no fast rotation is 2.4 (0.7 to 6.9) instead of 1.5 (0.4 to 3.6), mostly because of a new correction from 1-minute data. We now quote stars with and without a visible period separately, as upper limits for single stars.
- 2026-12-26: Added a second round with new code: a search of all Kepler light curves of these stars, a check with TESS, and one set of companion and rotation labels for all stars. The share of double hits is unchanged. The rate for stars without a companion was 1.9 (1.2 to 3.3); it still included fast rotators, and the new value without them is 1.5 (0.4 to 3.6).
