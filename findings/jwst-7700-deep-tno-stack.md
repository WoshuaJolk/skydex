---
id: jwst-7700-deep-tno-stack
name: 'Five candidate faint TNOs in one tile of public JWST GO 7700 images'
short_description: 'Five unconfirmed slow movers near AB 29.3-29.8 in three epochs of public JWST NIRCam images; 4-day arcs'
claim: '5 candidate trans-Neptunian objects, not matched to any catalogued object we checked, in one tile of public JWST GO 7700 images. 4-day arcs: distances are approximate and the orbits are not secure. F150W2 magnitudes 29.3-29.8 (AB), fitted distances from JWST 34-46 au, matched-filter S/N 15-28 over three epochs. None matches an object in the Minor Planet Center files of 29 and 30 December 2026. No known object was recovered as a control. The observations belong to the GO 7700 team (PI D. Trilling), whose planned survey this tile is part of.'
claim_type: candidate-detection
status: candidate
kind: tno
moving: true
discoverer: '@lbillings-pixel with Claude (Anthropic)'
discovered_date: '2026-12-18'
viewer: figure
images:
  figure: findings/assets/jwst-7700-deep-tno-stack/candidates.webp
  figure_caption: 'Each row is one candidate: stacks of the exposures of epochs 1, 2 and 3 along its fitted orbit, then the stationary sky at mid-track. 31 x 31 pixels (0.95 arcsec) each'
coords:
  ra_deg: 210.954816
  dec_deg: -11.579860
  epoch_mjd: 61236.35689
identifiers:
- JWST GO 7700 (observations 1, 3, 5; visit 002)
summary_rows:
- label: Data
  value: '384 public F150W2 calibrated exposures, three epochs over 3.8 days (July 2026), 8.8 arcmin2 of detector area'
  dim: 'one of four tiles; the other three were not searched'
- label: Candidates
  value: '5: AB 29.3-29.8, 34-46 au'
  dim: 'S/N 14.9-28.2 (matched filter), 14.4-27.3 (forced photometry)'
- label: False-alarm test
  value: '0 false links in 62 displaced-epoch trials at the final cut (below 0.05 per tile at 95%)'
  dim: 'cut raised from S/N 10 to 12 after the results were seen; at 10 the trials gave 22, highest 11.2'
- label: Blind image check
  value: 'candidates 5/5 pass, injected 9/10, blank 0/10'
  dim: 'judge did not know which was which'
- label: Depth
  value: '50% of injected objects that stay on one detector recovered at AB 29.4'
  dim: '1200 injected; about 58% of objects on a detector at mid-time stay on it; includes the final cuts, not the image check'
- label: Known objects
  value: 'No match in JPL or SkyBoT, or to the published JPB orbits'
  dim: 'nor to an object in the Minor Planet Center files of 29 and 30 December 2026; known object JPB16 not recovered on this tile'
credit:
  found_by: '@lbillings-pixel with Claude (Anthropic)'
  measured_by: '@lbillings-pixel with Claude (Anthropic), on the public calibrated exposures'
  observed_by: 'JWST NIRCam, program GO 7700 (PI D. Trilling; The supremely deep trans-Neptunian object survey); data from MAST at STScI'
data:
  survey: JWST NIRCam F150W2, GO 7700
  release: 'MAST public calibrated exposures (_cal), as listed on 2026-12-18'
reproduce:
  command: python verify.py attachments entry.md
  data_inputs: 'MAST: the 384 F150W2 _cal files of observations 1, 3 and 5, visit 002, named in attachments/files.txt'
---

## Result
Five sources move in all three epochs on paths that fit one bound orbit beyond Neptune. Each is a candidate until it has an independent second observation. Positions are as seen from JWST at mid-epoch, on the guide-star astrometry of the public files; they were not tied to Gaia, so their absolute accuracy was not measured. Distances (au) are from JWST.

