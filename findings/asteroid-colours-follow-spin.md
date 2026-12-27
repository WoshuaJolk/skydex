---
id: asteroid-colours-follow-spin
name: 'Asteroid colours that change in step with the spin: 58 of 1,151 in Gaia DR4 where chance gives 12, clearest in (533) Sara and (542) Susanna'
short_description: Colours of some asteroids repeat with their spin, in Gaia and ZTF; Sara and Susanna change by about 0.04 mag
claim: 'In Gaia DR4, the colours of some asteroids change in step with their spin. Of 1,151 asteroids brighter than G 16.5 with a known spin, 58 fit it better than 99% of deliberately wrong spins; chance gives about 12. In 25 asteroids picked from Gaia alone, ZTF, an independent survey, on average sees the same side red: a mean g-r wave of 9.4 to 10.6 mmag (0.001 mag, middle to top; errors 1.1 to 1.4) along Gaia''s red side with three light-curve models, against 0.9 to 2.1 (errors 1.2 to 1.5) in 25 quiet asteroids. A second list of 32 weaker cases did not pass the same test (0.5 to 3.1 sigma, 3 asked for). In the clearest two, (533) Sara and (542) Susanna, the reddest and the bluest side differ by about 0.04 mag; Susanna passed a separate Gaia analysis with a 0.1% limit, Sara did not. The cause is open.'
claim_type: statistical detection, with two named asteroids
kind: colour change with rotation
uat:
- Asteroids
- Asteroid surfaces
- Asteroid rotation
- Main belt asteroids
- Multi-color photometry
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/asteroid-colours-follow-spin/figure.webp
  figure_caption: 'Top: colour against the side facing us; dots are Gaia visits, diamonds are ZTF means, lines are the fitted waves. Bottom left: asteroids that beat 99% of the wrong spins. Bottom right: the ZTF test, one dot per asteroid, sorted by size, with one of our three light-curve models; the other two give means of 9.4 and 9.6.'
identifiers:
- (533) Sara
- (542) Susanna
summary_rows:
- label: Asteroids whose colour fits the true spin better than 99% of wrong spins
  value: 58 of 1,151; about 12 expected by chance
  dim: 44 of 1,126 with a second, simpler correction of the Gaia colours
- label: ZTF g-r wave along Gaia's red side, 25 asteroids picked from Gaia
  value: 9.4 to 10.6 mmag, middle to top, errors 1.1 to 1.4 (three light-curve models)
  dim: 0.9 to 2.1 mmag, errors 1.2 to 1.5, in 25 quiet asteroids; 1 mmag is 0.001 mag
- label: (533) Sara, reddest minus bluest side, Gaia
  value: 45 +- 7 mmag
  dim: 40 to 52 mmag in ZTF, same side
- label: (542) Susanna, reddest minus bluest side, Gaia
  value: 43 +- 5 mmag
  dim: 38 to 49 mmag in ZTF, same side
