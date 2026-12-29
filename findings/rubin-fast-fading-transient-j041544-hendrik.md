---
id: rubin-fast-fading-transient-j041544-hendrik
name: 'Fast-fading outburst in a faint galaxy (Rubin 171361125746606105, candidate)'
short_description: A flash in a faint galaxy that lost two thirds of its light within eight days
claim: The Rubin source 171361125746606105, for which no earlier report was found, faded from i = 22.20 to 23.49 mag in 9.0 days (0.150 +/- 0.013 mag per day) within 0.1 arcsec of the centre of a faint disc galaxy resolved by Euclid. It is a candidate for a luminous fast transient; the luminosity depends on a photometric redshift (about 1.1-1.6, no spectrum), and only one filter is available.
claim_type: new discovery
status: candidate
kind: transient
uat:
- Transient sources
- Time domain astronomy
- High energy astrophysics
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/rubin-fast-fading-transient-j041544-hendrik/rubin_61393.webp
  cutouts:
  - src: findings/assets/rubin-fast-fading-transient-j041544-hendrik/euclid_before.webp
    label: 'Euclid VIS, February 2025, before the outburst'
  - src: findings/assets/rubin-fast-fading-transient-j041544-hendrik/rubin_reference.webp
    label: 'Rubin reference image, i band'
  - src: findings/assets/rubin-fast-fading-transient-j041544-hendrik/rubin_61393.webp
    label: 'Rubin i band, 2026-12-19'
  - src: findings/assets/rubin-fast-fading-transient-j041544-hendrik/rubin_61402.webp
    label: 'Rubin i band, 2026-12-28'
  cutout_label: Rubin i band, 2026-12-19
  fov_arcsec: 6
coords:
  ra_deg: 63.93664
  dec_deg: -42.12297
  epoch_mjd: 61393.1965
identifiers:
- Rubin diaObject 171361125746606105
- 'host: Euclid DR1 J041544.791-420722.63'
summary_rows:
- label: fading
  value: 0.150 mag per day
  dim: '68% range 0.137-0.163; four nights, 19 to 28 December 2026, i band only'
- label: host galaxy
  value: VIS = 24.5 mag, half-light radius 0.46 arcsec
  dim: 'Euclid DR1 catalogue; axis ratio 0.26, point-source probability 0.00008'
- label: redshift (photometric)
  value: 'Euclid 1.64 (95%: 0.96-2.68)'
  dim: 'Legacy Survey DR10 1.17 (0.24-2.54); own fit 1.1 (0.6-2.1); no spectrum'
- label: brightness if z = 0.96-1.64
  value: M = -21.1 to -22.2
  dim: 'at z = 0.3 it would be only -18.5'
- label: comparison sources
  value: 25 neighbours checked, 5-15 usable per night
  dim: 'median brightness within 2.1% of normal on every night'
- label: gamma-ray or X-ray trigger
  value: none found in GCN circulars since mid-November 2026
  dim: 'GRB 261216A is 13.6 deg away and excluded by its IPN annulus'
- label: not checked
  value: SIMBAD could not be checked
  dim: 'Transient Name Server only through a daily copy of 2026-12-29'
reproduce:
  command: python3 findings/code/rubin-fast-fading-transient-j041544-hendrik/reproduce.py
  files:
  - path: findings/code/rubin-fast-fading-transient-j041544-hendrik/reproduce.py
    label: Loads the public data and re-measures fading, luminosity and host shape
  - path: findings/code/rubin-fast-fading-transient-j041544-hendrik/light_curve.csv
    label: Rubin light curve and fitted line
  - path: findings/code/rubin-fast-fading-transient-j041544-hendrik/luminosity.csv
    label: Absolute magnitude for a range of redshifts
  - path: findings/code/rubin-fast-fading-transient-j041544-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: Rubin alert and forced photometry through the public Fink LSST API; Euclid DR1 VIS mosaic, tile 102027650, public AWS bucket
