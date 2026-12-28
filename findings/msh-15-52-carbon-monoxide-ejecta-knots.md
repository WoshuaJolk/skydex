---
id: msh-15-52-carbon-monoxide-ejecta-knots
name: "Carbon monoxide knots in the supernova remnant MSH 15-52"
short_description: "Hot carbon monoxide found in the debris of a star that exploded about 1,700 years ago"
claim: "Candidate detection of molecules in the debris of the supernova remnant MSH 15-52 (RCW 89, around the pulsar B1509-58). SPHEREx spectra of six compact knots show the two humps of carbon monoxide at about 600 to 2,000 K; three other knots show a sharp line at 4.49 to 4.50 microns. Follow-up with Spitzer (2004, 2012) and Chandra (2004 to 2018): seven of the nine knots coincide with X-ray knots rich in neon and magnesium, and they move away from the pulsar at about 0.2 arcsec a year. Where both are seen, the sharp line shares the speed of the carbon monoxide if it is magnesium, [Mg IV], and not if it is argon."
claim_type: new discovery
status: candidate
kind: supernova-remnant-molecules
uat:
  - Supernova remnants
  - Ejecta
  - Astrochemistry
  - Core-collapse supernovae
  - Molecular spectroscopy
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"

viewer: data-plot

# Knot 1
coords:
  ra_deg: 228.50638
  dec_deg: -58.98533
  epoch_mjd: 61000.0

identifiers:
  - "MSH 15-52"
  - "SNR G320.4-1.2"
  - "RCW 89"
  - "PSR B1509-58 (the pulsar in the remnant)"

images:
  cutouts:
    - src: "findings/assets/msh-15-52-carbon-monoxide-ejecta-knots/knots-2004.webp"
      label: "2004: Spitzer 4.5 microns, stars removed (top); Chandra X-rays (bottom)"
    - src: "findings/assets/msh-15-52-carbon-monoxide-ejecta-knots/knots-2012-2018.webp"
      label: "2012 Spitzer (top) and 2018 Chandra (bottom): the knots have moved north"
  crosshair: false
  fov_arcsec: 78
  survey: auto
  blink_surveys: []
  scale_label: "each square 18 arcsec wide; north up, east left"
  figure: "findings/assets/msh-15-52-carbon-monoxide-ejecta-knots/followup-figure.webp"
  figure_caption: "Top: infrared and X-ray knots; speed of the sharp line against carbon monoxide. Bottom: motion of three knots"

summary_rows:
  - label: carbon monoxide
    value: "6 knots, about 600 to 2,000 K"
    dim: "SPHEREx; in every knot far better than nine separate lines (BIC 57 to 139 worse even with free speeds); clearly better than any two humps in knots 4, 5 and 6"
  - label: X-ray counterparts
    value: "7 of 9 knots within 4 arcsec"
    dim: "Chandra; 0.6 expected by chance, none of 1,000 shifted patterns reaches 7"
  - label: motion
    value: "0.20 +- 0.05 arcsec a year away from the pulsar"
    dim: "Spitzer 2004 to 2012, five knots; about 5,000 km/s at 5.2 kpc; X-ray knots: 0.12 to 0.21"
  - label: sharp line, probably magnesium
    value: "3 knots, line at 4.4885 to 4.5009 microns"
    dim: "as [Mg IV] it is within 640 km/s of the carbon monoxide in knots 4, 5 and 6; as [Ar VI] 2,900 to 3,500 km/s off"
  - label: other remnants
    value: "no such knots in 37 others"
    dim: "50 checked in total, 12 too bright or crowded to tell; Cassiopeia A shows the pattern; 20 empty fields show nothing"
  - label: distance and age
    value: "about 17,000 light years (5.2 kpc); about 1,700 years"
    dim: "from the literature (Gaensler et al. 1999; Seward et al. 1983)"

