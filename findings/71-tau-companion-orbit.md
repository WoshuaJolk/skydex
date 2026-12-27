---
id: 71-tau-companion-orbit
name: '71 Tau: a full orbit of about 17 years for its faint companion, confirming V. Mathur''s 16-year solution'
short_description: Gaia, Hipparcos and ground-based velocities give a 17-year orbit that fits the place of Hubble's 1999 source
claim: 'Gaia DR4 single-visit positions and velocities, ground-based velocities and Hipparcos fix the orbit of 71 Tau (HIP 20713) at about 16.8 years (15.8 to 17.1 across four separate fits to the same data). Without using Hubble, the orbit puts the companion where an ultraviolet source stood in Hubble frames of February 1999. If the bright star is a single star of 1.8 to 2.4 Suns, the companion weighs about 1.5 Suns (1.2 to 1.9) with the Hipparcos data of 1991, and about 1.2 (0.9 to 1.6) without them. It gives at most about 4% of the light. With the weight of the bright star left free, that is enough light for one normal star of the companion''s weight in 1 to 4% of the fits that use Hubble and Hipparcos, and in about 30% of those that use Hubble without Hipparcos. This confirms and sharpens the 16-year solution of V. Mathur (Zenodo 25361192), who had already matched it to the Hubble source. What the companion is stays open: a close pair of faint stars, proposed by Simon & Ayres (2000), fits but has not been seen.'
claim_type: confirmation of a published 16-year solution, with a full orbit and a range for the companion weight
kind: binary star in the Hyades with a faint companion
uat:
- Astrometric binary stars
- Open star clusters
- Multiple stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/71-tau-companion-orbit/figure.webp
  figure_caption: 'Top left: the path of the companion around 71 Tau (blue), for a bright star of 1.8 to 2.4 Suns. Orange points are predictions for 4 February 1999 from fits that did not use Hubble and left the weight of 71 Tau free. The black ellipse (1 sigma) is the Hubble place as given to the fit, 118 mas at 186°. Top right: weight of the companion from fits with Hipparcos (blue) and without it (purple), the weight of 71 Tau left free. Bars show 95% ranges, dots single fits with the light of the companion. The black lines are one normal Hyades star and two equal ones: 1% of the blue and 29% of the purple fits have enough light for one star. Bottom: velocity of 71 Tau, with the orbit published in 1965 for comparison.'
coords:
  ra_deg: 66.586987
  dec_deg: 15.618197
  epoch_mjd: null
identifiers:
- 71 Tau
- HIP 20713
- HD 28052
- V777 Tau
- Gaia DR4 3312759303913978624
summary_rows:
- label: Orbital period
  value: 16.8 years
  dim: 15.8 to 17.1 across four fits to the same data
- label: Weight of the companion, with Hipparcos
  value: about 1.5 Suns (1.2 to 1.9)
  dim: if the bright star weighs 1.8 to 2.4; 1.0 to 2.1 if its weight is left free (fits with Hubble)
- label: Weight of the companion, without Hipparcos
  value: about 1.2 Suns (0.9 to 1.6)
  dim: if the bright star weighs 1.8 to 2.4; 0.8 to 1.8 if its weight is left free (fits with Hubble)
- label: Light of the companion
  value: at most about 4%
  dim: one normal star of 1.2 Suns would give about 6%
- label: Place in February 1999
  value: Hubble 115 mas at 187°
  dim: predicted without Hubble, 93 to 152 mas at 178° to 225° (widest ranges of two fits)
reproduce:
  command: 'cd findings/code/71-tau-companion-orbit/ && uv run --with numpy python checks.py'
  files:
  - path: findings/code/71-tau-companion-orbit/README.md
    label: What each file is, where our four fits differ, how much Hipparcos matters, the 1980 occultation, and controls
  - path: findings/code/71-tau-companion-orbit/checks.py
    label: Tests Gaia's bright-star errors and the 1965 orbit (seconds)
  - path: findings/code/71-tau-companion-orbit/fit_orbit.py
    label: Fits the orbit with and without Hubble, and without Hipparcos (about 10 minutes each)
  - path: findings/code/71-tau-companion-orbit/second_fit.py
    label: A second, separately written fit, also with the 1980 occultation (3 to 6 minutes per case)
  - path: findings/code/71-tau-companion-orbit/numbers_second_fit.json
    label: Results of the second fit
  - path: findings/code/71-tau-companion-orbit/occultation_1980.py
    label: The Moon's path in front of 71 Tau in 1980 (a minute)
  - path: findings/code/71-tau-companion-orbit/planted.py
    label: Made-up orbits through the same fit, as a control
  - path: findings/code/71-tau-companion-orbit/inner_pair.py
    label: What Gaia's positions leave for a second, closer star, and the scatter about the orbit (a minute)
  - path: findings/code/71-tau-companion-orbit/two_telescopes.py
    label: The fit with a separate image width for each of Gaia's two telescopes (about 3 minutes per case)
  - path: findings/code/71-tau-companion-orbit/measure_hubble.py
    label: Measures the source in the Hubble frames (needs files that are not attached)
  - path: findings/code/71-tau-companion-orbit/gaia_positions.csv
    label: 76 Gaia DR4 single-visit positions
  - path: findings/code/71-tau-companion-orbit/control_positions.csv
    label: The same for three other bright Hyades stars
  - path: findings/code/71-tau-companion-orbit/velocities.csv
    label: 37 Gaia and 17 TRES velocities
  - path: findings/code/71-tau-companion-orbit/numbers.json
    label: Results of the fits
  - path: findings/code/71-tau-companion-orbit/numbers_hipparcos.json
    label: The same fits without Hipparcos
  - path: findings/code/71-tau-companion-orbit/figure_draws.csv
    label: Orbits and points drawn in the figure
  - path: findings/code/71-tau-companion-orbit/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public data, listed under data. The Hubble frames and model spectra are not attached.
