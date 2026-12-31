---
id: noy-j0811-1435-paper-lantern
name: "The Paper Lantern (NOY J0811.9+1435), around SDSS J081157.13+143533.0 in Cancer"
short_description: "A round oxygen glow centered on a white dwarf in Cancer"
claim: "A round [O III] glow is centered on the white dwarf SDSS J081157.13+143533.0 to within about 1'. The simplest reading is that the star lights up part of a long filament of gas that was already there, but this is not proven."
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
    dim: "6.4 times the scatter at random places; 0.20 R (4.3 times) after removing the stray light of the bright star HIP 40058 (the uncertainty of that correction is not included)"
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
In the constellation Cancer, a round, faint glow of oxygen gas surrounds a white dwarf, the core left behind by a dead star. The simplest explanation is that the star lights up part of a long strand of gas that was already there, but this has not been shown.

## Introduction
Hot white dwarfs can light up ordinary gas around them, and the result is easy to mistake for a nebula that the star threw off ([Frew & Parker 2010](https://doi.org/10.1071/AS09040)). On the maps, this glow has the star inside it like a flame and hangs from the end of a long strand of hydrogen gas, like a paper lantern on a cord, which gave it its nickname.

## Methods
I found the glow in public DESI spectra, then compared the light within 12' of the star with a ring 30' to 60' away. I repeated the measurement at 600 random places and checked the glow in an oxygen image from the Northern Sky Narrowband Survey (NSNS). Brightness on this page is in rayleighs (R), a unit for faint glows.

## Results
Oxygen light is brightest at the star and gone beyond about 16'; within 12' it is nearly three times as bright as at any of the random places. Hydrogen, nitrogen, and sulfur light do the opposite: they are fainter at the star than around it, and belong to the strand, which runs more than 60' to the north. The NSNS image shows the oxygen glow too, even after I removed the stray light of a bright star nearby.

## Discussion
Only the position of the oxygen glow ties it to the star, and I searched thousands of places, so some chance matches are to be expected. The star would have to be hotter than about 53,000 K to light the gas, and its temperature is unknown, so measuring it is the next test. Nothing here shows that the star threw off the gas, so I do not call it a planetary nebula. Three other glows measured the same way did not pass all my tests; their numbers are in the Zenodo record.

## Data, code, and AI disclosure
https://doi.org/10.5281/zenodo.25818252

AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon) were used for data search, analysis, code, figures and tables, and English text. The author conceived the study, directed their use, and takes full responsibility for its content.

## Corrections
- 2026-12-31: Rewrote the text in plainer, shorter English. No measured value changed; the full details are in the Zenodo record.
