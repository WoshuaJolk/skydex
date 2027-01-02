---
id: second-transient-lensed-galaxy-macs-j0417-hendrik
name: A second transient in the lensed galaxy of SN Athena behind MACS J0417.5-1154
short_description: Hubble point source from August to October 2026, probably a supernova, that should appear again in 2027 or early 2028
claim: Public Hubble images show a transient at 64.39628 -11.90730 in the multiply imaged galaxy at z=0.872 behind the cluster MACS J0417.5-1154, 0.95 arcsec from SN Athena. It is present in four F105W visits from 11 August to 7 October 2026 (about 8 sigma combined with strict errors), peaks near 25.8 mag and has faded strongly by 28 October. It is absent in October 2025, when SN Athena was bright. It is probably a second supernova in this galaxy. Lens models predict that its light arrives again near 64.3945 -11.9077 between about March 2027 and January 2028. We found no public report, but the team that monitors SN Athena may already know it.
claim_type: archival candidate
status: candidate
kind: transient-candidate
uat:
- Supernovae
- Strong gravitational lensing
- Transient sources
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/second-transient-lensed-galaxy-macs-j0417-hendrik/before-after.webp
  cutouts:
  - src: findings/assets/second-transient-lensed-galaxy-macs-j0417-hendrik/before-after.webp
    label: Without the transient, with it, and the difference
  - src: findings/assets/second-transient-lensed-galaxy-macs-j0417-hendrik/lightcurve.webp
    label: Extra light since October 2025
  - src: findings/assets/second-transient-lensed-galaxy-macs-j0417-hendrik/cluster.webp
    label: 'Orange: transient. Green: predicted next image'
  cutout_label: Hubble F105W
  crosshair: false
  survey: auto
coords:
  ra_deg: 64.39628
  dec_deg: -11.9073
  epoch_mjd: 61282.9
identifiers:
- MACS J0417.5-1154
summary_rows:
- label: Seen
  value: 11 August to 7 October 2026
  dim: four visits in F105W, 30 August also in F814W at about 5 sigma
- label: Peak
  value: about 25.8 mag
  dim: F105W, 30 August 2026
- label: Host
  value: z = 0.872
  dim: the galaxy of SN Athena, imaged several times by the cluster
- label: Next image
  value: near 64.3945 -11.9077
  dim: between about March 2027 and January 2028, about 26 to 27 mag
viewer_data:
  export_pill: Hubble
  plot:
    mode: scatter
    x_label: Year
    y_label: Extra light in F105W (nJy)
    series:
    - label: F105W
      color: '#f0b657'
      points:
      - - 2025.772
        - -44.0
      - - 2025.96
        - -20.0
      - - 2026.61
        - 102.0
      - - 2026.662
        - 188.0
      - - 2026.714
        - 168.0
      - - 2026.766
        - 93.0
      - - 2026.823
        - 26.0
      - - 2026.896
        - 15.0
      - - 2026.968
        - 20.0
      - - 2026.973
        - 41.0
reproduce:
  command: python3 findings/code/second-transient-lensed-galaxy-macs-j0417-hendrik/measure.py
  files:
  - path: findings/code/second-transient-lensed-galaxy-macs-j0417-hendrik/measure.py
    label: Extra light in each visit
  - path: findings/code/second-transient-lensed-galaxy-macs-j0417-hendrik/cutouts.csv
    label: Aligned F105W cutouts of 12 visits
  - path: findings/code/second-transient-lensed-galaxy-macs-j0417-hendrik/epochs.csv
    label: Dates, reference visits and errors
  repo: null
  data_inputs: Public Hubble WFC3 and ACS images of MACS J0417.5-1154 from MAST.
credit:
  observed_by: NASA/ESA Hubble Space Telescope
  measured_by: Hendrik (@Ginandstocks) with Claude, from public images
  found_by: Hendrik (@Ginandstocks) with Claude, by comparing all public Hubble visits to clusters with known lensed explosions
data:
  survey: Hubble
  release: public MAST archive
  usage_rules: public data; small derived cutouts only
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main and pull requests, by position
  - NED
  - OpenAlex
  - arXiv
  - copy of the TNS list of 27 December 2026
  result: No public report of a second transient found. The team that watches this cluster for SN Athena has the same images and may well have noticed it. SIMBAD and the live TNS could not be checked.
reported_to: not yet
---

## Plain-language summary
The gravity of a galaxy cluster bends the light of a galaxy far behind it, so that galaxy appears several times. The light needs a different time on each path. In 2025 the supernova Athena was found there, and Hubble has been watching for its next appearance ever since. In the same images a second point of light lit up in August 2026, almost one arcsecond away, and had faded strongly by the end of October. It is probably another supernova. Its light should reach us once more, about six arcseconds away. Measuring such a delay helps to work out how fast the universe expands.

## Evidence
- **Four visits, one place.** The point sits at the same position to within a tenth of an arcsecond each time.
- **Second camera.** The F814W image of 30 August shows it at the same position with about 5 sigma.
- **Independent of the comparison images.** Three different sets of reference visits give the same result.
- **Not SN Athena.** In October 2025 Hubble and Webb show SN Athena next to it and nothing here.

Output of measure.py, aperture radius 0.26 arcsec, no aperture correction (about a factor of 1.35):
- 2016-12-30: -22 +- 20 nJy (-1.1 sigma), reference visit
- 2017-02-10: -48 +- 18 nJy (-2.7 sigma), reference visit
- 2025-10-09: -44 +- 23 nJy (-1.9 sigma)
- 2025-12-17: -20 +- 13 nJy (-1.6 sigma), reference visit
- 2026-08-11: 102 +- 22 nJy (4.7 sigma)
- 2026-08-30: 188 +- 20 nJy (9.7 sigma)
- 2026-09-18: 168 +- 19 nJy (8.8 sigma)
- 2026-10-07: 93 +- 21 nJy (4.5 sigma)
- 2026-10-28: 26 +- 20 nJy (1.4 sigma), reference visit
- 2026-11-24: 15 +- 17 nJy (0.9 sigma), reference visit
- 2026-12-20: 20 +- 13 nJy (1.5 sigma), reference visit
- 2026-12-22: 41 +- 20 nJy (2.0 sigma), reference visit

## Limits
- Four visits between 20 October and 19 November 2025 could not be matched cleanly to the others and are left out. They fall into the time of SN Athena, nine months before this transient.
- There is no spectrum. The type of explosion is unknown, and a faint explosion in the cluster itself is not strictly ruled out.
- For a supernova it is faint, about -15 mag after correcting for the lens, and it faded quickly.
- Three published lens models give a return between late September 2027 and mid January 2028. They overestimate the delay for SN Athena. Corrected for that, it could be as early as March 2027.

## Confidence
- **Something lit up there:** very high.
- **It belongs to the lensed galaxy:** high.
- **Supernova:** likely.
- **Date of the next image:** rough estimate.

## What would help now
Hubble or Webb images from March 2027 on that include 64.3945 -11.9077, deep enough for 27 mag.

## Corrections

- **2026-12-30:** An independent measurement confirms the transient: 168 +- 21 nJy in the four visits combined, and none of 150 empty spots in similar surroundings is as bright. With errors from such empty spots the significance is 8 sigma, not 15, and 5 instead of 7 in F814W. From 28 October on 49 +- 17 nJy remain, so "gone" was too strong.
- **2026-12-30:** A fourth lens model (CANUCS, 100 variants) puts the next image at 64.39447 -11.90754, 419 days later (401 to 435). Calibrated on SN Athena that means about March to August 2027.
