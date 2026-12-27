---
id: lsdr10-sdss-ps1-three-2mrs-tidal-features
name: "PGC 170410 + 2 galaxies"
batch_count: 3
short_description: "Three galaxies with a faint loop, shell or plume of stars, each checked in a second sky survey"
claim: "Candidate tidal features around PGC 170410 (closed loop), PGC 1029796 (shell-like edge) and UGC 8763 (plume) in Legacy Surveys images, checked with the same strips in SDSS DR17 or Pan-STARRS1. We found no earlier report of these features in NED, NASA ADS or VizieR catalogues; SIMBAD was offline."
claim_type: candidate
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
  figure: findings/assets/lsdr10-sdss-ps1-three-2mrs-tidal-features/figure.webp
  figure_caption: "PGC 170410, PGC 1029796 and UGC 8763, top to bottom. Left: Legacy Surveys. Middle: Legacy Surveys minus a smooth elliptical galaxy model. Right: SDSS DR17 or Pan-STARRS1 minus a model, smoothed more. Red boxes are the measured strips, identical in both surveys. Panels are 5 arcmin wide, N up, E left. The black and white cores are model residuals."
  fov_arcsec: 300
  survey: legacy
coords:
  ra_deg: 355.92690
  dec_deg: -6.56822
identifiers:
  - PGC 170410
  - 2MASX J23434247-0634060
  - PGC 1029796
  - 2MASX J11022459-0642073
  - UGC 8763
  - PGC 49240
  - 2MASX J13510540+2505374
summary_rows:
  - label: "PGC 170410 N side of loop"
    value: "mu_r,0 = 25.23 +/- 0.06"
    dim: "Legacy g/r/z 15.0/19.5/4.7 sigma; SDSS g/r/i 6.6/8.0/5.0 sigma; cz = 7770 km/s"
  - label: "PGC 1029796 S shell"
    value: "mu_r,0 = 25.32 +/- 0.05"
    dim: "Legacy g/r/z 13.2/21.5/9.8 sigma; PS1 g/r/i 3.8/5.1/6.0 sigma; cz = 9172 km/s"
  - label: "UGC 8763 S plume"
    value: "mu_r,0 = 25.21 +/- 0.11"
    dim: "Legacy g/r/z 8.1/9.5/5.6 sigma; SDSS g/r/i 4.6/4.5/6.7 sigma; cz = 8764 km/s"
  - label: Search
    value: "752 galaxies reviewed by eye"
    dim: "7 of 13 known tidal galaxies recovered; a second pass found 31 of 40 hidden artificial features; false-positive rate not measured"
reproduce:
  command: "python3 findings/code/lsdr10-sdss-ps1-three-2mrs-tidal-features/measure.py"
  files:
    - path: findings/code/lsdr10-sdss-ps1-three-2mrs-tidal-features/measure.py
      label: Downloads the public images, makes every measurement and the figure
    - path: findings/code/lsdr10-sdss-ps1-three-2mrs-tidal-features/measurements.csv
      label: Strip measurements in both surveys
    - path: findings/code/lsdr10-sdss-ps1-three-2mrs-tidal-features/review.csv
      label: Every galaxy reviewed, with the known test galaxies and hidden artificial features
  data_inputs: "Legacy Surveys DR9 and DR10 cutout service; SDSS DR17 calibrated frames; Pan-STARRS1 stacks; 2MRS (VizieR J/ApJS/199/26)"
credit:
  observed_by: "DESI Legacy Imaging Surveys (DECam); Sloan Digital Sky Survey; Pan-STARRS1"
  measured_by: "Claude (Anthropic AI agent), directed by the discoverer"
  found_by: "Thomas Coffy (@k4rm), with Claude (Anthropic AI agent) reviewing the images"
data:
  survey: "DESI Legacy Imaging Surveys; SDSS; Pan-STARRS1"
  release: "LS DR9 and DR10; SDSS DR17; PS1 DR2"
  usage_rules: "Public data; acknowledge the Legacy Surveys, SDSS, Pan-STARRS1 and 2MRS (Huchra et al. 2012)"
