---
id: noy-j0811-1435-paper-lantern
name: "The Paper Lantern (NOY J0811.9+1435), around SDSS J081157.13+143533.0 in Cancer"
short_description: "The round [O III] emission has the star in its center like a flame"
claim: "For NOY J0811.9+1435, the [O III] emission is centered on the star to within about 1 arcmin; the simplest interpretation is a long interstellar filament ionized by the star within it, but it is not established that the star lies inside the filament or ionizes the gas."
claim_type: new discovery
status: candidate
kind: emission-nebula
uat:
  - Emission nebulae
  - Interstellar medium
  - White dwarf stars
moving: false
discoverer: "Yuki Noguchi (@longlongsakana)"
discovered_date: "2026-12-23"
viewer: data-plot
images:
  cutout: "findings/assets/noy-j0811-1435-paper-lantern/cutout.webp"
  cutouts:
    - src: "findings/assets/noy-j0811-1435-paper-lantern/cutout.webp"
      label: "DESI DR1 [O III] map, 8' FWHM, 120' wide, centered on the star (N up, E left)"
    - src: "findings/assets/noy-j0811-1435-paper-lantern/halpha.webp"
      label: "DESI DR1 Hα map, 8' FWHM, 120' wide, centered on the star (N up, E left)"
  cutout_label: "DESI DR1 [O III] map, 8' FWHM, 120' wide, centered on the star (N up, E left)"
  fov_arcsec: 7200
coords:
  ra_deg: 122.98806
  dec_deg: 14.5925
identifiers:
  - NOY J0811.9+1435
  - Paper Lantern
  - SDSS J081157.13+143533.0
  - WD 0809+147
summary_rows:
  - label: "[O III]"
    value: "0.236 ± 0.032 R"
    dim: "within 12' of the star; largest value at random positions 0.083 R"
  - label: "Hα"
    value: "0.956 ± 0.127 R"
    dim: "within 12' of the star; largest value at random positions 0.938 R"
  - label: "Center of [O III]"
    value: "0.8' ± 0.7' east, 0.6' ± 0.5' south of the star"
    dim: "2D Gaussian fitted to the DESI emission; FWHM 16.1' ± 0.7'"
  - label: "Velocity"
    value: "[O III] +12 ± 6; Hα +7 ± 2 km s⁻¹"
    dim: "barycentric"
  - label: "NSNS DR0.2"
    value: "[O III] 0.307 R"
    dim: "6.4 times image random-position scatter; with 10' around HIP 40058 masked and the halo of that star also subtracted: 0.20 R (4.3 times the scatter, not including the uncertainty of the subtracted halo)"
  - label: "Star"
    value: "632 ± 12 pc"
    dim: "white dwarf with a dwarf carbon star; no published temperature found"
  - label: "Comparison ring"
    value: "30'–60' around the star"
viewer_data:
  plot:
    made_from: {"file": "findings/code/noy-j0811-1435-paper-lantern/chart.csv", "x": "distance", "y": ["oiii", "halpha", "nii"], "err": "oiii_err"}
    mode: "scatter"
    x_label: "Distance from the star (arcmin)"
    y_label: "Surface brightness (R)"
    series:
      - label: "[O III]"
        style: points
        points:
          [[2, 0.421, 0.076], [6, 0.296, 0.04], [10, 0.178, 0.029], [14, 0.045, 0.024], [18, 0.01, 0.02], [22, -0.031, 0.018]]
      - label: "Hα"
        style: points
        points:
          [[2, 0.644], [6, 0.903], [10, 1.059], [14, 0.985], [18, 0.695], [22, 0.53]]
      - label: "[N II] 6583"
        style: points
        points:
          [[2, 0.266], [6, 0.539], [10, 0.722], [14, 0.743], [18, 0.483], [22, 0.311]]
reproduce:
  command: "python hotstars.py fetch && python hotstars.py measure && python hotstars.py figure"
  files:
    - path: findings/code/noy-j0811-1435-paper-lantern/chart.csv
      label: The numbers in the chart
  repo: "https://doi.org/10.5281/zenodo.25818252"
  data_inputs: "DESI DR1 (from Amazon S3); NSNS DR0.2 (via hips2fits at CDS)"
credit:
  observed_by: "DESI Collaboration; Northern Sky Narrowband Survey (Stefan Ziegenbalg)"
  measured_by: "Yuki Noguchi, using AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon)"
  found_by: "Yuki Noguchi (@longlongsakana), using AI tools"
data:
  survey: "DESI; NSNS; Gaia"
  release: "DESI DR1; NSNS DR0.2; Gaia DR4"
  usage_rules: "DESI DR1: CC BY 4.0. NSNS DR0.2 (Stefan Ziegenbalg): CC BY-NC-SA 4.0; values measured from NSNS, not the images themselves."
