---
id: noy-j1252-2500-berenices-strand
name: "Berenice's Strand (NOY J1252.8+2500), near the North Galactic Pole"
short_description: "A long thin filament of gas in Coma Berenices"
claim: "A faint [O III] filament about 1.5° long lies near the North Galactic Pole (b = +88°) and is in none of the catalogs I checked. DESI spectra and an NSNS image show it independently, and its velocity of -8 ± 2 km/s puts it inside the Milky Way."
claim_type: new discovery
status: candidate
kind: emission-nebula
uat:
  - Emission nebulae
  - Interstellar medium
  - Interstellar filaments
moving: false
discoverer: "Yuki Noguchi (@longlongsakana)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/noy-j1252-2500-berenices-strand/cutout.webp"
  cutout_label: "DESI DR1 [O III] map, 6' FWHM resolution, 160' wide (N up, E left; gray: unobserved or masked areas)"
  crosshair: false
  fov_arcsec: 9600
coords:
  ra_deg: 193.2125
  dec_deg: 25.0
identifiers:
  - NOY J1252.8+2500
  - Berenice's Strand
summary_rows:
  - label: "[O III] 5007"
    value: "0.191 ± 0.009 R"
    dim: "DESI, filament minus comparison region; statistical error; scatter at random positions 0.03 R"
  - label: "[O III] 4959"
    value: "0.071 ± 0.007 R"
    dim: "DESI, filament minus comparison region; statistical error"
  - label: "Barycentric velocity"
    value: "-8.0 ± 1.8 km s⁻¹"
  - label: "Outline"
    value: "95' long, 0.54 deg²"
    dim: "from the NSNS image alone; position angle 140° (east of north)"
  - label: "Null test"
    value: "largest absolute value 0.06 R"
    dim: "same outline at 267 overlapping random field positions; about 10–15 independent"
  - label: "[O III] 5007 / Hβ"
    value: "greater than about 3 (2σ)"
viewer_data:
  plot:
    made_from: {"file": "findings/code/noy-j1252-2500-berenices-strand/chart.csv", "x": "velocity", "y": ["oiii5007", "oiii4959"], "line": ["hbeta"], "err": "oiii5007_err"}
    mode: "scatter"
    x_label: "Barycentric velocity (km/s)"
    y_label: "Surface brightness (R per Å)"
    series:
      - label: "[O III] 5007"
        style: points
        points:
          [[-684.8, 0.0062, 0.004], [-636.9, -0.0017, 0.004], [-589, -0.0006, 0.004], [-541.1, 0.0057, 0.004], [-493.2, 0.0022, 0.004], [-445.4, -0.0034, 0.004], [-397.5, -0.0064, 0.004], [-349.6, 0.0044, 0.004],
           [-301.7, -0.0015, 0.004], [-253.8, 0.0043, 0.004], [-205.9, 0.0062, 0.004], [-158, -0.0024, 0.004], [-110.1, -0.0027, 0.004], [-62.3, 0.0383, 0.004], [-14.4, 0.1184, 0.0041], [33.5, 0.0629, 0.004],
           [81.4, 0.0081, 0.004], [129.3, -0.0045, 0.004], [177.2, 0.0037, 0.004], [225.1, 0.0039, 0.004], [273, 0.0071, 0.0039], [320.8, 0.0003, 0.0039], [368.7, 0.0008, 0.0039], [416.6, -0.0051, 0.0039],
           [464.5, 0.0007, 0.0039], [512.4, 0.0056, 0.004], [560.3, -0.0072, 0.0039], [608.2, -0.0044, 0.0039], [656.1, -0.0008, 0.0039]]
      - label: "[O III] 4959"
        style: points
        points:
          [[-694.7, 0.0039], [-646.4, -0.001], [-598, -0.005], [-549.7, 0.0027], [-501.3, -0.0025], [-453, 0.0011], [-404.6, -0.0036], [-356.3, -0.0008],
           [-307.9, 0.0001], [-259.6, -0.0001], [-211.2, 0.0016], [-162.9, 0.0007], [-114.5, -0.0017], [-66.2, 0.0215], [-17.8, 0.0393], [30.5, 0.0251],
           [78.9, 0.0067], [127.2, 0.0082], [175.6, 0.0053], [223.9, -0.0085], [272.3, 0.0046], [320.6, 0.0076], [369, 0.0067], [417.3, 0.0016],
           [465.7, 0.0057], [514, 0.0045], [562.4, 0.0005], [610.7, -0.0026], [659.1, 0.0114]]
      - label: "Hβ"
        style: line
        points:
          [[-658.6, 0.0038], [-609.3, 0.0054], [-560, -0.0046], [-510.7, 0.0034], [-461.3, -0.0088], [-412, 0.0034], [-362.7, -0.0032], [-313.4, 0.0003],
           [-264.1, -0.0034], [-214.7, 0.0017], [-165.4, -0.0026], [-116.1, -0.0018], [-66.8, -0.0009], [-17.4, 0.004], [31.9, 0.0094], [81.2, -0.0038],
           [130.5, 0.0058], [179.8, 0], [229.2, 0.0037], [278.5, 0.0033], [327.8, 0.0026], [377.1, 0.003], [426.4, 0.0079], [475.8, 0.0057],
           [525.1, -0.0007], [574.4, -0.0051], [623.7, -0.0027], [673.1, 0.0086]]
