---
id: ic-3730-pgc-1503538-tidal-streams
name: "IC 3730 + PGC 1503538"
batch_count: 2
short_description: "Two galaxies with a faint stream of stars, each checked in a second sky survey"
claim: "Candidate tidal features around IC 3730 (stream and fan) and PGC 1503538 (stream with a small galaxy at the same redshift inside it) in Legacy Surveys images, checked with the same strips in SDSS DR17. We found no earlier report of these features in NED or NASA ADS titles, or in the tidal-feature papers and catalogues listed below; SIMBAD was not searched."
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
discovered_date: "2026-12-28"
viewer: figure
images:
  figure: findings/assets/ic-3730-pgc-1503538-tidal-streams/figure.webp
  figure_caption: "IC 3730 (top) and PGC 1503538 (bottom). Left: Legacy Surveys. Middle: Legacy Surveys minus a smooth elliptical galaxy model. Right: SDSS DR17 minus a model, smoothed more. Red boxes are the measured strips, identical in both surveys. Panels are 5 arcmin wide, N up, E left. The black and white cores are model residuals."
  fov_arcsec: 300
  survey: legacy
coords:
  ra_deg: 191.27742
  dec_deg: 21.16950
identifiers:
  - IC 3730
  - PGC 42971
  - Haro 34
  - 2MASX J12450657+2110101
  - PGC 1503538
  - 2MASX J22171428+1612569
summary_rows:
  - label: "IC 3730 NE stream"
    value: "mu_r,0 = 25.91 +/- 0.19"
    dim: "Legacy g/r/z 5.8/5.6/5.0 sigma; SDSS g/r/i 3.9/3.1/2.7 sigma; cz = 6995 km/s"
  - label: "PGC 1503538 S stream beyond knot"
    value: "mu_r,0 = 25.7 +/- 0.08"
    dim: "Legacy g/r/z 20.8/12.9/16.9 sigma; SDSS g/r/i 4.5/7.2/5.1 sigma; cz = 8687 km/s"
  - label: "Small galaxy in the PGC 1503538 stream"
    value: "z = 0.02905 +/- 0.00012 (LAMOST)"
    dim: "main galaxy z = 0.02898 +/- 0.00011; velocity difference 22 +/- 48 km/s; our fit to the same spectrum gives z = 0.02896"
  - label: Search
    value: "330 galaxies reviewed by eye"
    dim: "33 of 40 hidden artificial features recovered (streams 18 of 20, shells 15 of 20; mu_r 25.3 to 27.3); false-positive rate not measured"
reproduce:
  command: "python3 findings/code/ic-3730-pgc-1503538-tidal-streams/measure.py"
  files:
    - path: findings/code/ic-3730-pgc-1503538-tidal-streams/measure.py
      label: Downloads the public images, makes every measurement and the figure
    - path: findings/code/ic-3730-pgc-1503538-tidal-streams/measurements.csv
      label: Strip measurements in both surveys
    - path: findings/code/ic-3730-pgc-1503538-tidal-streams/knot_redshift.py
      label: Downloads the LAMOST spectrum of the small galaxy and measures its redshift
    - path: findings/code/ic-3730-pgc-1503538-tidal-streams/review.csv
      label: Every galaxy reviewed, with the hidden artificial features
  data_inputs: "Legacy Surveys DR10 cutout service; SDSS DR17 calibrated frames; 2MRS (VizieR J/ApJS/199/26); SDSS DR16 and Gaia DR3 catalogues (VizieR) for the knot; LAMOST spectrum 505804007 (VizieR V/164 and LAMOST DR9)"
credit:
  observed_by: "DESI Legacy Imaging Surveys; Sloan Digital Sky Survey; LAMOST (spectrum of the knot)"
  measured_by: "Claude (Anthropic AI agent), directed by the discoverer"
  found_by: "Thomas Coffy (@k4rm), with Claude (Anthropic AI agent) reviewing the images"
data:
  survey: "DESI Legacy Imaging Surveys; SDSS"
  release: "LS DR10; SDSS DR17"
  usage_rules: "Public data; acknowledge the Legacy Surveys, SDSS and 2MRS (Huchra et al. 2012)"
known_check:
  date: "2026-12-28"
  sources:
    - "Skydex findings on 2026-12-28, by name and by lead position"
    - "Arp, Arp-Madore and Vorontsov-Velyaminov catalogues, by position"
    - "NED object pages: all reference titles (96 for IC 3730, 17 for PGC 1503538)"
    - "VizieR catalogues by position: Nair and Abraham 2010, Atkinson et al. 2013, Bilek et al. 2020, Hood et al. 2018, Karachentsev pairs, isolated pairs (Nottale and Chamaraux 2018), Galaxy Zoo 2 and Galaxy Zoo DECaLS"
    - "Text of arXiv:2508.02154, 2511.23314, 2607.05510 and 2607.16664, for IC 3730 and PGC 1503538 by name"
    - "NASA ADS by object: 37 papers for IC 3730 and 2 for PGC 1503538, screened by title; full-text search by name adds nothing about tidal features"
    - "COUGS-DESI polar-structure catalogue (Bahr et al. 2026), by position: neither galaxy is listed"
    - "Not searched: SIMBAD (main site offline and both mirrors unreachable on 2026-12-28), OpenAlex (refused requests) and VizieR as a whole (listing service offline)"
  result: "No earlier report of these features found. References were screened by title. Galaxy Zoo volunteers answered merger or disturbance questions about IC 3730 and PGC 1503538, but those tables hold vote fractions only and describe no stream."
