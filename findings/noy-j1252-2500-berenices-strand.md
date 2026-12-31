---
id: noy-j1252-2500-berenices-strand
name: "Berenice's Strand (NOY J1252.8+2500), near the North Galactic Pole"
short_description: "A long thin filament of gas in Coma Berenices"
claim: "I report the discovery of NOY J1252.8+2500 (nicknamed \"Berenice's Strand\"), an uncataloged faint [O III] filament at b = +88° (R.A. 12h52m51s, decl. +25°00', J2000), in two independent surveys: Dark Energy Spectroscopic Instrument (DESI) Data Release 1 spectra and the Northern Sky Narrowband Survey (NSNS) [O III] image. Its [O III] λ5007 surface brightness is 0.2–0.3 rayleigh (R; 0.19 R in DESI, 0.31 R in NSNS), positive in 21 of 22 DESI tiles of one field."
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
In the constellation Coma Berenices, far from the band of the Milky Way, there is a long, very faint strand of gas that glows in the light of oxygen. It is about three times as long as the full Moon is wide, and it lies inside our galaxy, but what made it is not known. The author also gives it the unofficial nickname "Berenice's Strand", from the constellation Coma Berenices ("Berenice's Hair"), because the filament looks like a single strand.

## Introduction
Amateur astronomers discovered degree-scale [O III]-bright, Hα-faint nebulae, notably a 1.5° arc projected near M31 (Drechsler et al. 2023), attributed to M31 halo gas (Fesen et al. 2023), a Milky Way filament (Lumbreras-Calle et al. 2025), or a shocked, evolved planetary nebula (Ogle et al. 2026). Another, the Silk Nebula (Wu et al. 2026), was studied with public data including Dark Energy Spectroscopic Instrument (DESI) spectra and the Northern Sky Narrowband Survey (NSNS) [O III] image (Wang 2026).

## Methods
I analyzed the NSNS DR0.2 [O III] image (Ziegenbalg 2025) and DESI DR1 spectra (DESI Collaboration et al. 2026) from all 22 tiles of one One-Percent Survey field, covering most of the filament, and three first-phase Survey Validation tiles, reaching the northwestern end. Using NSNS alone, I masked LoTr 5, NGC 4725, and NGC 4747, smoothed the image to 6' FWHM, subtracted the median, and defined the filament spectra by the connected area above half the peak (95' long). The comparison region lies 15'–60' outside. Placing the outline at 267 overlapping random off-filament positions (about 10–15 independent) yields 0.03 R scatter about zero (never exceeding 0.07 R), setting the uncertainty on 0.191 R.

## Results
It is about 1.5° long, about 19' wide in DESI and about 29' in NSNS (FWHM), with one end projected near the galaxy NGC 4725. Across the filament spectra, the mean surface brightness is 0.191 ± 0.009 rayleigh (R) in [O III] λ5007 (3775 spectra) and 0.071 ± 0.007 R in λ4959 (3571 spectra). Jointly fitting both [O III] lines gives -8.0 ± 1.8 km s⁻¹ (barycentric).

## Discussion
Its origin remains uncertain: the planetary nebula LoTr 5 (1.1° away) and gas stationary in the local standard of rest share this velocity, so kinematics cannot establish an association. Its [O III]/Hβ lower limit is compatible with the Silk Nebula's (> 11), matched by Wang (2026) with an edge-on incomplete radiative shock. Processed identically at the same fibers, NSNS gives 0.31 R (30% calibration uncertainty) and a broader profile (FWHM 29' versus 19'); thus DESI sky subtraction cannot explain the narrower width, whose cause is unknown. Across all 25 tiles combined, about 15% of the area inside the outline has no DESI spectra, lying between decl. +25°05' and +25°32' west of a line running from R.A. 12h51m30s (southern end) to 12h52m05s (northern end). That portion is seen in the NSNS image only.

## Data, code, and AI disclosure
https://doi.org/10.5281/zenodo.25782577

AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon) were used for data search, analysis, code, figures and tables, and English text. The author conceived the study, directed their use, and takes full responsibility for its content.
