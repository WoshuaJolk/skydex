---
id: musca-two-outburst-stars
name: 'Two faint stars in Musca that shone up to 25 and 31 times brighter for months, then faded'
short_description: 'Two faint southern stars grew 25 and 31 times brighter, in 2014-16 and in 2017, with hydrogen and calcium glowing'
claim: 'Two faint stars in Musca had temporary outbursts, each seen by Gaia, VISTA, NEOWISE and DECam. Gaia DR4 5861822978284643328 (star A) was up to 3.5 mag brighter than at rest between August 2014 and mid 2016, interrupted in autumn 2015 by a fade to 0.8 mag below its resting level. Gaia DR4 5861099430867828608 (star B) was up to 3.7 mag brighter from March to about November 2017, and from February 2018 to January 2020 was on average 0.6 to 0.7 mag brighter than before. In the outbursts Gaia''s low-resolution spectra of both show strong emission at the calcium triplet near 857 nm, and emission at H-alpha that is strong in star B and weaker in star A. The cause is open. Star B is the weaker case: VISTA and NEOWISE each caught its outburst only once, and its lines do not rule out a cataclysmic variable.'
claim_type: outbursts of a star already on lists of variables (A) and of one that we found on no list (B)
kind: stars with outbursts of months to years
uat:
- Variable stars
- Eruptive variable stars
- Time domain astronomy
moving: false
batch_count: 2
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/musca-two-outburst-stars/figure.webp
  figure_caption: 'Top and middle: brightness of the two stars. Bottom: their red light in outburst, divided by that of ordinary stars.'
coords:
  ra_deg: 189.172262
  dec_deg: -64.842793
  epoch_mjd: null
identifiers:
- Gaia DR4 5861099430867828608
- Gaia DR4 5861822978284643328
- VarWISE J124830.19-644955.5
summary_rows:
- label: Star A, outburst
  value: up to 3.5 mag (25 times) brighter
  dim: 'August 2014 to mid 2016, with a deep fade in autumn 2015; RA 192.126326, Dec -64.831956'
- label: Star B, outburst
  value: up to 3.7 mag (31 times) brighter
  dim: 'March to about November 2017; RA 189.172262, Dec -64.842793'
- label: Emission in the outbursts
  value: H-alpha and calcium triplet
  dim: 'Gaia low-resolution spectra; 28 to 142 angstroms, ordinary stars at most 10'
- label: Distance
  value: about 1.1 to 2.3 kpc
  dim: Gaia parallaxes; too faint for red giants or novae
reproduce:
  command: 'cd findings/code/musca-two-outburst-stars/ && uv run --with numpy,pandas python measure.py'
  files:
  - path: findings/code/musca-two-outburst-stars/README.md
    label: What each file is, and the method
  - path: findings/code/musca-two-outburst-stars/measure.py
    label: Prints the measured numbers on this page
  - path: findings/code/musca-two-outburst-stars/numbers.json
    label: Those numbers
  - path: findings/code/musca-two-outburst-stars/gaia.csv
    label: Gaia DR4 brightness of both stars, visit by visit
  - path: findings/code/musca-two-outburst-stars/gaia_comparison.csv
    label: The same for 15 comparison stars each
  - path: findings/code/musca-two-outburst-stars/gaia_close_neighbour_starA.csv
    label: The same for the star 1.4 arcsec from star A
  - path: findings/code/musca-two-outburst-stars/vista_ks.csv
    label: VISTA brightness at 2.1 micron, with 20 neighbours each
  - path: findings/code/musca-two-outburst-stars/neowise.csv
    label: NEOWISE exposures
  - path: findings/code/musca-two-outburst-stars/neowise_detections_starA.csv
    label: In how many NEOWISE exposures star A and two neighbours were detected
  - path: findings/code/musca-two-outburst-stars/decam.csv
    label: DECam brightness
  - path: findings/code/musca-two-outburst-stars/skymapper.csv
    label: SkyMapper brightness of star A
  - path: findings/code/musca-two-outburst-stars/spectra_visits.csv
    label: Gaia DR4 red spectra of both stars, visit by visit
  - path: findings/code/musca-two-outburst-stars/spectra_controls.csv
    label: Red spectra of 60 ordinary stars
  - path: findings/code/musca-two-outburst-stars/spectra_known.csv
    label: Red spectra of known young stars and cataclysmic variables
  - path: findings/code/musca-two-outburst-stars/wavelengths.csv
    label: Wavelength of each spectrum sample
  - path: findings/code/musca-two-outburst-stars/vphas_starB_field.csv
    label: H-alpha image of April 2014, star B and its field
  - path: findings/code/musca-two-outburst-stars/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public survey data, listed under data.
