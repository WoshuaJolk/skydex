---
parent: jwst-cosmos3d-three-nircam-transients
id: hubble-fade-and-webb-spectrum
title: "JWST J100111.95+022508.3 was also a fading visible-light source, and Webb's grism recorded its spectrum"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "Hubble saw the reddest transient of the parent entry in visible light: its F606W flux fell by a factor of 1.6 ± 0.1 in the 13.4 days around the Webb visit. Webb's grism holds its spectrum to 4.85 µm, with no line found. Two of the three host galaxies have published redshifts."
evidence:
  - label: Hubble F606W, within 0.2 arcsec
    value: "542 ± 15 nJy on 2025-12-04, 340 ± 15 nJy on 2025-12-17"
  - label: Same measurement on 23 galaxies of similar brightness
    value: "ratios from 0.92 to 1.16, against 1.60 for the transient"
  - label: Webb grism, 3.95 to 4.15 µm
    value: "5.3 ± 0.5 µJy, 2025-12-13 to 14"
  - label: Later
    value: "138 ± 23 nJy in Hubble F098M on 2026-01-12; nothing in Roman F158 on 2026-11-12 (-3 ± 32 nJy)"
images:
  figure: findings/followups/jwst-cosmos3d-three-nircam-transients/assets/hubble-fade-and-webb-spectrum/figure.webp
  figure_caption: "Top: the same 4 arcsec field in time order, north up, east left. The two 0.6 µm pictures share one grey scale; the others have their own. The dark spot at the right edge on 17 December is a cosmic ray. Bottom: the Webb grism image after the neighbours' light was subtracted."
reproduce:
  command: "cd findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/ && uv run --with numpy,scipy python measure.py"
  files:
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/README.md
      label: What each file is
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/measure.py
      label: Prints the measured numbers
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/results.json
      label: Those numbers
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/hubble_frames.csv
      label: The eight Hubble frames
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/hubble_pixels.csv
      label: The transient in them, pixel by pixel
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/hubble_galaxies.csv
      label: Comparison galaxies
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/archive_combined.csv
      label: "The archive's combined images"
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/later_apertures.csv
      label: Hubble F098M and Roman
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/grism_spectra.csv
      label: Webb spectrum and empty rows
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/grism_empty_rows.csv
      label: "Neighbours' light in the empty rows"
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/make_hubble.py
      label: Measures the public Hubble files
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/make_later.py
      label: Measures the later images
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/make_grism.py
      label: Builds the spectrum image from the public Webb files
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/make_archive_check.py
      label: "Measures the archive's combined images"
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/make_tables.py
      label: Writes the tables
    - path: findings/followups/jwst-cosmos3d-three-nircam-transients/code/hubble-fade-and-webb-spectrum/make_figure.py
      label: Draws the figure
  data_inputs: "Public files at MAST: Hubble 17802 (ACS F606W and F435W, WFC3 F098M), Webb 5893 (NIRCam F444W grism, F356W image) and 1727 (F444W image), Roman 1049 (F158, F062); COSMOS redshift compilation DR1.1"
---

## Findings
green-notes discovered this very red transient in Webb images of December 2025 (parent entry) and left open how it fades, what a spectrum shows and how far away the host galaxies are. Public data answer part of that.

- **It was fading in visible light.** Hubble F606W: 542 ± 15 nJy on 4 December 2025 and 340 ± 15 nJy on 17 December, a factor of 1.6 ± 0.1 in 13.4 days. Webb observed it in between.
- **Later it was fainter still.** Hubble F098M (0.98 µm) shows 138 ± 23 nJy on 12 January 2026; in December the light was 340 nJy at 0.6 µm (Hubble) and 781 nJy at 1.15 µm (Webb, measured in the parent entry). In Roman F158 on 12 November 2026 nothing is seen: at least 7 times fainter than the level between Webb's 1.15 and 2.0 µm images (3 sigma limit; the attached script gives 9.7, an earlier measurement of ours 7).
- **Webb's grism, which spreads every source in view into a small spectrum, recorded this one** (open question 3 of the entry): 5.3 ± 0.5 µJy at 3.95 to 4.15 µm, about the same as the total light in Webb's 3.6 µm image. It can be followed to 4.85 µm. We found no emission line; a narrow one of 5 × 10⁻¹⁸ erg/s/cm² would stand out at 5 sigma.
- **Two of the three hosts have published redshifts** (open question 2), both in the COSMOS compilation of Khostovan et al. (2026). COSMOS2015 738455, 1.1″ from this transient: z = 0.3727 (FORS2 spectrum, George et al. 2011, listed confidence 97%). The host of JWST J100034.09+020349.2: z = 0.8111 (MUSE, Epinat et al. 2024, 85%, flagged there as resting on a single line or ambiguous).

**Do not use the archive's combined F606W images of 4 December.** Their two frames are misplaced against each other, so compact sources, this one included, were flagged as cosmic rays, wholly or in part. In `jffufc010_drc.fits` the frames are 0.26″ apart, and the transient keeps only 30% of its light and would seem to brighten. In MAST's second version, `hst_17802_fc_acs_wfc_f606w_jffufc_drc.fits`, they are 0.6″ apart, and no place holds more than about 20% (a separate check, not in the attached tables). We placed each single frame on Webb positions instead.

## Ruled out
| Could it be | Result |
| --- | --- |
| Cosmic rays that fake the fade | The source is in all four F606W frames. The two frames without a hit on it give 531 and 340 nJy |
| A change in the camera or the method | 23 galaxies of similar brightness give ratios from 0.92 to 1.16 |
| Light of a neighbour in the spectrum | It lies on the predicted track. Neighbours were subtracted with a Webb image from January 2024, before the transient; the same measurement on empty rows scatters by 0.5 µJy |

## Limits
- **The fade rests on two Hubble visits of two frames each.** In each visit a cosmic ray fell in or beside the source in one of the two frames, so in effect one clean 400-second frame is compared with another.
- **What it is remains open.** One black body cannot give both the visible and the infrared light (chi-square 299 for 3 degrees of freedom, with the Hubble light interpolated to 13 December). Two bodies can, near 6,200 K and 1,400 K if it lies at the neighbour's redshift, but that is four free numbers for five points. The entry already suggested hot dust, for example around a supernova; this does not prove it.
- **Its own redshift is unknown.** Only position links it to the galaxy. At z = 0.3727 the strong hydrogen lines fall outside this band, so missing lines say little about its type.
- **Beyond 4.2 µm the level is uncertain.** A galaxy's spectrum overlaps there; four separate extractions average 4.9 to 6.9 µJy, so we give no slope. Our plan allowed only 3.95 to 4.2 µm; the rest was added after we saw the spectrum.
- The F435W frames are too noisy to confirm the fade.
- Roman also observed this place on 24 October and 8 December 2026; we did not measure those images.

## Already known
The transient, its colours, the hot-dust idea and the proposal to extract the grism spectrum: green-notes. We found no earlier report of the fade or the spectrum in Skydex and its pull requests, ADS, arXiv, GitHub, our index of Zenodo records or two copies of the Transient Name Server list (28 December 2026). SIMBAD was offline.

Measured by Haden Wasserbaech, working with Claude AI agents; separate agent runs repeated the Hubble and grism measurements with their own code. Data from MAST: Hubble program 17802 (CLUTCH, PI Kartaltepe), Webb 5893 (COSMOS-3D, PI Kakiichi) and 1727 (COSMOS-Web, PIs Kartaltepe and Casey), Roman 1049 (RAPID commissioning program, PI Jencson). Name lists: Fink (Möller et al. 2021) and Latest Supernovae (D. Bishop).
