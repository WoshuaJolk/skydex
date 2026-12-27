---
id: massive-white-dwarfs-pulsate-less
name: 'Strong pulsation is about half as common in massive white dwarfs'
short_description: 'Gaia DR4: strong pulsation is about half as common in white dwarfs of 0.70-0.95 Suns as in those of 0.55-0.65'
claim: 'In Gaia DR4, fast brightness changes of 12 mmag rms (about 1%) or more are about half as common among hydrogen-type white dwarfs of 0.70-0.95 solar masses as among those of 0.55-0.65: on average 8-9% against 18% of the stars between 10,000 and 13,200 K (G < 18.5). Four analyses of the same Gaia data give ratios of 0.44, 0.50, 0.44 and 0.45, with 95% ranges inside 0.31-0.63 (counting noise only). The ratio is 0.27-0.32 for stars brighter than G = 18 and 0.56-0.70 for fainter ones, which have larger mass errors; it also depends on which comparison stars are subtracted. The data do not settle whether massive stars pulsate more weakly or less often. Mukadam et al. (2006) had already described four stars of about 1 solar mass as weak pulsators. The cause of the drop is not known.'
claim_type: population measurement
kind: pulsating white dwarfs
uat:
- ZZ Ceti stars
- White dwarf stars
- Stellar pulsations
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/massive-white-dwarfs-pulsate-less/figure.webp
  figure_caption: 'Top left: share of white dwarfs that vary by 12 mmag rms or more, by temperature (method 1). Blue: normal mass. Orange: massive. Top right: the share averaged over 10,000-13,200 K, by mass, in the first three analyses. Both top panels show shares before the stars that vary for other reasons are subtracted, so they are higher than in the table; bars are 1 sigma. Bottom: share among massive stars divided by share among normal ones, after the subtraction. In the control, the same artificial pulsation was put into real light curves at both masses.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- 3,505 Gaia DR4 stars of the two mass groups (method 1), in strip_stars_1.csv and strip_stars_2.csv
summary_rows:
- label: Strongly varying, 0.55-0.65 solar masses
  value: 18% on average
  dim: 526 to 538 of about 2,700 stars, 10,000-13,200 K
- label: Strongly varying, 0.70-0.95 solar masses
  value: 8, 9, 8 and 8%
  dim: four analyses, each +- 1%; 83 to 97 of about 850 stars
- label: Ratio
  value: 0.44, 0.50, 0.44 and 0.45
  dim: 95% ranges 0.33-0.56, 0.38-0.63, 0.31-0.56 and 0.34-0.58
- label: Brighter than G = 18
  value: 0.27 to 0.32
  dim: 28 to 31 massive stars that vary strongly
- label: G 18 to 18.5
  value: 0.56 to 0.70
  dim: larger mass errors
- label: Hydrogen type confirmed by a DESI spectrum
  value: 0.62, 0.56, 0.61 and 0.47
  dim: 95% ranges within 0.22-0.97; 15 to 20 of about 160 massive stars
- label: Equal pulsation planted at both masses
  value: comes back equal, ratio 1.00
  dim: 95% range 0.88-1.13
