---
id: mirror-star-nuggets-desi-null
name: "No thin mirror-star nuggets found among 27,673 stars with DESI spectra"
short_description: "Searched spectra of 27,673 stars for the predicted glow of dark-matter stars: none matches the published models"
claim: "Null result: a search of 27,673 Gaia stars with DESI DR1 spectra (parallax above 5 sigma, BP-RP -0.1 to 1.15, well below the main sequence) found none with the spectrum published for thin mirror-star nuggets; the 79 stars that passed the search rules each have an ordinary explanation. Planted model spectra came back in 85% of cases at signal-to-noise 5-8 and 93% at 8-12, averaged over 64 models. For models of absolute magnitude 10 to 11 the 95% upper limit is 1.4e-8 to 2.1e-7 per cubic parsec, depending on the model, if they are spread evenly in space and look exactly like the published spectra. Real nuggets may look different: in gas as dense as in most of the models we expect the brightness step at 8206 Å, which the search uses, to move. A rough test then finds only 37 to 58% of planted signals, so for them the limits are weaker. Howe et al. (2022) had searched Gaia photometry for such objects before."
claim_type: null-result
kind: 'null search: mirror stars'
uat:
- Dark matter
- White dwarf stars
- Cataclysmic variable stars
- Spectroscopy
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/mirror-star-nuggets-desi-null/figure.webp
  figure_caption: "Top: a published nugget model planted in the noise of a real DESI spectrum. Second: SDSS J1243+0255, a known cataclysmic variable that shows the same two signs. Bottom left: stars searched (grey), models (blue; cross: one we cannot find), stars that passed a rule (orange), and one star left over from a second search (green). Bottom right: 95% upper limit for each of 63 models."
identifiers:
- SDSS J124325.92+025547.5
- Gaia DR4 3722151325959203456
- ZTF21aavpixt
summary_rows:
- label: Stars searched
  value: 27,673
  dim: 35,638 DESI DR1 spectra
- label: Passed a rule
  value: 79 stars, all explained
  dim: 68 are cataclysmic variables
- label: Planted signals recovered
  value: 85% at S/N 5-8, 93% at 8-12
  dim: average of 64 models, single ones 0 to 100%; 98% of the stars are above 5
- label: Upper limit, absolute magnitude 10-11
  value: 1.4e-8 to 2.1e-7 per cubic parsec
  dim: 95%, uniform density, nine models, spectra exactly as published
reproduce:
  command: 'cd findings/code/mirror-star-nuggets-desi-null/ && python3 check_numbers.py'
  files:
  - path: findings/code/mirror-star-nuggets-desi-null/README.md
    label: What each file is, search rules, independent checks
  - path: findings/code/mirror-star-nuggets-desi-null/check_numbers.py
    label: Recomputes quoted numbers from the tables
  - path: findings/code/mirror-star-nuggets-desi-null/passing_stars.csv
    label: The 79 stars that passed, with class and measurements
  - path: findings/code/mirror-star-nuggets-desi-null/limits.csv
    label: Upper limit for each model
  - path: findings/code/mirror-star-nuggets-desi-null/recovery_models.csv
    label: Planted signals and what came back, per model
  - path: findings/code/mirror-star-nuggets-desi-null/planted_moving.csv
    label: Test signals that move at up to 300 km/s, per model
  - path: findings/code/mirror-star-nuggets-desi-null/planted_moved_step.csv
    label: Rough test with the step moved, as expected in dense gas
  - path: findings/code/mirror-star-nuggets-desi-null/planted_widths.csv
    label: Line widths measured on planted signals
  - path: findings/code/mirror-star-nuggets-desi-null/score.py
    label: The search rule
  - path: findings/code/mirror-star-nuggets-desi-null/volume.py
    label: How no finds become a limit
  - path: findings/code/mirror-star-nuggets-desi-null/period.py
    label: Period of the left-over star from the attached ZTF data
  - path: findings/code/mirror-star-nuggets-desi-null/make_figure.py
    label: Draws the figure from the attached tables
  repo: null
  data_inputs: Public spectra, catalogues and models, listed under data. The spectra are not attached.
credit:
  observed_by: DESI; ESA Gaia (DPAC); ZTF
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. The idea is by Curtin and Setford (2020); the model spectra are by Armstrong, Gurbuz, Curtin and Matzner (2024).
data:
  survey: DESI; Gaia; ZTF
  release: DESI DR1 spectra and stellar catalogue; Gaia DR3 and DR4; ZTF light curves
  usage_rules: 'Public data. DESI DR1: DESI Collaboration et al. 2026, AJ 171, 285 (CC BY 4.0; acknowledgement text at data.desi.lbl.gov/doc/acknowledgments), read through SPARCL at NSF NOIRLab. White dwarf classes: Swan et al. 2026 (MNRAS, arXiv:2609.04314). Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required), partly through Gaia@AIP (Leibniz Institute for Astrophysics Potsdam). Models: Armstrong et al. 2024 (ApJ 965, 42), github.com/davidrcurtin/mirror_star_emissions, magnitudes as corrected by the authors in October 2026; idea: Curtin and Setford 2020 (Phys. Lett. B 804, 135391). Thick nuggets: Cabral et al. 2026 (ApJ 1009, 65). ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD viewer (Malanchev et al. 2023). Variable stars: AAVSO VSX (Watson et al. 2006), through VizieR (CDS, Strasbourg).'
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries (2,920) and pull requests, for mirror stars and for the left-over star
  - ADS (abstracts, full text, citations of the model papers), arXiv, GitHub code, a local index of Zenodo records
  - AAVSO VSX, ALeRCE, the ZTF periodic variables of Chen et al. 2020, and Gaia DR3 and DR4 variable stars, for the left-over star
  result: "We found no search for mirror stars in survey spectra. Howe et al. (2022, arXiv:2112.05766) searched Gaia photometry with simplified models, listed 14 candidates, judged the three they could examine likely to be white dwarfs without excluding mirror stars, and projected limits. Armstrong et al. (2024) compared their models with SDSS white dwarf spectra and proposed searches in spectroscopic surveys. The left-over star is already listed as variable: Gaia DR4 (class SOLARLIKE, not in the short-timescale or rotation tables) and ZTF alerts (ZTF21aavpixt); we found no published period. SIMBAD was offline."
