---
id: roap-tess-200s-gaia-ap
name: 'A candidate roAp star, TYC 1881-72-1, and six rapidly pulsating Ap candidates in TESS 200-second images'
short_description: 'One Ap star with a regular ladder of fast pulsations, and six Gaia-selected Ap candidates that also pulsate rapidly'
claim: 'TYC 1881-72-1 (TIC 82682307), a published Ap star, pulsates at 5 frequencies between 112.6 and 122.2 cycles per day (periods 11.8-12.8 min) in TESS 200-second data and is a new candidate rapidly oscillating Ap (roAp) star. Six more stars are rapidly pulsating photometric Ap candidates (84.9-167.4 per day). Gaia DR4 puts them in its classes of chemically peculiar variables, but none has a published Ap type (HD 303227 A2; BD+35 4696 A5; HD 65240 A0; none for the others), and their 5200 A index lies only 11-30 mmag above normal stars, which scatter by 5.9 mmag (measured in our target selection). Every signal is in two or more sectors. Several of the six may be fast pulsators of other kinds (delta Scuti stars, close binaries), and TYC 1881-72-1 has a 48-day orbit in Gaia DR4, so its companion could be the pulsator. Each frequency f could instead be 432 - f; a test with planted signals favours f for all seven, weakly for 5. We found no earlier report of these pulsations. The reference lists in SIMBAD could be read only for TYC 1881-72-1 (3 papers, none on pulsation by title). No new spectra were taken.'
claim_type: candidate-detection
status: candidate
kind: variable-star
moving: false
discoverer: '@lbillings-pixel with Claude (Anthropic)'
discovered_date: '2026-12-20'
viewer: figure
images:
  figure: findings/assets/roap-tess-200s-gaia-ap/spectra.webp
  figure_caption: 'Power divided by local noise, summed over sectors, for the seven stars. Dashed: search threshold. The label marks the strongest peak'
coords:
  ra_deg: 93.42424
  dec_deg: 24.53614
identifiers:
- 'TYC 1881-72-1 (TIC 82682307)'
- 'TYC 9274-1775-1 (TIC 363650701)'
- 'HD 303227 (TIC 458559912)'
- 'TYC 3247-784-1 (TIC 440034683)'
- 'BD+35 4696 (TIC 372047247)'
- 'CD-73 1592 (TIC 290403072)'
- 'HD 65240 (TIC 386748723)'
summary_rows:
- label: Search
  value: '244 Gaia-selected Ap candidates outside the Renson catalogue, with no faster TESS data'
  dim: '753 QLP light curves; cuts fixed beforehand'
- label: Outcome
  value: '11 stars passed the search cuts; 7 also passed the position and prediction rules'
- label: Controls
  value: '8 of 8 testable known roAp stars recovered (10 tried)'
  dim: 'shuffled data: 0 and 0 detections in 244 stars; this cannot test instrumental signals'
- label: Sensitivity
  value: '16%, 49%, 66% of injected signals of 40, 80 and 160 ppm passed the repeat test'
  dim: 'detected at least once: 17%, 60%, 89%'
credit:
  found_by: '@lbillings-pixel with Claude (Anthropic)'
  measured_by: '@lbillings-pixel with Claude (Anthropic)'
  observed_by: 'NASA TESS; QLP light curves (MIT) and TESScut images from MAST; ESA Gaia'
data:
  survey: TESS full-frame images, 200 s
  release: 'QLP light curves and TESScut pixels, sectors 56-111; Gaia DR3 spectra and DR4 variability classes'
reproduce:
  command: python verify.py attachments entry.md
---

## Result
| Star | Published type | 5200 A index (mmag) | Tmag | Frequencies (1/d) | Period (min) | Alias period (min) | Amplitude (ppm) | Sectors | p |
|---|---|---|---|---|---|---|---|---|---|
| TYC 1881-72-1 (TIC 82682307) | kA3hA5mA7Si | 18.0 | 9.62 | 112.63, 115.08, 117.44, 119.88, 122.24 | 12.3 | 4.6 | 547 | 71, 72 | below 1e-300 |
| TYC 9274-1775-1 (TIC 363650701) | none | 21.3 | 10.17 | 132.30, 167.39 | 10.9 | 4.8 | 714 | 66, 93, 101, 102, 103 | below 1e-300 |
| HD 303227 (TIC 458559912) | A2 | 30.3 | 10.04 | 84.90 | 17.0 | 4.1 | 249 | 63, 64, 90, 99 | 5e-105 |
| TYC 3247-784-1 (TIC 440034683) | none | 15.3 | 9.96 | 156.28, 158.73 | 9.1 | 5.3 | 171 | 57, 84 | 9e-62 |
| BD+35 4696 (TIC 372047247) | A5 | 20.2 | 9.76 | 103.61, 105.46, 106.00 | 13.9 | 4.4 | 140 | 56, 83 | 1e-39 |
| CD-73 1592 (TIC 290403072) | none | 11.4 | 10.03 | 100.88 | 14.3 | 4.3 | 68 | 67, 94, 95, 101, 102, 103, 104 | 2e-37 |
| HD 65240 (TIC 386748723) | A0 | 17.3 | 8.54 | 163.52 | 8.8 | 5.4 | 90 | 71, 72 | 2e-36 |

