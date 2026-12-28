---
id: lsdr10-sdss-ngc3580-ugc2375-tidal-streams
name: "NGC 3580 + UGC 2375"
batch_count: 2
short_description: "Two galaxies with long, faint streams of stars, seen by two different telescopes"
claim: "Candidate stellar streams around NGC 3580 (SSE, mu_r,0 = 25.88 +/- 0.06 mag/arcsec^2) and UGC 2375 (N, mu_r,0 = 25.74 +/- 0.11 mag/arcsec^2) in Legacy Surveys DR10, recovered in the same strips in independent SDSS DR17 imaging at 9.2 and 8.4 sigma in r. We found no earlier report in NED's literature lists or other sources; SIMBAD was offline."
claim_type: new discovery
kind: extragalactic-tidal-features
status: candidate
moving: false
hunt: extragalactic-tidal-features
uat:
  - Galaxy tides
  - Stellar streams
  - Galaxy mergers
  - Low surface brightness galaxies
discoverer: "Thomas Coffy (@k4rm)"
discovered_date: "2026-12-27"
viewer: figure
images:
  figure: findings/assets/lsdr10-sdss-ngc3580-ugc2375-tidal-streams/figure.webp
  figure_caption: "NGC 3580 (top) and UGC 2375 (bottom). Left: Legacy Surveys DR10 g+r. Middle: DR10 g+r minus a smooth elliptical galaxy model. Right: SDSS DR17 g+r minus a model, smoothed more. Red boxes are the measured strips, identical in both surveys. Panels are 5 arcmin wide, N up, E left. The black and white cores are model residuals."
  fov_arcsec: 300
  survey: legacy
coords:
  ra_deg: 168.31635
  dec_deg: 3.65736
identifiers:
  - NGC 3580
  - PGC 34159
  - 2MASX J11131591+0339265
  - UGC 2375
  - PGC 10943
  - 2MASX J02540351+0615286
summary_rows:
  - label: NGC 3580 stream
    value: "mu_r,0 = 25.88 +/- 0.06, (g-r)_0 = 0.57"
    dim: "DR10 g/r/z 20.9/18.2/12.6 sigma; SDSS g/r/i 7.5/9.2/5.4 sigma; cz = 6745 km/s"
  - label: UGC 2375 stream
    value: "mu_r,0 = 25.74 +/- 0.11, (g-r)_0 = 0.60"
    dim: "DR10 g/r/z 17.5/10.2/12.3 sigma; SDSS g/r/i 8.4/8.4/9.2 sigma; cz = 7604 km/s"
  - label: Search
    value: "268 galaxies reviewed by eye"
    dim: "8 of 13 known tidal galaxies recovered; false-positive rate not measured"
reproduce:
  command: "python3 findings/code/lsdr10-sdss-ngc3580-ugc2375-tidal-streams/measure.py"
  files:
    - path: findings/code/lsdr10-sdss-ngc3580-ugc2375-tidal-streams/measure.py
      label: Downloads the public images, makes every measurement and the figure
    - path: findings/code/lsdr10-sdss-ngc3580-ugc2375-tidal-streams/measurements.csv
      label: Strip measurements in both surveys, including the two galaxies not claimed
    - path: findings/code/lsdr10-sdss-ngc3580-ugc2375-tidal-streams/review.csv
      label: Every galaxy reviewed, with the 13 known test galaxies
  data_inputs: "Legacy Surveys DR10 cutout service; SDSS DR17 calibrated frames; 2MRS (VizieR J/ApJS/199/26)"
credit:
  observed_by: "DESI Legacy Imaging Surveys (DECam); Sloan Digital Sky Survey"
  measured_by: "Claude (Anthropic AI agent), directed by the discoverer"
  found_by: "Thomas Coffy (@k4rm), with Claude (Anthropic AI agent) reviewing the images"
data:
  survey: "DESI Legacy Imaging Surveys; SDSS"
  release: "LS DR10; SDSS DR17"
  usage_rules: "Public data; acknowledge the Legacy Surveys, SDSS and 2MRS (Huchra et al. 2012)"
known_check:
  date: "2026-12-27"
  sources:
    - "All 2,992 Skydex findings, by name and position"
    - "Arp, Arp-Madore and Vorontsov-Velyaminov catalogues (VizieR)"
    - "Full EGIS and EGIPS edge-on tidal catalogues of arXiv:2607.16664, by position"
    - "Text of arXiv:1102.2905, 2104.06071, 2407.20483, 2504.02071 and 2508.02154, by name"
    - "NED object pages: notes, classifications and reference titles (47 of 48 references listed for NGC 3580, 76 of 76 for UGC 2375)"
    - "RESOLVE tidal feature catalogue (Hood et al. 2018, VizieR J/ApJ/857/144): NGC 3580 = rs0402 is listed with a blank tidal class, which matches the galaxies not inspected"
    - "NGC 3580 in Nair & Abraham 2010 (no interaction or tails flagged); UGC 2375 in Moss & Whittle 2000 (not flagged as disturbed)"
    - "OpenAlex full text, arXiv and web search, by name"
  result: "No earlier report of either stream found. References were screened by title, with the most relevant ones opened. SIMBAD was offline (CDS outage), and automated merger catalogues were not checked."
