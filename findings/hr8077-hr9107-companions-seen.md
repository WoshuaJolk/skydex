---
id: hr8077-hr9107-companions-seen
name: 'HR 8077 (4 Equ) and HR 9107: Gemini images show light where the orbits put their hidden companions'
short_description: Faint light beside two bright stars in Gemini images, where the known orbits put companions of about 1.2 Suns
claim: 'In public Gemini speckle frames, one night per star, a faint second star stands where the known orbits put the unseen companions of HR 8077 (121.4 ± 1.0 mas away, 3.9 ± 0.1 mag fainter at 832 nm) and HR 9107 (86 to 87 mas, 3.3 to 3.9 mag fainter). They weigh 1.14 to 1.22 and 1.1 to 1.3 Suns. Both are too bright for a lone white dwarf of that mass and too faint for a single normal star of that mass. The 2.092-day eclipse cycle of HR 8077, already catalogued by IJspeert et al. (2024), was 6.5 ± 1.6 seconds longer in 2022 than in 2024 (3 to 4 sigma in two analyses; our written plan had asked for more than 4); 7.0 is expected if the companion is itself the eclipsing pair. Willmarth et al. (2016) and earlier authors had argued that this companion is a pair of small stars. For HR 9107 a pair of small stars, or one small star with an ordinary white dwarf, both fit.'
claim_type: 'measurement: place and brightness of the companions of two known binary stars'
kind: companions of two known binary stars
uat:
- Multiple stars
- Eclipsing binary stars
- Speckle interferometry
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/hr8077-hr9107-companions-seen/figure.webp
  figure_caption: 'Top: speckle maps of both stars at 832 nm; circles, where the orbits put the companion (the method also shows a mirror image). The marks at the rim of the grey disc of HR 9107 are leftovers of the bright star; the search began at 73 mas (69 for HR 8077). Bottom left: the two eclipses of HR 8077 in TESS. Bottom right: eclipse times against a constant period, with what is expected if the eclipsing pair is the companion (solid), an unrelated pair (dotted) or a body around the bright star (dashed).'
coords:
  ra_deg: 316.360957
  dec_deg: 5.957547
  epoch_mjd: null
identifiers:
- HR 8077
- 4 Equ
- HD 200790
- Gaia DR4 1736325127380047744
- TIC 408294141
- HR 9107
- HD 225239
- Gaia DR4 2876698936572615424
- TIC 372131402
summary_rows:
- label: HR 8077, companion
  value: 121.4 ± 1.0 mas at position angle 287.0 ± 0.5°, 3.9 ± 0.1 mag fainter
  dim: Gemini South, 2021-09-21; expected 117.9 ± 3.2 mas at 287.2°
- label: HR 9107, companion
  value: 86 to 87 mas (± 1.5) at 128 ± 1°, 3.3 to 3.9 mag fainter
  dim: Gemini North, 2025-12-12; expected 83.2 ± 1.5 mas at 128.3°
- label: Eclipses of HR 8077
  value: 0.6% and 0.8% deep, in turn, every 1.046 days
  dim: TESS 2022 and 2024, 38 eclipses
- label: Eclipse cycle of 2.092 days, 2022 against 2024
  value: 6.5 ± 1.6 seconds longer in 2022
  dim: 7.0 expected if the pair is the companion, 0 if unrelated, -6.0 if around the bright star
reproduce:
  command: 'cd findings/code/hr8077-hr9107-companions-seen/ && uv run --with numpy python check.py'
  files:
  - path: findings/code/hr8077-hr9107-companions-seen/README.md
    label: What each file is, the four separate analyses compared, and details left out of this page
  - path: findings/code/hr8077-hr9107-companions-seen/check.py
    label: Recomputes the main numbers from the tables here
  - path: findings/code/hr8077-hr9107-companions-seen/map_hr8077.csv
    label: Speckle map of HR 8077
  - path: findings/code/hr8077-hr9107-companions-seen/map_hr9107.csv
    label: Speckle map of HR 9107
  - path: findings/code/hr8077-hr9107-companions-seen/eclipses.csv
    label: TESS light of HR 8077 around 38 eclipses
  - path: findings/code/hr8077-hr9107-companions-seen/eclipse_times.csv
    label: Times of the 38 eclipses
  - path: findings/code/hr8077-hr9107-companions-seen/eclipse_times_2.csv
    label: The same, measured again with separate code
  - path: findings/code/hr8077-hr9107-companions-seen/check2_results.txt
    label: Tests against speckle and atmosphere artefacts, and the second eclipse timing, as printed
  - path: findings/code/hr8077-hr9107-companions-seen/check2_speckle.py
    label: Those tests
  - path: findings/code/hr8077-hr9107-companions-seen/check2_reduce.py
    label: Raw speckle frames to power spectra, second version
  - path: findings/code/hr8077-hr9107-companions-seen/check2_scale.py
    label: Image scale and north, second version
  - path: findings/code/hr8077-hr9107-companions-seen/gaia_pairs.csv
    label: Gaia DR4 pairs used for it
  - path: findings/code/hr8077-hr9107-companions-seen/check2_eclipses.py
    label: Eclipse times, second version
  - path: findings/code/hr8077-hr9107-companions-seen/make_figure.py
    label: Draws the figure
  - path: findings/code/hr8077-hr9107-companions-seen/eclipse_timing.py
    label: Eclipse times from the TESS files
  - path: findings/code/hr8077-hr9107-companions-seen/spk_ps.py
    label: Raw speckle frames to power spectra
  - path: findings/code/hr8077-hr9107-companions-seen/bin.py
    label: Speckle helper functions
  - path: findings/code/hr8077-hr9107-companions-seen/fast.py
    label: Fringe fit
  - path: findings/code/hr8077-hr9107-companions-seen/side_fn.py
    label: Side of the companion
  - path: findings/code/hr8077-hr9107-companions-seen/gen.py
    label: Map, fit, planted companions and comparison stars
  - path: findings/code/hr8077-hr9107-companions-seen/zcal.py
    label: Image scale and north, Gemini South
  - path: findings/code/hr8077-hr9107-companions-seen/affine.py
    label: Image scale and north, Gemini North
  repo: null
  data_inputs: Public archive data, listed under data. Raw frames and light-curve files are not attached; their names are in the README.
