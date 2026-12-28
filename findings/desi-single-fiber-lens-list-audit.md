---
id: desi-single-fiber-lens-list-audit
name: "In our test, 57 of 245 high-probability DESI lens candidates fit another reading of their public spectra better"
short_description: Two tests flag 57 and 60 of 245 high-probability DESI lens candidates, 41 in both; some may still be lenses
claim: "The DESI single-fiber list (Karp et al. 2026) gives each candidate a foreground galaxy and an [O II] line from a galaxy behind it. We tested 245 candidates with published lens probability above 0.9 on public DESI DR1 spectra, with a rule fixed before we had looked at any result for them. It flags 57 (23%, 95% counting range 18-29%) as not fitting that reading. In 28, the line fits H-alpha, [N II], [O III] or H-beta of a galaxy at another redshift; 21 of these still lie behind the foreground galaxy, so lensing stays possible. In 25, one object, usually a quasar, fits better than the published pair; in 22 of these the published [O II] redshift stands and the foreground galaxy is in doubt. The other 4 are assigned to the foreground galaxy itself, an unreliable class. A second test, changed after its first results on these rows, flags 60, 41 of them the same (17%). With a stricter line cut our rule would flag 47 (19%). The authors worked from DR2 spectra, which are not public yet and can be deeper; they were not asked. Earlier work had warned that quasar lines can be taken for [O II] (McArthur et al. 2026) and that the standard templates do not cover all reddened quasars (Bailey et al. 2026)."
claim_type: catalogue audit
kind: catalogue-correction
uat:
- Strong gravitational lensing
- Redshift surveys
- Quasars
- Astronomy data analysis
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/desi-single-fiber-lens-list-audit/figure.webp
  figure_caption: "Top: DESI spectrum of a candidate whose published [O II] line is H-alpha of a galaxy at redshift 0.154. Middle: a candidate that is a quasar at the published source redshift; the published foreground galaxy at 0.204 is not needed. Both smoothed. Bottom: how many of the 245 rows each test flags, by class."
identifiers:
- doi:10.5281/zenodo.20616755
summary_rows:
- label: Probability above 0.9, flagged by our rule
  value: 57 of 245 (23%, 18-29%)
  dim: rule fixed before results for these rows were looked at; counting error only; 19% with a stricter line cut
- label: Line of another galaxy
  value: 28 of 245
  dim: 21 still behind the foreground galaxy, lensing possible (36 of 45 in the second test)
- label: One object, usually a quasar
  value: 25 of 245
  dim: in 22 the published source redshift stands
- label: Second test, same rows
  value: 60 of 245, 41 in common
  dim: rules changed after its first results (43 flagged, 25 in common)
- label: Probability 0.9 or below, our rule only
  value: 34 of 505 (6.7%, 4.7-9.3%)
  dim: also not looked at before the rule was fixed
reproduce:
  command: 'cd findings/code/desi-single-fiber-lens-list-audit/ && uv run python check_numbers.py && uv run --with numpy python measure_examples.py'
  files:
  - path: findings/code/desi-single-fiber-lens-list-audit/README.md
    label: What each file is, definitions, controls, slips and failed predictions
  - path: findings/code/desi-single-fiber-lens-list-audit/rows.csv
    label: All 2,144 DR1 rows with both classes and redshifts
  - path: findings/code/desi-single-fiber-lens-list-audit/check_numbers.py
    label: Recomputes the quoted counts and ranges
  - path: findings/code/desi-single-fiber-lens-list-audit/examples.csv
    label: The two DESI spectra in the figure
  - path: findings/code/desi-single-fiber-lens-list-audit/measure_examples.py
    label: Line positions in the two spectra
  - path: findings/code/desi-single-fiber-lens-list-audit/make_figure.py
    label: Draws the figure
  - path: findings/code/desi-single-fiber-lens-list-audit/rule/PLAN.md
    label: Test plan with the rule, as fixed beforehand (scripts and the recheck in the same folder)
  - path: findings/code/desi-single-fiber-lens-list-audit/second_test/PLAN.md
    label: Plan of the second test (scripts in the same folder)
  repo: null
  data_inputs: 'The public list (Zenodo 20616755), DESI DR1 spectra (SPARCL) and DR1 QuasarNet files. Only the two example spectra are attached.'
credit:
  observed_by: DESI Collaboration
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: "Haden Wasserbaech, working with Claude AI agents. The candidates, their redshifts and probabilities are from Karp et al. 2026 (ApJ 999, 198; arXiv:2512.04275)."
data:
  survey: DESI
  release: DESI Data Release 1 spectra and QuasarNet files; list of 4,089 candidates, Zenodo 20616755
  usage_rules: 'Public data. DESI DR1: DESI Collaboration et al. 2026, AJ 171, 285 (CC BY 4.0; acknowledgement text at data.desi.lbl.gov/doc/acknowledgments), read through SPARCL, NSF NOIRLab. List, with its Legacy Surveys and WISE photometry: Karp et al. 2026 (CC BY 4.0). Redrock templates: Bailey et al. 2026 (arXiv:2611.23636). QuasarNet: Busca & Balland 2018 (arXiv:1808.09955), Farr et al. 2020, Green et al. 2025. Earlier lenses: lenscat (Vujeva et al., arXiv:2406.04398), mostly from Talbot et al. 2021, and the Euclid DR1 lens catalogue ECLIPSE (Zenodo 19654904).'
