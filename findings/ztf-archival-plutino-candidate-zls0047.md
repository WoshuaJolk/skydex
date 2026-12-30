---
id: ztf-archival-plutino-candidate-zls0047
name: "zls0047"
short_description: "A faint icy body near Neptune's distance, on an orbit like Pluto's; seen in thirteen pictures of 2012 to 2015"
subtitle: "Candidate · found in ZTF, decided by archival pictures of two larger telescopes"
claim: "A candidate uncatalogued body beyond Neptune, about magnitude 22.2, found by adding up ZTF pictures of one night in 2019 and then seen in thirteen single archival pictures of two larger telescopes on four nights, 2012 to 2015: a 39.10 au, e 0.276, i 10.7°, probably locked to Neptune's 3:2 resonance. Ten positions reported to the Minor Planet Center, not designated."
claim_type: discovery in archival images
status: candidate
kind: trans-neptunian-object-candidate
uat:
  - Trans-Neptunian objects
  - Kuiper belt
  - Astrometry
moving: true
discoverer: "Sergiy Usatyuk (@Rasbora1337)"
discovered_date: "2026-12-27"
viewer: solar-orbit
identifiers:
  - "zls0047 (working name; trkSub in the attached ADES file)"
coords:
  ra_deg: 70.813402
  dec_deg: 25.457640
  epoch_mjd: 56361.267809
images:
  cutouts:
  - src: "findings/assets/ztf-archival-plutino-candidate-zls0047/2013-03_body.webp"
    label: "zls0047 · 2013-03-10 · CFHT 3.6 m, Maunakea · single picture, S/N 14"
    crosshair: [0.5, 0.5]
  - src: "findings/assets/ztf-archival-plutino-candidate-zls0047/2013-03_same-spot.webp"
    label: "zls0047 · The same spot on 2013-01-19 · CFHT 3.6 m, Maunakea · nothing of its brightness"
    crosshair: [0.5, 0.5]
  - src: "findings/assets/ztf-archival-plutino-candidate-zls0047/2012_body.webp"
    label: "zls0047 · 2012-02-16 · Mayall 4 m, Kitt Peak · single picture, S/N 17 · not in the report to the MPC; the brighter mark to the right is a star"
    crosshair: [0.5, 0.5]
  - src: "findings/assets/ztf-archival-plutino-candidate-zls0047/2012_same-spot.webp"
    label: "zls0047 · The same spot on 2018-11-04 · CFHT 3.6 m, Maunakea · only the star is left"
    crosshair: [0.5, 0.5]
  - src: "findings/assets/ztf-archival-plutino-candidate-zls0047/2013-01_body.webp"
    label: "zls0047 · 2013-01-19 · CFHT 3.6 m, Maunakea · single picture, S/N 9 · the weakest night"
    crosshair: [0.5, 0.5]
  - src: "findings/assets/ztf-archival-plutino-candidate-zls0047/2013-01_same-spot.webp"
    label: "zls0047 · The same spot on 2013-03-10 · CFHT 3.6 m, Maunakea · nothing of its brightness; grey: edge of the chip"
    crosshair: [0.5, 0.5]
  - src: "findings/assets/ztf-archival-plutino-candidate-zls0047/2015_body.webp"
    label: "zls0047 · 2015-02-12 · Mayall 4 m, Kitt Peak · single picture, S/N 22 · not in the report to the MPC"
    crosshair: [0.5, 0.5]
  - src: "findings/assets/ztf-archival-plutino-candidate-zls0047/2015_same-spot.webp"
    label: "zls0047 · The same spot on 2011-01-28 · CFHT 3.6 m, Maunakea · nothing of its brightness"
    crosshair: [0.5, 0.5]
  fov_arcsec: 18
  scale_label: "18″ · north up, east left"
  figure: "findings/assets/ztf-archival-plutino-candidate-zls0047/at-a-glance.webp"
  figure_caption: "zls0047 · Three spots on the body's night (above) and on another date (below): the dot in the ring is gone, it moved on"
summary_rows:
  - label: orbit
    value: "a 39.102 ± 0.007 au · e 0.2760 · i 10.703°"
    dim: "about the Sun, epoch JD 2458790.5; thirteen positions on four nights, 2012 to 2015"
  - label: Neptune
    value: "3:2 in 100 of 100 orbits"
    dim: "drawn from the errors of one fit that includes ZTF's places, over 1 million years"
  - label: size
    value: "about 90 to 180 km, if"
    dim: "it reflects 16 to 4 % of the light; assumed, not measured"
  - label: MPC
    value: "positions submitted 2026-12-28"
    dim: "10 positions on 2 nights of 2013; pending, not designated. 2012 and 2015 were not sent"
  - label: next
    value: "2027-01-15: RA 114.440°, Dec +30.602°"
    dim: "0 h UTC from the Earth's centre, good to about 4″ (1 sd)"
viewer_data:
  export_pill: "Candidate · a body beyond Neptune, on an orbit like Pluto's · archival pictures 2012–2019"
  orbits_file: findings/code/ztf-archival-plutino-candidate-zls0047/orbits.json
  el:
    a: 39.101772
    e: 0.275969
    i: 10.702983
    node: 57.657727
    peri: 21.998992
    M0: 7.260851
    n: 0.004030969
    epoch: 2458790.5
  obs_jd:
  - 2455973.657662
  - 2456311.728445
  - 2456361.736351
  - 2457065.647928
  - 2458790.9224
