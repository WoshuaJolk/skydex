---
id: gaia-dr4-active-dwarf-velocity-bias
name: Gaia DR4 velocities run too negative for magnetically active dwarf stars
short_description: "Two other surveys show Gaia's speeds for magnetically active small stars are off by about 0.6 to 0.9 km/s"
claim: "Gaia DR4 radial velocities of cool dwarfs with activityindex >= 0.05 are more negative than those of matched inactive dwarfs by 0.87 +/- 0.15 km/s against APOGEE DR17 (451 stars) and 0.72 +/- 0.14 km/s against GALAH DR4 (286 stars). A later test traces it to the calcium lines for stars below about 5000 K (gaia-dr4-active-star-offset-calcium-lines)."
claim_type: catalog audit
kind: catalog audit
uat:
- Radial velocity
- Stellar activity
- Stellar kinematics
- Runaway stars
moving: false
hunt: galactic-centre-cluster-hvs
discoverer: "@Kierkegaardist"
github:
- Kierkegaardist
discovered_date: '2027-01-02'
viewer: data-plot
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: Against APOGEE DR17
  value: "-0.87 km/s"
  dim: "±0.15, 451 active stars"
- label: Against GALAH DR4
  value: "-0.72 km/s"
  dim: "±0.14, 286 active stars"
- label: GALAH minus APOGEE, same active stars
  value: "-0.05 km/s"
  dim: "±0.07, 102 stars"
- label: Inactive stars against each other
  value: "+0.01 km/s"
  dim: "±0.07, control"
- label: Stars traced to young clusters
  value: "10 past, 13 future"
  dim: "no ejected star found"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-active-dwarf-velocity-bias/chart.csv", "x": "activity", "y": ["shift"], "err": "error", "by": "survey"}
    mode: "scatter"
    x_label: "Gaia activity index"
    y_label: "Velocity offset of active stars (km/s)"
    series:
      - label: "APOGEE"
        style: points
        points:
          [[0.0523, -0.29, 0.13], [0.0571, -0.54, 0.23], [0.0648, -0.79, 0.2], [0.0741, -1.64, 0.24], [0.0866, -2.34, 0.6]]
      - label: "GALAH"
        style: points
        points:
          [[0.0523, -0.57, 0.41], [0.0571, -0.87, 0.22], [0.0648, -0.54, 0.15], [0.0741, -1.47, 0.82]]
reproduce:
  command: python3 findings/code/gaia-dr4-active-dwarf-velocity-bias/reproduce.py
  files:
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/chart.csv
    label: The numbers in the chart
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/reproduce.py
    label: Recomputes every velocity number from the three tables (numpy, scipy)
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/apogee.csv
    label: Gaia and APOGEE velocities, 2,026 stars
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/galah.csv
    label: Gaia and GALAH velocities, 3,277 stars
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/halpha.csv
    label: Stars chosen by GALAH H-alpha
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/results.json
    label: All results
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/traceback.json
    label: Results of the cluster ejection search
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/preregistration_velocities.md
    label: Rules, predictions and deviations for the velocity test
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/preregistration_traceback.md
    label: Rules and deviations for the ejection search
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/freeze_hashes.txt
    label: File hashes at each freeze
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/trace.py
    label: Orbit tracer
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/search.py
    label: Cluster encounter search
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/clusters.py
    label: Cluster selection
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/analyse.py
    label: Shuffled-sky statistics
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/young.py
    label: Young-star flag
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/main_v4.py
    label: The single ejection-search run
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/rvtest.py
    label: Original velocity test
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/shift.py
    label: Original offset test (argument handling edited after the confirm run)
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/third.py
    label: Original GALAH test
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/halpha2.py
    label: Corrected H-alpha test
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/temperature.py
    label: Temperature check added in the correction (not pre-registered)
  - path: findings/code/gaia-dr4-active-dwarf-velocity-bias/temperature.csv
    label: Colours and reference temperatures for that check
  repo: null
  data_inputs: "Gaia DR4 gaia_source and ap_emission (ESA TAP), APOGEE DR17 apogeeStar (SkyServer), GALAH DR4 mainstartable (Data Central TAP), Hunt & Reffert 2024 clusters (J/A+A/686/A42)"
credit:
  observed_by: "ESA Gaia, SDSS-IV APOGEE-2, GALAH"
  measured_by: "Gaia DPAC, APOGEE and GALAH teams. Comparison by @Kierkegaardist with AI assistance."
  found_by: "@Kierkegaardist, with AI assistance from Claude (Anthropic)"
data:
  survey: Gaia, APOGEE, GALAH
  release: Gaia DR4, APOGEE DR17, GALAH DR4
  usage_rules: Public archive data and derived tables
known_check:
  date: '2027-01-02'
  sources:
  - Skydex llms.txt and all 23 entries of this hunt
  - arXiv searches on Gaia DR4 velocities, young and active stars
  - Gaia DR4 papers 2612.06191, 2612.02792, 2612.05093 and the ESA known-issues page
  - Kounkel et al. 2022, MNRAS 517, 1946 (arXiv 2209.14319)
  - Gagné et al. 2026 (arXiv 2602.15695), section IV.7.3
  - Gagné 2026, Zenodo 10.5281/zenodo.25456198 (published 20 December 2026)
  result: "Partly known. Gagné et al. 2026 reported a blueshift of up to about 1 km/s for K dwarfs in young associations in Gaia DR3, and suggested magnetic activity or gravitational redshift as possible reasons. Gagné (Zenodo, 20 December 2026) also measured the offset in DR4, in young groups, and tabulated it by the temperature of Gaia's template spectrum. No earlier test found against other surveys with matched inactive stars. Kounkel et al. reported large unexplained scatter, not an offset, in DR3 velocities of young stars. The DR4 velocity validation paper (Katz et al. 2026) was not public and could not be checked."
