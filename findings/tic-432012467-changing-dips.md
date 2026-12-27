---
id: "tic-432012467-changing-dips"
name: "TIC 432012467: a disintegrating planet candidate"
short_description: "A planet candidate whose dips change depth and sometimes vanish, as if the planet is turning to dust"
claim: "The 10.43-hour dips of known planet candidate TIC 432012467.01 (Montalto 2022) change depth. In TESS sector 34 they range from undetected to about 1% and vary 2.7 times more than noise. We propose it as a disintegrating planet candidate; a hidden, fast-spinning red dwarf is not ruled out."
claim_type: "follow-up"
kind: "exoplanet candidate"
uat: ["Exoplanets", "Transits", "Transit photometry"]
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-27"
viewer: "figure"
images: {"figure": "findings/assets/tic-432012467-changing-dips/figure.png", "figure_caption": "Top: depth of each dip in sector 34. Bottom: the average dip in each of four TESS sectors."}
viewer_data: {}
coords: {"ra_deg": 129.36487, "dec_deg": 4.976457}
identifiers: ["TIC 432012467", "CTOI-432012467.01", "Gaia DR3 594482164495322496", "2MASS J08372763+0458357"]
summary_rows: [{"label": "period", "value": "10.43 h (0.434618 d)"}, {"label": "single dips, 2021", "value": "undetected to about 1%"}, {"label": "average depth", "value": "0.27% (2021); 0.05 to 0.11% (2019, 2023, 2025)"}, {"label": "star", "value": "K dwarf, 114 pc, TESS mag 12.2"}]
reproduce: {"command": "python3 findings/code/tic-432012467-changing-dips/measure_dips.py", "files": [{"path": "findings/code/tic-432012467-changing-dips/measure_dips.py", "label": "Measures every dip from the public TESS pictures"}, {"path": "findings/code/tic-432012467-changing-dips/dips.csv", "label": "Depth of each dip"}, {"path": "findings/code/tic-432012467-changing-dips/folded_light.csv", "label": "Light against time from mid-dip"}], "repo": null, "data_inputs": "TESS sectors 7, 34, 61 and 88 (TESScut, MAST)"}
credit: {"observed_by": "NASA TESS", "measured_by": "Analysis and draft largely by Claude (Anthropic AI), directed by Naelis; not checked by a professional astronomer", "found_by": "Candidate and period: M. Montalto (ExoFOP, October 2022; arXiv 2210.14559). The changing depth: Naelis"}
data: {"survey": "TESS", "release": "public archive data", "usage_rules": "public"}
known_check: {"date": "2026-12-27", "sources": ["ExoFOP", "NASA Exoplanet Archive", "TESS pipeline signals", "arXiv", "VizieR", "VSX", "DataCite/Zenodo", "ALeRCE", "GitHub", "Planet Hunters Talk", "Skydex"], "result": "A known candidate. We found no earlier report of changing depth or of a disintegrating planet here. SIMBAD and OpenAlex did not answer, so a mention inside a paper could have been missed. ALeRCE lists a few ZTF alerts here; all score low for being real and none falls in a dip."}
reported_to: "not yet"
---

## Plain-language summary
Every 10.4 hours, something blocks a little of this orange star's light: about 1% on one pass, nothing we can detect on another. A solid planet would block the same amount every time. A crumbling one wouldn't, because the cloud of dust around it keeps changing. Only four crumbling (disintegrating) planets are known around ordinary stars ([arXiv 2612.17747](https://arxiv.org/abs/2612.17747)), and TIC 432012467 could be a fifth.

## Introduction
M. Montalto listed this star as a planet candidate in 2022, from one TESS sector and with a single fixed depth. Changing dips are how disintegrating planets such as Kepler-1520 b and K2-22 b were recognised, so we searched about 243,500 TESS stars for them. This was the only good candidate left at the end.

## Methods
We measured the dips one by one in the raw images from four TESS sectors. For comparison, we made the same measurement at 18 other points in the orbit, where any variation is just noise. A second analysis with separate code found the same pattern.

## Results
In January 2021 (sector 34), the dips varied 2.7 times more than noise. The deepest reached about 1%. A week earlier, seven in a row were missing, with good data at every one. Averaged together, those seven measure −0.07 ± 0.04%, so any dips hiding there were shallower than about 0.07% on average (2σ), a quarter of the sector's usual depth.

| TESS sector | Average depth | Dip-to-dip variation | Noise per dip |
|---|---|---|---|
| 7 (2019) | 0.11 ± 0.02% | 0.112% | 0.093% |
| **34 (2021)** | **0.27 ± 0.04%** | **0.262%** | **0.097%** |
| 61 (2023) | 0.10 ± 0.02% | 0.131% | 0.087% |
| 88 (2025) | 0.05 ± 0.01% | 0.089% | 0.093% |

The errors on average depth include the dip-to-dip variation. Even so, a single fixed depth does not fit the four sectors.

- **Shape:** the dips last about 0.8 hours and look symmetrical within the errors. In sector 34, the light lost in the hour or so after a dip, compared with before it, is −0.01 ± 0.01%.
- **Odd and even dips:** they match overall, differing by 0.02 ± 0.02%. Sectors 34 and 61 each differ by about 2σ, in opposite directions.
- **Position:** in sector 34 the missing light comes from the star itself, to about 1 arcsecond.

We chose the star from sectors 7 and 34. The dips then appeared on schedule in sector 61, and more weakly in sector 88.

## Discussion
The strong variation is in one sector, so this is still a candidate. We found no sign of a dust tail, but a very short or very long, faint one could be missed. The main alternative is a faint, fast-spinning red dwarf hidden beside the star, with dust or gas trapped around it. We found no X-rays, extra ultraviolet light or obvious flares, but a faint one could escape all three. Gaia DR4 velocities rule out a second star circling this one every 10.4 or 20.9 hours, and a white dwarf with rubble should be far brighter in ultraviolet than GALEX saw.

The best test is to watch several dips in two colours, because fine dust blocks more blue light than red. A spectrum or sharp imaging would check for the red dwarf. The star is well placed from January to April.
