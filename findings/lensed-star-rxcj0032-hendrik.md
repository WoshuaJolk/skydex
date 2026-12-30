---
id: lensed-star-rxcj0032-hendrik
name: Lensed star candidate in RXC J0032.1+1808
short_description: Probable single distant star that nearly doubled in brightness within 2.3 days
claim: 'Candidate: a point source at RA 8.050146, Dec +18.131462, beside a lensed arc (photometric redshift about 1.65) behind the galaxy cluster RXC J0032.1+1808, brightened by a factor 1.83 ± 0.05 in all ten NIRCam filters between 2025-11-28 and 2025-11-30 without changing colour. Probably a single, extremely magnified star. No spectrum of the star.'
claim_type: new discovery
status: candidate
kind: lensed-star-candidate
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/lensed-star-rxcj0032-hendrik/before_after.webp
  cutouts:
  - src: findings/assets/lensed-star-rxcj0032-hendrik/before_after.webp
    label: 2024-12-05, 2025-11-28, 2025-11-30, change and photometry
  - src: findings/assets/lensed-star-rxcj0032-hendrik/colour.webp
    label: Colour image
  - src: findings/assets/lensed-star-rxcj0032-hendrik/field.webp
    label: 60 arcsec field, North up
  cutout_label: JWST NIRCam, North up, East left
  fov_arcsec: 6
  survey: auto
  blink_surveys: []
coords:
  ra_deg: 8.050146
  dec_deg: 18.131462
  epoch_mjd: 61010.0
identifiers:
- RXC J0032.1+1808 star candidate (8.050146 +18.131462)
summary_rows:
- label: change
  value: x 1.83 ± 0.05 in 2.3 days
  dim: same factor in ten filters (chi2 9.9 for 9) · five neighbours constant
- label: a year earlier
  value: 15-18 nJy (F150W2, 2024-12-05)
  dim: 68 -> 120 nJy in F150W on 2025-11-28 / 11-30
- label: arc redshift
  value: about 1.65 (1.55-1.75)
  dim: photometric only
- label: needed magnification
  value: about 2,000-13,000
  dim: if one luminous supergiant
- label: not settled
  value: no spectrum of the star
  dim: two of three lens models put the critical line 2.0 and 3.7 arcsec away
viewer_data:
  export_pill: RXC J0032 star candidate · ten filters, two dates
  plot:
    mode: scatter
    x_label: Wavelength (µm)
    y_label: Flux (nJy, PSF fit)
    x_min: 0.7
    x_max: 4.7
    y_min: 0
    y_max: 140
    legend_pos: top-right
    series:
    - label: '2025-11-28'
      color: '#2563eb'
      style: line+points
      points:
      - - 0.9
        - 19.3
        - 1.2
      - - 1.15
        - 60.0
        - 1.7
      - - 1.5
        - 68.2
        - 2.8
      - - 1.99
        - 61.4
        - 3.2
      - - 2.1
        - 62.8
        - 2.8
      - - 2.77
        - 54.5
        - 2.6
      - - 2.99
        - 46.3
        - 3.5
      - - 3.57
        - 38.5
        - 4.6
      - - 4.08
        - 27.1
        - 4.0
      - - 4.4
        - 28.1
        - 3.9
    - label: '2025-11-30'
      color: '#d97706'
      style: line+points
      points:
      - - 0.9
        - 30.1
        - 1.2
      - - 1.15
        - 106.9
        - 7.6
      - - 1.5
        - 119.7
        - 4.2
      - - 1.99
        - 126.5
        - 2.3
      - - 2.1
        - 113.6
        - 2.6
      - - 2.77
        - 101.9
        - 2.3
      - - 2.99
        - 89.6
        - 4.9
      - - 3.57
        - 76.9
        - 2.2
      - - 4.08
        - 60.4
        - 5.5
      - - 4.4
        - 58.6
        - 4.2
reproduce:
  command: python3 findings/code/lensed-star-rxcj0032-hendrik/measure.py
  files:
  - path: findings/code/lensed-star-rxcj0032-hendrik/measure.py
    label: Re-measures the star and five comparison sources in every public exposure
  - path: findings/code/lensed-star-rxcj0032-hendrik/measurements.csv
    label: All PSF fits, Hubble limits and counter-image limits
  repo: null
  data_inputs: Public JWST NIRCam level-2 exposures, programmes 5594 (obs 50) and 6882 (obs 3), from stpubdata.s3.amazonaws.com
credit:
  observed_by: NASA/ESA/CSA James Webb Space Telescope, programmes 5594 and 6882 (VENUS); NASA/ESA Hubble Space Telescope
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
data:
  survey: JWST NIRCam
  release: Public MAST archive, as of 2026-12-29
  usage_rules: Public NASA archive data; no proprietary period.