reproduce:
  command: "python n1254.py fetch && python n1254.py measure && python n1254.py figure"
  files:
    - path: findings/code/noy-j1252-2500-berenices-strand/chart.csv
      label: The numbers in the chart
  repo: "https://doi.org/10.5281/zenodo.25782577"
  data_inputs: "DESI spectra from the public DESI bucket on Amazon S3 and the three NSNS images (4 MB) from hips2fits, a service of CDS"
credit:
  observed_by: "DESI Collaboration; Northern Sky Narrowband Survey (Stefan Ziegenbalg)"
  measured_by: "Yuki Noguchi, using AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon)"
  found_by: "Yuki Noguchi (@longlongsakana), using AI tools"
data:
  survey: "DESI; NSNS"
  release: "DESI DR1; NSNS DR0.2"
  usage_rules: "DESI DR1: CC BY 4.0. NSNS DR0.2 (Stefan Ziegenbalg): CC BY-NC-SA 4.0; values measured from the NSNS image, not the image itself."
known_check:
  date: "2026-12-30"
  sources: [SIMBAD (2026 October copy), HASH (VizieR V/163), planetarynebulae.net, NSNS list of uncataloged objects, Skydex (2026-12-31), Zenodo (2026-12-31), arXiv (2026-12-31), alphaXiv (2026-12-31)]
  result: "No matching nebula appears in SIMBAD (2026 October copy), HASH (2026 August copy; Parker et al. 2016), the planetary nebula registry, or the NSNS list of uncataloged objects."
reported_to: "Zenodo, 2026-12-30, doi:10.5281/zenodo.25782577"
---

## Plain-language summary
In the constellation Coma Berenices, far from the band of the Milky Way, there is a long, very faint strand of gas that glows in the light of oxygen. It is about three times as long as the full Moon is wide, and it lies inside our galaxy, but what made it is not known.

## Introduction
In the last few years, amateur astronomers have found large oxygen glows that hardly show in hydrogen light, including a 1.5° arc beside the Andromeda Galaxy ([Drechsler et al. 2023](https://doi.org/10.3847/2515-5172/acaf7e)). This filament is about as long as that arc. Coma Berenices means "Berenice's Hair", so I nicknamed it "Berenice's Strand".

## Methods
I drew the outline of the filament from the oxygen image of the Northern Sky Narrowband Survey (NSNS) alone. I then averaged thousands of public DESI spectra inside that outline and compared them with the sky around it. To see what chance can do, I moved the same outline to 267 random places in the same field. Brightness on this page is in rayleighs (R), a unit for faint glows.

## Results
DESI shows both oxygen lines (5007 and 4959 Å) along the filament, and the stronger one is about three times as bright as at any of the random places. The two lines give a velocity of -8.0 ± 1.8 km/s. The galaxy NGC 4725, near one end of the filament, recedes at about 1200 km/s, so the gas is not part of it and belongs to the Milky Way. Hydrogen light is not detected.

## Discussion
What made the filament is open. It has the same velocity as the planetary nebula LoTr 5, 1.1° away, but so does ordinary gas that travels with the Sun's neighborhood, so the match proves nothing. One puzzle is its width: 29' in the NSNS image but only 19' in DESI, for a reason I have not found; a deeper oxygen image would help. About 15% of the area has no DESI spectra and is seen in the image alone.

## Paper, data, code, and AI disclosure
Paper (preprint): [doi:10.5281/zenodo.25827422](https://doi.org/10.5281/zenodo.25827422)

Data and code: [doi:10.5281/zenodo.25782577](https://doi.org/10.5281/zenodo.25782577)

AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon) were used for data search, analysis, code, figures and tables, and English text. The author conceived the study, directed their use, and takes full responsibility for its content.

## Corrections
- 2026-12-31: Rewrote the text in plainer, shorter English. No measured value changed; the full details are in the Zenodo record.
- 2026-12-31: Added a link to the paper.
