---
id: noy-j0645-5711-u-chans-ears
name: "U-chan's Ears (NOY J0645.2+5711), beside 13 Lyn"
short_description: "Two thin, faint streaks of glowing gas beside the bright star 13 Lyn"
claim: "Two thin, faint streaks of ionized gas, each 10' to 16' long, run side by side next to the giant star 13 Lyn. Two independent Hα images show both, and DESI spectra confirm part of the northern one. The gas does not move with the star."
claim_type: new discovery
status: candidate
kind: emission-nebula
uat:
  - Emission nebulae
  - Interstellar filaments
  - Warm ionized medium
moving: false
discoverer: "Yuki Noguchi (@longlongsakana)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/noy-j0645-5711-u-chans-ears/cutout.webp"
  cutout_label: "[N II] 6583 in DESI fibers (larger and brighter: stronger), 44' wide (N up, E left; cross: 13 Lyn)"
  crosshair: [0.205, 0.489]
  fov_arcsec: 2640
coords:
  ra_deg: 101.3083
  dec_deg: 57.1969
identifiers:
  - NOY J0645.2+5711
  - U-chan's Ears
  - 13 Lyn
  - HD 48432
summary_rows:
  - label: "Width (FWHM)"
    value: "0.9' / 1.7' (northern), 0.9' / 1.3' (southern)"
    dim: "MDW / NSNS"
  - label: "Extent"
    value: "4'–20' west of 13 Lyn"
    dim: "NSNS, both streaks; MDW: 4'–16' (northern streak), 8'–18' (southern streak)"
  - label: "[N II] 6583"
    value: "3.56 ± 0.20 R on the streaks"
    dim: "1.27 ± 0.08 R in the comparison region; DESI, statistical"
  - label: "[N II] 6583 / Hα"
    value: "2.46 ± 0.63"
    dim: "on the streaks; fiber scatter"
  - label: "Null test"
    value: "largest absolute value 0.67 R"
    dim: "same pattern at 1000 random positions; about 120 independent"
  - label: "Barycentric velocity"
    value: "+0.2 ± 1.9 km s⁻¹"
    dim: "13 Lyn: +18.4 ± 0.1 km s⁻¹"
viewer_data:
  plot:
    made_from: {"file": "findings/code/noy-j0645-5711-u-chans-ears/chart.csv", "x": "distance", "y": ["fibers"], "line": ["nsns", "mdw"], "err": "fibers_err"}
    mode: "scatter"
    x_label: "Distance from the axis of the northern streak (arcmin, north positive)"
    y_label: "Surface brightness above comparison region (R)"
    series:
      - label: "[N II], DESI fibers"
        style: points
        points:
          [[-2.051, 0.364, 0.521], [-1.964, -0.642, 0.49], [-1.814, -0.192, 0.535], [-1.769, -0.33, 0.5], [-1.239, -0.246, 0.69], [-0.421, 5.467, 0.573], [-0.362, 3.139, 0.559], [-0.183, 4.958, 0.585],
           [0.573, 0.798, 0.499], [0.982, 0.296, 0.481], [1.534, -0.034, 0.492], [1.536, -0.638, 0.475], [1.816, -0.082, 0.498], [1.879, -1.25, 0.512], [2.339, -0.075, 0.517], [2.404, 0.087, 0.501],
           [2.924, -0.904, 0.483]]
      - label: "NSNS image"
        style: line
        points:
          [[-3, 1.587], [-2.8, 1.561], [-2.7, 1.649], [-2.6, 1.674], [-2.5, 1.646], [-2.4, 1.516], [-2.3, 1.329], [-2.2, 1.087],
           [-2.1, 0.801], [-2, 0.5], [-1.9, 0.223], [-1.8, 0.013], [-1.7, -0.095], [-1.6, -0.09], [-1.5, 0.016], [-1.4, 0.207],
           [-1.3, 0.466], [-1.2, 0.777], [-1.1, 1.038], [-1, 1.363], [-0.9, 1.654], [-0.8, 1.919], [-0.7, 2.211], [-0.6, 2.481],
           [-0.5, 2.709], [-0.4, 2.87], [-0.3, 2.986], [-0.2, 2.99], [-0.1, 2.933], [0, 3.019], [0.1, 2.899], [0.2, 2.707],
           [0.3, 2.478], [0.4, 2.228], [0.5, 1.985], [0.6, 1.773], [0.8, 1.4], [0.9, 1.179], [1, 0.91], [1.1, 0.612],
           [1.2, 0.323], [1.3, 0.078], [1.4, -0.105], [1.5, -0.225], [1.6, -0.295], [1.7, -0.327], [1.8, -0.33], [2, -0.309],
           [2.2, -0.3], [2.3, -0.29], [2.4, -0.268], [2.5, -0.234], [2.6, -0.19], [2.7, -0.142], [2.8, -0.092], [3, 0.016]]
      - label: "MDW image"
        style: line
        points:
          [[-3, 1.183], [-2.9, 1.107], [-2.8, 1.058], [-2.7, 1.118], [-2.6, 1.188], [-2.5, 1.242], [-2.4, 1.212], [-2.3, 1.141],
           [-2.2, 1.044], [-2.1, 0.944], [-2, 0.855], [-1.9, 0.773], [-1.8, 0.682], [-1.6, 0.472], [-1.5, 0.391], [-1.4, 0.36],
           [-1.3, 0.375], [-1.2, 0.446], [-1.1, 0.484], [-1, 0.69], [-0.9, 0.876], [-0.8, 1.052], [-0.7, 1.279], [-0.6, 1.447],
           [-0.5, 1.57], [-0.4, 1.676], [-0.3, 1.839], [-0.2, 1.931], [-0.1, 1.941], [0, 1.976], [0.1, 1.794], [0.2, 1.49],
           [0.3, 1.173], [0.4, 0.893], [0.5, 0.686], [0.6, 0.574], [0.7, 0.547], [0.8, 0.565], [0.9, 0.58], [1, 0.561],
           [1.1, 0.505], [1.2, 0.415], [1.3, 0.302], [1.4, 0.182], [1.5, 0.07], [1.6, -0.03], [1.7, -0.114], [1.8, -0.178],
           [1.9, -0.216], [2, -0.22], [2.1, -0.187], [2.2, -0.134], [2.4, -0.02], [2.5, 0.019], [2.6, 0.087], [2.7, 0.125],
           [2.8, 0.087], [2.9, -0.037], [3, -0.254]]
