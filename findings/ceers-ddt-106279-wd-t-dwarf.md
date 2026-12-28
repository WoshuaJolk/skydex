---
id: ceers-ddt-106279-wd-t-dwarf
name: 'CEERS DDT 106279: a faint moving point whose Webb spectrum shows a brown dwarf plus smooth light of 5,500 K'
short_description: Webb spectrum of a faint moving point shows the methane peaks of a T5 to T6 dwarf on a smooth 5,500 K continuum
claim: 'The public Webb NIRSpec prism spectrum of CEERS DDT 106279 (programme DD 2750, 24 March 2023; r = 24.6) is a smooth continuum close to a 5,500 K blackbody plus peaks at 1.07, 1.27, 1.58, 2.08 and 4.05 micron that match a T dwarf (best T5 to T6, range T4 to T7). The peaks at 1.27, 1.58, 2.08 and 4.05 micron are present in each of the 9 exposures. In Hubble images of 2004 and 2013 the object is unresolved and moves 7.8 ± 1.2 mas a year against field objects, so it is in our Galaxy. The light of the T dwarf lies within 7 mas (3 sigma) of the smooth light along the slit. The smooth light would fit a cool white dwarf at roughly 1,000 pc, but no line of one is seen. It is not shown that the two are bound.'
claim_type: 'measurement: a T dwarf on a smooth continuum in a public spectrum (no prior report found as of 2026-12-22)'
kind: T dwarf spectrum on a smooth continuum
uat:
- White dwarf stars
- T dwarfs
- Brown dwarfs
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-22'
viewer: figure
images:
  cutout: null
  fov_arcsec: 10
  survey: auto
  figure: findings/assets/ceers-ddt-106279-wd-t-dwarf/figure.webp
  figure_caption: 'Top: the Webb spectrum split into a blackbody and a T6 standard. The labels call the blackbody "white dwarf"; that is the likely reading, not a proven one. Lower left: the excess at three slit positions. Lower right: Hubble shifts of the object and 16 others; a line joins the two filters.'
coords:
  ra_deg: 214.858499
  dec_deg: 52.928593
  epoch_mjd: null
identifiers:
- CEERS DDT 2750_106279 (DAWN JWST Archive)
summary_rows:
- label: Brown dwarf type
  value: T5 to T6 (range T4 to T7)
  dim: SpeX spectra of known dwarfs plus a blackbody, 0.85 to 2.4 micron
- label: Motion
  value: 7.8 ± 1.2 mas a year, towards the south-east
  dim: Hubble ACS, 2004 to 2013; error from 16 comparison objects
- label: Offset of the two lights along the slit
  value: less than 7 mas (3 sigma)
  dim: March 2023
- label: Distance
  value: about 1,000 pc
  dim: 'if the smooth light is a white dwarf, models give 790 to 960 pc for 0.6 solar masses (550 to 1,250 pc for other masses); T5 to T6 dwarf 1,000 to 1,130 pc ± 20%'
reproduce:
  command: 'cd findings/code/ceers-ddt-106279-wd-t-dwarf/ && uv run --with numpy,pandas,scipy python check_pair.py .'
  files:
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/check_pair.py
    label: Spectral fits, exposures, motion and the Webb position test
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/spectrum.csv
    label: Webb prism spectrum (DAWN JWST Archive)
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/dwarf_spectra.csv
    label: Spectra of 15 known dwarfs (SpeX Prism Library)
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/dwarf_list.csv
    label: Names, types and source papers of those dwarfs
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/exposures.csv
    label: Peak strengths in the nine exposures
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/hubble_controls.csv
    label: Hubble shifts of the object and of every comparison object
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/hubble_positions.csv
    label: Hubble positions in all nine images
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/webb_shutters.csv
    label: Place of the light in the Webb shutters, 75 targets
  - path: findings/code/ceers-ddt-106279-wd-t-dwarf/webb_plan_frame.csv
    label: Hubble positions against the Webb plan