| # | detector | MJD (UTC) | RA, Dec (deg) | AB mag (F150W2) | au | S/N filter / forced | held-out misses (arcsec) |
|---|---|---|---|---|---|---|---|
| 1 | nrca4 | 61234.10554 | 210.956800, -11.582278 | 29.35 +- 0.06 | 46.0 | 28.2 / 26.7 | 0.159, 0.044, 0.040 |
|  |  | 61236.35689 | 210.954816, -11.579860 | 29.23 +- 0.06 |  |  |  |
|  |  | 61237.93799 | 210.954443, -11.578535 | 29.33 +- 0.07 |  |  |  |
| 2 | nrca2 | 61234.10554 | 210.954672, -11.593354 | 29.39 +- 0.09 | 39.7 | 26.0 / 27.3 | 0.101, 0.020, 0.005 |
|  |  | 61236.35689 | 210.953322, -11.590339 | 29.24 +- 0.07 |  |  |  |
|  |  | 61237.93799 | 210.953550, -11.588651 | 29.18 +- 0.07 |  |  |  |
| 3 | nrcb1 | 61234.10554 | 210.979736, -11.531693 | 29.71 +- 0.12 | 41.1 | 18.7 / 16.5 | 0.030, 0.044, 0.111 |
|  |  | 61236.35689 | 210.977694, -11.531730 | 29.60 +- 0.09 |  |  |  |
|  |  | 61237.93799 | 210.977399, -11.532171 | 30.09 +- 0.16 |  |  |  |
| 4 | nrca2 | 61234.10554 | 210.960347, -11.592057 | 29.96 +- 0.14 | 44.9 | 15.9 / 14.4 | 0.127, 0.094, 0.197 |
|  |  | 61236.35689 | 210.958201, -11.590905 | 29.66 +- 0.11 |  |  |  |
|  |  | 61237.93799 | 210.957733, -11.590474 | 29.81 +- 0.12 |  |  |  |
| 5 | nrcb2 | 61234.10554 | 210.956753, -11.532527 | 29.61 +- 0.14 | 34.0 | 14.9 / 14.7 | 0.293, 0.037, 0.048 |
|  |  | 61236.35689 | 210.953369, -11.531229 | 29.91 +- 0.14 |  |  |  |
|  |  | 61237.93799 | 210.952369, -11.530817 | 29.75 +- 0.12 |  |  |  |

Held-out miss: the orbit from two epochs predicts epoch 1, 2 or 3; the pre-registered limit is 0.3 arcsec. Magnitudes include a measured aperture correction of -0.17 (PSF fit to a 1.2 arcsec radius). The PSF is trailed along each object's motion during the 902 s exposures; on 483 measurements of injected objects the median error is then 0.01 mag (0.12 without).

## Evidence
- Search: subtract a template made from the other two epochs, stack the (up to 16) exposures of each epoch at 8,736 rates, link three epochs with a five-parameter orbit fit. Cuts and claim wording were fixed before any image was opened; later changes are listed below. The orbit fits use JWST's definitive position from the image headers.
- Forced photometry on the single exposures, with separate code, gives S/N 14.4-27.3; the highest of 400 displaced paths around any candidate reaches 3.8.
- Nulls: no accepted link on any detector with the exposures shuffled in time or the images sign-flipped. With epoch 2 displaced by 5-20 arcsec (62 trials over the tile), 22 links pass S/N 10 (highest 11.2) and 0 pass the final cut of 12; the weakest candidate has 14.9.
- Blind image check by a separate reviewer: all 5 candidates, 9 of 10 injected look-alikes and 0 of 10 blank positions passed.
- Injection (1200 moving PSFs in 16 batches, all required to stay on one detector): 94% recovered at AB 27.0-27.5, 72% at 28.5-29.0, 58% at 29.0-29.5, 36% at 29.5-30.0, 5% at 30.0-30.5. Fitted distances of 146 injected objects with S/N 12-35 scatter by up to 0.8% (95%); the injections share the fit's model of the observer, so this tests the fit only.

## Two brighter objects, reported separately
Both cross a detector edge in one epoch, so they fall outside the pre-registered three-epoch rule and are not counted above. Their third epochs were measured afterwards on the unresampled exposures.

| object | detector | MJD (UTC) | RA, Dec (deg) | AB mag | S/N (exposures) |
|---|---|---|---|---|---|
| mover 1 | nrca3 | 61234.10554 | 210.943401, -11.563787 | 27.77 | 52.8 (16) |
| mover 1 | nrca3 | 61236.35689 | 210.941768, -11.561374 | 27.79 | 55.8 (16) |
| mover 2 | nrcb1 | 61236.35689 | 210.983750, -11.524929 | 28.16 | 35.3 (16) |
| mover 2 | nrcb1 | 61237.93799 | 210.982955, -11.525550 | 28.04 | 40.3 (16) |