reproduce:
  command: 'cd findings/code/massive-white-dwarfs-pulsate-less/ && uv run --with numpy,pandas,scipy python check_numbers.py'
  files:
  - path: findings/code/massive-white-dwarfs-pulsate-less/README.md
    label: What each file is, the four analyses, and numbers left out of this page
  - path: findings/code/massive-white-dwarfs-pulsate-less/check_numbers.py
    label: Recomputes the quoted numbers (under a minute); README.md lists the few it cannot
  - path: findings/code/massive-white-dwarfs-pulsate-less/shares.py
    label: How the shares and ratios are measured
  - path: findings/code/massive-white-dwarfs-pulsate-less/strip_stars_1.csv
    label: 6,400 white dwarfs in and near the pulsation range, first half
  - path: findings/code/massive-white-dwarfs-pulsate-less/strip_stars_2.csv
    label: Second half
  - path: findings/code/massive-white-dwarfs-pulsate-less/comparison_stars_1.csv
    label: 7,171 comparison stars, too hot or too cool to pulsate (three files)
  - path: findings/code/massive-white-dwarfs-pulsate-less/comparison_stars_2.csv
    label: Comparison stars, second file
  - path: findings/code/massive-white-dwarfs-pulsate-less/comparison_stars_3.csv
    label: Comparison stars, third file
  - path: findings/code/massive-white-dwarfs-pulsate-less/later_check_strip.csv
    label: Fourth analysis, 3,599 stars in the pulsation range
  - path: findings/code/massive-white-dwarfs-pulsate-less/later_check_outside.csv
    label: Fourth analysis, 6,610 comparison stars
  - path: findings/code/massive-white-dwarfs-pulsate-less/planted_stars.csv
    label: The planted control
  - path: findings/code/massive-white-dwarfs-pulsate-less/published_stars.csv
    label: Stars with fast photometry by other authors
  - path: findings/code/massive-white-dwarfs-pulsate-less/field_test.csv
    label: Search for hidden magnetic fields in 292 DESI spectra
  - path: findings/code/massive-white-dwarfs-pulsate-less/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public data, listed under data. The strength of variation of every star is attached, not the light curves.
credit:
  observed_by: ESA Gaia (DPAC); DESI; ZTF
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. Mukadam et al. 2006 already described four massive pulsators as weak because of their high gravity.'
data:
  survey: Gaia DR4; DESI; ZTF
  release: 'Gaia DR4 epoch photometry; white dwarf catalogue of Gentile Fusillo et al. 2021 (temperatures, masses); types from Gaia spectra by Vincent et al. 2024; Montreal White Dwarf Database; DESI DR1 spectra (through SPARCL at NOIRLab) and white dwarf tables of Kilic et al. 2026; ZTF public light curves (through the SNAD viewer); pulsators of Guidry et al. 2021 and stars of Vincent et al. 2020'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). White dwarf parameters: Gentile Fusillo et al. 2021 (MNRAS 508, 3877). Types: Vincent et al. 2024 (A&A 682, A5); Montreal White Dwarf Database (Dufour et al. 2017, ASP Conf. Ser. 509, 3). DESI DR1 (CC BY 4.0; DESI Collaboration et al. 2026, AJ 171, 285), types, temperatures and masses by Kilic et al. 2026 (arXiv:2602.07246, arXiv:2606.25377); full acknowledgement text in README.md. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; read through the SNAD mirror (Malanchev et al. 2023). Fast photometry: Guidry et al. 2021 (ApJ 912, 125), Vincent et al. 2020 (AJ 160, 252). This research has made use of the VizieR catalogue access tool, CDS, Strasbourg.'
known_check:
  date: '2026-12-27'
  sources:
  - NASA ADS, full text and abstracts (25 searches, 2026-12-26 and 27)
  - arXiv titles and abstracts, web search, GitHub
  - Skydex entries, pull requests and hunts
  - 'Text, at least the passages on pulsation, of Mukadam et al. 2006, Castanheira et al. 2010, Eyer et al. 2019, Vincent et al. 2020, Jewett et al. 2024, 2025 and 2026, Steen et al. 2024 and Jestin et al. 2026; only the abstract of Castanheira et al. 2013'
  - Our own index of Zenodo records (not all of Zenodo)
  result: 'We found no measurement of how common strong pulsation is as a function of mass in a sample not picked for variability. Closest: Eyer et al. 2019 (share of variable stars by colour and brightness, not split by mass), Vincent et al. 2020 (90 candidates within 100 parsecs) and Jewett et al. 2025 (31 stars above about 0.9 solar masses, 16 of them pulsate).'
reported_to: not yet
---

## Plain-language summary
White dwarfs with hydrogen atmospheres start to pulsate when they cool to about 12,000 K. Among 3,500 such stars in Gaia DR4, strong pulsation is about half as common in the massive ones (0.70-0.95 solar masses) as in the usual ones (0.55-0.65). We do not know why.