reproduce:
  command: "python j0645.py fetch && python j0645.py measure && python j0645.py figure"
  files:
    - path: findings/code/noy-j0645-5711-u-chans-ears/chart.csv
      label: The numbers in the chart
  repo: "https://doi.org/10.5281/zenodo.25782568"
  data_inputs: "Amazon S3 (DESI), MDW, hips2fits (NSNS), the ESA Gaia archive, kurucz.harvard.edu"
credit:
  observed_by: "DESI Collaboration; MDW H-alpha Sky Survey; Northern Sky Narrowband Survey (Stefan Ziegenbalg); Gaia"
  measured_by: "Yuki Noguchi, using AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon)"
  found_by: "Yuki Noguchi (@longlongsakana), using AI tools"
data:
  survey: "DESI; MDW H-alpha Sky Survey; NSNS; Gaia"
  release: "DESI DR1; MDW DR1; NSNS DR0.2; Gaia DR4"
  usage_rules: "DESI DR1: CC BY 4.0. NSNS DR0.2 (Stefan Ziegenbalg): CC BY-NC-SA 4.0. MDW DR1: \"All commercial rights for the use of the data are reserved\". Values measured in the NSNS and MDW images, not the images themselves."
known_check:
  date: "2026-12-30"
  sources: [SIMBAD (2026 April copy), HASH (VizieR V/163), planetarynebulae.net, NSNS list of uncataloged objects, RNAAS, Skydex (2026-12-31), Zenodo (2026-12-31), arXiv (2026-12-31), alphaXiv (2026-12-31)]
  result: "The nearest cataloged planetary nebula is PuWe 1, 3.9° away. No earlier report was found in titles on arXiv (2026), in RNAAS (since 2023), on Zenodo, or on Skydex. Later SIMBAD entries, AstroBin, Cloudy Nights, and unpublished lists were not checked."
reported_to: "Zenodo, 2026-12-30, doi:10.5281/zenodo.25782568"
---

## Plain-language summary
Beside the bright star 13 Lyn, two thin, faint streaks of glowing gas run side by side like a pair of long ears. It is not known where the gas came from, how far away it is, or whether it has anything to do with the star.

## Introduction
Another thin streak of glowing gas was once put down to a passing star, but it proved to be part of a 30° arc, which [Bracco et al. (2020)](https://doi.org/10.1051/0004-6361/202037975) interpreted as a shock wave. These two start beside 13 Lyn and open slightly, like long ears on a head, so I named them after my plush rabbit, U-chan.

## Methods
I found the gas in public DESI spectra, then drew the two streaks from the MDW Hα image alone, so that the spectra could test them. I compared spectra taken on the streaks with spectra taken a few arcminutes away and repeated the comparison at 1000 random places. A second Hα image, from the Northern Sky Narrowband Survey (NSNS), comes from another telescope. Brightness on this page is in rayleighs (R), a unit for faint glows.

## Results
Both images show both streaks. In the spectra, nitrogen light on the streaks is nearly three times as bright as beside them, a larger jump than at any of the random places. Three spectra confirm part of the northern streak; the southern one rests on the images. A wider, fainter glow surrounds both. Along our line of sight the gas hardly moves (+0.2 ± 1.9 km/s), while 13 Lyn recedes at 18.4 km/s.

## Discussion
The gas is probably rich in nitrogen, like gas thrown off by old stars. A hot white dwarf 8' south of the southern streak could be the source: traced back 50,000 to 80,000 years, it passed near the center of the glow. But a random path would come just as close about one time in ten, so this is unproven. The gas could also be unrelated, or stirred up by 13 Lyn. Measuring how far away it is, from the absorption lines it leaves in the spectra of stars behind it, would help decide.

## Paper, data, code, and AI disclosure
Paper (preprint): [doi:10.5281/zenodo.25827435](https://doi.org/10.5281/zenodo.25827435)

Data and code: [doi:10.5281/zenodo.25782568](https://doi.org/10.5281/zenodo.25782568)

AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon) were used for data search, analysis, code, figures and tables, and English text. The author conceived the study, directed their use, and takes full responsibility for its content.

## Corrections
- 2026-12-31: Rewrote the text in plainer, shorter English. No measured value changed; the full details are in the Zenodo record.
- 2026-12-31: Added a link to the paper.