credit:
  observed_by: ESA Gaia (DPAC); ESA Hipparcos; TRES at the Fred Lawrence Whipple Observatory (Torres, Stefanik & Latham 2026); NASA/ESA Hubble Space Telescope (programme 7741, PI T. Simon)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The ultraviolet source and the idea that it is a close pair: Simon & Ayres 2000, who credit an earlier suggestion of a double companion to Stern et al. 1994. The case against the 1965 orbit: Abt & Levy 1974 (according to Simon & Ayres), and with modern data Varun Mathur (Zenodo 25361192, 2026-12-17); A. Tokovinin''s Multiple Star Catalog calls it suspect. The occultation companion of 1980: Peterson et al. 1981 (from the abstract and the Fourth Interferometric Catalog). A likely period of about 16 years, a companion of 1.2 to 3 Suns, and the match with the place of the Hubble source: the same note by Mathur. The full orbit with error ranges and the comparison of weight with light: Haden Wasserbaech, working with Claude AI agents.'
data:
  survey: Gaia DR4; TRES; Hipparcos; Hubble STIS
  release: Gaia DR4 epoch astrometry and epoch radial velocities; TRES velocities 2013-2024 from Torres, Stefanik & Latham 2026, table 3; Hipparcos new reduction; seven STIS G140L exposures of 1999-02-04
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). TRES velocities: Torres, Stefanik & Latham 2026, ApJS 283, 81. Hipparcos: ESA 1997; van Leeuwen 2007. Hubble: NASA/ESA Hubble Space Telescope, programme 7741, obtained from MAST at STScI, operated by AURA under NASA contract NAS 5-26555. Model spectra: BOSZ, Meszaros et al. 2024, via MAST; white dwarfs, Koester 2010, via the SVO theory server. 1965 orbit: Abt 1965, read from SB9 (Pourbaix et al. 2004). Weights and brightness of Hyades stars: Torres et al. 2024. Motion of the Hyades: Gaia Collaboration 2018. Occultation of 1980: Peterson et al. 1981, read from the Fourth Interferometric Catalog. This research has made use of the Washington Double Star Catalog maintained at the U.S. Naval Observatory. Multiple Star Catalog: Tokovinin 2018. Catalogues read through VizieR, CDS, Strasbourg (doi:10.26093/cds/vizier).'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex (copy of 2026-12-26, and its pull requests on GitHub by five names of the star)
  - ADS full text by seven names, arXiv by five names, Zenodo titles and tables by name and Gaia number, GitHub code by four names
  - 'VizieR at this position: SB9, Washington Double Star catalogue, Multiple Star Catalog, VSX, Kervella et al. 2022'
  - Fourth Interferometric Catalog; Gaia DR4 tables of double-star solutions (2026-12-23)
  - Simon & Ayres 2000 and Mathur's note, read in full
  result: 'Known before: see found_by. Two Skydex entries by V. Mathur (hyades-retained-black-holes-gaia-dr4-test and first-census-black-hole-binaries-within-490-light-years) list this star as an open case because of the 1965 orbit; his later Zenodo note closed it. Rowan et al. 2026 (PASP 138, 024203) proposed 71 Tau for interferometry. The catalogues above list only the 1965 orbit, and Gaia DR4 lists none. We found no published full orbit from modern data. Not checked: SIMBAD (offline), and the full text of Abt 1965, Abt & Levy 1974, Peterson et al. 1981, Radick et al. 1982 and Stern et al. 1994. That Abt & Levy no longer counted 71 Tau as a spectroscopic binary is quoted from Simon & Ayres; their abstract says that no convincing case of a companion heavier than its star was left.'
reported_to: not yet
---