known_check:
  date: '2026-12-29'
  sources:
  - 'TNS: local copy of the public list dated 2026-12-27'
  - NED cone search
  - Skydex main and pull requests by position
  - arXiv, OpenAlex and web search
  - VENUS lensing census, arXiv:2611.33142 and arXiv:2512.05180
  result: No entry at this position in any of these. The VENUS team has placed NIRSpec slits on the arc and may know the star. SIMBAD could not be checked.
reported_to: not yet
---

## Evidence
- **Fast, colourless brightening.** Between 2025-11-28 and 2025-11-30 the source rose by the same factor in all ten filters (chi2 9.9 for 9 degrees of freedom).
- **Not a calibration effect.** Five neighbouring sources stayed constant (15 ratios between 0.88 and 1.06).
- **Present before.** It was faintly visible at the same place on 2024-12-05.
- **Constant within each visit** of 0.9 hours (slopes −0.04 ± 0.07 and −0.04 ± 0.04 per hour).
- **Near the critical line without any lens model.** The lower of two arcs shows two mirrored knots. The star lies 0.2 arcsec beside the line joining them and 0.4 arcsec from their midpoint.
- **Lens model.** The glafic v2 critical line passes through the position.
- **Colour** of a hot supergiant (about 8,000 K) with a Balmer break at the arc's photometric redshift.
- **Hubble** (2011 and 2016) shows nothing, with a noise of 25-39 nJy.

## Measured
| Filter | 2025-11-28 | 2025-11-30 |
|---|---|---|
| F090W | 19.3 ± 1.2 | 30.1 ± 1.2 |
| F115W | 60.0 ± 1.7 | 106.9 ± 7.6 |
| F150W | 68.2 ± 2.8 | 119.7 ± 4.2 |
| F200W | 61.4 ± 3.2 | 126.5 ± 2.3 |
| F210M | 62.8 ± 2.8 | 113.6 ± 2.6 |
| F277W | 54.5 ± 2.6 | 101.9 ± 2.3 |
| F300M | 46.3 ± 3.5 | 89.6 ± 4.9 |
| F356W | 38.5 ± 4.6 | 76.9 ± 2.2 |
| F410M | 27.1 ± 4.0 | 60.4 ± 5.5 |
| F444W | 28.1 ± 3.9 | 58.6 ± 4.2 |

PSF-fit fluxes in nJy. On 2024-12-05, F150W2 gave 15.3 ± 2.0 and 18.3 ± 1.3 nJy in two sets of exposures.

## Inferred
- Probably one luminous star near the critical line, brightened by a compact object passing in front (microlensing). The magnification needed is about 2,000-13,000.
- A star cluster cannot double in 2.3 days without changing colour. A variable active nucleus is not directly excluded, but would be expected to show a counter-image.

## Confidence
Judgment calls, not computed probabilities. The brightening is real: high. A single lensed star: probable.

## Arguments against
- No spectrum of the star. A public NIRSpec slit lies 0.5 arcsec away; it shows a continuum break compatible with z = 1.6-1.9 and no secure line.
- The star lies 0.2 arcsec beside the ridge of the arc.
- Two other lens models put the critical line 2.0 arcsec (zitrin-nfw) and 3.7 arcsec (lenstool v2) away.
- No counter-image is seen at the mirrored place (1-4 nJy, no detection). Unequal microlensing could explain this.
- A star in our own Galaxy is not strictly excluded. The motion over one year is 6 ± 4 mas, not significant. A white dwarf of this colour would be about 5 kpc away, and three brightness levels without a colour change do not fit an eclipse.
- ZTF has one alert 0.5 arcsec away (ZTF26acdicgq, 28 October 2026, i = 17.2). Its deep real-bogus score is 0.008 and nothing was seen before or after, so it is an image artefact.
- A very young supernova fits the colour and the earlier detection poorly, but is not fully excluded.

## Left out
- No other cluster in this programme has two visits a few days apart, so the same search could not be repeated elsewhere.

## Open questions
- Does it keep flickering? Any new visit would tell.
- A spectrum of the star and a secure arc redshift.
- SIMBAD was not reachable on 2026-12-29 and has not been checked. TNS was checked in a copy from 27 December.

## Reproduce
`measure.py` needs numpy and astropy and takes about half a minute. It uses a 0.10 arcsec aperture without aperture correction, so absolute values are lower than the PSF fits. The ratios agree: 1.88 in F150W and 1.84 in F277W, with the comparison sources constant.

## Corrections
- None yet.