viewer_data:
  export_pill: "SPHEREx spectra of the knots"
  plot:
    mode: timeseries
    x_label: "Wavelength (microns)"
    y_label: "Flux density (millijansky)"
    legend_pos: top-left
    series:
      - label: "MSH 15-52, knot 3"
        style: line
        color: "#ea580c"
        points:
          - [3.768, 0.06]
          - [3.833, 0.20]
          - [3.867, 0.25]
          - [3.901, 0.11]
          - [3.935, 0.48]
          - [3.970, 0.02]
          - [4.005, 0.11]
          - [4.040, -0.01]
          - [4.076, 1.03]
          - [4.112, 0.22]
          - [4.148, 0.14]
          - [4.184, 0.17]
          - [4.220, 0.16]
          - [4.257, 0.29]
          - [4.294, 0.44]
          - [4.331, 1.72]
          - [4.368, 1.74]
          - [4.405, 2.41]
          - [4.435, 2.43]
          - [4.467, 3.67]
          - [4.500, 4.10]
          - [4.533, 6.52]
          - [4.566, 6.39]
          - [4.600, 5.93]
          - [4.635, 5.52]
          - [4.669, 3.80]
          - [4.704, 2.22]
          - [4.739, 2.12]
          - [4.773, 2.55]
          - [4.808, 3.32]
          - [4.843, 4.21]
          - [4.879, 4.56]
          - [4.915, 4.19]
          - [4.951, 3.04]
          - [4.988, 3.17]
      - label: "MSH 15-52, knot 1"
        style: line
        color: "#2563eb"
        points:
          - [3.768, -0.13]
          - [3.833, 0.06]
          - [3.867, 0.18]
          - [3.901, -0.28]
          - [3.935, 0.06]
          - [3.970, 0.05]
          - [4.005, -0.24]
          - [4.040, -0.28]
          - [4.076, -0.17]
          - [4.112, 0.08]
          - [4.148, 0.03]
          - [4.184, 0.12]
          - [4.220, -0.06]
          - [4.257, -0.14]
          - [4.294, 0.08]
          - [4.331, 0.49]
          - [4.368, 0.29]
          - [4.405, 1.13]
          - [4.435, 0.80]
          - [4.467, 1.84]
          - [4.500, 2.61]
          - [4.533, 2.78]
          - [4.566, 3.80]
          - [4.600, 3.54]
          - [4.635, 2.57]
          - [4.669, 1.34]
          - [4.704, 1.68]
          - [4.739, 2.46]
          - [4.773, 2.89]
          - [4.808, 2.37]
          - [4.843, 2.37]
          - [4.879, 1.85]
          - [4.915, 1.76]
          - [4.951, 1.65]
          - [4.988, 0.77]
      - label: "MSH 15-52, knot A"
        style: line
        color: "#059669"
        points:
          - [3.768, 0.30]
          - [3.833, 0.25]
          - [3.867, 0.29]
          - [3.901, 0.38]
          - [3.935, 0.65]
          - [3.970, 0.22]
          - [4.005, 0.31]
          - [4.040, 0.63]
          - [4.076, 0.46]
          - [4.112, 0.32]
          - [4.148, 0.38]
          - [4.184, 0.35]
          - [4.220, 0.20]
          - [4.257, 0.22]
          - [4.294, 0.65]
          - [4.331, 0.67]
          - [4.368, 0.96]
          - [4.405, 0.78]
          - [4.435, 1.31]
          - [4.467, 2.26]
          - [4.500, 7.61]
          - [4.533, 1.55]
          - [4.566, 1.40]
          - [4.600, 1.24]
          - [4.635, 0.83]
          - [4.669, 0.32]
          - [4.704, 0.79]
          - [4.739, 0.42]
          - [4.773, 0.49]
          - [4.808, 0.68]
          - [4.843, 0.72]
          - [4.879, 0.58]
          - [4.915, 0.78]
          - [4.951, 0.86]
          - [4.988, 0.49]
      - label: "Cassiopeia A, a knot, for comparison"
        style: line
        color: "#6b7280"
        points:
          - [3.768, -0.04]
          - [3.833, -0.08]
          - [3.867, -0.27]
          - [3.901, -0.00]
          - [3.935, -0.11]
          - [3.970, -0.10]
          - [4.005, -0.17]
          - [4.040, -0.11]
          - [4.076, -0.12]
          - [4.112, -0.13]
          - [4.148, -0.23]
          - [4.184, 0.05]
          - [4.220, -0.24]
          - [4.257, -0.17]
          - [4.294, -0.18]
          - [4.331, 0.19]
          - [4.368, 0.01]
          - [4.405, 0.16]
          - [4.435, 0.61]
          - [4.467, 0.52]
          - [4.500, 1.35]
          - [4.533, 2.54]
          - [4.566, 2.35]
          - [4.600, 2.70]
          - [4.635, 2.48]
          - [4.669, 0.91]
          - [4.704, 1.41]
          - [4.739, 2.15]
          - [4.773, 2.03]
          - [4.808, 2.04]
          - [4.843, 1.62]
          - [4.879, 1.25]
          - [4.915, 0.86]
          - [4.951, 0.44]
          - [4.988, 0.28]

