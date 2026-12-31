---
id: jwst-7700-tiles-t1-t3
name: 'Nine candidate TNOs in two more tiles of public JWST GO 7700 images'
short_description: 'Nine unconfirmed slow movers near AB 27.6-29.9 in three epochs of public JWST NIRCam images; 4-day arcs'
claim: '9 candidate trans-Neptunian objects, not matched to any catalogued object we checked, in two tiles of public JWST GO 7700 images. 4-day arcs: distances are approximate and the orbits are not secure. F150W2 magnitudes 27.6-29.9 (AB), matched-filter S/N 14-130. Fitted distances from JWST are 41-46 au for seven, and about 61 and 85 au for two. None matches an object in the Minor Planet Center files of 29 and 30 December 2026. The observations belong to the GO 7700 team (PI D. Trilling).'
claim_type: candidate-detection
status: candidate
kind: tno
moving: true
discoverer: '@lbillings-pixel with Claude (Anthropic)'
discovered_date: '2026-12-19'
viewer: figure
images:
  figure: findings/assets/jwst-7700-tiles-t1-t3/candidates.webp
  figure_caption: 'Stacks of the exposures of epochs 1, 2 and 3 along each fitted orbit, then the stationary sky at the epoch 2 position. 31 x 31 pixels (0.95 arcsec) each. White: outside the detector'
coords:
  ra_deg: 210.990854
  dec_deg: -11.594932
  epoch_mjd: 61235.93015
identifiers:
- JWST GO 7700 (observations 1-6; visit 001)
summary_rows:
- label: Data
  value: '768 public F150W2 calibrated exposures; two tiles, three epochs each within 3.8 days (July 2026)'
  dim: 'a third tile is the entry jwst-7700-deep-tno-stack; the fourth was not searched'
- label: Candidates
  value: '9: AB 27.6-29.9, 41-85 au'
  dim: 'S/N 14.3-129.5 (matched filter), 14.1-126.9 (forced photometry)'
- label: Known object
  value: 'T1-1 is 2023 BD23 (JPB16): recovered, not counted'
  dim: 'one orbit fits its positions of 2023 and 2026 within 0.003 arcsec (follow-up of 31 December)'
- label: False-alarm test
  value: '1 false link in 124 displaced-epoch trials at the cut of S/N 12: 0.008 per tile (below 0.04 at 95%)'
  dim: 'cut fixed beforehand; highest false link 12.05, weakest candidate 14.3'
- label: Blind image check
  value: 'real links 10/10 pass, injected 19/20, blank 0/20'
  dim: 'judge did not know which was which; JPB16 is among the real links'
- label: Depth
  value: '50% of all injected objects recovered at AB 28.9 (T1) and 28.9 (T3)'
  dim: '2400 injected over the tile, gaps and edges included. Of those on a detector in the middle epoch, 50% at 29.1 and 29.3, and only 62% and 68% of the bright ones (AB 26.5-28.5)'
credit:
  found_by: '@lbillings-pixel with Claude (Anthropic)'
  measured_by: '@lbillings-pixel with Claude (Anthropic), on the public calibrated exposures'
  observed_by: 'JWST NIRCam, program GO 7700 (PI D. Trilling; The supremely deep trans-Neptunian object survey); data from MAST at STScI'
data:
  survey: JWST NIRCam F150W2, GO 7700
  release: 'MAST public calibrated exposures (_cal), as downloaded on 2026-12-19'
reproduce:
  command: python verify.py attachments entry.md
  data_inputs: 'MAST: the 768 F150W2 _cal files of observations 1-6, visit 001, named in attachments/files.txt'
---

## Result
Nine sources move in all three epochs on paths that fit one bound orbit beyond Neptune. Each is a candidate until it has an independent second observation. The table gives epoch 2; `positions.csv` has all epochs. Positions are as seen from JWST, on the guide-star astrometry of the public files (not tied to Gaia). Ranges of distance are a chi-square rise of 4, for bound orbits only.

| # | detectors | MJD (UTC) | RA, Dec (deg) | AB mag (F150W2), mean | au from JWST | S/N filter / forced | F322W2 S/N |
|---|---|---|---|---|---|---|---|
| T1-1 (2023 BD23) | nrca1 | 61235.93015 | 210.965497, -11.596959 | 27.24 | 42.4 (42.2-42.6) | 182.7 / 190.0 | 17.4 |
| T1-2 | nrca4 | 61235.93015 | 210.990854, -11.594932 | 28.89 | 84.8 (83.9-85.5) | 42.2 / 40.3 | 5.8 |
| T1-3 | nrcb1 | 61235.93015 | 211.020822, -11.542514 | 29.05 | 41.6 (41.4-41.8) | 33.2 / 31.6 | 4.9 |
| T1-4 | nrcb2 | 61235.93015 | 210.992689, -11.528914 | 29.53 | 41.6 (41.4-41.8) | 22.8 / 22.4 | 3.5 (no detection) |
| T1-5 | nrca2 | 61235.93015 | 210.982847, -11.611460 | 29.71 | 45.5 (45.2-45.8) | 16.1 / 14.1 | 4.0 |
| T1-6 | nrca4, nrca3 | 61235.93015 | 210.989799, -11.580989 | 29.87 | 44.9 (44.6-45.2) | 14.3 / 14.4 | 1.5 (no detection) |
| T3-1 | nrca2 | 61236.55739 | 210.910138, -11.584864 | 27.64 | 44.2 (44.0-44.4) | 129.5 / 121.9 | 12.9 |
| T3-2 | nrcb4 | 61236.55739 | 210.921363, -11.525772 | 27.67 | 42.5 (42.3-42.7) | 127.2 / 126.9 | 11.9 |
| T3-3 | nrca2 | 61236.55739 | 210.913767, -11.585606 | 29.46 | 41.3 (41.1-41.5) | 23.9 / 23.1 | 3.0 (no detection) |
| T3-4 | nrcb3 | 61236.55739 | 210.936560, -11.541782 | 29.57 | 60.5 (60.0-61.0) | 19.8 / 19.0 | 1.0 (no detection) |