known_check:
  date: "2026-12-27"
  sources:
    - "Skydex findings on 2026-12-27, by name and by lead position"
    - "Arp, Arp-Madore and Vorontsov-Velyaminov catalogues, by HyperLEDA name"
    - "NED object pages: all reference titles (21 for PGC 170410, 24 for PGC 1029796, 42 for UGC 8763)"
    - "Edge-on galaxy catalogues EGIS and EGIPS, by position"
    - "Text of arXiv:1102.2905, 2104.06071, 2407.20483, 2504.02071, 2508.02154 and 2607.16664, by name"
    - "arXiv:1807.04922 (prominent stellar halos), read: UGC 8763 is in its table, but not among the nine galaxies it flags as having outer shells, and no plume is described"
    - "OpenAlex and INSPIRE full text, by name"
    - "NASA ADS, by object and by name: 5 papers for PGC 170410, 6 for UGC 8763, none for PGC 1029796; all are catalogues or surveys by title"
    - "942 VizieR catalogues on mergers, tidal features and galaxy morphology, by position, including the COUGS-DESI polar-structure catalogue (Bahr et al. 2026): none of the three is in COUGS-DESI"
    - "Isolated galaxy pairs (Nottale and Chamaraux 2018, VizieR J/other/AstBu/73.310): lists UGC 8763 as a pair member; the table gives velocities only"
    - "Galaxy Zoo DESI (Walmsley et al. 2023) automated scores: PGC 170410 major disturbance 0.57 and merger 0.16; PGC 1029796 major disturbance 0.27; UGC 8763 no merging 0.72"
  result: "No earlier report of these features found. References were screened by title. Galaxy Zoo DESI's automated scores already mark PGC 170410 as probably disturbed, without describing the loop. SIMBAD was offline (CDS outage)."
reported_to: "not yet"
---

## Plain-language summary
Three galaxies roughly 360 to 430 million light-years away are surrounded by a faint loop, plume or edge made of stars. Shapes like these are usually left behind when galaxies pass close to each other or merge.

## Introduction
Many faint tidal features are missing from catalogues, and the STRRINGS visual census of the Legacy Surveys (arXiv:2508.02154) stops at z = 0.02. This is a second batch from a search just beyond that limit, at cz = 6200-11000 km/s.

## Methods
An AI agent (Claude) reviewed Legacy Surveys g+r images of 752 2MRS galaxies by eye, with 13 known tidal galaxies mixed in. For the best features we subtracted a smooth galaxy model, masked stars, and compared the mean light in a strip with the same strip rotated around the galaxy. The strips were then applied unchanged to SDSS DR17 frames, or to Pan-STARRS1 stacks for PGC 1029796, which SDSS does not cover. PGC 170410 uses DR9, because the DR10 r image has a hole beside the loop.

## Results
SNR is the excess over the rotated strips divided by their scatter. Surface brightness is corrected for Galactic extinction.

| Galaxy | Feature | mu_r,0 | SNR Legacy g/r/z | SNR second survey g/r/i |
|---|---|---|---|---|
| PGC 170410 | N side of loop | 25.23 +/- 0.06 | 15.0/19.5/4.7 | SDSS 6.6/8.0/5.0 |
| PGC 170410 | E side of loop | 26.07 +/- 0.26 | 12.9/4.2/2.7 | SDSS 3.5/5.9/4.2 |
| PGC 1029796 | S shell | 25.32 +/- 0.05 | 13.2/21.5/9.8 | PS1 3.8/5.1/6.0 |
| UGC 8763 | S plume | 25.21 +/- 0.11 | 8.1/9.5/5.6 | SDSS 4.6/4.5/6.7 |

- **PGC 170410:** a closed loop runs from the north round the east side.
- **PGC 1029796:** a shell-like edge lies to the south.
- **UGC 8763:** the plume continues past a small companion 39 arcsec to the south, whose SDSS redshift (z = 0.02941) matches UGC 8763 (cz = 8764 km/s) to about 50 km/s. The two are already catalogued as an isolated pair (Nottale and Chamaraux 2018), so the companion may be its source.

## Discussion
**Dust:** Galactic cirrus is unlikely. E(B-V) is 0.015 to 0.033, 100 micron emission is 0.9 to 1.9 MJy/sr, and star-masked DR10 images show no filaments across the surrounding 33 arcmin of any of the three. UGC 8763 is slightly brighter than its surroundings at 100 microns (0.90 against 0.66 MJy/sr); that map is too coarse to say whether this comes from the galaxies themselves.

**Limits:** the strips were placed after seeing the images, so SNR describes contrast rather than blind significance. The PGC 1029796 result is less certain, because with an earlier, simpler star mask 3 of 19 control strips were brighter than the shell in Pan-STARRS1; with the mask used here none of 16 is. The UGC 8763 plume lies in the bright outskirts of two galaxies, so its measured brightness depends on the galaxy model. The companion links have not been modelled. The known test galaxies had been seen before the review, so 7 of 13 is optimistic. A second pass with galaxy-subtracted images found 20 of 20 hidden artificial streams but only 11 of 20 shells, so faint shells are often missed. Other leads were left out: CGCG 076-050 is already classed as having a polar tidal structure in COUGS-DESI (Bahr et al. 2026), MC 2147-465 is already in the shell-galaxy catalogue of Malin and Carter (1983), and PGC 34786 did not stand out from its control strips. Deeper imaging of all three would be the most useful next step.
