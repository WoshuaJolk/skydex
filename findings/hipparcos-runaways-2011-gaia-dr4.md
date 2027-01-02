---
id: hipparcos-runaways-2011-gaia-dr4
name: "Gaia DR4 Finds 114 Fast Stars Missing from a 2011 Runaway List"
short_description: "Most 2011 runaway flags hold; 114 stars it missed are fast in Gaia DR4 under ten Galaxy models"
claim: "Tetzlaff et al. (2011) searched 7663 Hipparcos stars they took as young for runaways. With Gaia DR4, 114 stars that are not among their 2547 candidates move faster than their 20 km/s tangential limit by more than three measurement errors under each of ten models of Galactic rotation and solar motion, with no sign of a binary in DR4. Of the stars they flagged on tangential velocity, 1087 of 1340 with a DR4 motion (81 per cent) are still above the limit."
claim_type: audit
kind: literature-correction
batch_count: 114
uat:
  - "Runaway stars"
  - "Proper motions"
  - "Stellar kinematics"
  - "Astronomy databases"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "HIP 101328"
  - "HIP 74295"
  - "HIP 15137"
summary_rows:
  - label: "Fast stars missing from the 2011 candidates"
    value: "114"
    dim: "34 above 30 km/s; 312 before the strict cuts"
  - label: "2011 tangential flags that hold"
    value: "1087 of 1340"
    dim: "72 to 83 per cent if the 168 unmeasured stars are counted either way"
  - label: "Flags that drop below 20 km/s"
    value: "253"
    dim: "238 by more than three errors"
  - label: "Hipparcos parallax of the missed stars"
    value: "about twice too large"
    dim: "median Gaia over Hipparcos 0.48"
reproduce:
  command: "python3 findings/code/hipparcos-runaways-2011-gaia-dr4/check.py"
  files:
    - path: findings/code/hipparcos-runaways-2011-gaia-dr4/fast_not_flagged.csv
      label: "486 fast stars not flagged on tangential velocity in 2011; columns mark the 2011 candidates and the firm core of 114"
    - path: findings/code/hipparcos-runaways-2011-gaia-dr4/chart.csv
      label: The numbers in the chart
    - path: findings/code/hipparcos-runaways-2011-gaia-dr4/check.py
      label: "Recomputes the velocities and counts (Python with numpy, under a minute)"
    - path: findings/code/hipparcos-runaways-2011-gaia-dr4/stars2011.csv
      label: "The 7663 stars with Hipparcos astrometry and the 2011 flags"
    - path: findings/code/hipparcos-runaways-2011-gaia-dr4/dr4.csv
      label: "Gaia DR4 astrometry of the matched stars"
  data_inputs: "VizieR J/MNRAS/410/190; Hipparcos new reduction and Gaia DR4 source table (ESA Gaia archive); identifiers and paper lists from SIMBAD"