reproduce:
  command: "python3 findings/code/msh-15-52-carbon-monoxide-ejecta-knots/fit_co.py"
  files:
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/fit_co.py
      label: "Fits the carbon monoxide model to every spectrum"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/knot_spectra.csv
      label: "SPHEREx spectra of the nine knots and of a knot in Cassiopeia A"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/single_exposures_near_4.49.csv
      label: "Single exposures around the line at 4.49 microns, with dates"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/other_remnants.csv
      label: "The same map test on 20 other young remnants"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/knots.csv
      label: "Places and fit results of the nine knots"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/plan.md
      label: "Follow-up plan, written before the new data were measured"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/knot_exposures.csv
      label: "All single SPHEREx exposures of the nine knots, 0.75 to 5 microns"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/co_band.py
      label: "Carbon monoxide with hot bands and optical depth against rival spectra"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/line_speed.py
      label: "Speed of the sharp line against the speed of the carbon monoxide"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/partner_lines.py
      label: "Search for partner lines of magnesium and argon"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/images.py
      label: "Spitzer and Chandra images: X-ray match and motion"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/knot_motions.csv
      label: "Infrared and X-ray motion of each knot"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/xray_lines.py
      label: "Chandra line fit"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/xray_speeds.csv
      label: "Chandra speeds and line ratios"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/more_fields.csv
      label: "Map test on 30 more remnants, the rest of MSH 15-52 and 20 empty fields"
  repo: null
  data_inputs: "SPHEREx spectral images, 2025 to 2026 (IRSA); unWISE time-resolved coadds, neo11 release, tile 2275m591 (NERSC); Spitzer GLIMPSE I and Deep GLIMPSE mosaics (IRSA); Chandra observations 5562, 9138, 19299, 19300, 20910, 20932, 20933 (HEASARC)"

credit:
  observed_by: "NASA SPHEREx team; NASA WISE and NEOWISE teams; Spitzer GLIMPSE teams; Chandra X-ray Observatory"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"

data:
  survey: "SPHEREx, WISE and NEOWISE, Spitzer, Chandra"
  release: "SPHEREx quick release; unWISE neo11 time-resolved coadds; GLIMPSE I v2.0; Deep GLIMPSE; Chandra archive"
  usage_rules: "All public data. This publication makes use of data products from the Spectro-Photometer for the History of the Universe, Epoch of Reionization and Ices Explorer (SPHEREx), which is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, and is funded by the National Aeronautics and Space Administration. This publication makes use of data products from the Wide-field Infrared Survey Explorer, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, and NEOWISE, a project of the Jet Propulsion Laboratory/California Institute of Technology, both funded by NASA."

known_check:
  date: "2026-12-25"
  sources:
    - "arXiv, web and OpenAlex full-text searches under the names MSH 15-52, RCW 89, G320.4-1.2, B1509-58 and IRAS 15099-5856, for carbon monoxide, molecules, Spitzer, Webb and SPHEREx: no report of molecules in the debris"
    - "109 papers that cite the main studies of this remnant or came up in those searches, checked by title, and the infrared ones opened: iron light from the shell (Seward et al. 1983; arXiv 2511.12891), far-infrared lines and dust near the pulsar (arXiv 2108.07461) and dust in IRAS 15099-5856 (arXiv 1101.4453, 2310.15733). None reports carbon monoxide or a line at 4.49 microns"
    - "X-ray and radio papers: Borkowski et al. 2020 (arXiv 2005.07721, moving X-ray knots), arXiv 2508.14476, 2509.04723 and 2610.11813"
    - "Telescope archives: no Webb observation at this place and no Webb programme named after it in cycles 1 to 5. Spitzer covered RCW 89 only in its surveys of the Milky Way. ESO lists no infrared observation of it"
    - "Skydex and Star Hunter: no entry on this remnant"
    - "2026-12-27: Reach et al. 2006 (Spitzer survey of remnants, astro-ph/0510630) stops at 1 degree from the plane and leaves this one out; Borkowski et al. 2020 and arXiv 2511.12891 do not mention knots at 4.5 microns. ALMA has no data on the knots"
    - "Not checked: ADS full text, SIMBAD (out of service on this date), and work that is not published yet"
  result: "Not found in these sources on this date."

reported_to: "not yet"
---

## Plain-language summary
When a massive star explodes, its debris flies out at thousands of kilometres a second. In the debris of one such star, around a pulsar about 17,000 light years away, we found small clouds of hot carbon monoxide, a simple molecule. Older Spitzer and Chandra pictures now show that these clouds sit in the X-ray debris of the explosion and are still flying away from the pulsar.

## Introduction
Molecules are the first step from exploded gas to dust. Carbon monoxide is known in the debris of Cassiopeia A, about 350 years old (Rho et al. 2009, 2012, 2024). MSH 15-52 is about 1,700 years old, and its northern part, RCW 89, holds X-ray knots rich in neon and magnesium (Borkowski et al. 2020, arXiv 2005.07721). The first version of this entry (25 December 2026) left three questions open: are the knots debris, do they move, and is the sharp line at 4.49 microns magnesium or argon? This version adds archive data on all three. The tests and their pass marks were written down first (plan.md).

