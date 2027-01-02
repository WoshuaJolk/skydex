---
id: gaia-dr4-active-star-offset-calcium-lines
name: Gaia's average speed error for active cool stars comes from the calcium lines
short_description: "Gaia's speeds for active cool stars are off by about 1 km/s. Without the calcium lines, the average error goes away"
claim: "The average negative Gaia DR4 velocity offset of cool dwarfs that Gaia's own calcium index marks as active comes from the calcium triplet lines. In a locked test on 618 active stars not used to build the method, re-measuring Gaia's own spectra without those lines takes the offset from -0.96 +/- 0.13 to +0.06 +/- 0.09 km/s against APOGEE DR17 and GALAH DR4. This is shown for stars below about 5000 K and is unresolved above. Inactive stars measured with the same Gaia template temperatures (4250-5250 K) show only -0.09 +/- 0.02 and -0.17 +/- 0.02 km/s, so one correction per template temperature cannot suit both active and inactive stars."
claim_type: catalog audit
kind: catalog audit
uat:
- Radial velocity
- Stellar activity
- Stellar chromospheres
- Astronomical methods
moving: false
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
- label: Offset as Gaia published it
  value: "-0.96 km/s"
  dim: "±0.13, locked test, 618 active stars"
- label: Offset without the calcium lines
  value: "+0.06 km/s"
  dim: "±0.09, same stars"
- label: Equal gaps cut elsewhere
  value: "-1.6 to -2.2 km/s"
  dim: "placebo, the offset does not shrink (-1.7 with nothing cut)"
- label: Where it is shown
  value: "below about 5000 K"
  dim: "unresolved for hotter stars"
reproduce:
  command: python3 findings/code/gaia-dr4-active-star-offset-calcium-lines/reproduce.py
  files:
  - path: findings/code/gaia-dr4-active-star-offset-calcium-lines/chart.csv
    label: The numbers in the chart
  - path: findings/code/gaia-dr4-active-star-offset-calcium-lines/reproduce.py
    label: Recomputes the offsets in the text from the tables (numpy, under a minute)
  - path: findings/code/gaia-dr4-active-star-offset-calcium-lines/stars.csv
    label: 1,736 stars with velocities and re-measured shifts
  - path: findings/code/gaia-dr4-active-star-offset-calcium-lines/catalogue.csv
    label: 5,303 catalogue rows for the template test
  - path: findings/code/gaia-dr4-active-star-offset-calcium-lines/halpha_stars.csv
    label: 400 stars of the test with stars chosen by hydrogen light
  - path: findings/code/gaia-dr4-active-star-offset-calcium-lines/spectra.py
    label: Measures the shifts from Gaia's raw spectra (first program)
  - path: findings/code/gaia-dr4-active-star-offset-calcium-lines/second.py
    label: Second program, with the placebo test (run spectra.py all first, about 75 minutes)
  - path: findings/code/gaia-dr4-active-star-offset-calcium-lines/templates.csv
    label: Comparison spectra used by the first program
  - path: findings/code/gaia-dr4-active-star-offset-calcium-lines/gagne_table.csv
    label: Template offsets from Gagné 2026 (Zenodo 25456198, CC BY 4.0)
  - path: findings/code/gaia-dr4-active-star-offset-calcium-lines/plans.md
    label: The plans and pass rules, written before the locked test by my own record
  - path: findings/code/gaia-dr4-active-star-offset-calcium-lines/README_columns.txt
    label: What the columns mean
  repo: null
  data_inputs: "Gaia DR4 mean RVS spectra (ESA bulk files) and all_source_rvs, APOGEE DR17, GALAH DR4, Zenodo 10.5281/zenodo.25456198"
credit:
  observed_by: "ESA Gaia, SDSS-IV APOGEE-2, GALAH"
  measured_by: "Gaia DPAC, APOGEE and GALAH teams. Re-measurement by @Kierkegaardist with AI assistance."
  found_by: "@Kierkegaardist, with AI assistance from Claude (Anthropic)"
