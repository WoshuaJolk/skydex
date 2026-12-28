---
id: gaia-dr4-white-dwarfs-round-orbits
name: 'Round orbits of 16-100 days: about half of the unseen partners of 0.45-0.8 Suns give no detectable light'
short_description: 'About half of the unseen partners on round 16-100 day Gaia orbits give no detectable light; on stretched orbits about 1%'
claim: 'In well-measured Gaia DR4 velocity orbits of Sun-like stars (G brighter than 13.5) with an unseen partner whose smallest possible mass is 0.45-0.8 Suns, about half of the partners on round orbits (eccentricity below 0.05) of 16-100 days give no detectable light: 51, 55 and 60% in three analyses of the light and 56% from positions alone, each +- 4 to 6%. On stretched orbits (above 0.15) it is about 1% (smallest masses below 0.75 Suns). On round orbits the share falls with the size of the star, from 72-81% below 1.05 solar radii to 19-47% above 1.2, after a correction tested with planted pairs. Shahaf et al. (2026) and Wilson Ching Wai Fung had reported dark partners on nearly round orbits; we add the share at 16-100 days. What the partners are is open: we have no spectrum of any, and an eclipse count in TESS data, with its rule fixed in advance, did not show the shortage on round orbits expected for white dwarfs (0.97 +- 0.17 of the rate on stretched orbits; our shares predict about 0.75, so the count neither supports nor excludes them; we worked out that prediction after the count). We list 180 stars with such partners, at 12-100 days; 5 to 9 are probably wrong.'
claim_type: population measurement
kind: dark-companion-candidate
uat:
- White dwarf stars
- Spectroscopic binary stars
- Common envelope evolution
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-dr4-white-dwarfs-round-orbits/figure.webp
  figure_caption: 'Top left: share of partners without light on round orbits (eccentricity below 0.05, 16-100 days) by radius of the star, corrected; diamonds use positions only. Top right: the first analysis before the correction. Planted pairs with the same dark share at every size (dashed) come back with a false fall; after the correction (thin line) they do not. Bottom left: corrected share by eccentricity; above 0.15 only the blind analysis can be used. Bottom right: the test from positions (eccentricity below 0.1, 8-100 days), groups sorted by the first analysis. Bars are 68% ranges.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- 180 Gaia DR4 stars in white_dwarf_partners.csv
summary_rows:
- label: Partners without light, all star sizes
  value: 51, 55 and 60%
  dim: three analyses, +- 4, 4 and 6%; from positions alone 56 +- 5%; 270 to 308 stars (positions 127)
- label: Stars below 1.05 solar radii
  value: 72, 72 and 75%
  dim: each +- 4%; positions 81 +- 5%
- label: Stars above 1.2 solar radii
  value: 23, 37 and 47%
  dim: +- 8, 9 and 12%; positions 19 +- 9%
- label: False fall with star size, before correction
  value: 52 to 54 points
  dim: planted pairs with one share for every size, light analyses; positions 12 points
- label: Stretched orbits
  value: 1.0 +- 0.3%
  dim: eccentricity above 0.15; blind analysis, light only, smallest mass below 0.75 Suns, 7,849 stars
- label: Eclipses, round against stretched orbits
  value: 0.97 +- 0.17
  dim: 'TESS, 12-100 days, rule fixed in advance: no shortage. These shares predict about 0.75; by eye, a step chosen later, 0.62 +- 0.13'
- label: Candidates listed
  value: '180'
  dim: 12-100 days; 5 to 9 are probably wrong
reproduce:
  command: 'cd findings/code/gaia-dr4-white-dwarfs-round-orbits/ && uv run --with numpy python verify.py'
  files:
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/README.md
    label: What each file is, the cuts, the correction, and checks left out of this page
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/white_dwarf_partners.csv
    label: The 180 candidates
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/verify.py
    label: Recounts the planted test, the shares, the orbit ratios, the list numbers and the TESS eclipse count
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/orbits_round.csv
    label: 3,205 orbits with eccentricity below 0.15
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/orbits_stretched_1.csv
    label: Stretched orbits, 12-35 days
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/orbits_stretched_2.csv
    label: Stretched orbits, 35-100 days
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/planted_first.csv
    label: Planted pairs, first analysis
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/planted_second.csv
    label: Planted pairs, second analysis
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/planted_blind_light.csv
    label: Planted pairs, blind analysis
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/planted_positions.csv
    label: Planted pairs, positions
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/gaia_tables_ordinary.csv
    label: Gaia's own light ratios for ordinary round pairs
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/eclipse_count_tess.csv
    label: The TESS eclipse count, 1,959 stars
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/orbits_per_period.csv
    label: Number of orbits in each period step
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/period_test.csv
    label: Wrong-period test, 60 stars
  - path: findings/code/gaia-dr4-white-dwarfs-round-orbits/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public data, listed under data. The light and position measurements of each star, real and planted, are attached as results, not as raw photometry.
