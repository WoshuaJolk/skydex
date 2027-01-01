---
id: perpignan-eclipse-forecasts
name: "A Hebrew parallel to three Catalan eclipse forecasts from Perpignan"
short_description: "Three Perpignan eclipse forecasts closely match entries in Paris, BnF Hébreu 1082, folio 32v."
claim: "Three consecutive entries in Paris, BnF Hébreu 1082 closely parallel the sequence and numerical details of Vidal’s Catalan forecasts. Subtracting 28 days fits all three printed dates under evening dating. Dating the lunar eclipse by its UT maximum instead selects a different trio 149 days later."
claim_type: historical comparison
kind: historical astronomy
uat: ["History of astronomy", "Lunar eclipses", "Solar eclipses"]
moving: false
discoverer: "Joshua Wicoff (@jowicoff)"
discovered_date: "2026-12-20"
viewer: data-plot
coords: null
identifiers: ["Paris BnF Hébreu 1082 f. 32v lines 15–20", "Sciència.cat obra 2909", "doi:10.5281/zenodo.25469750"]
summary_rows:
  - {label: "Forecasts", value: "Moon, Sun, Sun"}
  - {label: "Shifts tested", value: "731"}
  - {label: "Lunar evening", value: "28 days earlier"}
  - {label: "Date of maximum", value: "149 days later"}
viewer_data:
  plot:
    mode: scatter
    x_label: "Days added to the printed dates"
    y_label: "Exact matches out of three"
    series:
      - label: "Night by opening evening"
        points: [[-28,3],[149,2],[326,2]]
      - label: "Night by date of maximum"
        points: [[-28,2],[149,3],[326,2]]
reproduce:
  command: "Extract Perpignan-Eclipses-Methods.zip and run python -B verify.py with Python 3.11 or later. Compare B C, A B C and A B C civil. The verifier subtracts its offsets, so reverse their signs for the plot."
  files: []
  data_inputs: "https://joshuawicoff.com/perpignan-eclipses/Perpignan-Eclipses-Methods.zip"
credit:
  observed_by: "Medieval forecasts in BnF Hébreu 1082 and the Catalan text printed by Pierre Vidal in 1888. Solar predictions by Fred Espenak and lunar predictions by Fred Espenak and Jean Meeus (NASA’s GSFC)."
  measured_by: "OpenAI ChatGPT agents read and compared the texts, performed the calculations, and drafted and checked the analysis."
  found_by: "Joshua Wicoff directed the comparison and published the proposed parallel and date tests."
data:
  survey: "Medieval eclipse predictions and NASA’s Five Millennium Catalogs of Eclipses"
  release: "Open Inquiry, version 1.0, 20 December 2026"
  usage_rules: "Original text and derived comparisons by Joshua Wicoff under CC BY 4.0. Original code under MIT. Source images and catalogues remain with their providers."
known_check:
  date: "2026-12-27"
  sources: ["Sciència.cat 2909", "Wicoff 2026", "Skydex findings and pull requests"]
  result: "A Hebrew antecedent had already been proposed. Sciència.cat credits Wicoff’s specific Paris comparison. No matching Skydex entry found."
reported_to: "Open Inquiry, 20 December 2026, https://joshuawicoff.com/perpignan-eclipses/"
---

## Plain-language summary

Three consecutive eclipse forecasts in a Hebrew manuscript in Paris closely match the Catalan forecasts from Perpignan. Both lists appear to place each of the two solar eclipses four weeks late. [Sciència.cat](https://www.sciencia.cat/db/imatges.htm?obra=2909) credits Joshua Wicoff with proposing this specific parallel and [cites his research note](https://www.sciencia.cat/db/imatges.htm?bib=37697).

## Introduction

Pierre Vidal printed the Catalan forecasts in 1888 (Revue des langues romanes 32, § XIII, pp. [358](https://archive.org/download/revuedeslanguesr32univuoft/page/358.jpg)–[359](https://archive.org/download/revuedeslanguesr32univuoft/page/359.jpg)). The leaves remain unlocated. Earlier scholarship had suggested a Hebrew source. The passage in [Paris, BnF Hébreu 1082, folio 32v](https://iiif.nli.org.il/IIIFv21/FL41608173/full/max/0/default.jpg), lines 15–20, makes a direct comparison possible.

Both lists pair the first hour of daylight with 4½ digits in the first solar forecast. A digit is one twelfth of the Sun’s diameter. The next forecast pairs eight hours with a quarter of the Sun. The Hebrew day of the month for the lunar forecast is uncertain, so the test uses Vidal’s printed dates throughout.

## Methods

Take 26 March and 5 September 1393, then 25 August 1394, all Julian. Add the same whole number of days to each, from −365 through +365. Check the Moon, Sun and Sun in order against NASA’s [lunar](https://eclipse.gsfc.nasa.gov/LEcat5/LE1301-1400.html) and [solar](https://eclipse.gsfc.nasa.gov/SEcat5/SE1301-1400.html) catalogues. Count all global events, including penumbral eclipses, regardless of local visibility. Convert the catalogue times to UT by subtracting ΔT. For a lunar maximum before noon UT, use the previous evening’s date. Repeat using the UT date of maximum.

## Results

Only three shifts match both solar dates. The plot shows all three as days added to the forecasts. The [verification script](https://joshuawicoff.com/perpignan-eclipses/Perpignan-Eclipses-Methods.zip) counts days subtracted, so its signs are reversed. At +326 days the two points coincide. Subtracting 28 days gives the evening of 26 February 1393, then 8 August 1393 and 28 July 1394. That first eclipse peaked on the morning of 27 February. Using the date of maximum instead gives a single full match at +149 days, beginning with a different lunar eclipse on 22 August 1393.

## Discussion

Both texts point to Wednesday night, which fits the February eclipse. The August lunar maximum fell on a Friday. Eclipse seasons recur, so the shared hours and amounts matter. A fourth forecast, dated 30 August 1402, fails the four-week test. [NASA lists](https://eclipse.gsfc.nasa.gov/LEcat5/LE1401-1500.html) a lunar eclipse on 13 August that year, well after 2 August. The two lists might draw on the same table or on an existing set of predictions. The direction of transmission remains open.

[Research note and sources](https://joshuawicoff.com/perpignan-eclipses/) · [Methods and data](https://doi.org/10.5281/zenodo.25469750)

## Corrections

- 2026-12-27 — Clarified the distinction between the earlier Hebrew source hypothesis and the specific Paris parallel credited by Sciència.cat. The readings and calculations are unchanged.
- 2027-01-01 — Identified the Paris manuscript and folio in the short description. The date-shift test remains in the text. The analysis and conclusions are unchanged.