credit:
  observed_by: "Gemini Observatory, 'Alopeke and Zorro (programmes GN-2025B-Q-211, PI S. Howell, and GS-2021B-Q-329, PI T. Henry); NASA TESS; ESA Gaia (DPAC); ROSAT"
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. Both binaries were known; the eclipses of HR 8077 were catalogued by IJspeert et al. (2024); a pair of small stars was argued for by Willmarth et al. (2016) and earlier authors for HR 8077, and named as one possibility for HR 9107 by Kiefer et al. (2019).
data:
  survey: "Gemini 'Alopeke and Zorro; TESS; Gaia DR4; ROSAT 2RXS"
  release: "Raw speckle frames of 2021-09-21 and 2025-12-12 from the Canadian Astronomy Data Centre; TESS 2-minute data, sectors 55 and 82 (HR 8077) and 17, 57 and 84 (HR 9107); Gaia DR4 orbits and positions; second ROSAT all-sky survey catalogue"
  usage_rules: "Public data. Based on observations obtained at the international Gemini Observatory, a program of NSF NOIRLab. 'Alopeke and Zorro: Scott et al. 2021; funded by the NASA Exoplanet Exploration Program and built at the NASA Ames Research Center by S. B. Howell, N. Scott, E. P. Horch and E. Quigley. This research used the facilities of the Canadian Astronomy Data Centre operated by the National Research Council of Canada with the support of the Canadian Space Agency. TESS: Ricker et al. 2015, funded by NASA's Science Mission Directorate; via MAST at STScI. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). ROSAT: Boller et al. 2016. Velocity orbit of HR 8077: SB9 catalogue, Pourbaix et al. 2004. Catalogues read through VizieR, CDS, Strasbourg (doi:10.26093/cds/vizier)."
known_check:
  date: '2026-12-26'
  sources:
  - Skydex (entries, follow-ups and code files, by names, catalogue numbers and position; pull requests of every state on GitHub); GitHub code search
  - ADS full text, arXiv, and an index of Zenodo records, by names and catalogue numbers
  - VizieR, IJspeert et al. 2024 (J/A+A/691/A242), at HR 8077
  - VizieR, AAVSO VSX and GCVS at both stars and the Gaia DR3 eclipsing binaries at HR 8077, nothing within 60 arcsec (Algol came back as a control in VSX and GCVS)
  - Washington Double Star Catalog, copy of 2026-12-10 (only a 12th-magnitude star 30 arcsec from HR 8077), and Multiple Star Catalog, edition of June 2026 (neither star)
  - MAST (list of TESS and Hubble observations)
  result: 'HR 8077, known before: the velocity orbit (Griffin 2011, Willmarth et al. 2016; we use Griffin''s numbers as listed in the SB9 catalogue). Willmarth et al. write that their orbit supports "the conclusions of previous authors" that the companion is a pair of low-mass dwarfs; we take this to mean Griffin (2011), whose text we could not open. The Wikipedia article on 4 Equulei, which cites Griffin, also says that the lack of strong ultraviolet light appears to rule out a white dwarf. Mathur 2026 listed the star as a dark-companion candidate (arXiv:2612.27051) and, in a separate note, left open a massive white dwarf or a pair (Zenodo 25364593). The eclipses are in IJspeert et al. 2024, an automatic catalogue (period 2.0923 to 2.0924 days), and the search pipeline of TESS flagged them too (1.0461 days, half the period). The audit of that catalogue on Skydex by Gilang Adam (vultur-eb-catalogue-purity) lists this star, TIC 408294141, as not credible, with a best period of 7.03 days; in our reading of the TESS data the eclipses are real. HR 9107, known before: the velocity orbit (Fekel et al. 2018, Kiefer et al. 2019, Jaros et al. 2026). Kiefer et al. named light from the companion, a dead star or a pair of small stars as possible, and said that imaging could help to settle it. Jaros et al. suggested a second source of light, from the shape of a spectral line. Mathur 2026 wrote that it is not a dark companion, because the Gaia velocities do not fit one (arXiv:2612.27051), and in a separate note left open a massive white dwarf or a pair (Zenodo 25364613). On Skydex: the entry gaia-dr4-hr-9107 by Nolan Andrews, with follow-ups by Tharindu Jayasinghe, Ricardo Pinho and Varun Mathur. Both stars: the Gaia orbits, and the automatic sorting of them by Shahaf et al. 2026 (arXiv:2612.15890), which allows a pair in both (as quoted by Mathur). We found no report that either companion had been seen, nor one linking the eclipses to the companion. SIMBAD was offline and was not checked.'