## Evidence
- Search: subtract a template made from the other two epochs, stack the (up to 16) exposures of each epoch at 8,736 rates, link three epochs with a five-parameter orbit fit. Cuts and claim wording were fixed and committed before any image of these tiles was opened. On the neighbouring tile the same code finds that entry's five candidates and two brighter movers, and nothing else.
- Forced photometry along the orbits gives S/N 14.1-126.9; the highest of 400 displaced paths around any candidate reaches 3.3. A second measurement on the unresampled exposures (added afterwards) gives 11.8-114.9.
- Nulls: no link at the cut with the exposures shuffled in time or the images sign-flipped. With epoch 2 displaced (124 trials) 49 links pass S/N 10 and 1 reaches the cut of 12, at 12.05 in T3. These trials stop at the linking step, so the later checks are not applied to them. The pre-registered limit is 0.1 false links per tile; 1 in 62 for T3 is below it, so the cut was not changed. The weakest candidate has 14.3.
- Simultaneous F322W2 images show five of the nine (T1-2, T1-3, T1-5, T3-1, T3-2) above S/N 4 and above every displaced copy. T1-4, T1-6, T3-3, T3-4 are not detected there; this was a secondary test and does not reject them.
- Injection: many bright fakes are lost because the object is off a detector, or in too few exposures, in one epoch, or fails the held-out test. Of objects with at least 8 exposures in every epoch, half are recovered at AB 29.7 (T1) and 29.6 (T3). Of 316 linked fakes with S/N 12-35, only 73% pass the held-out test (an orbit from two epochs must predict the third within 0.3 arcsec); the rest count as not recovered.

## Known objects
- **T1-1 is JPB16**, listed as 2023 BD23 (updated 31 December 2026). One orbit fits its positions of 2023 and 2026 within 0.003 arcsec: see the [follow-up](https://skydex.org/jwst-7700-tiles-t1-t3#followup-t1-1-is-2023-bd23).
- **T3-1** fits none of the 55 objects of the 2023 survey, JPB40 and JPB33 included. An earlier version of this page could not tell, because it allowed errors of 0.1 arcsec; the real scatter is below 0.005.
- The other candidates fit none of the published JPB orbits. None of the links is one of the seven movers of the neighbouring tile. JPL and SkyBoT list only fast-moving asteroids within 60 arcsec.

## One link that fails a rule
A source in T3 (nrca1; MJD 61236.55739, RA 210.904595, Dec -11.577831; AB 29.3; 35 au; S/N 24.7) misses the held-out limit, 0.302 against 0.300 arcsec. The limit was fixed beforehand, so it is not counted. It may well be real.

## Caveats
- The arc is at most 3.8 days. Distance comes mainly from parallax; inclination, eccentricity and period are not given because they are not constrained.
- All three epochs come from one telescope with nearly repeated dithers. No independent second observation exists.
- T1-5 lies at a detector edge, with 3 usable exposures in epoch 3 on the search grid (12 unresampled). T1-6 crosses from one detector to another. T3-2 passes a stationary source in epoch 2 (6.8 sigma).
- These tiles were dithered in the opposite direction from the tile on which the grid was tested, so a strip of about 120 columns on one side of each detector was searched only in part. Objects there can be missed.
- **Not checked:** SIMBAD, VizieR, GitHub code search, DPS 2026 abstracts; the fourth tile.

## Pre-registration and amendments
The pre-registration was committed before any image of these tiles was opened (hash below). Amendments A1-A4 are in attachments/prereg.md. A1 fixed a crash in the injection code and A2 settled the F322W2 measurement, both after the T1 links had been seen. A3, after the links of both tiles, records the dither direction, quotes the completeness for objects on a detector, and adds the unresampled photometry and distance ranges. A4, after an independent review, corrected the per-epoch errors (two epochs had been given too small an error) and restored the completeness for all injected objects, which the pre-registration had promised and a draft had left out. No amendment changed a cut or gained or lost a link.

## Prior work
Checked on 2026-12-19 (UTC): the only earlier claim on GO 7700 data found on Skydex (main, open and closed PRs), arXiv, Zenodo, Hugging Face, GitHub repositories or the web is our own entry jwst-7700-deep-tno-stack, on another tile. The JPB objects come from program GO 1568 (Eduardo et al., arXiv 2609.09044; Morgan et al., arXiv 2609.09008; orbits doi 10.11570/26.0008). The GO 7700 team planned this survey and is the natural owner of any full analysis of this field.

## Reproduce
`python verify.py attachments entry.md` recomputes the headline numbers from the attached tables (standard library, under 5 s). The search needs about 90 GB of public images and a GPU.

Code and history: https://github.com/lbillings-pixel/skydex/tree/3db3bb6c2a9b3a1dc95e995b5d740ec703477ffd/analysis/jwst-7700-tiles-t1-t3
Pre-registration: commit 10732605c8757d0a5f81c5d12934afc53c48afaf in that history (git dates are self-reported). Hashes quoted inside committed files are those of the private working copy.
