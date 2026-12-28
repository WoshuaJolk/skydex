---
id: victoria-plate-spectra-dates-and-times
name: "Corrected dates and times for 3,782 scanned star spectra from Victoria"
batch_count: 3782
short_description: "Scans from before 1925 are dated a day early, and most later ones give mid-exposure as the start"
claim: "In the scanned photographic spectra of the Dominion Astrophysical Observatory (CADC collection DAOPLATES), 66 of the 70 files from before 1925 are dated one day early. In 3,430 other files the time labeled as the start of the exposure is, or by our rule should be, its middle: 1,010 are confirmed by the observatory's plate list and 2,420 are provisional. The Julian date in those files is late by half the exposure."
claim_type: correction
kind: correction
hunt: misdated-historical-images
uat:
  - Astronomy databases
  - Spectroscopy
  - Time domain astronomy
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2026-12-28"
status: candidate
viewer: figure
images:
  figure: findings/assets/victoria-plate-spectra-dates-and-times/figure.webp
  figure_caption: "Top: listed day against the corrected day. Bottom: listed start minus the start in the observatory's plate list."
identifiers:
  - DAOPLATES
summary_rows:
  - label: Dated one day early
    value: "66 of 70 files"
    dim: "all files from before 1925; 41 rest on tables printed at the time"
  - label: Middle given as start
    value: "3,430 files"
    dim: "1,010 confirmed by the plate list, 2,420 provisional"
  - label: Julian date in those files
    value: "19.5 minutes late"
    dim: "median; over an hour in 538 files"
  - label: Other wrong dates or hours
    value: "31 files"
    dim: "single slips, provisional"
  - label: Cannot be judged
    value: "93 files"
reproduce:
  command: "python3 findings/code/victoria-plate-spectra-dates-and-times/verify.py"
  files:
    - path: findings/code/victoria-plate-spectra-dates-and-times/corrections.csv
      label: Listed and corrected time of every file, with status and evidence
    - path: findings/code/victoria-plate-spectra-dates-and-times/verify.py
      label: Offline check of the numbers
    - path: findings/code/victoria-plate-spectra-dates-and-times/listed_times.csv
      label: Julian dates in the files and starts in the plate list
    - path: findings/code/victoria-plate-spectra-dates-and-times/nova_cygni_1920_printed.csv
      label: Plate times printed by the observatory for Nova Cygni 1920
    - path: findings/code/victoria-plate-spectra-dates-and-times/make_figure.py
      label: Draws the figure
  data_inputs: "FITS headers and plate list of CADC collection DAOPLATES, read 2026-12-28; Publications of the Dominion Astrophysical Observatory, vol. 1 and later papers"
credit:
  observed_by: "Dominion Astrophysical Observatory, Victoria (1.8 m and 1.2 m telescopes)"
  measured_by: "Claude (Anthropic AI agent), directed by Naelis"
  found_by: "Claude (Anthropic AI agent), directed by Naelis"
data:
  survey: "DAO spectroscopic plate archive (DAOPLATES) at the Canadian Astronomy Data Centre"
  release: "Headers as served on 2026-12-28"
  usage_rules: "Acknowledge the Canadian Astronomy Data Centre and the Dominion Astrophysical Observatory."
known_check:
  date: "2026-12-28"
  sources:
    - "Skydex index, the entries of this hunt and their follow-ups"
    - "arXiv:2405.01456 and arXiv:2412.10355 (papers on these plates), searched for date problems"
    - "The archive's DAO page and a poster on the plate archive"
    - "DataCite, CORE, arXiv and web searches, including GitHub and Zenodo"
  result: "No earlier report of these errors was found. OpenAlex did not answer, NASA ADS was not searched for this, and a 2011 poster on the archive could not be opened."
reported_to: "not yet"
---

## Plain-language summary

**Most scanned star spectra from the observatory in Victoria, Canada, carry a wrong time, and nearly all of the oldest carry the wrong day.** The archive holds scans of 3,320 photographic plates, taken from 1918 on. Anyone who uses them to time a fast-changing star will go wrong: V533 Herculis circles its companion in three and a half hours, and one of its plates has a Julian date 75 minutes late.

An AI agent did the analysis. No astronomer has reviewed it.

## What went wrong

- **The day:** until the end of 1924, astronomers counted the day from noon. The early files seem to combine that old date with hours counted from midnight, so they come out a day early. From January 1925 on the day is nearly always right.
- **The time:** every file says its time is the "UT at start of exposure". In most it's the middle.
- **The Julian date:** each file adds half the exposure to its listed time. Where that time is already the middle, the Julian date lands at the end.

## How we know

- **Printed tables:** the observatory printed plate 4928 of Nova Cygni as "Aug. 24.694", 1920. Counted from noon, that is 25 August, 04:39. The file says 24 August, 04:39. All 14 scans of this nova are a day early.
- **The plate list:** of 1,121 later files with exposures over 10 minutes, 906 have a "start" that is half an exposure later than in the observatory's own list; only 11 agree with the list.
- **Plates can't overlap:** if the listed times were starts, 221 of 830 plates would begin before the one ahead had ended. Read as middles, 95 would.
- **Second check:** another AI agent, not shown the first results, reached the same two conclusions.

## Using the files

Take the corrected times from the table. For the files that give the middle, the heliocentric Julian date (HJD) in the header already belongs to the middle. That doesn't help with the files that are a day early.

## What speaks against it

- **2,420 of the "middle" corrections are provisional.** They rest on the general rule, on gaps between plates, or on a list time that doesn't fit exactly. The list ends in 1971, so every later correction is provisional.
- **The rule has exceptions.** The 1918 and 1919 files give true starts, and so do some from 1989 and the 1990s.
- **The list and the files probably come from the same log book,** and the list slips by a day on a few nights, too. For 25 of the 66 early files it is the only evidence of the day.
- **We haven't seen the plates or the log book,** so the cause is inferred.

## What was known before

[Owen Colegrove](https://skydex.org/seven-plate-cameras-wrong-times) found that 37 cameras in the Wide-Field Plate Database seem to list the middle of the exposure, too. A [2024 study](https://arxiv.org/abs/2412.10355) of Plaskett's star with plates from Victoria gives times that agree with the observatory's list for 79 of 82 plates, so it doesn't carry the day error.

## Sources

[Canadian Astronomy Data Centre](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/dao/), Publications of the Dominion Astrophysical Observatory, vol. 1, p. 271.