reported_to: "not yet"
---

## Plain-language summary
Two galaxies more than 300 million light-years away each have a long, faint ribbon of stars reaching out from them. Ribbons like these are usually what is left of a small galaxy torn apart by a larger one, so they record how galaxies grow.

## Introduction
Many faint tidal features are missing from catalogues, and the large STRRINGS visual census of the Legacy Surveys (arXiv:2508.02154) stops at z = 0.02. We looked just beyond that limit, at cz = 6200-11000 km/s.

## Methods
An AI agent (Claude) reviewed Legacy Surveys DR10 g+r images of 268 galaxies from 2MRS by eye, with 13 known tidal galaxies, rescaled to about 115 Mpc, mixed in; it picked out 31 targets and 8 of the 13 known ones. For the best features we subtracted a smooth galaxy model, masked stars, and compared the mean light in a strip with the same strip rotated around the galaxy. The strips were then applied unchanged to SDSS DR17 frames.

## Results
Both streams are brighter than all 22 rotated strips in every band of both surveys, and their colours are typical of old stars. The outer ends of the measured strips lie about 60 kpc from each nucleus in projection (H0 = 70 km/s/Mpc), and both streams visibly continue further.

| Galaxy | Strip | mu_r,0 DR10 | mu_r,0 SDSS | SNR r, DR10 / SDSS |
|---|---|---|---|---|
| NGC 3580 | SSE, 101 x 10 arcsec | 25.88 +/- 0.06 | 25.92 +/- 0.12 | 18.2 / 9.2 |
| UGC 2375 | N, 58 x 9 arcsec | 25.74 +/- 0.11 | 25.44 +/- 0.13 | 10.2 / 8.4 |

## Discussion
NGC 3580 is in the parent sample of the RESOLVE tidal feature study (Hood et al. 2018), but its tidal class there is blank, so that study neither reports nor rules out this stream. The strips were placed after seeing the DR10 images, so the DR10 values describe contrast rather than blind significance, and the test galaxies had been seen before the review, so 8 of 13 is optimistic. UGC 2375 lies behind more Galactic dust (E(B-V) = 0.20) in a field crossed by cirrus filaments, so cirrus is a real alternative for that feature (see Corrections), and its SDSS strip is 0.3 to 0.5 mag brighter than DR10. PGC 72192 and PGC 26311 were left out because SDSS showed them at only 1.1 to 1.7 sigma. Deeper imaging of the full length of each stream, and a far-infrared dust check for UGC 2375, would be the decisive tests.

## Corrections
- 2026-12-27: Dust check added; both features remain candidates. **UGC 2375:** smoothed, star-masked DR10 g+r images show parallel cirrus filaments across the surrounding 17-33 arcmin. The feature runs about 48 degrees from their mean direction and is narrower, and its SDSS colour is 2.3 sigma redder in r-i than the dust criterion of Roman et al. (2020, arXiv:1907.00978). However, its g-r (0.81 +/- 0.12, not extinction-corrected) matches the filaments (0.79 +/- 0.02), and unWISE 12 micron imaging shows no excess but is not deep enough to decide. Cirrus is therefore not ruled out. **NGC 3580:** 100 micron emission is low (1.9 MJy/sr, against 6.7 at UGC 2375) and the wide DR10 image shows no filaments.
- 2026-12-27: Streams traced further on DR10 g+r. **NGC 3580:** the stream is traced over 160 arcsec (75 kpc projected), to about 97 kpc from the nucleus. It passes through SDSS J111320.16+033713.3 (= RESOLVE rs0403; r = 17.7, about 3.9 mag fainter than NGC 3580), 148 arcsec from the nucleus, and continues on both sides of it. SDSS gives that galaxy z = 0.02246 +/- 0.00007 against 0.02250 for NGC 3580, a difference of 11 +/- 20 km/s, which makes it the probable disrupting satellite. This has not been modelled. **UGC 2375:** the feature is traced as one smooth curve over 133 arcsec (70 kpc projected), to about 87 kpc from the nucleus, crossing the direction of the cirrus filaments. The traced paths were drawn by eye.
