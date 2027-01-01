---
id: cassiopeia-1612-schedir
name: "One reversed direction in Grienberger’s 1612 Cassiopeia table"
short_description: "Reversing Schedir’s direction in Grienberger’s 1612 Cassiopeia table improves all 25 angular comparisons."
claim: "For Cassiopeia 2 (Schedir), reading D instead of the printed E at offset 28 agrees with the engraving and brings all 25 projected separations closer to those from the equatorial table."
claim_type: "catalogue audit"
kind: historical astronomy
uat: ["History of astronomy", "Astrometry"]
moving: false
discoverer: "Joshua Wicoff (@jowicoff)"
discovered_date: "2026-12-22"
viewer: data-plot
coords: null
identifiers: ["Grienberger 1612, Prospectiva III, Cassiopeia 2", "ETH Zürich Rar 4336, p. 74"]
summary_rows:
  - {label: "Stars 2 and 3, sky table", value: "101.61′"}
  - {label: "Printed E 28", value: "283.01′"}
  - {label: "Alternative D 28", value: "99.38′"}
  - {label: "Closer with D", value: "25 of 25 pairs"}
viewer_data:
  plot:
    mode: scatter
    x_label: "Other entry in Cassiopeia"
    y_label: "Absolute separation error (arcmin)"
    series:
      - label: "Printed E 28"
        points: [[1,23.945161],[3,181.402253],[4,169.740017],[5,186.814354],[6,182.590727],[7,179.674326],[8,150.112839],[9,138.098056],[10,141.033842],[11,107.720663],[12,10.52685],[13,95.787376],[14,76.584397],[15,154.025597],[16,133.927205],[17,162.592415],[18,186.895306],[19,187.489341],[20,180.315694],[21,57.64933],[22,11.617452],[23,50.394396],[24,56.935383],[25,64.717201],[26,90.904644]]
      - label: "D 28 (same offset)"
        points: [[1,0.896162],[3,2.225887],[4,0.535403],[5,0.171876],[6,1.209997],[7,0.667221],[8,1.56664],[9,2.9309],[10,0.651323],[11,2.389853],[12,0.315016],[13,1.58859],[14,2.976979],[15,1.867526],[16,2.755618],[17,0.694336],[18,0.608264],[19,2.707023],[20,1.415934],[21,1.865816],[22,0.658918],[23,0.445744],[24,0.750669],[25,2.008299],[26,0.515241]]
reproduce:
  command: "Extract Cassiopeia-1612-Methods-v1.zip. In that directory run python3 check.py with Python 3.10 or later."
  files: []
  data_inputs: "https://joshuawicoff.com/cassiopeia-1612/Cassiopeia-1612-Methods-v1.zip"
credit:
  observed_by: "Christoph Grienberger’s 1612 catalogue and engraving, ETH-Bibliothek Zürich, Rar 4336, digitized on e-rara."
  measured_by: "OpenAI ChatGPT agents transcribed the tables, compared the engraving, wrote and checked the code and drafted the text."
  found_by: "Joshua Wicoff directed the AI-assisted comparison and published the research note on Open Inquiry."
data:
  survey: "Grienberger, 1612 star catalogue, Cassiopeia"
  release: "Rome, 1612, pp. 58–59 and 74 and the engraved sheet. Open Inquiry v1.0, 23 December 2026."
  usage_rules: "Original text and derived comparison by Joshua Wicoff, CC BY 4.0. Original code under MIT. Scans linked at source."
known_check:
  date: "2026-12-26"
  sources: ["Grienberger (1612), ETH Zürich Rar 4336", "Takesako’s 2025 comparison", "Open Inquiry", "Skydex findings and pull requests"]
  result: "This is a numerical audit of the published chart, previously published by Wicoff on Open Inquiry. No matching Skydex entry located. No claim to historical priority."
reported_to: "Open Inquiry, 23 December 2026, https://joshuawicoff.com/cassiopeia-1612/"
---

## Plain-language summary

A reader plotting Cassiopeia from Christoph Grienberger’s 1612 table would put the star Schedir on the opposite side of an axis from where the engraver placed it. Changing one letter in the table brings its distance from every other entry closer to the value calculated from the book’s sky coordinates.

## Introduction

For star 2, [page 74](https://www.e-rara.ch/i3f/v20/730948/full/1450,/0/default.jpg) gives a sideways offset of 28 toward E. Find the upper panel of the [engraved sheet](https://www.e-rara.ch/i3f/v20/730978/full/full/0/default.jpg), then rotate the sheet a quarter turn counterclockwise. In the panel now on the left, D is left of the vertical axis and E is right. Star 2 sits on the D side. The engraving supplies the side. Both calculations use the table’s offset of 28.

## Methods

Use the right ascensions and declinations on [page 58](https://www.e-rara.ch/i3f/v20/730932/full/full/0/default.jpg) and [page 59](https://www.e-rara.ch/i3f/v20/730933/full/full/0/default.jpg) to calculate the angle between star 2 and each other entry. For the projection, calculate the angle between rays to the chart plane at a distance of 1,000 units. For stars 2 and 3 the rays are (28, 238, 1000) and (−56, 228, 1000). Change just the first 28 to −28 and repeat.

## Results

The sky coordinates give 101.61 arcminutes for stars 2 and 3. The printed side gives 283.01 and the engraved side gives 99.38. The absolute difference falls from 181.40 to 2.23 arcminutes.

The graph shows both absolute differences for each other entry, including the nova of 1572 at number 26. D is closer in all 25 pairs. The differences range from 10.53′ to 187.49′ with E and from 0.17′ to 2.98′ with D. The [calculation archive](https://joshuawicoff.com/cassiopeia-1612/Cassiopeia-1612-Methods-v1.zip) includes the input positions, all 25 comparisons and a Python check.

## Discussion

All pairs share Schedir. They test the internal consistency of one book and cannot identify who introduced the discrepancy. The [original note and diagram](https://joshuawicoff.com/cassiopeia-1612/) also discuss a separate numbering question.

## Corrections

- 2027-01-01 — Named the table and the change to Schedir’s direction in the short description. The analysis and conclusions are unchanged.
