---
id: noy-j0806-4111-brushstroke
name: "The Brushstroke (NOY J0806.6+4111), beside KUV 08026+4118 in Lynx"
short_description: "A faint band of glowing hydrogen beside a hot white dwarf in Lynx"
claim: "A band of Hα light about 40' long has its brightest end beside the hot white dwarf KUV 08026+4118. DESI spectra show it, and an NSNS image shows its brighter part, but a link with the star is not established."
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
In the constellation Lynx, a faint band of glowing hydrogen gas begins beside a hot white dwarf, the core left behind by a dead star, and stretches away to the northeast. The gas may have nothing to do with the star: the two could simply lie in the same direction on the sky.

## Introduction
Hot white dwarfs can light up ordinary gas around them ([Frew & Parker 2010](https://doi.org/10.1071/AS09040)), so I looked for faint glows near such stars. On the map, this one is thickest and brightest beside the star and fades away to the northeast, like a stroke of an ink brush, which gave it its nickname.

## Methods
I spotted the band in an image from the Northern Sky Narrowband Survey (NSNS) and tested it with public DESI spectra. I compared a circle at its bright end, 8' in radius, with a ring around it, and repeated that at 600 random places. The MDW Hα image served as a third look. Brightness on this page is in rayleighs (R), a unit for faint glows.

## Results
DESI confirms the hydrogen light. The bright end outshines all 600 random places, though the brightest of them comes close, and the band fades out over about 40'. Nitrogen light appears only within about 10' of the star, and oxygen light is not detected. In the MDW image the patch is visible but falls short of the limit I set in advance (2.3 times the scatter, where I asked for 3).

## Discussion
The only hint of a link is that the nitrogen light stays close to the star. The velocity, +6 km/s, is one that ordinary gas near the Sun also has, and I searched thousands of places, so some chance matches are to be expected. The glow is patchy, so its brightness depends on which spectra are used. Knowing how far away the gas is would help show whether the two belong together. Three other glows measured the same way did not pass all my tests; their numbers are in the Zenodo record.

## Data, code, and AI disclosure
https://doi.org/10.5281/zenodo.25818252

AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon) were used for data search, analysis, code, figures and tables, and English text. The author conceived the study, directed their use, and takes full responsibility for its content.

## Corrections
- 2026-12-31: Rewrote the text in plainer, shorter English. No measured value changed; the full details are in the Zenodo record.
