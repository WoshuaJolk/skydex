---
id: noy-j1201-0345-u-chans-fluffy-tail
name: "U-chan's Fluffy Tail (NOY J1201.7-0345), around PG 1159-035"
short_description: "A faint glow around a very hot star in Virgo"
claim: "Using public Dark Energy Spectroscopic Instrument (DESI) Data Release 1 spectra, I measure faint [O III] and H-alpha emission, designated NOY J1201.7-0345 and nicknamed \"U-chan's Fluffy Tail\", within about 12 arcmin (2 pc) of the hot star PG 1159-035 (GW Vir) in Virgo; archival Keck Cosmic Web Imager spectra 9.3 arcmin northwest independently confirm only [O III], whereas H-alpha rests on DESI alone and is much less certain."
claim_type: new discovery
status: candidate
kind: emission-nebula
uat:
  - Interstellar medium
  - PG 1159 stars
  - Planetary nebulae
  - Emission nebulae
moving: false
discoverer: "Yuki Noguchi (@longlongsakana)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: "findings/assets/noy-j1201-0345-u-chans-fluffy-tail/cutout.webp"
  cutout_label: "DESI DR1 [O III] map, 8' FWHM resolution, 110' wide, centered on PG 1159-035 (N up, E left)"
  fov_arcsec: 6600
coords:
  ra_deg: 180.44153
  dec_deg: -3.76129
identifiers:
  - NOY J1201.7-0345
  - U-chan's Fluffy Tail
  - PG 1159-035
  - GW Vir
summary_rows:
  - label: "[O III], DESI"
    value: "0.139 ± 0.022 R"
    dim: "within 12' of the star, both lines combined on the λ5007 scale; largest value at the 600 random positions is 0.065 R"
  - label: "[O III] 5007, Keck"
    value: "0.22 ± 0.04 R"
    dim: "9.3' northwest of the star; 14.5σ with all eight sky exposures, 4–16σ across 239 versions of the reduction"
  - label: "Hα, DESI"
    value: "0.141 ± 0.037 R"
    dim: "not independently confirmed and rests on DESI alone"
  - label: "Barycentric velocity"
    value: "Keck +50 ± 8 km s⁻¹, DESI +52 ± 15 km s⁻¹"
    dim: "[O III]"
  - label: "Star"
    value: "+44 to +50 km s⁻¹"
    dim: "PG 1159-035, GW Vir; distance 592 ± 21 pc"
  - label: "Physical radius"
    value: "2.1 pc"
    dim: "an angular radius of 12' at 592 pc"