reproduce:
  command: 'cd findings/code/asteroid-colours-follow-spin/ && uv run --with numpy python measure.py'
  files:
  - path: findings/code/asteroid-colours-follow-spin/README.md
    label: What each file is, the method, every test, weaker cases
  - path: findings/code/asteroid-colours-follow-spin/measure.py
    label: Makes the main numbers of the page
  - path: findings/code/asteroid-colours-follow-spin/results.json
    label: Its output
  - path: findings/code/asteroid-colours-follow-spin/asteroid_results.csv
    label: One line per asteroid (most are noise)
  - path: findings/code/asteroid-colours-follow-spin/asteroids.csv
    label: Spins used, with their DAMIT models and papers
  - path: findings/code/asteroid-colours-follow-spin/gaia_visits_1.csv
    label: Gaia colours, one line per visit, part 1 of 6
  - path: findings/code/asteroid-colours-follow-spin/gaia_visits_2.csv
    label: Gaia colours, one line per visit, part 2 of 6
  - path: findings/code/asteroid-colours-follow-spin/gaia_visits_3.csv
    label: Gaia colours, one line per visit, part 3 of 6
  - path: findings/code/asteroid-colours-follow-spin/gaia_visits_4.csv
    label: Gaia colours, one line per visit, part 4 of 6
  - path: findings/code/asteroid-colours-follow-spin/gaia_visits_5.csv
    label: Gaia colours, one line per visit, part 5 of 6
  - path: findings/code/asteroid-colours-follow-spin/gaia_visits_6.csv
    label: Gaia colours, one line per visit, part 6 of 6
  - path: findings/code/asteroid-colours-follow-spin/ztf_chosen.csv
    label: ZTF magnitudes of the 25 chosen asteroids
  - path: findings/code/asteroid-colours-follow-spin/ztf_quiet.csv
    label: ZTF magnitudes of the 25 quiet asteroids
  - path: findings/code/asteroid-colours-follow-spin/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Tables made from public Gaia DR4 epoch spectra, DAMIT spins and ZTF alerts. The command takes about 10 minutes and starts from the corrected colours; the programs that made them from the ESA files are in colours_from_esa_files.
credit:
  observed_by: ESA Gaia (DPAC); Zwicky Transient Facility
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. That asteroids can change colour as they turn was known: Degewij, Tedesco & Zellner 1979 found changes above 0.03 mag in 6 of 24 asteroids, Mottola et al. 1994 in (243) Ida; Szabo et al. 2004 found colour changes in SDSS without known spins, and Hasegawa et al. 2024 list candidates from repeated infrared spectra. Humes & Agarwal 2026 tested in simulations how to find such asteroids in sparse survey data.'
data:
  survey: Gaia DR4; ZTF
  release: Gaia DR4 SsoXpEpochSpectrum and SsoObservation; ZTF alerts through the Fink broker, to 2026-12-24; DAMIT export of 2026-10-01
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Spins: DAMIT (Durech et al. 2010, CC BY 4.0) and the papers named in asteroids.csv; for Sara Durech et al. 2019, for Susanna Hanus et al. 2021. ZTF: Palomar Observatory and the ZTF project (Bellm et al. 2019; Masci et al. 2019), alerts through Fink (Moller et al. 2021), positions from IMCCE Miriade.'
known_check:
  date: '2026-12-27'
  sources:
  - ADS (about 40 searches), arXiv, a local index of Zenodo records, GitHub, Skydex entries and pull requests; VizieR keyword search did not answer and SIMBAD was offline
  - 'Full texts searched for this effect: Mahlke et al. 2026 (arXiv:2612.11155), Gaia Collaboration, Tanga et al. 2026 (arXiv:2612.04628) and Cellino et al. 2026 (arXiv:2612.05482) on asteroids in Gaia DR4; Humes & Agarwal 2026 (arXiv:2605.22353). Hasegawa et al. 2024 (AJ 167, 224) and Degewij et al. 1979 (Icarus 40, 364), searched through ADS, do not name Sara or Susanna.'
  result: We found no earlier report of a colour change with rotation for Sara or Susanna, and no such search in Gaia data. Cellino et al. 2026 mention substantial variegation of the BP and RP magnitudes of (9) Metis and (21) Lutetia, without tying it to the spin.
reported_to: not yet
---

## Plain-language summary
Asteroids spin, so we see one side and then the other. In Gaia DR4, more asteroids change colour in step with their spin than chance allows, and a second survey, ZTF, on average sees the same sides red. The clearest are (533) Sara and (542) Susanna: one side looks about 4% redder than the other.

## Introduction
Colour changes with rotation were known: Degewij, Tedesco & Zellner (1979) found more than 0.03 mag in 6 of 24 asteroids, Mottola et al. (1994) 0.045 mag in (243) Ida. Szabó et al. (2004) saw colour changes in SDSS without known spins, Hasegawa et al. (2024) list candidates from infrared spectra, and Humes & Agarwal (2026) simulated searches like ours. We add a search in real Gaia data, a check with a second survey, and two named cases.