credit:
  observed_by: ESA Gaia (DPAC); 2MASS; WISE; TESS; GALEX
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The work began from the Skydex entry of Project VULTUR (Gilang Adam, @bO-05). Using colour excess to find white dwarf partners in Gaia orbits is the idea of Shahaf et al. That dark partners below 0.85-0.9 Suns sit on nearly round orbits was reported for Gaia DR4 by Shahaf et al. 2026 (arXiv:2612.15890) and, for orbits of 30-3,000 days, by Wilson Ching Wai Fung (@wilsoncwfung). Gaia DR4 itself marks 39 of the listed stars as white dwarf candidates, from their brightness and their orbits on the sky (Gaia Collaboration, Segransan et al. 2026, arXiv:2612.06171). At least four were studied before: CPD-76 472 (Hrishikesh Waikar, Zenodo 24963107; Kawahara et al., arXiv:2612.16695, who call it SLB5), TOI-5761 (Wilson Ching Wai Fung), Gaia DR4 5912033306264031616 (Varun Mathur, @twobitapps, Zenodo 25367767) and TYC 7592-466-1 (white dwarf candidate of Ren et al. 2020).'
data:
  survey: Gaia DR4; 2MASS; AllWISE; TESS; GALEX
  release: 'Gaia DR4 nss_two_body_orbit, nss_masses, nss_orbital_alternative_validation_criteria_k1_a0, gaia_source, FLAME masses and radii, epoch photometry and epoch velocities; 2MASS point sources; AllWISE; TESS full-frame images; GALEX GR6/7 catalogue'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required); single-lined orbits: Damerdji et al. 2026 (arXiv:2612.07386). 2MASS: Skrutskie et al. 2006, University of Massachusetts and IPAC/Caltech, funded by NASA and NSF. WISE: Wright et al. 2010, UCLA and JPL/Caltech, funded by NASA. TESS: Ricker et al. 2015, NASA, via MAST at STScI. GALEX: Martin et al. 2005, Morrissey et al. 2007, NASA, via MAST at STScI. Light of ordinary partners: table of Pecaut & Mamajek 2013. Older candidate lists: VizieR (CDS, Strasbourg).'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex entries, code files and pull requests, 2026-12-26 (the listed stars by Gaia number)
  - arXiv abstracts, 2026-12-26 (two queries, 40 newest results each)
  - ADS, up to 2026-12-26 (abstracts, and full text for five of the stars; a wider search on 2026-12-26 was refused by its rate limit)
  - Zenodo records about Gaia DR4 in our own index of 3,135, 2026-12-26 (the listed stars by Gaia number)
  - GitHub code search, 2026-12-26 (five of the listed stars, the three stretched pairs with ultraviolet light, and two phrases)
  - AAVSO VSX, 2026-12-26 (every listed star by position)
  - VizieR lists of Parsons et al. 2016, Rebassa-Mansergas et al. 2017 and Ren et al. 2020 (the listed stars by position), 2026-12-26
  - Eclipses by Appointment, Michelle Morawski (@Snowstar38), 4,934 eclipsing systems, 2026-12-26 (the listed stars by Gaia number)
  result: 'We found no count of white dwarf partners in velocity orbits of 10-100 days. Closest on Skydex: two entries of Wilson Ching Wai Fung (@wilsoncwfung), gaia-dr4-compact-binary-eccentricity-cliff and gaia-dr4-mass-transfer-conservation-bifurcation-bss-wd. Closest papers: Garbutt et al. 2024 (arXiv:2403.07985), 206 likely white dwarf + F/G/K pairs with Gaia orbits, from less than a day to hundreds of days; they drew them from three older lists, which contain one of our 180 stars (TYC 7592-466-1). Garbutt et al. 2026 (arXiv:2609.25216), 2,597 candidates with ultraviolet excess within 350 pc; their table was not available, so the 117 listed stars within that distance are not checked against it. On this period range: Yamaguchi et al. 2026 (arXiv:2607.12034), Shariat & El-Badry 2026 (arXiv:2601.00439), and Lagos et al. 2022 (arXiv:2203.08846), who found three white dwarf systems on eccentric orbits of about 10-42 days, two of them most likely triples. The GAMS catalogue (Shahaf et al. 2026, arXiv:2612.15890) holds 158 of the 180 as orbits from positions and puts four of them in its class of orbits that no ordinary partner can explain; it reports white dwarf partners on near-circular orbits. Shahaf et al. 2024 (arXiv:2309.15143) treat white dwarfs on wider orbits. Gaia Collaboration, Segransan et al. 2026 (arXiv:2612.06171) mark 2,625 white dwarf candidates among orbits from positions, mainly within 200 pc, with the same idea as our light test: a partner of that mass that does not brighten its star. 39 of them are in our list. VSX lists some of the stars as spotted rotators, none as eclipsing. Not checked: SIMBAD (offline) and public spectra of the single stars.'
reported_to: not yet
---

