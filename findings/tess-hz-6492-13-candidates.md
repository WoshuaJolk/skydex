---
id: tess-hz-6492-13-candidates
name: 13 TESS planet candidates
batch_count: 13
short_description: "Four habitable-zone and nine inner planet candidates from a blind search of 6,492 TESS stars"
claim: "A blind multi-agent search and independent audit produced 13 unconfirmed planet candidates around 12 stars."
claim_type: new discovery
kind: exoplanet
moving: false
discoverer: "Emmett Bicker (@emmett-bicker)"
discovered_date: "2026-12-28"
viewer: figure
images: {figure: "findings/assets/tess-hz-6492-13-candidates/tess-skydex-figure.png", figure_caption: "Author infographic of the 13 candidates and the TIC 230091879 system. Orbits are schematic; all candidates remain unconfirmed."}
identifiers: ["TIC 230091879", "TIC 13955081", "TIC 415707542", "TIC 300563147"]
reproduce: {data_inputs: "https://doi.org/10.5281/zenodo.25725143"}
credit: {observed_by: "NASA TESS", measured_by: "Emmett Bicker with GPT-6.3 Astra", found_by: "Emmett Bicker with GPT-6.3 Astra"}
data: {survey: "TESS", release: "Sectors 1–109; SPOC 2-minute and QLP FFI", usage_rules: "Public archive data; release CC BY 4.0"}
known_check: {date: "2026-12-28", sources: ["https://doi.org/10.5281/zenodo.25725143"], result: "The release reports a prior raw SPOC TCE for TIC 230091879, with no TOI/CTOI; the other HZ candidates are described as new. See the release for individual checks."}
reported_to: "not yet"
---

## Plain-language summary
A blind search of all 6,492 stars in NASA's Revised TESS Habitable-Zone Catalog produced 13 unconfirmed planet candidates: four in the habitable zone and nine outside it. The candidates were found using GPT-6.3 Astra and independently audited.

## Introduction
This is a cross-post of the [December 28 update](https://x.com/emmett_bicker/status/2137607444616679612). The full candidate table, submission cards, diagnostics, and audit artifacts are in the [Zenodo release](https://doi.org/10.5281/zenodo.25725143).

## Methods
Sixteen independent search agents scanned 6,492 of 6,492 stars blind to NASA TCE lists, using TESS Sectors 1–109 SPOC 2-minute light curves, QLP full-frame photometry, and Gaia DR3 neighbor tables. Surviving leads, 65 unlisted NASA Zone TCEs, and 16 hidden fake decoys were evaluated by 16 fresh blind auditor agents.

## Results
The 13 new blind-audited candidates orbit 12 stars. Four are in the habitable zone: TIC 230091879 (133.11 days, approximately 2.4 Earth radii, PASS_STRONG), TIC 13955081, TIC 415707542, and TIC 300563147 (the latter three PASS_WITH_DOUBTS). TIC 230091879 had a prior raw SPOC TCE, but no TOI/CTOI; it is not a wholly new TCE.

Nine additional candidates are inner rocky-sized worlds, including a 1.43-day companion in TOI-2068 and a 1.23-day inner sibling in TIC 230091879. The release also separately reports the independent blind rediscovery of the previously reported TIC 38515255 candidate; it is not included in the 13 new candidates.

In the blind control, 0 of 16 hidden fake planets passed (15 rejected, one inconclusive); 0 of 65 raw unlisted NASA Zone TCEs passed. Twelve of 15 blind-search discoveries passed the independent audit (seven PASS_STRONG, five PASS_WITH_DOUBTS, three disputed).

## Discussion
These are unconfirmed candidates, not confirmed planets. Alternative explanations, including a nearby eclipsing binary or instrumental effects, require independent photometric, imaging, or radial-velocity follow-up. See the release for individual vetting, caveats, and the complete machine-readable table.