## Methods
SPHEREx: every single exposure of the nine knots, with the stars around them fitted at the same time. Carbon monoxide was modelled with its hot bands and with optical depth, and compared with nine separate lines and with two humps of any place and width. Spitzer: 4.5 micron images of March 2004 and May 2012, with the stars removed by means of the 3.6 micron images. Chandra: observations of 2004, 2008 and 2017 to 2018.

## Results
| Knot | RA, Dec (degrees) | CO speed (km/s) | Sharp line as [Mg IV] / [Ar VI] (km/s) | Distance to X-ray knot (arcsec) | Outward motion, infrared / X-ray (arcsec a year) |
|---|---|---|---|---|---|
| 1 | 228.5064, -58.9853 | +375 |  | none | 0.19 / - |
| 2 | 228.4711, -59.0255 | +3600 |  | 4.4 | 0.33 / 0.02 |
| 3 | 228.4578, -59.0255 | +2250 |  | 1.5 | 0.20 / 0.14 |
| 4 | 228.4114, -59.0442 | +3400 | +2700 / -100 | 3.0 | 0.18 / 0.18 |
| 5 | 228.3223, -59.0258 | +1400 | +1300 / -1600 | 2.7 | 0.27 / 0.20 |
| 6 | 228.3100, -59.0287 | +900 | +700 / -2100 | 1.0 | 0.19 / 0.06 |
| A | 228.4477, -58.9965 |  | +100 / -2700 | 3.5 | 0.02 / 0.04 |
| B | 228.4218, -59.0125 |  | +1000 / -1800 | 1.2 | 0.08 / 0.10 |
| C | 228.3968, -59.0255 |  | +700 / -2200 | 2.3 | 0.11 / -0.01 |

**The knots are supernova debris: passed.** Seven of nine have an X-ray knot within 4 arcsec. Shifted patterns give 0.6 on average, and none of 1,000 gives seven. The X-ray spectra of knots 3, 4, 5, A, B and C are ruled by neon and magnesium.

**They move: half passed.** The five knots bright enough in 2004 moved away from the pulsar by 0.20 ± 0.05 arcsec a year on average, like the X-ray knots (0.12 to 0.21), while stars stay put within 0.02. The plan also asked for no sideways motion. We find 0.09 ± 0.03 clockwise, mostly from knot 3, which changed shape and faded, so that part failed. The error comes from the scatter between knots; flickering shapes can still imitate part of a single knot's motion.

**Carbon monoxide: passed in three of six knots.** Nine separate lines fail in all six, even if each has its own speed (BIC worse by 57 to 139). In knots 4, 5 and 6 carbon monoxide also beats two free humps (by 58 to 113). In knots 1, 2 and 3 two free humps do as well (+9, -5, -3), so there the shape alone does not prove the molecule. The glow needs at least 10^-11 to 10^-10 solar masses of hot gas; the true mass can be far larger, because the gas may be too thin to shine at full strength.

**Magnesium or argon? Undecided by our own rule, but magnesium is much more likely.**
- Partner lines: none passes 4 sigma. The best, [Al VI] on the magnesium side, has 3.3. [Ca IV] and [Ca V], expected with argon, are not seen.
- Spitzer in 2004: knot A has a 4.1 sigma signal at 8.0 microns and none at 5.8. By our rule that favours argon, though the knot lies on a patch of diffuse light. B and C show nothing certain.
- Chandra: in A, B and C the argon line has at most 3 per cent of the photons of the magnesium line (3 sigma). The gas moves at -100, +800 and +1,100 km/s, close to the magnesium reading. This scale is rough: for a neighbouring knot we get -5,300 where the published value is -3,100. Correcting for that would move A to C further from argon.
- Not in the plan: in knots 4, 5 and 6 we measured the carbon monoxide speed with 4.46 to 4.56 microns cut out. The sharp line agrees with it within 110 to 640 km/s as magnesium, and is off by 2,900 to 3,500 km/s as argon.

**Other remnants.** The map test on 30 more remnants, the rest of MSH 15-52 and 20 empty fields found no new knot. Places the rule flagged were bright stars or their halos, one single-exposure flash and one place at the threshold with nothing in its spectrum. The maps are deep enough for knot 1 in 24 of the 30. The rule is strict: in MSH 15-52 itself it finds only knot 1 again, so fainter or crowded knots elsewhere can be missed.

## Discussion
The knots are debris of the explosion, heated now as they run into denser gas, and 1,700 years after the explosion some still hold carbon monoxide. Temperatures and speeds are rough, because SPHEREx is coarse. The entry stays a candidate until the separate lines of the molecule are seen. A Webb spectrum would show them, and would settle the 4.49 micron line with [Mg V] at 5.61 and [Ar II] at 6.99 microns. If it showed a smooth hump, the carbon monoxide claim would be wrong.
