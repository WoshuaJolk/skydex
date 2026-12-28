---
id: "kic-6629106-kic-3731292-changing-pulses"
name: "KIC 6629106 and KIC 3731292: one pulse surged, one faded"
batch_count: 2
short_description: "In two pulsating stars, one pulse is now about 40 times larger and another about 10 times smaller"
claim: "Between Kepler (2009-2013) and TESS (2019-2024), the 15.683/day pulse of KIC 6629106 became about 40 times larger (range 28 to 45), and the 11.421/day pulse of KIC 3731292 became about 10 times smaller (8 to 12). Ground surveys show the second fading between about 2015 and 2017. The causes are unknown."
claim_type: "follow-up"
kind: "pulsating star"
uat: ["Delta Scuti variable stars", "Stellar pulsations", "Pulsating variable stars"]
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-26"
viewer: "figure"
images: {"figure": "findings/assets/kic-6629106-kic-3731292-changing-pulses/figure.png", "figure_caption": "Size of one pulse in each star, 2007 to 2026, all converted to Kepler's scale. Bars are fit errors only."}
viewer_data: {}
coords: {"ra_deg": 297.66, "dec_deg": 42.02312}
identifiers: ["KIC 6629106", "TIC 273505563", "HD 226135", "Gaia DR3 2076930052737714816", "KIC 3731292", "TIC 120823012", "Gaia DR3 2100052503084659584"]
summary_rows: [{"label": "KIC 6629106 pulse", "value": "15.683 per day (92 min)"}, {"label": "its size", "value": "0.2 to 0.6 mmag (Kepler); 13.8 mmag (late 2024)"}, {"label": "KIC 3731292 pulse", "value": "11.421 per day (126 min)"}, {"label": "its size", "value": "about 6.5 mmag (2013); about 0.7 mmag (2019 to 2024)"}]
reproduce: {"command": null, "files": [{"path": "findings/code/kic-6629106-kic-3731292-changing-pulses/sizes.csv", "label": "Every size in the figure"}], "repo": null, "data_inputs": "Kepler long cadence, quarters 0 to 17; TESS full-frame images, sectors 14 to 82 (MAST); SuperWASP; ASAS-SN; Gaia DR4 epoch photometry"}
credit: {"observed_by": "NASA Kepler and TESS; SuperWASP; ASAS-SN; ESA Gaia", "measured_by": "Analysis and draft largely by Claude (Anthropic AI), directed by Naelis; not checked by a professional astronomer", "found_by": "Both are known delta Scuti stars, and Mo et al. 2026 (A&A 710, A245) list both pulses in Kepler data. Debosscher et al. 2011 (A&A 529, A89) had already listed the KIC 3731292 pulse. Bowman et al. 2016 counted changing pulses in each during Kepler. Orbit of KIC 6629106: Murphy et al. 2018; matched in Gaia DR4 by Haden Wasserbaech (Skydex). The changes from Kepler to TESS: Naelis"}
data: {"survey": "Kepler, TESS", "release": "public archive data", "usage_rules": "public"}
known_check: {"date": "2026-12-28", "sources": ["OpenAlex (text search; papers citing Bowman et al. 2014, 2015, 2016)", "OpenCitations", "arXiv", "Crossref", "VizieR (Harvard mirror)", "DataCite/Zenodo", "ExoFOP", "TASC10/KASC17 abstracts", "NASA TESS guest programme target lists", "GitHub (partial)", "web search", "Skydex"], "result": "Both stars and both pulses are known, and Bowman et al. 2016 counted changing pulses in each. We found no earlier report of either change from Kepler to TESS. We searched the text of about 150 of the 205 papers found citing the main earlier studies, but not all online tables. NASA ADS/SciX and SIMBAD did not answer, so a mention could have been missed."}
reported_to: "not yet"
---

## Plain-language summary
Some stars ripple in several rhythms at once. In KIC 6629106, a rhythm Kepler could barely see is now one of the strongest. In KIC 3731292, the only strong rhythm has almost gone. Together they show that a star's pulsing can be remade within a decade.

## Introduction
We were looking for pulsating stars that had gone quiet since Kepler watched them. None of about 1,200 had stopped, but a few had changed a great deal. Here are two of the clearest.

## Methods
We measured each pulse in Kepler and TESS data, then repeated it from the raw images with separate code. Older and newer ground surveys helped fill the gaps.

## Results
| Pulse size (mmag, Kepler scale) | KIC 6629106 | KIC 3731292 |
|---|---|---|
| Before Kepler (SuperWASP) | 0.9 ± 0.3 (2008) | 5.1 ± 0.7 (2007) |
| Kepler, 2009 to 2013 | 0.2 to 0.6 | 5.9 to 6.6 |
| TESS, 2019 | 3.8 to 3.9 | 0.6 ± 0.2 |
| TESS, 2024 | 11.6 to 13.8 | 0.6 to 0.8 |

- **KIC 6629106:** ASAS-SN still saw the pulse, strong and on time, in 2026. Several of the star's other pulses changed too.
- **KIC 3731292:** Gaia still saw the pulse at close to full strength in early 2015. In ASAS-SN it was gone by 2017. What is left keeps the same rhythm, but runs about 32 minutes off Kepler's timing.

Both signals come from the star's position. In KIC 6629106, the pulse also follows the main star's known 402-day orbit, so it isn't the companion's.

## Discussion
Pulses that change size are common in these stars, and one in KIC 7106205 shrank 20 times between 2007 and 2013 (Bowman et al. 2015). A pulse becoming this much larger seems rarer, though it started very small.

Close pulses drifting in and out of step can imitate a change. Two steady ones fit neither star. For KIC 6629106, four could fit, but only with a lucky alignment, so one growing pulse is the simpler reading. We can't tell whether it is still growing. KIC 3731292 has a faint neighbour 0.8 arcseconds away and only low-resolution spectra that we know of (LAMOST, 2017 and 2022), so a hidden close companion isn't excluded.

TESS is due to see this field again between June and September 2027 (provisional schedule). Detailed spectra of both stars would help before then.