## Methods
Gaia's epoch spectra are not corrected for time, telescope and detector row (Mahlke et al. 2026), so we corrected their colours with other asteroids, in two separate ways. We then fitted one smooth colour wave around each asteroid, with its published spin from DAMIT, a public catalogue of asteroid shapes and spins, and with thousands of wrong spins.

ZTF takes its green (g) and red (r) pictures at different times, so the changing brightness of the turning asteroid (its light curve) must be fitted together with the colour; we did this with three models. The choice of asteroids and the 3-sigma pass mark were written before we fetched ZTF data; two of the three models were added later.

## Results
Of 1,151 asteroids brighter than G 16.5, 58 beat 99% of the wrong spins (44 of 1,126 with the simpler correction); chance gives about 12. We set that brightness limit after a first look; in an earlier version of the test without it, 90 of 3,409 passed, where chance gives 34.

In 25 asteroids chosen from Gaia alone, with our first version of the test and a stricter rule (19 of them are among the 58), ZTF finds a mean wave of 9.4 to 10.6 mmag (0.001 mag, middle to top) along Gaia's red side, 7 to 10 sigma; without Sara and Susanna, 7.8 to 9.1 mmag. In 25 quiet asteroids it is 0.9 to 2.1, at most 1.5 sigma.

The two clearest cases:

| | (533) Sara | (542) Susanna |
|---|---|---|
| Reddest minus bluest side, Gaia, BP-RP scale (mmag) | 45 ± 7 | 43 ± 5 |
| Same, ZTF g-r, three models | 40 to 52, ± 8 to 10 | 38 to 49, ± 10 to 13 |
| Red side, Gaia (longitude in DAMIT model) | 207° ± 9° | 21° ± 7° |
| Red side, ZTF | 210° to 225°, ± 11° | 42° to 46°, ± 11° to 19° |
| Wrong spins that fit as well, Gaia, main and simple correction | 1 and 3 of 20,000 | 0 and 5 of 20,000 |

## Ruled out

| Explanation | Why not |
|---|---|
| Chance | With another asteroid's spin only 16 and 10 pass, not 58 and 44 |
| A long shape, seen twice per turn | At half the period 12 and 12 pass, as by chance |
| Colour errors following brightness | With brightness in the fit, 54 and 38 still pass |
| A fault in Gaia | ZTF, another telescope, agrees on the red side in 19 to 21 of the 25 |

## Limits
- We cannot say which of the 58 are chance; only 22 pass with both corrections.
- Sara is the weaker of the two. It has only 23 Gaia visits, and the wave is 9 ± 6 mmag (middle to top) in the first half of them against 28 ± 4 in the second. It did not pass a separate analysis from the ESA files with a limit of 0.1%: with the 16 best-centred visits, as first planned, 0.6% of wrong spins fitted better in one colour and 15% in another; with all visits, 0.12%. Its case rests mainly on ZTF finding the same side. Susanna passed both times.
- A second list of 32 weaker cases did not pass: we had asked ZTF for 3 sigma and got 0.5 to 3.1, depending on the model.
- One wave is not a map, and we do not know the cause: minerals, age, grain size, or a lopsided shape (surfaces lit at a slant can look redder).
- Susanna is a candidate binary: its Gaia positions wobble with a period of 10.02 to 10.04 h, close to its 10.09 h spin (Liberato et al. 2024, A&A 688, A50). One conference abstract already counts it among the known binaries (Kruhlyi et al., EPSC 2026-1126). A lopsided body or a close companion could play a part in both effects, and then no single body need have a redder side; we did not test this. Sara is not on the 2024 list.
- Sara and Susanna were picked for strong waves, so their sizes may be a little too large. ZTF's g-r spans less of the spectrum than BP-RP: an even change of slope should look about 0.6 times as large there, and ZTF finds 1 to 2 sigma more. The surveys agree in the side; this is not a test of the size.
