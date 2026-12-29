---
id: huang-decam-distant-body-candidates
name: 451 distant Solar System candidates from the DECam archive
batch_count: 451
short_description: 451 candidate worlds beyond Neptune found by an AI-written search of public telescope images
claim: 'An AI-written search of public DECam archive images (2013 to 2026) links 451 candidate distant Solar System bodies: 144 firm and 307 leads. On 2026-12-29, 49 of them match objects that now have MPC designations, and 402 match none; those 402 remain candidates.'
claim_type: new discovery
status: candidate
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
moving: true
discoverer: Zesen Huang (@huangzesen)
discovered_date: '2026-11-25'
viewer: solar-orbit
identifiers:
- Candidates between C009 and C999 of huangzs/decam-tno-candidates (full list in catalog.csv)
summary_rows:
- label: objects
  value: '451: 144 firm, 307 leads'
- label: MPC match
  value: 49 designated by 2026-12-29
  dim: 402 without a match
- label: outside audit
  value: 16 confirmed, 32 supported, 65 probable, 336 unconfirmed, 2 known
  dim: V. Mathur, 2026-12-12; not re-checked by us
- label: other finders
  value: 103 also found by another searcher
  dim: named in catalog.csv
viewer_data:
  orbits_file: findings/code/huang-decam-distant-body-candidates/catalog.csv
reproduce:
  command: null
  files:
  - path: findings/code/huang-decam-distant-body-candidates/catalog.csv
    label: '451 bodies: evidence, orbit, H, arc, MPC match, other finders, audit verdict'
  repo: null
  data_inputs: 'Positions, orbits, ephemerides and evidence for each body: https://huggingface.co/datasets/huangzs/decam-tno-candidates. Images: NOIRLab Astro Data Archive.'
credit:
  observed_by: DECam observing programmes at the CTIO Blanco 4-m telescope; other surveys used for checks are named per body in the dataset
  measured_by: 'Zesen Huang (@huangzesen; X: x.com/zesenhuang) and the OpenRSI Astronomy team, with AI agents (mainly Claude)'
  found_by: 'Zesen Huang (@huangzesen; X: x.com/zesenhuang) and the OpenRSI Astronomy team, with AI agents (mainly Claude). 103 bodies are also in the lists of other searchers, mainly G. Cerati and P. Barbaste, as matched by V. Mathur; several of those lists were public first. C347 is MFTNO1, found first by Shapley. Audit verdicts: Varun Mathur, doi:10.5281/zenodo.25129038 (CC BY 4.0).'
contact: https://x.com/zesenhuang
data:
  survey: DECam (NOIRLab Astro Data Archive)
  release: Public archive images, 2013 to 2026
  usage_rules: Public data. Our catalogue is CC BY 4.0.
known_check:
  date: '2026-12-29'
  sources:
  - MPC Distant.txt (10,438 orbits, 2026-12-29)
  - Audit by V. Mathur (Skydex decam-ai-tno-list-audit-510)
  - MPCORB, ITF and SkyBoT (November to December 2026)
  result: '49 bodies match designated objects: 48 found within 10 arcmin of the MPC prediction with agreeing orbit and brightness (0 to 1 chance matches when our positions are shifted along the ecliptic), and 1 (C164 = 2026 XB1) taken from the audit. Looser possible matches are not marked.'
reported_to: Six of the 451 are marked as reported to the MPC; the rest are not reported by us.
---

## Plain-language summary
Software written by AI agents searched old public telescope images for slow-moving dots far beyond Neptune. It found 451 candidate bodies, and 49 of them now match objects in the official catalogue.

## Introduction
Many distant bodies were photographed by chance and never noticed. This list collects ours, so that others can check, observe or rule them out.

## Methods
The program links faint detections from different nights into one orbit, and its recall was measured on known bodies. Candidates were then compared with exposures the search had not used, with fixed stars and galaxies, and with MPC files. On 2026-12-29 we compared predicted positions, orbits and brightness with every distant object on the MPC list. Shifting our positions along the ecliptic as a control gave 0 to 1 matches, against 48 real ones.

## Results
| Group | Bodies | Now designated |
|---|---|---|
| Firm (seen in another archive, linked over more than a year, or reported) | 144 | 14 |
| Leads (weaker evidence) | 307 | 35 |

The designated bodies are marked in the catalogue and are not claimed as new. An independent audit by Varun Mathur rated 16 of the 451 confirmed, 32 supported, 65 probable, 336 unconfirmed and 2 known. Those verdicts are Mathur's, and we have not re-checked them.

## Discussion
**We have not measured the false-link rate of the leads**, so some of the 307 may be chance alignments. The audit also rated some orbits implausible.

We left out 59 of the 510 bodies in the [full dataset](https://huggingface.co/datasets/huangzs/decam-tno-candidates): 12 duplicates, 16 without published positions, 25 where one of our checks went against or doubted the link, 3 without a full orbit, and 3 whose match to another team's candidates is still being checked. New images on two nights about a month apart would settle most candidates.