credit:
  observed_by: ESA Gaia (DPAC); VISTA (VVV and VVVX surveys); NEOWISE; DECam; SkyMapper; VST (VPHAS+)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Star A was listed as a variable star before us by Mowlavi et al. (2021), Molnar et al. (2022) and Paz et al. (2026). The outbursts and the emission described here: Haden Wasserbaech, working with Claude AI agents, in a search of the Gaia DR4 light curves.'
data:
  survey: Gaia DR4; VVV and VVVX (VIRAC2); NEOWISE; NOIRLab Source Catalog DR2; SkyMapper DR4; VPHAS+
  release: Gaia DR4 epoch photometry, epoch spectra and parallaxes (DR3 parallax for comparison); VIRAC2 light curves from the ESO archive; NEOWISE single exposures 2014-2024; NOIRLab Source Catalog DR2; SkyMapper DR4; VPHAS+ images of 2014-04-09
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). VISTA and VST: based on data obtained from the ESO Science Archive Facility, ESO programmes 179.B-2002, 198.B-2004 and 177.D-3023; VIRAC2: Smith et al. 2025; VPHAS+: Drew et al. 2014. NEOWISE: Mainzer et al. 2014; this research has made use of the NASA/IPAC Infrared Science Archive, which is funded by the National Aeronautics and Space Administration and operated by the California Institute of Technology. DECam: NOIRLab Source Catalog DR2, Nidever et al. 2021. SkyMapper DR4: Onken et al. 2024. This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France, of the International Variable Star Index (VSX) operated at AAVSO, and of NASA ADS.'
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex entries, code files and pull requests, by Gaia number, position, name and topic: not found'
  - 'GitHub code search and copies of 22 public archives of Gaia DR4 results: not found'
  - 'ADS full text, by Gaia number and coordinate name: not found; ADS and arXiv by topic: other stars'
  - 'VarWISE (IRSA, Pure and Extended): star A listed, class cv; star B not listed'
  - 'The journal tables in VizieR (mirror of 14 October 2026), by position. Star A: VIVACE, large-amplitude variables in Gaia DR2, a table of Gaia brightness scatter, a list of possible members of cluster tidal tails (Kos 2024) and a reference catalogue. Star B: only the reference catalogue'
  - 'Lists of eruptive and high-amplitude infrared stars (Contreras Peña et al. 2017; Guo et al. 2021, 2022, 2024; Lucas et al. 2024) and of young stars (SPICY; Marton et al. 2016; Gaia DR4): neither star'
  - 'AAVSO VSX: neither star. The nearest entry to star B, NSV 5768 (5 arcsec), is its 14th-magnitude neighbour, which VSX marks as non-variable. Gaia Science Alerts and the Transient Name Server list (copy of the Fink broker): nearest entry 6 arcmin from star A and 39 arcmin from star B'
  - 'SIMBAD: not checked'
  - 'Variable infrared sources in unTimely (Kang et al. 2026, doi 10.12149/101775), main and excluded tables, by position: neither star'
  - 'The WISE Transients Project list (arXiv:2611.38160): not checked, because we could not search it; it may list star A or B'
  result: 'Star A is a known variable. We found no description of either outburst, and star B on no list of variables; Gaia DR4 marks both as variable, without a class.'
reported_to: not yet
---

## Plain-language summary
Two faint stars in the southern constellation Musca grew to 25 and 31 times their usual brightness and faded again: one over about two years, the other within about eight months. During the outbursts calcium glowed strongly in both; hydrogen glowed strongly in the star of 2017 and more weakly in the other. We do not know the cause; gas falling from a disc onto a young star fits best. They share a page because both showed strong calcium emission in a long outburst; they are 1.3 degrees apart and we know of no link.