## Methods
Gaia usually measures a star two or more times per visit. These stars pulsate in minutes, so the differences show how strongly. We count stars that vary by 12 mmag rms (about 1%) or more, and subtract the share among stars too hot or too cool to pulsate (0.2-0.8% at normal mass, 1.7-2.5% for massive stars). Only stars classed as hydrogen type count, nearly all of them from Gaia's low-resolution spectra.

Four analyses share the Gaia data, temperatures, masses and the 12 mmag limit, but not the code that measures the stars. The third was not told the result.

## Results

| | 0.55-0.65 solar masses | 0.70-0.95 | Ratio |
| --- | --- | --- | --- |
| All, G < 18.5 | 18% | 8-9% | 0.44-0.50 |
| G < 18 | 18-19% | 5-6% | 0.27-0.32 |
| G 18-18.5 | 17-18% | 10-12% | 0.56-0.70 |

Above 0.95 solar masses, 15 or 16 of about 150 stars vary strongly: no further fall, but few stars.

## Ruled out

| Other explanation | Test |
| --- | --- |
| Pulsation missed in massive stars | equal pulsation planted in real light curves comes back equally often |
| Massive stars are fainter | at equal brightness the normal-mass share stays 18% |
| How the stars were picked | fourth analysis: within 150 parsecs 0.28 (95% 0.14-0.42); mass errors below 0.04 only 0.25 (0.07-0.47); stricter hydrogen cut 0.48 (0.36-0.60) |
| Not hydrogen stars | DESI spectra class 156 of 166 massive ones as plain hydrogen type and 9 as magnetic hydrogen type; the plain ones alone give 0.47-0.62 (95% within 0.22-0.97) |
| Catalogue temperatures and masses | DESI's own give 0.56 and 0.59 (95% within 0.38-0.78), partly for other stars |
| Gaia error | ZTF, G < 17.85: 0.49 ± 0.14 |

## Limits
- A count above a fixed strength cannot tell weaker from rarer pulsation. We chose 12 mmag and G 18.5 after a first look; at 20 mmag the ratio is 0.34-0.44.
- With only hotter comparison stars the ratio is 0.49-0.55 (0.36-0.41 at G < 18), with only cooler ones 0.22-0.38 (below 0.1 at G < 18). Massive stars right next to the pulsation range are mostly quiet, which favours the higher values. Why cooler massive stars vary more was not studied.
- Mass errors mix the groups, so the true drop may be larger. The gap between bright and faint stars is only 2 to 3 sigma, so part of it may be chance.
- The share falls near 0.70 solar masses in the catalogue, near 0.75 with DESI's masses (few stars).
- Most massive stars (685 of 844) have no DESI spectrum. If they are magnetic as often as the others and magnetic stars do not pulsate, the ratio rises by 4-12% of its value. Weaker fields could explain more; our search in 292 DESI spectra did not decide it.
- We saw the drop in a rough table before writing the tests, and the sky north of the Milky Way missed our mark (p = 0.005, not 0.001).

## Earlier work
Gaia Collaboration, Eyer et al. (2019) mapped the share of variable stars by colour and brightness: about half vary at the usual place of these pulsators. Mukadam et al. (2006) blamed gravity for the weak pulsation of four stars of about 1 solar mass. Castanheira et al. (2010) expected such stars to pulsate more weakly because they are smaller or partly crystallised. Castanheira et al. (2013) first studied massive pulsators as a group. In Vincent et al. (2020) 11 new massive pulsators seem to follow the usual trend of strength with period: no sign of weaker pulsation, but only stars seen to pulsate count there. In the pulsation range their tables hold 9 pulsating or possibly pulsating and 11 quiet stars at 0.70-0.95 solar masses, against 22 and 18 at 0.55-0.65: no clear drop, even if only strong variation in Gaia counts. But pulsators known before, few of them massive, are left out, and the stars are too few to decide. Jewett et al. (2025) saw 16 of 31 stars above about 0.9 solar masses pulsate and suggested weak magnetism, or pulsation too weak to be seen, in some of the rest.

## Corrections
- 2026-12-27: The claim now names Mukadam et al. (2006) for the earlier work. The measurements are unchanged.
