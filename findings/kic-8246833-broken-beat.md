---
id: "kic-8246833-broken-beat"
name: "KIC 8246833: a star that broke its beat"
short_description: "Two pulses kept a steady beat for Kepler's four years. TESS shows at least one of them has since changed"
claim: "In Kepler data (2009-2013) the main pulse of KIC 8246833 swelled and shrank as two close pulses beating every 1,002 days (Bowman et al. 2016). If both were steady, it could never be smaller than about 6 mmag. TESS finds about 3 mmag in 2021 and 0.7 to 1.6 from 2022 to 2024, so at least one of the two has changed."
claim_type: "follow-up"
kind: "pulsating star"
uat: ["Delta Scuti variable stars", "Stellar pulsations", "Pulsating variable stars"]
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-28"
viewer: "figure"
images: {"figure": "findings/assets/kic-8246833-broken-beat/figure.png", "figure_caption": "Size of the main pulse over time. The blue band is the range two steady pulses allow after Kepler. Grey: another pulse in the same star."}
viewer_data: {}
coords: {"ra_deg": 296.326970, "dec_deg": 44.134396}
identifiers: ["KIC 8246833", "TIC 272370555", "TYC 3148-1036-1", "Gaia DR3 2079585643890217856"]
summary_rows: [{"label": "main pulse", "value": "13.728 per day (105 min)"}, {"label": "size, 2009 to 2013", "value": "6.7 to 12.3 mmag"}, {"label": "size, 2022 to 2024", "value": "0.7 to 1.6 mmag"}, {"label": "smallest a steady beat allows", "value": "about 6 mmag"}]
reproduce: {"command": null, "files": [{"path": "findings/code/kic-8246833-broken-beat/sizes.csv", "label": "Every size in the figure"}], "repo": null, "data_inputs": "Kepler long cadence; TESS full-frame images, sectors 14 to 82 (MAST); Gaia DR4 epoch photometry"}
credit: {"observed_by": "NASA Kepler and TESS; ESA Gaia", "measured_by": "Analysis and draft largely by Claude (Anthropic AI), directed by Naelis; not checked by a professional astronomer", "found_by": "The pair of pulses and their 1,002-day beat: Bowman et al. 2016 (MNRAS 460, 1970). The change since then: Naelis"}
data: {"survey": "Kepler, TESS", "release": "public archive data", "usage_rules": "public"}
known_check: {"date": "2026-12-28", "sources": ["OpenAlex", "arXiv", "DataCite", "ExoFOP", "web search", "Skydex"], "result": "The star and its Kepler beat are known. We found no earlier report of the change seen by TESS. NASA ADS/SciX and SIMBAD were not searched, so a mention could have been missed."}
reported_to: "not yet"
---

## Plain-language summary
When two pulses have almost the same rhythm, they drift in and out of step, and together they slowly grow and fade. This star did that while Kepler watched, on a steady 1,002-day beat. When TESS looked again, the pulsing had dropped far below anything that beat can produce. At least one of the two pulses has changed.

## Introduction
Pulsating stars often seem to grow or fade when nothing has really changed, because two close pulses are drifting in and out of step. Bowman et al. (2016) studied 983 Kepler stars and found two where such a pair explained the changes. KIC 8246833 is one of them. TESS lets us test whether the pair really stayed steady.

## Methods
We measured the main pulse in Kepler and TESS data in the same way, put both on Kepler's scale, and compared them with two steady pulses fitted to Kepler.

## Results
| When | Main pulse (mmag) | Another pulse, 11.570 per day |
|---|---|---|
| Kepler, 2009 to 2013 | 6.7 to 12.3 | 1.8 to 1.9 |
| TESS, 2019 | 4.6 to 5.1 | 2.0 |
| TESS, 2021 | 3.3 | 1.9 |
| TESS, 2022 | 0.7 to 0.9 | 2.0 |
| TESS, 2024 | 0.9 to 1.6 | 1.9 to 2.2 |

Two steady pulses fit Kepler well, but can never drop below about 6 mmag. In 2019 the size was only a little under that. From 2021 on, it was far below.

The timing changed too. Gaia data show the pulse had already slipped out of the old pattern by about 2016.

The pulse in the last column held steady, so the instruments aren't to blame, though at least two of the star's other pulses also changed. The signal comes from the star's position in both missions. A second analysis from the raw images, with separate code, gave the same result.

## Discussion
The stronger pulse of the pair almost certainly changed, and perhaps both did. We don't know why. A finely tuned group of about six steady pulses isn't strictly ruled out, and nor is a faint companion too close to separate.

The result is also a caution: a beat that looks steady for four years may not last ten.
