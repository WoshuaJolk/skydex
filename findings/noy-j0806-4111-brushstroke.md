---
id: noy-j0806-4111-brushstroke
name: "The Brushstroke (NOY J0806.6+4111), beside KUV 08026+4118 in Lynx"
short_description: "The band of Hα emission is thickest and brightest beside the star and fades toward the northeast"
claim: "NOY J0806.6+4111 is diffuse ionized gas seen close to its white dwarf in projection on the sky; its distance and origin are not known, and a link with the star is not established."
claim_type: new discovery
status: candidate
kind: emission-nebula
uat:
  - Emission nebulae
  - Interstellar medium
  - White dwarf stars
moving: false
discoverer: "Yuki Noguchi (@longlongsakana)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/noy-j0806-4111-brushstroke/cutout.webp"
  cutout_label: "DESI DR1 Hα map, 8' FWHM, 120' wide, centered on the star (N up, E left; gray: no DESI data; cross: the star)"
  fov_arcsec: 7200
coords:
  ra_deg: 121.65
  dec_deg: 41.19
identifiers:
  - NOY J0806.6+4111
  - Brushstroke
  - KUV 08026+4118
  - WD J080558.34+410931.84
summary_rows:
  - label: "Hα"
    value: "0.648 ± 0.101 R"
    dim: "DESI, circle of radius 8', 7.3' east-northeast of the star; largest value at random positions 0.533 R"
  - label: "[N II] 6583"
    value: "0.216 ± 0.044 R"
    dim: "DESI, same circle"
  - label: "[O III]"
    value: "0.114 ± 0.076 R (not detected)"
    dim: "DESI, same circle"
  - label: "Velocity"
    value: "Hα +6 ± 2 km s⁻¹"
    dim: "barycentric"
  - label: "NSNS DR0.2"
    value: "Hα 1.073 R"
    dim: "5.0 times image random-position scatter; the center of the circle was taken from this image"
  - label: "MDW DR1"
    value: "Hα 0.850 R"
    dim: "2.3 times image random-position scatter (threshold not reached)"
  - label: "Star"
    value: "224.5 ± 1.1 pc"
    dim: "DA white dwarf; temperature 45,000–53,000 K in the literature"
  - label: "Comparison ring"
    value: "20'–60' around the center of the circle"
viewer_data:
  plot:
    made_from: {"file": "findings/code/noy-j0806-4111-brushstroke/chart.csv", "x": "distance", "y": ["halpha", "nsns", "nii"], "err": "halpha_err"}
    mode: "scatter"
    x_label: "Distance from the star toward the northeast (arcmin)"
    y_label: "Surface brightness (R)"
    series:
      - label: "Hα, DESI"
        style: points
        points:
          [[0, 0.4935, 0.0488], [8, 1.256, 0.057], [16, 0.7079, 0.0611], [24, 0.5549, 0.0612], [32, 0.3966, 0.0594], [40, 0.2773, 0.0544], [48, 0.0642, 0.0531]]
      - label: "Hα, NSNS image"
        style: points
        points:
          [[0, 1.01], [8, 1.583], [16, 0.916], [24, 0.5295], [32, 0.5332], [40, 0.3309], [48, -0.0295]]
      - label: "[N II] 6583, DESI"
        style: points
        points:
          [[0, 0.4026], [8, 0.342], [16, 0.045], [24, -0.0112], [32, 0.0205], [40, 0.0624], [48, 0.009]]
reproduce:
  command: "python hotstars.py fetch && python hotstars.py measure && python hotstars.py figure"
  files:
    - path: findings/code/noy-j0806-4111-brushstroke/chart.csv
      label: The numbers in the chart
  repo: "https://doi.org/10.5281/zenodo.25818252"
  data_inputs: "DESI DR1 (from Amazon S3); NSNS DR0.2 (via hips2fits at CDS); MDW H-alpha Sky Survey DR1 (field 1390)"
credit:
  observed_by: "DESI Collaboration; Northern Sky Narrowband Survey (Stefan Ziegenbalg); MDW H-alpha Sky Survey"
  measured_by: "Yuki Noguchi, using AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon)"
  found_by: "Yuki Noguchi (@longlongsakana), using AI tools"
data:
  survey: "DESI; NSNS; MDW H-alpha Sky Survey; Gaia"
  release: "DESI DR1; NSNS DR0.2; MDW DR1; Gaia DR4"
  usage_rules: "DESI DR1: CC BY 4.0. NSNS DR0.2 (Stefan Ziegenbalg): CC BY-NC-SA 4.0. MDW DR1: \"All commercial rights for the use of the data are reserved\". Values measured from NSNS and MDW, not the images themselves."