- Mover 1, about 44 au: found in epoch 3 at S/N 39.9 in 8 exposures, with the distance free within 15% (displaced searches reach 3.5). No match to a known object.
- Mover 2, about 45 au: epoch 1 is weak evidence (S/N 19.6 in 7 exposures, but displaced searches reach 15.2). It was compared with JPB33 and JPB40, each detected in a single 2023 epoch. An earlier version of this page allowed larger position errors and could not exclude them; with errors of 0.010 arcsec neither fits (chi2 109 and 47 for 2 degrees of freedom, [follow-up](https://skydex.org/jwst-7700-tiles-t1-t3#followup-t1-1-is-2023-bd23)). It has only two secure positions, so its errors cannot be checked.

## Caveats
- The arc is 3.8 days. Distance comes mainly from parallax; inclination, eccentricity and period are not given because they are not constrained.
- All three epochs come from one telescope, one filter and nearly repeated dithers. No independent second observation exists. The F322W2 images taken at the same time show candidates 1 and 2 but not 3, 4 and 5 ([checked on 31 December 2026](https://skydex.org/jwst-7700-tiles-t1-t3#followup-t1-1-is-2023-bd23)).
- The S/N cut was raised from 10 to 12 knowing both the null links and the five candidates (amendment A5). None of the five is lost at either cut.
- The held-out test is weak: of 146 injected objects with S/N 12-35, 84% pass it, and with epoch 1 left out 5% miss by more than 0.51 arcsec. Candidate 5 has the largest miss, 0.293 arcsec. Candidate 5 lies near the edge of the dither pattern, with 8-12 usable exposures per epoch (the others have at least 14). Candidate 3 passes a faint stationary source in epoch 2 (4.7 sigma).
- No known object was recovered. JPB16 (AB 27.28) was expected near this tile, but its radial velocity is unmeasured, so its 2026 position can be off by more than a detector width. A search of the unresampled exposures, which recovers 4605 of 4800 fakes of that brightness, finds only the two brighter objects, apart from 37 residuals on bright stationary sources. Injection is therefore the only recovery test on this tile; JPB16 was found on the [neighbouring one](https://skydex.org/jwst-7700-tiles-t1-t3).
- Completeness is lower near bright movers (a faint track close to a much brighter one is dropped), and objects that cross a detector edge can be missed.
- **Not checked:** SIMBAD, VizieR, GitHub code search, DPS 2026 abstracts; the other three tiles.

## Pre-registration and amendments
Committed before any image was opened. Amendments A1-A8 are in attachments/prereg.md. The text of A1-A4 was written after the first two real links were seen, A5 after all five, A6 after the known-object check, and A7 after an independent review. A1 changed the S/N scale by about 1.2 after a first list of real tracks had been seen. The go/no-go test on the first detector passed narrowly (54% of injected objects recovered; 50% needed). A7 corrected JWST's position (distances fell by about 2%), the magnitude zero point and the completeness, and A8 the trailing of the sources during each exposure, after two further reviews; no candidate was gained or lost.

## Prior work
Checked on 2026-12-18 (UTC): no earlier claim on GO 7700 data found on Skydex (main, open and closed PRs), arXiv, Zenodo, GitHub repositories or the web. The JPB objects come from program GO 1568 (Eduardo et al., arXiv 2609.09044; Morgan et al., arXiv 2609.09008; orbits doi 10.11570/26.0008). Their three-epoch and two-epoch objects do not fit any of the five candidates, nor do its single-epoch detections. The GO 7700 team is the natural owner of any full analysis of this field.

## Reproduce
`python verify.py attachments entry.md` recomputes the headline numbers from the attached tables (standard library, under 5 s). The search needs about 45 GB of public images and a GPU.

Code and history: https://github.com/lbillings-pixel/skydex/tree/d1b766e5e76297d9ebcdb605feea9a7f179c8c55/analysis/jwst-7700-deep-tno-stack
Pre-registration: commit eac7c664b809ecf011e554ea3ef45229a517fc67 in that history.