credit:
  observed_by: NSF-DOE Vera C. Rubin Observatory; Euclid (ESA)
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in public Rubin alerts distributed by the Fink broker
data:
  survey: Rubin LSST alerts, Euclid DR1, Legacy Survey DR10
  release: Rubin alerts of December 2026; Euclid DR1
  usage_rules: Derived values and small cutouts from public data; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - Skydex main branch and all retrievable pull request heads
  - Transient Name Server, daily copy of 2026-12-29 (not the live server)
  - NED
  - 'VizieR through the CfA mirror; NSC DR2; RACS (radio)'
  - GCN circulars, mid-November to 28 December 2026
  - arXiv, OpenAlex
  result: No earlier report of this outburst was found. SIMBAD could not be checked. The public Rubin alert itself was visible to every broker, so others may be following it without having said so.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-fast-fading-transient-j041544-hendrik/light_curve.csv", "x": "days", "y": ["mag_ab"], "line": ["fit_mag"], "err": "mag_err"}
    mode: "scatter"
    x_label: "Days since 19 December 2026"
    y_label: "Brightness of the extra light (AB magnitudes)"
    invert_y: true
    series:
      - label: "Rubin, i band"
        style: points
        points:
          [[0, 22.205, 0.049], [6.991, 23.216, 0.147], [7.996, 23.446, 0.137], [8.955, 23.494, 0.219]]
      - label: "Steady fading, 0.15 mag per day"
        style: line
        points:
          [[0, 22.204], [7.996, 23.404], [8.955, 23.547]]
---

## Plain-language summary

Something flared up in a very faint, probably distant galaxy and lost two thirds of its light within eight days. If the galaxy is as far away as its colours suggest, this was an unusually powerful and short-lived explosion.

## Introduction

Most supernovae fade over weeks. Only a few kinds of events are both very luminous and gone within days, such as AT 2018cow-like transients and the afterglows of gamma-ray bursts.

## Methods

I searched 226,819 new Rubin sources (28 October to 28 December 2026) for fast changes and re-measured the best ones on the public cutouts. Artificial outbursts showed that the search recovers only about 20% of AT 2018cow-like events at 22 mag. I tested the shape of the host in the Euclid VIS image against stars and 1,500 artificial point sources of the same brightness.

## Results

| Date (2026) | i (mag) | Error |
|---|---:|---:|
| 19 December | 22.20 | 0.05 |
| 26 December | 23.22 | 0.15 |
| 27 December | 23.45 | 0.14 |
| 28 December | 23.49 | 0.22 |

A steady decline of 0.150 mag per day fits all four points. A power law fits equally well, for example t^-1.2 starting about five days before the first detection. None of the 1,500 artificial point sources looks as extended as the host, and a disc fits far better than a point (chi-squared 291 against 1,053 for 193 pixels).

## Discussion

Reasons for caution:

- **Colour unknown.** All four points are in the i band, so a blue colour is not shown.
- **Rise not seen.** No Rubin visit covers the position earlier in the searched period, and seven days are missing after the first point.
- **Distance is photometric.** At z = 0.3 this would be a fast supernova of ordinary brightness.
- **Star or galaxy?** The Legacy Survey lists the source at this position as point-like, and the Euclid colours alone do not decide (star 0.56, galaxy 0.45). The Legacy images are blurred by the atmosphere to about 1 arcsec, too coarse for a galaxy this small; the sharper Euclid image resolves it.
- **Chance alignment.** A dwarf nova in the Milky Way halo could lie in front of the galaxy. The chance is about 0.13% per object, but many objects were searched.
- **Near the centre (0.08 arcsec).** A flare of a weak active nucleus or a fast tidal disruption event is not excluded; RACS shows no radio source.

Deep g, r and z images in the next days, with X-ray and radio observations, would be decisive. A spectrum of the host can follow later.