credit:
  observed_by: "ESA Hipparcos and Gaia"
  measured_by: "ESA Gaia DPAC"
  found_by: "The 2011 search is by Tetzlaff, Neuhaeuser and Hohle (arXiv:1007.4883). Rescoring by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Hipparcos; Gaia DR4"
  release: "Hipparcos new reduction (2007); Gaia DR4"
  usage_rules: "Public catalogues. Gaia data ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Skydex index and the text of findings that mention runaway stars or Tetzlaff, 2027-01-01"
    - "Three follow-up papers on the 2011 list (arXiv 2009.02123, 2109.01511, 2503.20856)"
    - "arXiv and Zenodo searches, 2027-01-01"
    - "SIMBAD: runaway and bow-shock papers for all listed stars, and the paper lists, by title, of the ten fastest non-candidates"
    - "Texts of Boubert and Evans 2018 (arXiv 1804.05849), Maiz Apellaniz et al. 2018 (1804.06915), Carretero-Castrillo et al. 2023 (2311.01827) and Martinez Garcia et al. 2026 (2607.14633)"
    - "Later tables on VizieR: Carretero-Castrillo et al. 2023, 2025, 2026; Kobulnicky et al. 2022; Maiz Apellaniz et al. 2020"
  result: "We found no rescoring of the 2011 velocity flags. Carretero-Castrillo et al. recovered 15 stars of the 2011 list among their own O and Be runaways. Of the 114 stars, 8 are named in a runaway or bow-shock paper in SIMBAD or those tables; the file lists the papers. Martinez Garcia et al. (2026) give Gaia runaway probabilities for 24487 B stars within 1 kpc; their star list was not available to us, so some of the 114 may be in it. ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hipparcos-runaways-2011-gaia-dr4/chart.csv", "x": "ratio", "y": ["held", "missed", "fell"]}
    mode: "scatter"
    x_label: "Gaia parallax divided by Hipparcos parallax"
    y_label: "Number of stars"
    series:
      - label: "Flagged in 2011, still fast"
        style: points
        points:
          [[0.1, 16], [0.3, 32], [0.5, 69], [0.7, 169], [0.9, 368], [1.1, 203], [1.3, 91], [1.5, 66],
           [1.7, 37], [1.9, 16], [2.1, 11], [2.3, 1], [2.5, 4], [2.7, 2], [2.9, 1]]
      - label: "Not flagged, fast in Gaia"
        style: points
        points:
          [[0.1, 78], [0.3, 103], [0.5, 121], [0.7, 118], [0.9, 63], [1.1, 2], [1.3, 1], [1.5, 0],
           [1.7, 0], [1.9, 0], [2.1, 0], [2.3, 0], [2.5, 0], [2.7, 0], [2.9, 0]]
      - label: "Flagged in 2011, now below the limit"
        style: points
        points:
          [[0.1, 4], [0.3, 3], [0.5, 3], [0.7, 9], [0.9, 13], [1.1, 54], [1.3, 57], [1.5, 37],
           [1.7, 26], [1.9, 17], [2.1, 15], [2.3, 9], [2.5, 3], [2.7, 1], [2.9, 1]]
---

## Plain-language summary
In 2011 astronomers listed stars that race through the Galaxy, using distances from the Hipparcos satellite. Gaia has now measured the same stars far better. Most flagged stars are still fast. At least 114 others are fast too, and were missed because Hipparcos had placed them about twice too close.

## Methods
A runaway here means only that a star moves fast relative to circular Galactic rotation. We used the 2011 recipe for the speed across the sky: limit 20 km/s, solar motion (10.4, 11.6, 6.1) km/s, flat rotation of 225 km/s, and the Sun 8 kpc from the centre (our choice). With Hipparcos data our speeds differ from the published ones by a median 1.08 km/s. Stars were matched to DR4 through the archive's Hipparcos cross-match, then through SIMBAD identifiers.

The 114 stars pass stricter tests, written down before counting. Their speed exceeds 20 km/s by three errors with rotation of 220, 225, 230 and 240 km/s, with falling and rising curves, with three other choices of solar motion, and with 0.04 mas added to the parallax. RUWE is below 1.4, DR4 lists no orbit, the brightness agrees, and SIMBAD does not call them RR Lyrae stars or hot subdwarfs.

## Results
Of 1508 flagged stars, 1340 have a DR4 speed and 1087 exceed 20 km/s.

Of 5445 unflagged stars, 486 exceed the limit; 312 of these were not 2011 candidates on any velocity. The count is 246 in the least favourable model, and 114 pass every test: 55 lie within 0.5 kpc, 26 at 0.5 to 1 kpc and 33 beyond.

Distance is the cause: with the Gaia parallax and the old Hipparcos motion, 91 per cent of the 114 exceed the limit; with the Hipparcos parallax and the Gaia motion, 3 per cent. Such misses are expected. Adding Hipparcos errors to the Gaia values and repeating the 2011 rule loses about 370 fast stars and keeps 86 per cent of the flags.

## Limits
- A tangential speed just above 20 km/s is no proof of ejection; the 2011 authors expected 9 per cent ordinary stars at this limit.
- "Young" was the 2011 judgement, made with the same parallaxes. At twice the distance a star is four times brighter, so those ages need redoing. We make no claim on age or origin.
- Of the other 198 stars, many are less certain: of the 312, 43 have RUWE above 1.4, 60 have no RUWE and 82 have a DR4 orbit.
- No parallax zero point was applied to the main counts.
- The test rule for the flags was set on the first match alone (82 per cent held); the wider match was added later.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 1 January 2027: Added batch_count: 114, the number of objects that carry the finding. Nothing else changed.