## Plain-language summary
71 Tau is a naked-eye star in the Hyades. An orbit published in 1965 implied a dark companion of at least about four Suns. That orbit is wrong. The real companion takes about 17 years, and Hubble most likely saw its ultraviolet glow in 1999. If the bright star is a single star of about two Suns, the companion weighs about 1.2 to 1.5 Suns. It gives very little light, perhaps too little for one normal star of that weight. How heavy it comes out depends much on a single position measured by Hipparcos in 1991.

## Introduction
By 1974 Abt & Levy no longer counted 71 Tau as a spectroscopic binary, according to Simon & Ayres. Varun Mathur showed on 2026-12-17 that modern data exclude the 1965 orbit, and that a 16-year orbit puts the companion where Simon & Ayres (2000) found an ultraviolet source. We repeat his test with a full orbit and error ranges.

## Methods
We fitted 76 Gaia positions, 37 Gaia and 17 TRES velocities, and Hipparcos. AI agents wrote four separate fits; one did not know where Hubble had seen the source. All use the same data, so they test the code, not the data.

## Results
- **Period:** 16.8 years, eccentricity about 0.6 (0.4 to 0.7).
- **Hubble:** the source lay about 115 mas (thousandths of an arcsecond) from the star at position angle 187°, almost due south (published: 120 mas, due south). Fits without Hubble agree within their 95% range. This test needs Hipparcos: without both, the period is only known to be about 13 to 23 years and the 1999 place is open.
- **Light:** at most about 4% of the total, like one normal star of 1.1 Suns.
- **Weight:** it leans mostly on one Hipparcos position of 1991, as the table shows.

| Weight of the companion in Suns (95%; last two rows: only fits that use Hubble) | with Hipparcos | without Hipparcos |
|---|---|---|
| bright star is one star of 1.8 to 2.4 Suns | about 1.5 (1.2 to 1.9) | about 1.2 (0.9 to 1.6) |
| weight of the bright star left free | about 1.5 (1.0 to 2.1) | about 1.1 (0.8 to 1.8) |
| share of the fits in the last row with enough light for one normal star | 1% to 4% | about 30% |

## Ruled out

| Explanation | Why not |
|---|---|
| The 1965 orbit | Chi-square 1,812 for 54 velocities, 394 with its phase free; ours gives 48 |
| A longer orbit, near 38 years | Fits worse by 22 to 24 in log-likelihood |
| Gaia errors on bright stars | Three similar Hyades stars scatter by up to 0.3 mas about a straight path; 71 Tau by 2.4, and still by about 0.5 about our orbit (see Limits) |
| One normal star: unlikely, not excluded | See the last row above |
| A white dwarf of 14,500 K and 0.8 Suns | Over 30 times brighter near 1,270 Å than Hubble shows, both as a black body and in a white-dwarf model (Koester 2010) |

## Discussion
Two equal faint stars, as Simon & Ayres proposed, fit weight and light up to a total of about 1.9 Suns. The pair has not been seen as two stars. A neutron star, or a cool heavy white dwarf, beside a faint star is not excluded.

In August 1980 the Moon's edge seemed to reveal a star 3.6 magnitudes fainter, 8.9 mas away along direction 173° (Peterson et al. 1981, according to the Fourth Interferometric Catalog); in September 1979 it showed none (Radick et al. 1982, according to Simon & Ayres). Our orbit puts the companion about 25 to 90 mas away along that line, about 2.5 sigma off (1.5 without Hipparcos). If both are the same star, the companion weighs 1.3 to 1.6 Suns (1.0 to 1.6 without Hipparcos). If not, the 1980 detection was probably false: a normal star that faint and that close would swing 71 Tau by about 1.6 to 3 mas within months, and Gaia's positions allow at most about 0.9, unless its orbit is very elongated.

Limits: 71 Tau may itself be a close pair of similar stars, an idea of Simon & Ayres because it is too bright. It may then weigh 2.6 to 3.4 Suns and the companion 1.7 to 2.3 (1.2 to 1.8 without Hipparcos). The light limit rests on a simple model of Gaia's blended images, and 71 Tau still scatters by about 0.5 mas about our orbit, partly because Gaia's two telescopes disagree by about 0.9 mas when the companion is 90 to 120 mas away. A separate image width for each telescope gives much the same weights (about 1.6 Suns with Hipparcos, 1.2 without) and light limit (about 3%).

**Test:** in January 2027 the companion should stand 160 to 270 mas away at position angle 61° to 73° (without Hipparcos: 120 to 265 mas at 41° to 78°). One sharp image would check this.

## Corrections
- 2026-12-27: Title and short description now lead with the orbit, and the title names the solution that it confirms. That the companion is probably too heavy for one normal star is no longer a headline: without Hipparcos, about 30% of the fits allow one, and the claim now says so. The measurements are unchanged.