## Plain-language summary
Many Sun-like stars circle something unseen. A small ordinary star would add some red light. A white dwarf, the Earth-sized remains of a dead star, adds almost none. We looked at partners of about half a Sun or more. On round orbits of 16-100 days, about half of them add none that we can detect. On stretched orbits almost all of them shine.

White dwarfs are the simplest explanation, but we have no spectrum of one. They should also make eclipses rarer on round orbits, and our automatic count of eclipses did not show that (first point under Limits).

Expectations differ: Yamaguchi et al. 2026 predict few white dwarf pairs at about 10-100 days, while Shariat & El-Badry 2026 suspect that this range is well populated.

## Methods
We looked for the partner's light in brightness and colour, and in positions: light from the partner makes the orbit on the sky look smaller than the velocities say. Three analyses used separate code: the second tested the first, the third was made without seeing either.

**Planted test.** Large, evolved single stars resemble stars with extra light, and a partner's light makes its star seem 8 to 9% larger. So we planted pairs with a known answer, 60% dark at every size: the light analyses gave 82 to 84% for small stars and 28 to 32% for large ones. We now compare only stars of the same measured radius and take the partner's light out of the radius; the planted pairs then give 56 to 63% at every size.

## Results
Partners without light, corrected (16-100 days, smallest possible partner mass 0.45-0.8 Suns, eccentricity below 0.05; 0 is a circle):

| Radius of the star (Suns) | First | Second | Blind | Positions only |
|---|---|---|---|---|
| 0.6-1.05 | 72 ± 4% | 72 ± 4% | 75 ± 4% | 81 ± 5% |
| 1.05-1.2 | 42 ± 7% | 45 ± 7% | 52 ± 7% | 46 ± 12% |
| 1.2-2 | 23 ± 8% | 37 ± 9% | 47 ± 12% | 19 ± 9% |
| **All** | **51 ± 4%** | **55 ± 4%** | **60 ± 6%** | **56 ± 5%** |

- **Size of the star.** The fall that remains is 28 to 62 points. With one share for all sizes, chance gives as much in at most 6 of 1,000 planted samples. Its cause is open.
- **Eccentricity.** The share is 0 to 3% at 0.10-0.15 and 1.0 ± 0.3% above (blind, light only, smallest masses below 0.75 Suns; above that this measure fails, see README).
- **Positions.** The orbit on the sky is 1.02 times the size from velocities (median) for 92 round pairs without extra light (1 means a dark partner), 0.84 for 188 with it.
- **White dwarf seen another way.** Seven stars on round orbits: one by self-lensing, one by eclipses, five by far-ultraviolet light (our GALEX matches, 5 of 479 pairs with eccentricity below 0.1). All seven come out as dark, with chances of at least 88%. But 3 of 1,599 stretched pairs show such light too, although the first analysis finds an ordinary partner there; its source is open (README).

## Ruled out

| Other explanation | Why not |
|---|---|
| One ordinary small star | It would add light, as on stretched orbits of the same colour and mass |
| Two smaller red dwarfs | The orbit ratio would average 0.94; it averages 1.01 to 1.02, good to 0.02 (as a group, only for the 92 dark pairs with good positions) |
| Wrong periods | Gaia's single velocities prefer the published period for 59 of 60 random dark stars |
| Unusual metal content | Within 0.25 dex of the Sun the share is 56 to 69% |

## Limits
- **The eclipse test failed.** Ordinary partners must sometimes eclipse their stars; white dwarfs do so almost invisibly, so round orbits should show fewer eclipses. In TESS data (12-100 days, smallest masses 0.45-0.65 Suns) a rule fixed in advance found them 0.97 ± 0.17 times as often as on stretched orbits, allowing for geometry: no shortage. We had expected 0.5, with failure set at above 0.85. The shares on this page predict about 0.75 (worked out after the count): the count includes 12-16 days, eccentricities up to 0.1 and many large stars, where fewer partners are dark. The result is 1.3 sigma above 0.75 and 2.8 above 0.5. It does not contradict the shares, but gives them no support.
- Judged by eye, the ratio was 0.62 ± 0.13, as about half of the flags were scattered light, spots or gaps; we chose that step only after seeing a first automatic result. Gaia's own brightness visits, also with a rule fixed in advance, gave 0.47 ± 0.12, but the round stars were largely the same. These counts are too small to settle it.
- We have no spectrum of a partner. Single stars are candidates; 5 to 9 are probably wrong. The partner of Gaia DR4 5912033306264031616 has 1.1-1.3 Suns; its nature is open (Mathur).
- This is a share of the orbits Gaia published, not of all stars. It depends on the type of orbit: 41 to 51% from velocities alone, 56 to 70% with positions.
- For the least precise orbits used (velocity amplitude 10-20 times its error) two of the analyses show no clear fall with star size.
- All analyses share the same data. Other choices in the correction move the shares by up to 5 points.

## Corrections
- 2026-12-27: Short description and claim rewritten and shortened: they state the measured share of partners without detectable light, leave open what the partners are, and name the earlier reports by Shahaf et al. (2026) and Wilson Ching Wai Fung. The measurements are unchanged.