reported_to: "not yet"
---

## Plain-language summary
Gaia measures how fast stars move towards or away from us, but for small, magnetically active stars its numbers are slightly off. Two independent surveys agree with each other on these stars and disagree with Gaia, by about 0.6 to 0.9 km/s on average.

## Introduction
I searched for young stars thrown out of 156 young clusters and found none: 10 young stars trace back to a cluster at 20 km/s or more, 13 head towards one, and chance predicts 11 and 11. With 270 usable young stars, that is too few to rule out a small number of ejections. The one star that passed the orbit cuts failed vetting because its Gaia velocity readings scatter by 235 km/s, so I tested Gaia's velocities for such stars.

## Methods
I compared active dwarfs (`activityindex` ≥ 0.05, 3000–5600 K, within 1 kpc, quoted velocity error ≤ 3 km/s) with inactive ones (< 0.03) of the same brightness and temperature. Half the APOGEE stars suggested the offset and the other half tested it; GALAH then served as a third survey, with its prediction written down first. Errors in the two main results allow for clustering on the sky; the others are plain bootstrap errors.

## Results
The test half gives −0.91 ± 0.12 km/s, matching −0.93 ± 0.17 in the first half. Against APOGEE the offset grows with activity, to −2.3 ± 0.6 km/s for the most active stars. DR3 had a larger offset than DR4 for the same GALAH stars (−1.35 ± 0.24 against −0.75 ± 0.14).

| Sample | Offset (km/s) | Stars |
|---|---:|---:|
| APOGEE, all active | −0.87 ± 0.15 | 451 |
| APOGEE, without Orion | −0.70 ± 0.11 | 317 |
| GALAH, unflagged | −0.72 ± 0.14 | 286 |
| Most active 3% by GALAH Hα | −0.20 ± 0.04 | 1,998 |
| Inactive against inactive | +0.01 ± 0.07 | 230 |

## Discussion
Gagné et al. (2026) had already seen K dwarfs in young groups blueshifted by up to about 1 km/s in Gaia DR3, and named activity as one possible reason. This comparison shows that an offset remains in DR4. APOGEE and GALAH agree with each other on these stars, so the offset is specific to Gaia's velocities. Gravitational redshift is the same in all three surveys and cancels. Convective blueshift may not: it depends on the spectral lines used, and activity weakens it. It is probably too small to explain the full offset, at about 20% of the Sun's for late K dwarfs (Liebing et al. 2021, arXiv 2108.03859) and a few tenths of a km/s for the hottest stars here, but it could contribute.

Gagné (2026, [dataset](https://doi.org/10.5281/zenodo.25456198)) measured the offset in DR4 too, in young groups, and listed it by the temperature of Gaia's template spectrum. Template temperature does not explain it: at the same template temperatures (4250–5250 K), inactive stars show −0.09 ± 0.02 km/s against APOGEE and active ones −1.01 ± 0.18.

Against APOGEE the offset is larger (−1.79 ± 0.19 km/s) where Gaia's photometric temperature is at least 400 K above APOGEE's, and smaller (−0.36 ± 0.12) where it is not above it. Matching on both colour and temperature leaves 163 stars and −0.38 ± 0.16, while GALAH shows no clear trend (−0.65 ± 0.15 with both matched). Inactive stars that Gaia makes at least 200 K too hot show no offset (+0.03 ± 0.10 and −0.04 ± 0.07). That photometric temperature is not the one used for the velocities, so this does not show that wrong temperatures cause the offset.

The cause was open when this was first published. [A follow-up test](/gaia-dr4-active-star-offset-calcium-lines) re-measured Gaia's spectra without the calcium lines, and the offset went away for stars below about 5000 K. Gaia measures activity after aligning each spectrum with its own velocity, so part of the link with activity could still run backwards: stars chosen by Hα show a smaller offset, and none where Gaia's index is low. My first Hα test selected the wrong end of the scale and failed; the table gives the corrected run.

GALAH alone does not show the growth with activity. A test inside 14 clusters was too imprecise to help (0.02 ± 0.64 km/s). The offset is a sample median and should not be used to correct single stars, but 1 km/s moves a traced orbit by about 10 pc in 10 million years.

## Corrections
- 2027-01-02: Credited Gagné et al. (2026), an earlier report of a similar offset in Gaia DR3 that the first version missed when it said none was found. Added the temperature check, which shows the APOGEE offset is smaller for stars with consistent temperatures. Clarified which errors allow for sky clustering. The published measurements are unchanged.
- 2027-01-02: Narrowed the statement that any real shift of the star's light would cancel between surveys. That holds for gravitational redshift, but not necessarily for convective blueshift, which could explain part of the offset. No measurements changed.
- 2027-01-02: Corrected the statement that no earlier report existed for DR4: Gagné's dataset of 20 December 2026 shows the offset in young groups. Corrected the temperature paragraph, which treated Gaia's photometric temperature as the one used for the velocities. Added the result of the calcium test. The published measurements are unchanged.