credit:
  observed_by: JWST programme DD 2750 (PI Arrabal Haro); HST programmes 10134, 12063, 12177
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents, in the DAWN JWST Archive (Brammer; de Graaff et al. 2025; Heintz et al. 2025)
data:
  survey: JWST NIRSpec (DAWN JWST Archive v4 and MAST); HST ACS; CFHTLS
  release: DJA v4 file ceers-ddt-v4_prism-clear_2750_106279; MAST products of 2026-12-22
  usage_rules: 'Public data. DJA spectra CC BY 4.0 (cite de Graaff et al. 2025, Heintz et al. 2025, Valentino et al. 2025, Pollock et al. 2025, msaexp). SpeX Prism Library: Burgasser et al. 2017 and the source paper of each spectrum. Webb T dwarf standards: programme GO 2302 (Beiler et al. 2024). White dwarf models: Koester 2010 (SVO) and the Montreal cooling tables (Bedard et al. 2020). Dwarf distances: Dupuy & Liu 2012.'
known_check:
  date: '2026-12-22'
  sources:
  - 'Skydex entries and open pull requests, by position and topic; ADS full text, arXiv and Zenodo by id, position and topic'
  - 'Brown dwarf lists of Tu et al. 2025, Holwerda et al. 2024, Hainline et al. 2024 and 2026, Morrissey et al. 2026; CANDELS and 3D-HST catalogues; CFHTLS on VizieR'
  result: 'No earlier report found. The object is in none of the published lists of brown dwarfs from Webb spectra that we could read. Not checked: SIMBAD (down); the unpublished list of dwarfs from the DAWN archive by the UC San Diego group (meeting abstracts only), which may include it.'
reported_to: not yet
---

## Plain-language summary
Webb's spectrum of a faint point in a well-studied deep field shows the methane-marked glow of a brown dwarf on top of smooth light from something at about 5,500 K. The point drifts slowly across the sky, so it is in our Galaxy. The smooth light is best explained by a white dwarf, the cooling core of a dead star, about 3,000 light years away. But no line of a white dwarf is seen.

## Methods
We fitted the public spectrum with a blackbody plus each of 98 SpeX spectra of known dwarfs (M, L, T and subdwarfs), and extracted the nine exposures ourselves. We compared Hubble positions from 2004 and 2013, filter by filter, for this object and for every compact object nearby that is measured in both filters, with none removed.

## Results
| Test | Result |
| --- | --- |
| Blackbody alone, 0.85 to 2.4 micron | chi-squared 1,460 for 93 pixels |
| Blackbody + T4.5, T5.5, T6, T6.5, T8 dwarf | 194, 164, 147, 149, 252 |
| Blackbody + M or L dwarf, or subdwarf | 1,080 or more |
| Peaks over neighbouring light, mean of 9 exposures | 1.27, 1.27, 1.25 and 1.69 at 1.27, 1.58, 2.08 and 4.05 micron; lowest single value 1.19 |
| Motion | (+5.7 ± 1.2, -5.3 ± 1.3) mas a year east and north |

- **Not a galaxy or a single star.** None of 11,457 other prism spectra in the archive fits it alone, and 5,160 galaxies tried at any redshift do not fit, alone or with a blackbody. The peaks are 3.5 to 31 pixels wide, against about 2 for an emission line.
- **Motion.** From 2004 to 2013 the object shifted by 70 mas, and the two filters agree to 2 mas. Three of 16 comparison objects shift as much. For two of them the filters disagree by more than 100 mas, so one image is spoiled; the third is a bright star that probably does move.
- **Webb agrees with the motion.** The shutter was aimed with an older position. In 2023 the light fell 0.9 ± 0.4 pixel from the planned place along the slit, and the features of the brown dwarf 0.75 ± 0.35 pixel to the blue. The Hubble motion predicts 0.8 and 0.5.
- **A normal star is very unlikely.** It would be beyond 38 kpc and moving at about 1,400 km/s.

## Discussion
A T dwarf falling by chance within the same 0.2 arcsecond shutter is expected about once in a million targets. This object was picked out of 47,616 public prism spectra, so over the whole archive the chance is about 5%, and lower if the match along the slit is counted.

Limits:
- No spectral line of a white dwarf is seen; it is inferred from colour, faintness and motion.
- The early Hubble position rests on a single visit in 2004.
- Beyond 4 micron the brown dwarf is fainter than T5 and T6 standards scaled to the shorter wavelengths, by 1.3 to 1.9 times at 4.05 micron and about 3 times further out. We have no explanation.
- No infrared image from another year exists to show the two moving together.

Deeper Webb imaging in a few years would test whether they do.

## Corrections
- 2026-12-27: Title, short description and claim had named a cool white dwarf as the source of the smooth light. They now state what was measured: a T dwarf on a smooth 5,500 K continuum. A white dwarf is still the best explanation, but no line of one is seen. The measurements are unchanged.