known_check:
  date: '2026-12-26'
  sources:
  - 'Karp et al. 2026 (arXiv:2512.04275, version 2) and both versions of its Zenodo record'
  - ADS (full text and the four citing papers it lists), arXiv, Zenodo, GitHub code, VizieR
  - Skydex entries and pull requests
  result: "No correction of these readings and no count of misread rows found. The list was reissued once: the paper and the first Zenodo version (17795798, 2025-12-03) have 4,110 rows; the second (20616755, 2026-06-09, used here) has 4,089, because 21 targets were listed twice. The authors expect 2,165 of 4,110 candidates (53%) to be lenses; that number covers chance alignment, not misread lines. The kind of error is known: the Redrock paper (Bailey et al. 2026) says that its quasar templates do not capture the full diversity of highly reddened quasars, and McArthur et al. 2026 (ApJ 1006, 147), who searched DESI for quasars acting as lenses, warn that quasar lines can be misidentified as [O II]. Seven DR1 rows named in Skydex entries or their tables (DESI-269.5230+65.4398, DESI-266.5580+66.4778, DESI-139.8994+66.7322, DESI-011.6230+04.9418, DESI-211.3522+05.0641, DESI-257.3700+38.4671, DESI-253.9569+34.1984) are not flagged by our rule. The authors were not asked."
reported_to: not yet
---

## Plain-language summary
When one galaxy sits exactly behind another, gravity can magnify it. DESI's team found thousands of candidates in single spectra: one galaxy's light plus a line of glowing oxygen, [O II], from another behind it. We tested 245 of those with a high published lens probability. Our rule finds 57 whose public spectrum fits another reading better; a second test finds 60, and 41 are in both. Some of these could still be lenses.

## Results
The published probability is the chance of lensing if both redshifts are right. Above 0.9, 713 candidates have a DR1 spectrum; for these 245, no result had been looked at when our rule was fixed. The second test is separate code with its own thresholds.

| Reading | Our rule | Second test |
|---|---|---|
| Line of another galaxy, other redshift | 28 | 45 |
| One object, not two | 25 | 14 |
| Line of the foreground galaxy | 4 | 1 |
| Flagged | 57 | 60 |

- **Another galaxy's line** is the firmest class: each row shows at least two more lines (partner lines) where a galaxy at the new redshift should have them, and the second test agrees on 24 of the 28.
- **One object**: in 22 of 25 the published [O II] redshift stands, but belongs to the object that gives most of the light, usually a quasar. The second test agrees on 13. Two signs outside both tests point to quasars (the colour was a check while the rule was built): WISE colour W1-W2 above 0.8 in 24 of the 25 (13 of 188 unflagged rows) and a point-like image in 23 (7 of 188).
- **Line shape**: the authors kept only lines that fit a close pair, as [O II] should. A pair fits better than one line in 110 of 171 measurable unflagged rows, but in 6 of these 28. Two of the 6 flags are weak (`note` in `rows.csv`).

## What stands
Our rule does not contradict 188 of the 245 rows, nor 471 of 505 at probability 0.9 or below. The authors write that the purity of the list "is difficult to evaluate quantitatively" and see "evidence that the purity is quite high". This entry adds a count for one part of it.

## Ruled out

| Other explanation | Why not |
|---|---|
| Partner lines match by chance | Scrambled line patterns pass in 1.0% of trials, the real one in 12% of rows |
| A coding error | Separately written code for the same rule flags 56 of the 57 and no other row |
| The rule rejects real lenses | It flags 2 of 150 DR1 rows in earlier lens lists: DESI-119.4754+43.2316 (probably wrongly; the only one flagged of the 53 not used to build the rule) and DESI-121.6031+38.2032 (open). A weak control: 100 of the 150 also come from single spectra (Talbot et al. 2021); none of the other 50 is flagged |

## Limits
- The classes use spectra only. Nothing here confirms or excludes a lens.
- The range 18-29% is counting error only. The share also depends on the cut: asking for two partner lines at 4 sigma, not one at 4 and one at 3, would flag 47 rows (19%). Both tests agree on 41 (17%).
- By eye (an AI agent), 53 of the 57 looked misread. Of 30 unflagged rows, one did, one showed no line and six were unclear.
- In 11 of the 25 one-object rows, at least one measurement hints at light from the published foreground galaxy, so a quasar behind a faint galaxy is possible.
- The second test uses the same spectra and Redrock templates. As first run it flagged 43 (none as one object), 25 shared with our rule. Its rules were then changed.
- The list was made from DR2 spectra, not public on 2026-12-26. DR1 spectra can have fewer exposures; 1,945 candidates have none. We tried a rougher test on those, using the authors' published plots; it is not counted here.
- The foreground-line class is unreliable: the second test gives 3 of the 4 to another galaxy.

## Corrections

- 2026-12-27: The title, short description and summary said "about a quarter". The title now gives the count of our own rule (57 of 245); the other two give the counts of both tests (57 and 60, 41 in both). The claim now says that the authors used DR2 spectra, which are not public yet, and names earlier warnings. The measurements are unchanged.