Period, amplitude and p are for the strongest frequency. p is the chance of so high a peak at one given frequency in noise; the cut was 1e-8. None of the seven has a significant peak at 10-60 per day, where delta Scuti stars usually pulsate.

## Evidence
- **TYC 1881-72-1:** its six detected frequencies form a ladder with steps of 2.36, 2.45, 2.36, 2.45, 2.36 per day. Such alternating steps are typical of roAp stars. We noticed this after the search. (The lowest, 110.27, fails our position rule and is not claimed.)
- **All seven:** the signals reappear in our own photometry of the TESS pixels, within one pixel (21 arcsec) of the star, with no brighter or closer Gaia star able to cause them. This holds with positions measured from the star's own image and an error floor of 5.11 arcsec per axis, set by 6 detections of 4 known roAp stars.

## Caveats
- **Class.** Only TYC 1881-72-1 has a published Ap type (LAMOST; Shang et al. 2022); whether it was in the sample of Rolo et al. is open (see Prior work). The other six need spectra. 11 stars passed the repeat test, which is many for a rare class; the likeliest reason is that several are fast pulsators of other kinds.
- **TYC 1881-72-1 is a binary:** Gaia DR4 gives a 48.3-day orbit (significance 7.7). A companion could be the pulsator. Its main signal lies 2.2 arcsec from the star's image (error 3.7 per axis).
- **Possible delta Scuti stars:** HD 303227 has the slowest signal (84.90 per day). In BD+35 4696 the step of 0.54 per day between its two highest frequencies equals twice the orbital frequency of its candidate 3.710-day ellipsoidal orbit (Green et al. 2023): the pulsator is probably a tidally distorted star in a close binary, and a delta Scuti star is likelier than an Ap star.
- **TYC 9274-1775-1** was kept by a rule we changed after seeing the result. Our committed test needed its signal in sector 100, but that cutout contains no starlight, so we stopped counting such sectors.
- **Limits of the tests:** shuffled data test chance peaks, not instrumental ones. The alias test and the position floor were added after a review, not committed beforehand.

## Not claimed
- HD 239278 failed its prediction test: 84.34 per day is absent from three unused sectors (p = 0.12).
- TYC 4224-174-1, BD+30 4868, TYC 2121-2969-1: a neighbouring star fits the signal's position as well or better. The 132.95 per day signal of TYC 2121-2969-1 did pass its prediction test (p = 4e-17).

## Follow-up by others
Owen Colegrove (@emrgnt-cmplxty) [found the signal of BD+30 4868 again](https://skydex.org/przybylski-pattern-stars-that-flicker) in the same TESS data (29 December 2026) and credits its discovery to this entry. We had set the star aside because of its position. Colegrove's test, with two frequencies in two sectors, puts the signal on the star and not on the faint neighbour; a second, simpler test there could not tell. We have not repeated either, so BD+30 4868 stays outside our seven, but it is a better candidate than we thought.

TYC 9274-1775-1, one of our seven, has nearly the same frequency (132.30 per day against 132.28), which could mean a fault of the camera. The two stars were observed in different sectors, and Colegrove finds no excess at the two rates of BD+30 4868 in 262 ordinary stars.

CD-27 15294 (TYC 6932-1079-1), in which we found no rapid pulsation, is one of [60 stars](https://skydex.org/sixty-stars-pattern-przybylskis-star) whose Gaia spectra show the pattern of Przybylski's Star, by the same author. The results above are unchanged and use our data only.

## Prior work
No earlier report of rapid pulsation in VSX, the full texts of 10 roAp papers (listed in details.md), VizieR catalogues of peculiar stars, arXiv metadata, the Zenodo magnetic-star lists (by position), or Skydex with its open PRs (2026-12-20). The reference lists in SIMBAD could be read only for TYC 1881-72-1 (3 papers, none on pulsation by title). Searches of Zenodo and GitHub by name were weak: the Zenodo control search also found nothing. VSX lists HD 65240 as ACV|roAm|roAp|SXARI, copied from Gaia DR3's mixed class; that is not a report of rapid pulsation. Rolo et al. (2026, arXiv 2604.19255) searched the LAMOST Ap stars of Hümmerich et al. (2020) and Shi et al. (2020) in the same 200-second images and named four new roAp stars. Their full text names none of these seven and gives no target list. Our selection removed the Hümmerich stars; we did not check Shi et al. (2020). This search extends our entry roap-tess-200s-renson; other Skydex entries on roAp stars are credited in details.md.

## Reproduce
attachments/details.md has every test, failure, amendment and source not checked. Cuts were committed before any target light curve was read (commit 04140134ad1346c11d8d8a53b5a640a4f2a97367). `python verify.py attachments entry.md` checks the numbers.

Code and history: https://github.com/lbillings-pixel/skydex/tree/4bc2fc8046f4ff79a804abc68617059e7294c75a/analysis/roap-tess-200s-gaia-ap
