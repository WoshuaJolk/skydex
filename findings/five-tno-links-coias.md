---
id: five-tno-links-coias
name: Five trans-Neptunian candidates from COIAS volunteers' tracklets
short_description: Five icy bodies beyond Neptune, joined up from sightings made by COIAS volunteers
claim: Unmatched Subaru tracklets measured by COIAS volunteers join into five orbits spanning 327 to 1,036 days, with
  a from 39.3 to 47.9 au. Each body is also seen on 2 to 4 further nights in public Subaru images.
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
- {label: H323758 = H435949, value: a 43.1 au · e 0.05 · i 1.6° · 41.1 au away, dim: 16 positions · 7 nights · 2015
    to 2017 · H about 9.1}
- {label: H301040 = H371189, value: a 47.4 au · e 0.20 · i 2.1° · 46.6 au away, dim: 17 positions · 7 nights · 2016
    to 2017 · H about 8.8}
- {label: H247927 = H371637 = H372370, value: a 48 au · e 0.26 · i 9.8° · 42.1 au away, dim: 13 positions · 6 nights
    · 2016 to 2017 · H about 9.2}
- {label: H301603 = H370266, value: a 40.7 au · e 0.10 · i 24.0° · 38.0 au away, dim: 16 positions · 5 nights · 2016
    to 2017 · H about 9.3}
- {label: H260627 = H457341 = H457343, value: a 39.3 au · e 0.28 · i 10.6° · 49.9 au away, dim: 13 positions · 5 nights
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
reported_to: Not yet reported to the Minor Planet Center. The links alone do not meet its rules on number of nights, so
  they need measurements from the extra nights.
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
| H323758 | 3 | 4 | 0.16 arcsec |
| H301040 | 3 | 4 | 0.16 arcsec |
| H247927 | 3 | 3 | 0.19 arcsec |
| H301603 | 3 | 2 | 0.19 arcsec |
| H260627 | 3 | 2 | 0.14 arcsec |

When a night is predicted from the others, most misses are under 0.4 arcsec. The largest are 5.4 arcsec (H323758, January 2017) and 2.9 arcsec (H260627, January 2018), both months beyond the other nights.

## Discussion

The extra positions are rough, about 0.12 to 0.26 arcsec, and come from stacks of each night's exposures. The faintest detections, for H323758 in March 2015 and H247927 in January 2017, are only 3 to 5 sigma. Three nights alone gave many chance links in shifted-sky tests, so these five rest on the extra nights. Tracklet H370266 in the file also contains three positions from 18th August 2017 on the other side of the sky; they belong to something else and are left out.

## Acknowledgements

Every tracklet used here was found and measured by volunteers of COIAS (Come On! Impacting ASteroids). The finds are theirs first. Thank you to all of them, and to Mira-Ao and dkbk for sharing their lists.