data:
  survey: Gaia, APOGEE, GALAH
  release: Gaia DR4, APOGEE DR17, GALAH DR4
  usage_rules: Public archive data and derived tables
known_check:
  date: '2027-01-02'
  sources:
  - Žerjal et al. 2013, ApJ 776, 127 (RAVE), and Žerjal et al. 2017 (arXiv 1612.02433)
  - Kounkel et al. 2022 (arXiv 2209.14319)
  - Gagné et al. 2026 (arXiv 2602.15695) and Gagné 2026 (Zenodo 25456198)
  - Zhu et al. 2024 (arXiv 2402.15346), Appendix B
  - Gaia DR4 papers 2612.05093, 2612.06096, 2612.02792, 2612.04247 and ESA's known-issues page, searched for activity and velocity offsets
  - Web and arXiv searches on calcium emission and Gaia velocities
  result: "The mechanism is known: Žerjal et al. 2013 found that filled calcium lines shift automatic velocities in RAVE and re-measured active stars without them, with corrections averaging zero. Kounkel et al. 2022 suspected activity or accretion behind poor Gaia DR3 velocities of young stars, and Zhu et al. 2024 blamed their calcium emission. Gagné et al. 2026 saw a K-dwarf blueshift of up to about 1 km/s in DR3 and suggested magnetic activity as one possible cause. Gagné 2026 measured the DR4 offset in young groups and tabulated it by template temperature. No earlier test found that traces the DR4 offset to the calcium lines. The DR4 velocity paper (Katz et al. 2026) was not public and could not be checked."
reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-active-star-offset-calcium-lines/chart.csv", "x": "temperature_k", "y": ["offset_kms"], "err": "error_kms", "by": "velocity"}
    mode: "scatter"
    x_label: "Star temperature (K)"
    y_label: "Gaia's offset for active stars (km/s)"
    series:
      - label: "As Gaia published"
        style: points
        points:
          [[3802, -1.323, 0.341], [4167, -0.773, 0.216], [4443, -1.555, 0.254], [4697, -1.17, 0.218], [4890, -0.745, 0.192], [5098, -0.793, 0.36], [5318, -0.569, 0.459]]
      - label: "Calcium lines left out"
        style: points
        points:
          [[3802, 0.005, 0.236], [4167, 0.242, 0.182], [4443, 0.049, 0.222], [4697, 0.001, 0.179], [4890, 0.174, 0.166], [5098, -0.48, 0.301], [5318, -0.462, 0.595]]
---

## Plain-language summary
Gaia's speed for a small star leans heavily on three dark calcium lines in its light, and magnetically active stars glow in those same lines. Leaving the lines out removes, on average, an error of about 1 km/s for active stars cooler than about 5000 K.

## Introduction
Gaia's velocities for active dwarfs are [too negative](/gaia-dr4-active-dwarf-velocity-bias) compared with two other surveys, and the cause was open. Žerjal et al. (2013) had found that glowing calcium lines upset velocities in the RAVE survey, though with no average offset. Zhu et al. (2024) blamed the same glow for poor Gaia DR3 velocities of young stars, and Gagné et al. (2026) suggested activity as one possible reason for an offset in DR3. I tested the idea on Gaia's public DR4 spectra.

## Methods
These spectra are already shifted by Gaia's own velocity, so an error shows up as a leftover shift. I measured it with the calcium lines cut out (0.8 nm each side), for stars that Gaia's calcium index marks as active and for matched inactive ones. I built the method on half the stars, fixed the code and pass rules, and ran it once on the other half.

## Results
The locked test passed all three main rules, one of them only just: the shift had to be at least 1.0 km/s and came out at 1.0005. The third rule, on the shape of the glow, was checked with a script that is not in the files here. The other planned checks on these stars passed: every placebo cut leaves an offset more than 3 sigma below zero, and the re-measured shift is positive on both sides of 858 nm, in both surveys and at both cut widths (+0.8 to +1.3 km/s).