known_check:
  date: "2026-12-30"
  sources: [SIMBAD (Harvard mirror), HASH (VizieR V/163), planetarynebulae.net, NSNS list of uncataloged objects, nebula and bow-shock tables in VizieR, Skydex (2026-12-31), Zenodo (2026-12-31), arXiv (2026-12-31), alphaXiv (2026-12-31)]
  result: "Neither NOY J0811.9+1435 nor NOY J0806.6+4111 appeared in any of the following catalogs checked on 2026 December 30: SIMBAD (none within 1.5°), HASH (nearest: candidate Li 2, 5.9°), planetarynebulae.net (nearest: 13.0°), NSNS list (nearest: 13°), nebula and bow-shock tables in VizieR, arXiv, alphaXiv, Zenodo, Skydex."
reported_to: "Zenodo, 2026-12-31, doi:10.5281/zenodo.25818252"
---

## Plain-language summary
In the constellation Lynx, a faint band of glowing hydrogen gas begins beside a hot white dwarf, the core left behind by a dead star, and stretches away to the northeast. The gas may have nothing to do with the star: the two could simply lie in the same direction on the sky. NOY J0806.6+4111 is nicknamed "the Brushstroke" because, on the map, the band of Hα emission is thickest and brightest beside the star and fades toward the northeast, like a stroke made with an ink brush.

## Introduction
Faint diffuse ionized gas near two white dwarfs was measured in public data: NOY J0811.9+1435 (nicknamed "the Paper Lantern") around SDSS J081157.13+143533.0 in Cancer and NOY J0806.6+4111 (nicknamed "the Brushstroke") beside KUV 08026+4118 in Lynx; neither appears in the catalogs checked. Measurements use Dark Energy Spectroscopic Instrument (DESI) DR1 spectra, with emission also seen in Northern Sky Narrowband Survey (NSNS) DR0.2 images and, for NOY J0806.6+4111, the MDW H-alpha Sky Survey DR1 image, where the measurement is 2.3 times the image scatter, below the preset threshold of 3. All five emission regions near hot stars were identified earlier in searches of thousands of positions in the same DESI data and NSNS images. The tests evaluate a single position and do not account for the number of positions searched; among so many positions, chance coincidences between diffuse emission and a hot star are to be expected.

## Methods
Surface brightness is reported in rayleigh (R), where 1 R = 7.4 × 10⁻¹⁸ erg cm⁻² s⁻¹ arcsec⁻² at 5007 Å and 5.7 × 10⁻¹⁸ erg cm⁻² s⁻¹ arcsec⁻² at Hα. Here [O III] without a wavelength denotes both [O III] 4959 and 5007 combined on the λ5007 scale. All values are contrasts with the comparison ring. Around each line, a cubic continuum is subtracted and the line strength is measured with a matched filter combining the instrumental profile and an intrinsic Gaussian σ of 20 km s⁻¹ at 0 km s⁻¹, fixed in advance. For NOY J0806.6+4111, the circle center was taken from the NSNS image (found in NSNS, tested with DESI). The same circle and comparison ring are placed at random positions on the same DESI tiles, requiring at least half as many fibers as in the target circle and less than 1.7 times its uncertainty, while excluding fibers within 25' of NOY J0811.9+1435 or 20' of NOY J0806.6+4111.

## Results
The Hα emission forms the brightest end of a band extending about 40' to the northeast in DESI, with [N II] 6583 confined to within about 10' of the star; in the NSNS image, the band is clear out to 16' (0.92 ± 0.20 R), weak at 24' and 32' (0.53 ± 0.20 R), and not significant at 40' (0.33 ± 0.20 R). Most of the emission lies northeast of the star: within 8' of the star, Hα is 1.02 ± 0.06 R in the northeastern half and 0.18 ± 0.05 R in the southwestern half, and [N II] 6583 is 0.43 ± 0.05 R and 0.22 ± 0.04 R, respectively (1σ noise uncertainties). The MDW image, which played no part in choosing the circle, does not reach the threshold (2.3 times the scatter).

## Discussion
NOY J0806.6+4111: a link with the star is not established. In addition, [O III] is not detected, and the Hα velocity of the emission (+6 km s⁻¹) is one that ordinary gas near the Sun also has, so it gives no evidence for a link. The only hint favoring a link is that [N II] 6583 is confined to the part near the star; a chance alignment remains possible. With 59 fibers in the circle and patchy emission, the measured value depends on which fibers are used. No fiber is rejected for being bright, because in the separate check, rejecting fibers more than 4σ from the petal median removes the brightest part of the emission (in NOY J0806.6+4111, reducing Hα from 0.65 R to 0.35 R). This record does not claim that either object is a planetary nebula; nothing measured here shows that the gas was ejected by the star.

## Data, code, and AI disclosure
https://doi.org/10.5281/zenodo.25818252

The deposit contains hotstars.py (MIT), check-nsns.png (CC BY-NC-SA 4.0), and CC BY 4.0 tables, spectra, figures, and results.json, including values for three more objects near hot stars measured the same way, though all tests were run on only one; none passed all tests.

AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon) were used for data search, analysis, code, figures and tables, and English text. The author conceived the study, directed their use, and takes full responsibility for its content.