viewer_data:
  plot:
    made_from: {"file": "findings/code/noy-j1201-0345-u-chans-fluffy-tail/chart.csv", "x": "velocity", "y": ["keck", "desi"], "line": ["keck_fit"], "err": "keck_err"}
    mode: "scatter"
    x_label: "Barycentric velocity (km/s)"
    y_label: "Surface brightness (R per Å)"
    series:
      - label: "[O III] 5007, Keck"
        style: points
        points:
          [[-594.9, -0.0193, 0.0201], [-579.9, 0.0432, 0.0185], [-565, 0.0011, 0.0204], [-550, -0.0165, 0.0182], [-535.1, 0.0198, 0.0195], [-520.1, -0.0032, 0.0184], [-505.1, 0.0005, 0.02], [-490.2, 0.0153, 0.0182],
           [-475.2, -0.0219, 0.0198], [-460.2, -0.001, 0.0182], [-445.3, -0.0063, 0.0194], [-430.3, -0.0083, 0.018], [-415.3, -0.0046, 0.0192], [-400.4, 0.0081, 0.0182], [-385.4, -0.0007, 0.0193], [-370.4, 0.0175, 0.0184],
           [-355.5, 0.0359, 0.0197], [-340.5, 0.0293, 0.0191], [-325.5, -0.0423, 0.0191], [-310.6, -0.0157, 0.0194], [-295.6, -0.0233, 0.018], [-280.6, 0.0227, 0.0199], [-265.7, 0.0144, 0.0177], [-250.7, -0.0005, 0.0193],
           [-235.8, 0.0017, 0.0184], [-220.8, -0.0081, 0.02], [-205.8, -0.0186, 0.0185], [-190.9, -0.0259, 0.0203], [-175.9, 0.0038, 0.0185], [-160.9, -0.0264, 0.0203], [-146, -0.0304, 0.0184], [-131, -0.0624, 0.0193],
           [-116, -0.0209, 0.0184], [-101.1, -0.0189, 0.019], [-86.1, 0.0096, 0.0181], [-71.1, 0.003, 0.0192], [-56.2, 0.0221, 0.0185], [-41.2, 0.0405, 0.0191], [-26.2, 0.0326, 0.0194], [-11.3, 0.0198, 0.0188],
           [3.7, 0.0722, 0.0201], [18.7, 0.089, 0.0183], [33.6, 0.1205, 0.0204], [48.6, 0.1417, 0.0188], [63.5, 0.1194, 0.0205], [78.5, 0.1172, 0.0187], [93.5, 0.0485, 0.0206], [108.4, 0.0593, 0.0185],
           [123.4, 0.0052, 0.0202], [138.4, 0.0057, 0.0185], [153.3, 0.0511, 0.0196], [168.3, -0.0194, 0.019], [183.3, 0.0161, 0.0192], [198.2, -0.0029, 0.0191], [213.2, -0.0364, 0.019], [228.2, -0.0061, 0.019],
           [243.1, -0.01, 0.019], [258.1, 0.0331, 0.0192], [273.1, 0.0018, 0.0184], [288, -0.0174, 0.019], [303, 0.0036, 0.0176], [317.9, 0.002, 0.0194], [332.9, 0.0067, 0.0176], [347.9, -0.0336, 0.0196],
           [362.8, -0.0088, 0.0178], [377.8, -0.025, 0.0198], [392.8, 0.0059, 0.0176], [407.7, -0.0067, 0.0193], [422.7, 0.0019, 0.0178], [437.7, -0.0073, 0.0189], [452.6, 0.0092, 0.0183], [467.6, 0.028, 0.0189],
           [482.6, -0.0089, 0.0192], [497.5, -0.02, 0.019], [512.5, -0.0244, 0.0193], [527.5, -0.0166, 0.0191], [542.4, -0.0314, 0.0194], [557.4, 0.0143, 0.0186], [572.4, -0.0001, 0.0188], [587.3, 0.0276, 0.0188]]
      - label: "[O III] 5007, DESI"
        style: points
        points:
          [[-589, 0.0106], [-541.1, 0.0097], [-493.2, 0.014], [-445.4, -0.0135], [-397.5, 0.0097], [-349.6, -0.0078], [-301.7, -0.0092], [-253.8, 0.0082],
           [-205.9, 0.0043], [-158, -0.0092], [-110.1, 0.0036], [-62.3, 0.0262], [-14.4, 0.0169], [33.5, 0.0606], [81.4, 0.0555], [129.3, 0.0222],
           [177.2, -0.0016], [225.1, 0.0002], [273, 0.0067], [320.8, 0.003], [368.7, -0.008], [416.6, -0.0158], [464.5, 0.0185], [512.4, 0.0006],
           [560.3, 0.017]]
      - label: "Fit to the Keck spectrum"
        style: line
        points:
          [[-594.9, 0], [-131, 0], [-101.1, 0.0001], [-86.1, 0.0004], [-71.1, 0.0014], [-56.2, 0.0039], [-41.2, 0.0098], [-26.2, 0.0215],
           [-11.3, 0.0409], [3.7, 0.0677], [18.7, 0.0973], [33.6, 0.1217], [48.6, 0.1323], [63.5, 0.125], [78.5, 0.1027], [93.5, 0.0733],
           [108.4, 0.0455], [123.4, 0.0246], [138.4, 0.0115], [153.3, 0.0047], [168.3, 0.0017], [183.3, 0.0005], [198.2, 0.0001], [243.1, 0],
           [587.3, 0]]
reproduce:
  command: "python pg1159.py fetch && python pg1159.py measure && python pg1159.py figure"
  files:
    - path: findings/code/noy-j1201-0345-u-chans-fluffy-tail/chart.csv
      label: The numbers in the chart
  repo: "https://doi.org/10.5281/zenodo.25782573"
  data_inputs: "DESI DR1 (from Amazon S3); Keck Observatory Archive (https://koa.ipac.caltech.edu); NSNS DR0.2 (via hips2fits at CDS)"
credit:
  observed_by: "DESI Collaboration; Keck Observatory Archive (program U118, PI V. U)"
  measured_by: "Yuki Noguchi, using AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon)"
  found_by: "Yuki Noguchi (@longlongsakana), using AI tools"
data:
  survey: "DESI; Keck Cosmic Web Imager"
  release: "DESI DR1; Keck Observatory Archive"
  usage_rules: "DESI DR1: CC BY 4.0. Keck Observatory Archive: public data."