reported_to: not yet
---

## Plain-language summary
Mirror stars are hypothetical stars made of dark matter. Curtin and Setford (2020) pointed out that ordinary gas could collect in their centres and glow. Armstrong et al. (2024) computed the spectrum of such a "nugget" when its gas is thin, and proposed searching for it. None of 27,673 stars shows such a spectrum. Real nuggets may look different from the published models; our limits for those are weaker.

## Method
Thin nuggets show hydrogen emission and are brighter just short of 8206 Å than just beyond; ordinary stars are not. We fitted 127 published models to DESI DR1 spectra of stars well below the main sequence, mostly white dwarfs. We planted the 64 different models brighter than absolute magnitude 15 in the noise of 993 featureless white dwarfs: 85% came back at signal-to-noise 5-8 and 93% at 8-12.

## Ruled out
79 stars passed the search rules:

| What passed | Stars | Why it is not a nugget |
|---|---|---|
| Cataclysmic variables (white dwarfs pulling gas from a companion) | 68 | 64 have H-alpha wider than 400 km/s; three show white dwarf absorption; the last: see below |
| White dwarfs with metals | 6 | calcium absorption imitates the step |
| White dwarf + main-sequence star | 2 | broad white dwarf absorption; in one of them we see no companion |
| Hydrogen white dwarf | 1 | absorption; narrow lines, probably from a nebula in the line of sight |
| Featureless white dwarf | 1 | gap in the data |
| Active galaxy | 1 | redshift 0.631 (our reading) |

Classes are from Swan et al. (2026), or VSX for five cataclysmic variables. We expect nugget H-alpha lines under about 250 km/s. In seven of the 64 models, however, blended carbon and nitrogen lines make H-alpha look wider than 400 km/s; for those the second test decides.

A second test does not need these classes. The misfit is what a smooth curve fails to describe. We refitted 144 spectra (the 88 in which the 79 stars passed, and 56 near misses) with models moving at up to 600 km/s: none removes more than 62% of the misfit. For 99.6% of the recovered test signals planted with speeds up to 300 km/s, one does.

SDSS J1243+0255 (figure) is a cataclysmic variable known since Szkody et al. (2003). Its absolute magnitude is 8.6 and its H-alpha about 160 Å strong; models brighter than 12 reach about 10 Å.

## Upper limits
95%, in units of 10⁻⁸ per cubic parsec, with each model's own recovery. Last column: density in the middle plane of a disc with a 300 pc scale height.

| Absolute magnitude | Models | Even density | Median | Median, disc |
|---|---|---|---|---|
| 6-8 | 2 | 1.0-1.9 | 1.4 | 17 |
| 8-10 | 7 | 0.5-7.7 | 3.1 | 18 |
| 10-11 | 9 | 1.4-21 | 2.9 | 6.7 |
| 11-12 | 9 | 3.1-43 | 13 | 23 |
| 12-13 | 9 | 7-96 | 22 | 34 |
| 13-14 | 14 | 28-160 | 58 | 80 |
| 14-15 | 13 | 110-360 | 260 | 320 |

One model (magnitude 14.5, H-alpha 0.7 Å) was never recovered and has no limit.

## One star left over
Thick nuggets (Cabral et al. 2026) would look like normal stars that are far too faint. A separate search for those, without a limit, left Gaia DR4 3722151325959203456: a 6,600 K spectrum, 3.6 magnitudes too faint. It varies by about 0.01 magnitudes either way every 1.7649 hours, drifts by up to 0.2 over months, and its H-alpha absorption is weaker than in 25 similar stars. We suspect a stripped star in a close binary, but have no velocities to test that, so a thick nugget is not strictly excluded.

## Limits
- They hold only for published thin models brighter than magnitude 15, ignore dust, and assume that DESI observed such objects as often as real Gaia stars of the same brightness. Outside its white dwarf selection (open circles in the figure) it observed few stars, so the limits there are less certain.
- The published spectra have their step exactly at 8206 Å. In gas as dense as in most of these models, we expect the last hydrogen lines to merge and move the step to about 8,400 to 8,900 Å. In a rough test our rules found only 37 to 58% of such planted signals instead of 91%, and about half of those found failed the misfit test. For real nuggets the limits are therefore weaker than the table says, and for some models there is practically none.
- One of two search rules was added after a first planting run, before any star was scored. The tests that rule out the 79 stars were set after we knew them. The recipe for the limits changed three times.
- Two other calculations differ from the table by at most 30% for the even density and 49% for the disc.
- A blind repeat by another AI agent, for objects with at least 20% nebular light, also left no star.

## Corrections
- 2026-12-27: Short description, claim and summary now say that the search and its limits hold for the published model spectra, and that they are weaker for real nuggets if these look different. The claim also names the earlier search by Howe et al. (2022). The measurements are unchanged.
