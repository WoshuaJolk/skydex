---
id: ben-verga-saturn-latitude
name: "How a Hebrew Saturn table turns a 2°48′ limit into 49′ south"
short_description: "A worked example explains the “minutes of latitude” in a Saturn table attributed to Judah ben Verga."
claim: "The example in St Petersburg C 76 treats the minutes of latitude as a multiplier. A second example favors the Oxford reading of 13;30 over Paris’s 56;50 at a mean centre of 30°."
claim_type: numerical reconstruction
kind: historical astronomy
uat: ["History of astronomy"]
moving: false
discoverer: "Joshua Wicoff (@jowicoff)"
discovered_date: "2026-12-20"
viewer: data-plot
coords: null
identifiers: ["St Petersburg IOM C 76, ff. 59v–60r", "Judah ben Verga (attributed), Saturn, Goldstein Table 14"]
summary_rows:
  - {label: "Southern limit", value: "168′"}
  - {label: "Fraction used", value: "17½ / 60"}
  - {label: "Contributions", value: "35′ + 14′"}
  - {label: "Saturn’s latitude", value: "49′ south"}
viewer_data:
  plot:
    mode: scatter
    x_label: "Mean centre (degrees)"
    y_label: "Multiplier magnitude (parts of 60)"
    series:
      - label: "Oxford upper row"
        points: [[30,13.5],[60,14.866667],[90,41.616667],[120,56.983333],[150,56.666667]]
      - label: "Paris upper row"
        points: [[30,56.833333],[60,56.983333],[90,41.616667],[120,14.9],[150,13.566667]]
reproduce:
  command: "Extract Ben-Verga-Latitudes-Methods.zip and run python3 run.py with Python 3.9 or later. Compare OSu and PSu in entries.csv at indices 1 to 5."
  files: []
  data_inputs: "https://joshuawicoff.com/ben-verga-latitudes/Ben-Verga-Latitudes-Methods.zip"
credit:
  observed_by: "St Petersburg IOM C 76, Oxford MS Pococke 368 and Paris BnF Hébreu 1085. Edition by Bernard R. Goldstein (2001)."
  measured_by: "OpenAI ChatGPT agents read the manuscripts, wrote and ran the calculations, and drafted and checked the note."
  found_by: "Joshua Wicoff directed the study and published the interpretation on Open Inquiry."
data:
  survey: "Hebrew planetary tables and canons attributed to Judah ben Verga"
  release: "Open Inquiry, version 1.0, 20 December 2026"
  usage_rules: "Original text and tables by Joshua Wicoff under CC BY 4.0. Original code under MIT. Source images linked only."
known_check:
  date: "2026-12-27"
  sources: ["Goldstein (2001), Table 14 and p. 270", "Open Inquiry", "Skydex findings and pull requests"]
  result: "Goldstein recorded the variants. Wicoff’s published note connects them to the worked examples. No matching Skydex entry found. No priority claim."
reported_to: "Open Inquiry, 20 December 2026, https://joshuawicoff.com/ben-verga-latitudes/"
---

## Plain-language summary

How far south of the ecliptic is Saturn? One table gives a limit. A row headed “minutes of latitude” tells the reader how much of that limit to take. The two partial products in a Hebrew worked example reveal the scale.

## Introduction

[Bernard R. Goldstein (2001)](https://sites.pitt.edu/~brg/pdfs/brg_ii_9.pdf#page=44) published the row and its variants in Table 14 (pp. 248–249) but left its entries unidentified on p. 270. Chabás and Goldstein had already linked the unsigned tables and instructions in 2000, crediting Y. T. Langermann. The attribution to Judah ben Verga remains inferential.

## Methods

In [St Petersburg C 76](https://iiif.nli.org.il/IIIFv21/FL56805492/full/max/0/default.jpg), read from the foot of the right page to the first six lines on the left (f. 60r). The calculator takes about 17½ minutes per degree. The two whole degrees contribute 35′. The remaining 48′ contribute 48 × 17½ / 60 = 14′. Both steps give the same fraction independently of how one reads the initial numeral.

## Results

Together they give 49′ south. Check directly by multiplying 168′ by 17½ / 60.

A second example starts at 9 signs and 12°, or 282°. Subtracting the table’s apogee of 252° gives a mean centre of 30°. The example uses 13;30 north, meaning 13½ parts out of 60. At 30° the upper row in [Oxford, Pococke 368, f. 223v](https://iiif.bodleian.ox.ac.uk/iiif/image/f5bc81e0-f75e-43e1-9020-d083393f87b3/full/full/0/default.jpg) gives exactly that value. [Paris, Hébreu 1085, f. 92r](https://iiif.nli.org.il/IIIFv21/FL56603701/full/max/0/default.jpg) gives 56;50.

The plot shows the five interior columns of each upper row as unsigned magnitudes. Convert each entry a;b to a + b/60. The points coincide at 90°. The [methods archive](https://joshuawicoff.com/ben-verga-latitudes/Ben-Verga-Latitudes-Methods.zip) includes the readings and checks.

## Discussion

The first example establishes how to apply the multiplier. How the calculator obtained 17½ remains unclear. The second favors the Oxford order, but its southern reading is uncertain and the comparison cannot identify the copy used. The [original research note](https://joshuawicoff.com/ben-verga-latitudes/) discusses possible constructions and their limits.

## Corrections

- 2026-12-27 — Revised the short description to highlight what the worked example explains. The readings, calculations and conclusions are unchanged.
- 2027-01-01 — Named the latitude row and its attribution in the short description. The analysis and conclusions are unchanged.