## Already known
Star A is on three automatic lists of variable stars: Gaia DR2 large-amplitude variables (Mowlavi et al. 2021), VIVACE (Molnar et al. 2022; long-period variable) and VarWISE (Paz et al. 2026), which gives an amplitude of 2.5 mag at 4.6 micron (5th to 95th percentile) and the class "cv", used there for novae and eruptions of young stars alike. We add the course of the outburst and the spectra. We found star B on no such list; Gaia DR4 only marks it as variable. SIMBAD and the infrared list of the WISE Transients Project were not checked.

## Results
**Star A** was at rest in red light on 12 May 2014 (DECam). On 27 August Gaia saw it at magnitude 15.7, against 19.1 at rest (larger numbers are fainter). It fell to 19.9 by late September 2015, was back at 16.2 in March 2016, and faded to 20.6 by October 2016 before settling at 19.1. The outburst reached 2.1 mag at 2.1 micron and about 3 mag at 4.6 micron. In late July 2016 it was still near its peak at 4.6 micron; a week later visible light was at the resting level. Dust in front of the star would do this, but that is not proved.

**Star B** was at magnitude 19.9 on 26 January 2017, 16.6 on 23 March, 16.0 in May and 19.1 on 2 November. It rose by 1.8 mag at 2.1 micron. In mid December it was back at its old level, 19.7; from February 2018 to January 2020 it was on average 0.6 to 0.7 mag brighter. In each field 15 comparison stars changed by at most 0.05 mag in Gaia.

**Emission** in Gaia's low-resolution spectra (equivalent width, angstroms):

| | H-alpha | Calcium triplet |
|---|---|---|
| Star A in outburst | 28 to 37 | 98 to 142 |
| Star A at rest | 21 ± 14 | 0 ± 12 |
| Star B before | 98 ± 31 | 18 ± 26 |
| Star B in outburst | 61 to 129 | 80 to 138 |
| Star B after | 132 ± 27 | 37 ± 17 |

Thirty ordinary stars as bright as the outbursts reach at most 10 and 4; thirty as faint as the stars at rest reach 37 and 37. Two other programs, one by an AI agent that was not told our numbers, find the same lines in the outbursts, with strengths within about a third. In star A the hydrogen line is clear only in the first months, August 2014 to February 2015; after that the bump sits slightly off the line's wavelength, and its strength depends on how the light around it is modelled.

## What it could be

| Idea | Evidence |
|---|---|
| Red giant | No: ordinary red giants are more than 50 times brighter at 2.1 micron |
| Nova | No: novae get over 100 times brighter than these stars did |
| Gravitational lens | No: it makes neither emission lines nor deep fades |
| Dwarf nova or similar | Unlikely for star A, less clear for star B. Dwarf nova outbursts usually last days to weeks, but some cataclysmic variables stay bright for months or years. In 21 known ones, picked for strong H-alpha and averaged over all visits, calcium reaches at most 67 angstroms. Star B's lower value, 80 ± 13, is not clearly above that, and its ratio of calcium to H-alpha is like theirs; star A's is higher |
| Outburst of a young star (EX Lupi kind) | Fits best: two known ones, V1118 Ori and ASASSN-13db, show the same calcium in outburst and little or none when faint. The infrared colour in outburst (W1−W2 about 1) suits warm dust |

## Limits
- There is no proper spectrum, so the class stays open, most of all for star B. "Calcium" is a blend of three lines, perhaps with oxygen at 845 nm and weaker hydrogen (Paschen) lines at almost the same wavelengths.
- We found no clear group of young stars around either star.
- Distances are rough: 1.1 to 2.1 kpc (star A, whose parallax changed between Gaia releases) and 1.5 to 2.3 kpc (star B).
- Star A's infrared was slightly up in February and May 2014, and as much in February 2021 without a known outburst. We do not call it a forerunner.
- A star of magnitude 20.4 lies 1.4 arcsec from star A; Gaia measured it separately, and unchanged, when star A was faintest.
- Both stars blend with neighbours in NEOWISE, and VISTA saw star B's outburst on only one night, a poor one.
- After January 2020 we have only NEOWISE data, until 2024. They show no further large outburst. Only 5 of 73 exposures after July 2022 detected star A, against 81% from 2017 until then; two neighbours of similar brightness were found as often as before, so it was probably fainter in the infrared.
