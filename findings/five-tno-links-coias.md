---
id: five-tno-links-coias
name: Five trans-Neptunian candidates from COIAS volunteers' tracklets
short_description: Five icy bodies beyond Neptune, joined up from sightings made by COIAS volunteers
claim: Unmatched Subaru tracklets measured by COIAS volunteers join into five orbits spanning 327 to 1,096 days, with
  a from 39.4 to 47.0 au. Each body is also seen on 2 to 7 further nights in public Subaru images.
claim_type: link of existing observations
status: candidate
kind: Trans-Neptunian object candidates
uat: [Trans-Neptunian objects, Kuiper belt]
moving: true
discoverer: Paul Friend (@paulamihc), linking tracklets found by COIAS volunteers
discovered_date: '2026-12-27'
batch_count: 5
viewer: solar-orbit
coords: {ra_deg: 183.825208, dec_deg: 0.113389, epoch_mjd: 57480.3866}
identifiers: [H323758, H435949, H301040, H371189, H247927, H371637, H372370, H301603, H370266, H260627, H457341,
  H457343]
summary_rows:
- {label: H323758 = H435949, value: a 43.1 au · e 0.05 · i 1.6° · 41.1 au away, dim: 18 positions · 8 nights · 2015
    to 2017 · H about 9.1}
- {label: H301040 = H371189, value: a 47.0 au · e 0.18 · i 2.1° · 46.6 au away, dim: 16 positions · 6 nights · 2016
    to 2017 · H about 8.8}
- {label: H247927 = H371637 = H372370, value: a 46.8 au · e 0.22 · i 9.8° · 42.1 au away, dim: 15 positions · 6 nights
    · 2016 to 2017 · H about 9.2}
- {label: H301603 = H370266, value: a 40.6 au · e 0.10 · i 24.0° · 38.0 au away, dim: 21 positions · 5 nights · 2016
    to 2017 · H about 9.3}
- {label: H260627 = H457341 = H457343, value: a 39.4 au · e 0.27 · i 10.6° · 50.0 au away, dim: 28 positions · 10 nights
    · 2015 to 2018 · H about 8.6}
viewer_data: {orbits_file: findings/code/five-tno-links-coias/orbits.csv}
reproduce:
  command: python3 findings/code/five-tno-links-coias/orbit_check.py findings/code/five-tno-links-coias/observations.txt
    findings/code/five-tno-links-coias/orbits.csv
  files:
  - {path: findings/code/five-tno-links-coias/orbit_check.py, label: Independent two-body refit and leave-one-night-out
      test}
  - {path: findings/code/five-tno-links-coias/observations.txt, label: 'MPC 80-column positions from the Isolated
      Tracklet File (H names), and our own positions from the images (p names)'}
  - {path: findings/code/five-tno-links-coias/orbits.csv, label: Fitted orbits and tracklet names}
  data_inputs: https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz
credit: {observed_by: 'Hyper Suprime-Cam Subaru Strategic Program (HSC-SSP) at the Subaru Telescope, Maunakea', measured_by: 'COIAS
    volunteers (Come On! Impacting ASteroids, a citizen science project), who found and measured every H tracklet
    here and reported them to the Minor Planet Center (station T09)', found_by: 'COIAS volunteers, who found the bodies
    and had paired most of the same-year tracklets (lists by Mira-Ao and dkbk). Paul Friend, with analysis assistance from
    Claude (Anthropic), linked them across years'}
data: {survey: MPC Isolated Tracklet File; Subaru Hyper Suprime-Cam, release: ITF downloaded 27th December 2026; HSC-SSP
    PDR3 single exposures, usage_rules: 'Based on data collected at the Subaru Telescope and retrieved from the
    HSC data archive system, operated by the Subaru Telescope and the Astronomy Data Center at NAOJ. Credit the
    COIAS volunteers, the HSC-SSP survey and the Minor Planet Center.'}
known_check:
  date: '2026-12-27'
  sources: [MPC Distant.txt and MPChecker (27th December 2026), 'MPML mailing list, by tracklet name (27th December 2026)', 'Skydex repository, by tracklet name, position and orbit
      (27th December 2026)', 'F. M. Giorgi catalogue, Zenodo 25157200, by position and orbit', Huang et al. DECam candidate
      list, OrbitSift GCT list, 'Rasbora1337 test of the COIAS pairs (gist 296dbf0b8bf24cd3a1a1b28941a7d1e5), which has the
      two-night pairs but none of these links between years']
  result: No match for any of the five.
reported_to: 'Two of the five were sent to the Minor Planet Center on 27th December 2026: H260627 = H457341 = H457343 (as
  PF26C01) and H301603 = H370266 (as PF26C02), submission 2026-12-27T04:15:05.676_0000CSNf. They are waiting for review.
  The other three have not been sent, because on some nights they are too faint in single exposures.'
---

## Plain-language summary

These look like five small icy bodies beyond Neptune, very roughly 40 to 130 km across. Volunteers of the Japanese COIAS project spotted them in Subaru Telescope pictures. We worked out which sightings from different years belong to the same body.

## Introduction

COIAS volunteers look for moving objects in public Subaru images. Two of them, Mira-Ao and dkbk, keep public lists of slow objects seen on a night or two. The Minor Planet Center still holds nearly all of those tracklets in its Isolated Tracklet File, unmatched. I looked for more nights of each.

## Methods

I fitted a range of orbits to each tracklet or pair and searched the file for others on the same path. I then predicted where each body should be on nights not used in the fit, and looked there in HSC-SSP PDR3 single exposures. Orbits were fitted with my own code and with Find_Orb, and can be checked with the attached script.

## Results

| | Nights in the file | Extra nights in images | Radial rms |
|---|---|---|---|
| H323758 | 3 | 5 | 0.13 arcsec |
| H301040 | 3 | 3 | 0.16 arcsec |
| H247927 | 3 | 3 | 0.21 arcsec |
| H301603 | 3 | 2 | 0.18 arcsec |
| H260627 | 3 | 7 | 0.17 arcsec |

When a night is predicted from the others, most misses are under 0.4 arcsec. The largest are 1.3 arcsec (H301603, June 2016) and 0.9 arcsec (H301040, February 2017).

## Discussion

The extra positions were measured again on 27th December 2026, in single exposures or short stacks of one night, and tied to Gaia stars. They are good to about 0.05 to 0.1 arcsec. The faintest single-night detections are 4 to 5 sigma. At each place, images in other filters show no star or galaxy. Three nights alone gave many chance links in shifted-sky tests, so these five rest on the extra nights. Tracklet H370266 in the file also contains three positions from 18th August 2017 on the other side of the sky; they belong to something else and are left out.

### Correction

The first version of this page, published on 27th December 2026, had two mistakes. The position of H323758 on 26th January 2017 was about 0.9 arcsec out, far more than its stated error. It has been measured again, and the body was also found on 23rd and 28th January 2017. The sighting of H301040 on 4th June 2016 lies on top of a faint galaxy, so it can't be trusted and has been removed. A weak 3 sigma sighting of H323758 on 29th March 2015 has been removed too, and the one on 25th March 2015 (4 sigma) is no longer used. H260627 gained five nights in 2015 and 2016. All five links still stand.

## Acknowledgements

Every tracklet used here was found and measured by volunteers of COIAS (Come On! Impacting ASteroids). The finds are theirs first. Thank you to all of them, and to Mira-Ao and dkbk for sharing their lists.
