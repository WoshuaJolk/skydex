---
id: supernova-rise-at2023aecq-hendrik
name: AT 2023aecq, caught by Webb as it began
short_description: Webb images of a known supernova candidate show its start, first peak, dip and second rise
claim: 'Known object, new property: public JWST images show AT 2023aecq (behind Abell 2744, host spectroscopic redshift 0.6895) rising from 82 +/- 4 to 466 +/- 2 nJy in F182M between 2023-10-25 and 2023-10-29, dipping to 287 nJy by 2023-11-04 and rising again to 370 nJy by 2023-11-12. The first images were taken less than about two days after the start. The double-peaked curve suggests a type IIb supernova; there is no spectrum.'
claim_type: known object, new property
status: candidate
kind: supernova-candidate
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/supernova-rise-at2023aecq-hendrik/before_after.webp
  cutouts:
  - src: findings/assets/supernova-rise-at2023aecq-hendrik/before_after.webp
    label: 'Seven dates from November 2022 to 12 November 2023, and the light curve (about 10 nJy residual galaxy light subtracted)'
  - src: findings/assets/supernova-rise-at2023aecq-hendrik/colour.webp
    label: 'Colour image of the host galaxy, November 2022, before the outburst'
  - src: findings/assets/supernova-rise-at2023aecq-hendrik/field.webp
    label: '60 arcsec field, North up'
  cutout_label: JWST NIRCam, North up, East left
  fov_arcsec: 3
coords:
  ra_deg: 3.556665
  dec_deg: -30.380316
  epoch_mjd: 60242.2
identifiers:
- AT 2023aecq
summary_rows:
- label: first peak
  value: 466 nJy (F182M) on 2023-10-29
  dim: 'then a dip to 287 nJy and a second rise to 370 nJy'
- label: age at the first F182M image
  value: less than about 2 days
  dim: '1 to 12 hours only if the rise within the first 5 hours is real; model-dependent'
- label: host galaxy
  value: z = 0.6895 (spectroscopic, NED)
  dim: 'magnification about 1.94, from the remark in the TNS entry'
- label: probable type
  value: IIb, from the light curve only
  dim: 'best templates SN 2013df and SN 1993J, both a poor fit (chi2 190 and 212)'
- label: follow-up
  value: not possible any more
  dim: 'absent in images from 2024'
reproduce:
  command: python3 findings/code/supernova-rise-at2023aecq-hendrik/reproduce.py
  files:
  - path: findings/code/supernova-rise-at2023aecq-hendrik/reproduce.py
    label: Rebuilds the light curve and the age limits
  - path: findings/code/supernova-rise-at2023aecq-hendrik/exposures.csv
    label: PSF fit in each public exposure, with file name and detector position
  - path: findings/code/supernova-rise-at2023aecq-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: Public JWST NIRCam level-2 exposures (programmes 2561, 2883, 3516, 3538, 4111) from stpubdata.s3.amazonaws.com
credit:
  observed_by: NASA/ESA/CSA James Webb Space Telescope, programmes 2561, 2883, 3516, 3538 and 4111
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Reported to the TNS as AT 2023aecq (AstroNote 2025-217); early light curve measured by Hendrik (@Ginandstocks) with Claude (Anthropic)
data:
  survey: JWST NIRCam
  release: Public MAST archive, as of 2026-12-29
  usage_rules: Public NASA archive data; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - 'Transient Name Server, copy of 2026-12-27 (not the live server): listed as AT 2023aecq, no type'
  - NED (host redshift)
  - arXiv, OpenAlex and web search
  - Skydex, checked in a separate session
  result: The object is known. No publication of its early light curve was found. AstroNote 2025-217 could not be opened (access refused), so the early rise may already be described there. SIMBAD was not checked.
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    x_label: "Days since 25 October 2023, 00:00 UTC"
    y_label: "Brightness in F182M (nanojansky)"
    series:
      - label: "Detector B3"
        style: points
        points:
          [[0.315, 82, 4], [3.908, 461, 6], [5.892, 456, 10], [6.821, 403, 4], [7.35, 369, 5], [17.911, 367, 4], [18.368, 370, 4]]
      - label: "Detector B4"
        style: points
        points:
          [[0.517, 141, 5], [1.239, 269, 4], [3.884, 453, 4], [4.187, 466, 2], [5.902, 435, 8], [7.118, 402, 6], [10.149, 287, 4]]
---

## Plain-language summary

Webb happened to be watching when a star exploded in a distant galaxy. The object was already on record, but the public images also show how it began: a fast rise, a short dip and a second rise.

## Methods

In every single exposure I fitted the host galaxy (from images taken before the outburst), a constant background and a point source at a fixed position. One exposure was rejected because of a detector defect.

## Results

| Date (UTC) | Detector | F182M (nJy) |
|---|---|---:|
| 2023-10-25, 07:30 | B3 | 82 ± 4 |
| 2023-10-25, 12:30 | B4 | 141 ± 5 |
| 2023-10-26 | B4 | 269 ± 4 |
| 2023-10-29 | B4 | 466 ± 2 |
| 2023-11-04 | B4 | 287 ± 4 |
| 2023-11-12 | B3 | 370 ± 4 |

Errors are statistical only. Sixty-eight neighbouring sources stayed constant. The rise is also seen in F210M, F300M, F335M and F410M, and on four detectors at the same sky position. A second measurement with simple apertures, comparing only like detectors, confirmed the rise from 25 to 26 October, the peak, the dip and the second rise.

## Discussion

A short first peak followed by a second one is typical of a star with a thin, extended envelope that first cools after the shock. Such a model fits (chi2 18.8 for 16 points).

Reasons for caution:

- **The rise within the first five hours is not independently confirmed.** It coincides with a change from detector B3 to B4. The second measurement finds B4 brighter by 30 to 60 nJy at later times too; in the fits used here the two agree within 21 nJy on the same day. In F300M, without a detector change, the flux goes from 60 ± 12 to 101 ± 17 nJy, only about 2 sigma.
- **The start time depends on this.** Taken at face value the first F182M image is 1 to 12 hours after the start. Allowing for a 60 nJy detector offset, only "less than about two days" remains.
- **No spectrum.** The type comes from the light curve alone, and even the best template fits poorly.
- **High speed.** The cooling model needs about 33,000 km/s, unusually fast. Dust or a larger magnification could explain that.
- **The envelope size is uncertain** (about 10 to 200 solar radii).
- **The object has faded**, so nothing can be checked with new observations.