reproduce:
  command: null
  files:
    - path: findings/code/ztf-archival-plutino-candidate-zls0047/what_is_sure.md
      label: "What is sure and what is not: the tries, ZTF's tests and the one it missed, the thirteen pictures, orbit, resonance, size"
    - path: findings/code/ztf-archival-plutino-candidate-zls0047/zls0047.psv
      label: "ADES (PSV): all thirteen positions, each marked as sent or not sent to the Minor Planet Center; names of submitter and measurer are placeholders"
    - path: findings/code/ztf-archival-plutino-candidate-zls0047/exposures.csv
      label: "Every exposure behind every position: true mid-exposure time, programme, observer as in the header"
    - path: findings/code/ztf-archival-plutino-candidate-zls0047/orbits_with_errors.json
      label: "The orbit with errors, what is left over, places for the next year"
    - path: findings/code/ztf-archival-plutino-candidate-zls0047/orbits.json
      label: "The orbit for the viewer"
    - path: findings/code/ztf-archival-plutino-candidate-zls0047/acknowledgements.md
      label: "The providers' acknowledgement texts"
  repo: null
  data_inputs: "ZTF images of field 660 (IRSA); CFHT MegaCam pictures listed in exposures.csv (CADC); Mayall Mosaic pictures kp1524616 and k4m_150212_033530 (Astro Data Archive at NSF NOIRLab); Gaia"
credit:
  observed_by: "Zwicky Transient Facility on the 1.2-m Samuel Oschin telescope, Palomar (I41; PI M. Graham). CFHT with MegaCam (T14), 2013-01-19 and 2013-03-10: programme 12BD94, PI J.-C. Cuillandre, observer in the headers QSO Team. Mayall 4-m with Mosaic, Kitt Peak (695), PI A. Rest: 2012-02-16, programme 2012A-0419, observer A. Rest; 2015-02-12, programme 2015A-0371, observer G. Narayan. Archives: IRSA, CADC, Astro Data Archive at NSF NOIRLab; star places from Gaia."
  measured_by: "AI agent sessions directed by the poster; the CFHT pictures measured more than once with separately written programs"
  found_by: "AI agent sessions directed by the poster"
data:
  survey: "ZTF; CFHT MegaCam; Mayall Mosaic"
  release: "Public archive images as served in December 2026"
  usage_rules: "Public archive data; acknowledgements required (acknowledgements.md)"
known_check:
  date: "2026-12-28"
  sources:
    - "Whole files of December 2026, compared with our own program: 1,604,111 orbits of the Minor Planet Center and 1,604,150 of JPL, none alike; 8,927,689 unlinked observations, none within 30″."
    - "IMCCE's SkyBoT (15′ around): 2013-03-10: nearest known body 4.1′ away; 2013-01-19: 2.9′; both ordinary asteroids."
    - "JPL's identification service: asked, no answer within six minutes; JPL's whole orbit file was compared instead (above)."
    - "Skydex at commit add470e of 2026-12-28: no orbit or place like it among its entries."
    - "The Minor Planet Center's checker: not asked, it had refused us on 2026-12-25."
  result: "In no public list found. OrbitSift says it holds back the places of about 110 of its bodies; zls0047 may be among them."
reported_to: "Minor Planet Center, 2026-12-28: submission 2026-12-28T23:34:32.357_0000CSpK (10 positions on 2 nights, T14); pending, not designated"
---

## Plain-language summary

A small icy world near Neptune's distance, too faint to notice, turned up when ZTF pictures of one night in 2019 were added along a slow motion. Two bigger telescopes had photographed it by chance on four nights between 2012 and 2015.

## Introduction

Hundreds of bodies are known on such orbits, which go round the Sun twice while Neptune goes round three times, as Pluto does; this is one more, not a new kind. It comes from the same search of ZTF nights as zls0003 and zls0013. More candidates of that search exist; they are not reported.

## Methods

One night of ZTF was added along the slow motions a distant body can have, and the path was followed to other ZTF nights. Its place was then reckoned for archival pictures of other telescopes before each was opened, and the same spots were looked at on other dates. A second session repeated this with its own programs. All software was written and run by AI agents directed by the poster.

## Results

| | |
|---|---|
| Strength in the ZTF night | 14.7 in the search, 11.2 in the second session |
| Larger telescopes | 13 pictures, 4 nights, S/N 6 to 22 |
| Same spots on another date | nothing of its brightness |
| Orbit, without ZTF | a 39.102 ± 0.007 au, e 0.2760, i 10.703° |
| Size, if it reflects 16 to 4 % | about 90 to 180 km |

The larger telescopes decide. The orbit from ZTF and CFHT alone led to the two Kitt Peak pictures of 2012 and 2015 within 0.1″.

## Discussion

ZTF's own evidence is weak: some 55 finds were followed, and this one joined only at a second try after a mistake of ours. January 2013 is weak too. The case rests on March 2013 and the two Kitt Peak nights.

Only two nights have two or more pictures, and only these were reported. A third should be in Subaru's archive (February 2021), which we have not asked. In all 100 orbits tried it stays in step with Neptune, but all 100 rest on one fit.

Another search holds back the places of some 110 bodies, so somebody may have this one already. Every test and doubt is in `what_is_sure.md`.