| Second half of the stars | Offset (km/s) |
|---|---:|
| As Gaia published | −0.96 ± 0.13 |
| Calcium cut | +0.06 ± 0.09 |
| Calcium cut, APOGEE only | +0.09 ± 0.11 |
| Calcium cut, GALAH only | −0.01 ± 0.19 |
| Second program, calcium cut | +0.11 ± 0.11 |
| Second program, nothing cut | −1.71 ± 0.18 |
| Second program, equal gaps cut 2 nm away | −1.6 to −2.2 |

Errors allow for stars clustering on the sky; the locked run itself gave ±0.10 for the first two rows. The GALAH sample includes stars that GALAH flags. Without them, the second half goes from −0.87 ± 0.17 to only −0.45 ± 0.26, and both halves together from −0.83 ± 0.13 to −0.21 ± 0.23. Most of what is left comes from stars at 5000 K and above. Cutting only the narrow line cores (0.06 nm each side) fixes less than half of the offset. Slow rotators (GALAH, below 10 km/s) go from −0.87 ± 0.19 to −0.23 ± 0.24.

A second planned test chose stars by their hydrogen light (Hα) instead of Gaia's calcium index. Their offset goes from −0.43 ± 0.10 to +0.02 ± 0.15 km/s, as predicted, but the star-by-star match, 0.29, just missed my limit of 0.3. This is weak support at best: 168 of the 194 stars are at 5000 K or hotter, and without the 24 that were also in the locked test the shift is not clear (+0.19 ± 0.16). The 127 stars with a low Gaia index show no shift (−0.01 ± 0.20) but still have an offset of −0.33 ± 0.10, so theirs may have another cause.

Star by star, the shift follows the error (rank correlation 0.65 for APOGEE, 0.46 for GALAH) where Gaia and the survey agree within 8 km/s. A third of the active GALAH stars do not, against almost none of the inactive ones, and with them the GALAH value drops to 0.16. Fast rotation is more common among them (53% against 15%), GALAH's warning flags are not, and I have not explained them.

Gagné (2026) measured the DR4 offset in young groups and listed it by the temperature of Gaia's template spectrum, a correction named after Jason Curtis, who first saw such a trend in DR3 for hot stars. At the same template temperatures (4250–5250 K), Gaia minus APOGEE is −0.09 ± 0.02 km/s for inactive stars and −1.01 ± 0.18 for active ones, so one value per temperature cannot fit both. Applying the table to inactive stars would put them 0.4 to 0.5 km/s above APOGEE and GALAH. The table has a different zero point, so this does not show that its values are wrong for young stars.

## Discussion
Below 5000 K the second half goes from −1.03 ± 0.15 to +0.19 ± 0.10 km/s, a hint of over-correction. At 5000 K and above, −0.61 ± 0.32 remains in the second half and −0.42 ± 0.27 in both together, which could mean a full correction or none. I drew that limit after the test.

How the glow makes the speeds negative is open. My rule for a glow lopsided towards the red passed in all three lines, each by more than 4 sigma, but a reviewer's check with other settings found it clearly in only one. Simulations (not in the files here) give very different sizes depending on rotation. An earlier control on fast-rotating hotter stars (noted in plans.md) failed: Gaia and GALAH drift apart by 0.86 ± 0.16 km/s with rotation, in the opposite direction, and I have not explained it. A small part of the offset, 0.1 to 0.2 km/s, could come from convection.

This is an average and does not make single velocities reliable. A second analysis of the same stars and spectra (not in the files here, not a blind test, cut 0.3 nm each side) goes from −0.95 ± 0.15 to −0.01 ± 0.10 km/s for APOGEE and from −0.73 ± 0.14 to −0.11 ± 0.14 for unflagged GALAH stars. There, the red half of the spectrum still leaves −0.46 ± 0.16 against GALAH, and my own data are too uncertain to rule that out.