known_check:
  date: "2026-12-30"
  sources: [SIMBAD (Harvard mirror), HASH (VizieR V/163), planetarynebulae.net, NSNS list of uncataloged objects, nebula and bow-shock tables in VizieR, Skydex (2026-12-31), Zenodo (2026-12-31), arXiv (2026-12-31), alphaXiv (2026-12-31)]
  result: "Neither NOY J0811.9+1435 nor NOY J0806.6+4111 appeared in any of the following catalogs checked on 2026 December 30: SIMBAD (none within 1.5°), HASH (nearest: EGB 5, 3.6°), planetarynebulae.net (nearest: 7.1°), NSNS list (nearest: large filament O205.0, 4.3°), nebula and bow-shock tables in VizieR, arXiv, alphaXiv, Zenodo, Skydex."
reported_to: "Zenodo, 2026-12-31, doi:10.5281/zenodo.25818252"
---

## Plain-language summary
In the constellation Cancer, a round, faint glow of oxygen gas surrounds a white dwarf, the core left behind by a dead star. The simplest explanation is that the star lights up part of a long strand of gas that was already there, but this has not been shown. NOY J0811.9+1435 is nicknamed "the Paper Lantern" because, on the maps, the round [O III] emission has the star in its center like a flame and sits near the southern end of the long Hα filament that extends to the north, like a paper lantern hanging from a cord.

## Introduction
Faint diffuse ionized gas near two white dwarfs was measured in public data: NOY J0811.9+1435 (nicknamed "the Paper Lantern") around SDSS J081157.13+143533.0 in Cancer and NOY J0806.6+4111 (nicknamed "the Brushstroke") beside KUV 08026+4118 in Lynx; neither appears in the catalogs checked. Measurements use Dark Energy Spectroscopic Instrument (DESI) DR1 spectra, with emission also seen in Northern Sky Narrowband Survey (NSNS) DR0.2 images and, for NOY J0806.6+4111, the MDW H-alpha Sky Survey DR1 image, where the measurement is 2.3 times the image scatter, below the preset threshold of 3. All five emission regions near hot stars were identified earlier in searches of thousands of positions in the same DESI data and NSNS images. The tests evaluate a single position and do not account for the number of positions searched; among so many positions, chance coincidences between diffuse emission and a hot star are to be expected.

## Methods
Surface brightness is reported in rayleigh (R), where 1 R = 7.4 × 10⁻¹⁸ erg cm⁻² s⁻¹ arcsec⁻² at 5007 Å and 5.7 × 10⁻¹⁸ erg cm⁻² s⁻¹ arcsec⁻² at Hα. Here [O III] without a wavelength denotes both [O III] 4959 and 5007 combined on the λ5007 scale. All values are contrasts with the comparison ring. Around each line, a cubic continuum is subtracted and the line strength is measured with a matched filter combining the instrumental profile and an intrinsic Gaussian σ of 20 km s⁻¹ at 0 km s⁻¹, fixed in advance. The same circle and comparison ring are placed at random positions on the same DESI tiles, requiring at least half as many fibers as in the target circle and less than 1.7 times its uncertainty, while excluding fibers within 25' of NOY J0811.9+1435 or 20' of NOY J0806.6+4111.

## Results
In NOY J0811.9+1435, [O III] is brightest at the star and disappears beyond 16', whereas Hα, [N II] 6583, and [S II] 6716 are fainter at the star than at 8'–16', where they are brightest; they belong to a filament extending more than 60' to the north that is also seen in the NSNS image. Of the lines measured here, only [O III] is centered on the star.

## Discussion
NOY J0811.9+1435: only [O III] points to a connection with the star. The evidence for such a connection is the position of the [O III] emission on the sky alone, and it is not established that the star ionizes the gas. Hα, [N II], and [S II] inside the circle come from the surrounding filament and cannot be separated from it; comparably bright Hα emission occurs elsewhere in the field (largest random-position value 0.938 R, compared with 0.956 R in the circle). The temperature of SDSS J081157.13+143533.0 is unknown. A blackbody must be hotter than about 53,000 K to ionize the gas in the 12' circle. This record does not claim that either object is a planetary nebula; nothing measured here shows that the gas was ejected by the star.

## Data, code, and AI disclosure
https://doi.org/10.5281/zenodo.25818252

The deposit contains hotstars.py (MIT), check-nsns.png (CC BY-NC-SA 4.0), and CC BY 4.0 tables, spectra, figures, and results.json, including values for three more objects near hot stars measured the same way, though all tests were run on only one; none passed all tests.

AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon) were used for data search, analysis, code, figures and tables, and English text. The author conceived the study, directed their use, and takes full responsibility for its content.