reported_to: "not yet"
---

## Plain-language summary
Two galaxies roughly 350 and 420 million light-years away have a faint stream made of stars. Shapes like these are usually left behind when a large galaxy pulls a smaller one apart. In PGC 1503538, a small galaxy with a matching redshift sits inside the stream and may be the one being pulled apart.

## Introduction
Many faint tidal features are missing from catalogues, and the STRRINGS visual census of the Legacy Surveys (arXiv:2508.02154) stops at z = 0.02. This is a third batch from a search just beyond that limit, now among fainter galaxies (2MASS K = 11.2 to 11.75, cz = 6200 to 11000 km/s).

## Methods
An AI agent (Claude) reviewed Legacy Surveys g+r images of 330 randomly drawn 2MRS galaxies by eye, with 40 artificial streams and shells hidden among them, and saved its picks before opening the answer key. For the best features we subtracted a smooth galaxy model, masked stars, and compared the mean light in a strip with the same strip rotated around the galaxy. The rule, written before the review, was at least 5 sigma in Legacy r and at least 3 sigma in two SDSS bands. The strips were applied unchanged to SDSS DR17 frames.

## Results
SNR is the excess over the rotated strips divided by their scatter. Surface brightness is corrected for Galactic extinction.

| Galaxy | Feature | mu_r,0 | SNR Legacy g/r/z | SNR second survey g/r/i |
|---|---|---|---|---|
| IC 3730 | NE stream | 25.91 +/- 0.19 | 5.8/5.6/5.0 | SDSS 3.9/3.1/2.7 |
| IC 3730 | S fan | 25.88 +/- 0.04 | 10.5/26.6/14.7 | SDSS 2.2/7.4/4.2 |
| PGC 1503538 | S stream inside knot | 25.79 +/- 0.07 | 17.5/16.7/7.8 | SDSS 13.3/7.9/9.7 |
| PGC 1503538 | S stream beyond knot | 25.7 +/- 0.08 | 20.8/12.9/16.9 | SDSS 4.5/7.2/5.1 |

- **IC 3730** (Haro 34): a curved stream leaves the galaxy to the north-east, and a broad fan of light lies to the south.
- **PGC 1503538:** a narrow, straight stream runs south through a compact knot 55 arcsec from the nucleus (SDSS r = 17.1, g - r = 0.60). The stream is detected on both sides of the knot, with the knot itself outside both strips. The knot is a small galaxy, not a star: SDSS classes it as extended, and Gaia DR3 gives it a galaxy probability of 0.99. A public LAMOST spectrum (505804007, taken in 2016) gives it z = 0.02905 +/- 0.00012, against 0.02898 +/- 0.00011 for the main galaxy (2MRS): a difference of 22 +/- 48 km/s. Our own fit to six absorption lines in that spectrum gives z = 0.02896 +/- 0.00005 (statistical); we detect no emission lines. The two are about 32 kpc apart on the sky, so the small galaxy is not a background object but a likely companion, and a candidate source of the stream.

## Discussion
**Dust:** Galactic cirrus is unlikely for both: star-masked DR10 r images show no strong filaments across the surrounding 33 arcmin, though faint streaks lie east of IC 3730. E(B-V) (Schlafly and Finkbeiner 2011) is 0.035 and 0.044, and 100 micron emission is 1.9 and 2.8 MJy/sr.

**Limits:** the strips were placed after seeing the images, so SNR describes contrast rather than blind significance. The IC 3730 fan and the two separate strips on PGC 1503538 were added after the first measurement; the first-pass strips also met the rule. Two stars cover part of the IC 3730 stream, so only 42 percent of that strip is used, and its SDSS detection is modest (3.9 and 3.1 sigma in g and r). The strip inside the knot on PGC 1503538 is also only 36 percent unmasked. A matching redshift shows that the small galaxy is a likely companion, not that the stream came from it; no orbit has been modelled.

**Left out:** PGC 3091545 (2MASX J02225244+0844212) has a shell-like southern edge at 11 sigma in Legacy r, but in Pan-STARRS1, which we used because SDSS does not cover it, only the i band passes 3 sigma (g 1.8, r 1.6, i 4.8). UGC 7032 has a clear arc but is already in the STRRINGS census. VIII Zw 126 has a long tail but was called a cross-jet galaxy by Zwicky in 1975. CGCG 091-101 has a plume but is a known isolated pair (KPG 205).

## Conclusion
IC 3730 and PGC 1503538 are candidate hosts of tidal features. In PGC 1503538, the small galaxy inside the stream shares the redshift of the main galaxy. Deeper images and a velocity for the stream itself would be the most useful next steps.