reported_to: not yet
---

## Plain-language summary
Two stars at the edge of naked-eye sight each swing around an unseen companion of about 1.2 Suns. Public Gemini images show a faint light beside both, where the orbits put the companion. At HR 8077 it may be two small stars that eclipse each other: the timing of the eclipses fits that, at 3 to 4 sigma.

## Introduction
Willmarth et al. (2016) and earlier authors argued that HR 8077's companion is a pair of small stars. For HR 9107, Kiefer et al. (2019) named a dead star or a pair as possible. Mathur (2026) left a massive white dwarf open for both. We found no report that either had been seen.

## Methods
Gemini's speckle cameras take a thousand exposures of 0.06 seconds per file; together they undo most of the blur of the air. Both stars had served as comparison stars in other programmes, with two files each. We wrote down the expected places before downloading the frames, then compared them with single stars of the same night. AI agents did this four times with separate code, once blind. Ranges span the four results.

## Results
- **Both companions are at the expected place**, in both files of each star. Planted companions of the same brightness all came back (204 of 204).
- **They do not behave like artefacts.** Place and brightness hold through each file and in blurred as in sharp frames, to about 2 mas (thousandths of an arcsecond) and 0.3 mag (magnitudes).
- **HR 9107's companion** also shows at 562 nm, at the same angle on the sky, roughly 4 to 5 mag fainter; in nearly all our fits it is the strongest point beyond about 70 mas. A speckle artefact would sit a third closer in.
- **HR 8077 has two unequal eclipses every 2.0922 days.** One full cycle took 6.5 ± 1.6 seconds longer in 2022 than in 2024. The companion's motion along its orbit predicts 7.0.
- Both are strong ROSAT X-ray sources, as tight pairs often are.

## Ruled out

| Explanation | Why not |
|---|---|
| Atmosphere or telescope artefact | Comparison stars show nothing there, nor at the same angle to the zenith |
| Unrelated star behind | About 1 in 10 million, so bright and so close |
| Lone massive white dwarf | More than about 7 mag fainter, even at 100,000 K |
| Single normal star of 1.2 Suns | Only about 1 mag fainter |
| HR 8077: small star and white dwarf | A white dwarf is too small to cover much of a star, so only one of the two eclipses could be deep (if the eclipsing pair is the companion) |
| HR 8077: a neighbour eclipses | All within 90 arcsec are too faint for dips of 0.6% and 0.8% |
| HR 8077: a body circling the bright star | Times would shift the opposite way (about 7 sigma) |

## Discussion
For HR 8077, two stars of about 0.58 Suns match the mass, the light and the length of the eclipses. HR 9107 may be alike: it varies weakly every 1.82 to 1.83 days in two of three TESS sectors. But we found no eclipses, and a small star with an ordinary white dwarf fits too.

Limits: one night per star. HR 9107's companion lies only 5° from the line to the zenith, where the air smears starlight; it stays when that smear is fitted. Within about 50 mas of the star, leftovers are as strong as the companion at both wavelengths, and which side of the star it is on is firm in only two of the four analyses. The eclipse timing rests on two TESS sectors, was planned after a first look at the periods, and reaches 3 to 4 sigma where our written plan asked for more than 4.

Next test: in July 2027 the companions should stand about 140 mas away at 294° (HR 8077) and 102 mas at 112° (HR 9107).

## Corrections
- 2026-12-27: Title, short description and claim now state what was measured and no longer call one companion most likely a pair of eclipsing stars; that remains the best explanation. The claim also names the authors who had argued for it and says that the timing falls short of the 4 sigma we had planned. The measurements are unchanged.