known_check:
  date: "2026-12-30"
  sources: [SIMBAD (2026 April copy), NED, HASH (VizieR V/163), planetarynebulae.net, NSNS list of uncataloged objects, Skydex (2026-12-31), Zenodo (2026-12-31), arXiv (2026-12-31), alphaXiv (2026-12-31)]
  result: "No matching nebula appears in SIMBAD (copy of 2026 April; nearest beyond 1.5°), NED (none), HASH (VizieR V/163; nearest at 5.5°; PG 1159-035 is listed as a white dwarf), planetarynebulae.net (2026 December 23; nearest at 9.5°), or the NSNS list of uncataloged objects (https://www.simg.de/catalog/; nearest at 40°)."
reported_to: "Zenodo, 2026-12-30, doi:10.5281/zenodo.25782573"
---

## Plain-language summary
PG 1159-035 is a very hot star in the constellation Virgo, and there is a faint glow of oxygen gas around it that earlier searches did not find. It is not known whether the star threw off this gas, lights up gas that was already there, or only happens to lie in the same direction.

## Introduction
PG 1159-035 (GW Vir) is the prototype hydrogen-deficient PG 1159 star, at 140,000 K and 592 ± 21 pc (Oliveira da Rosa et al. 2022). Although some PG 1159 stars have planetary nebulae, three earlier searches around it found none (Méndez et al. 1988; Tweedy & Kwitter 1994; Frew 2008). I report NOY J1201.7-0345, faint, round, diffuse [O III] and Hα emission around it, which I nickname "U-chan's Fluffy Tail" after my plush rabbit's round, fluffy tail.

## Methods
I analyzed all 22 Dark Energy Spectroscopic Instrument (DESI) Data Release 1 tiles centered within 2.6° of the star (DESI Collaboration et al. 2026); nine have ≥ 10 usable fibers within 12'. Found by testing 1429 hot white dwarfs and subdwarfs, this emission requires independent confirmation. Because DESI models the sky per focal-plane petal (Guy et al. 2023), I subtracted a 20'–60' ring from the 12' circle per petal, choosing 12' after seeing [O III]. For confirmation, I used an archival 660 s Keck Cosmic Web Imager (KCWI; Morrissey et al. 2018) blank-sky exposure 9.3' northwest (program U118, PI V. U), sky-subtracted with four other blank fields.

## Results
Within 12', combined [O III] scaled to λ5007 is 0.139 ± 0.022 rayleigh (R), positive in all nine tiles; no random position exceeds 0.07 R. Hα is 0.141 ± 0.037 R. Some random positions are as bright in Hα, but have bright [N II] and [S II], undetected here at +50 km s⁻¹; Hα lies 0.11 ± 0.04 R above their prediction, exceeding all random positions. However, Hα tracks Earth's motion (+48 ± 8 km s⁻¹ in December–February, +28 ± 9 km s⁻¹ in March), so residual night-sky emission cannot be excluded; fitting geocoronal Hα jointly leaves 0.11 ± 0.04 R at +50 km s⁻¹. KCWI confirms only [O III]: λ5007 at 0.22 ± 0.04 R (calibration included; 14.5σ with all eight sky exposures, 4–16σ and 0.16–0.27 R for other choices) and λ4959 at 4.6σ. The [O III] velocity is +50 ± 8 (KCWI) and +52 ± 15 km s⁻¹ (DESI); DESI Hα is +39 ± 10 km s⁻¹.

## Discussion
Velocity does not tie the gas to the star: The ordinary ionized gas south of the star has nearly the same radial velocity (+47 ± 8 km s⁻¹ in Hα) as the emission around PG 1159-035 and as the star itself. The nature of NOY J1201.7-0345 remains uncertain; velocity alone cannot link it to the star given the similar southern-gas velocity. Possibly centered on the star, with [O III] as strong as Hα, it is a candidate planetary nebula. Against this (Frew & Parker 2010), Hα is 9 times below the empirical lower planetary-nebula surface-brightness limit, its radius is 2.1 pc (most are < 1.5 pc), and its uniform-sphere electron density is 0.4 cm⁻³ (typically > 1 cm⁻³). Alternatively, it may be star-ionized interstellar gas, as around other hot white dwarfs (Frew & Parker 2010); the star emits more than 100 times the ionizing photons needed.

## Data, code, and AI disclosure
https://doi.org/10.5281/zenodo.25782573

AI tools (Claude Opus 5.6, GPT-6.3 Astra, and Gemini 4 Neon) were used for data search, analysis, code, figures and tables, and English text. The author conceived the study, directed their use, and takes full responsibility for its content.
