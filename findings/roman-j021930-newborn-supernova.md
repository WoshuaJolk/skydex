---
id: roman-j021930-newborn-supernova
name: "Roman J021930.20-040906.8"
short_description: "Probable supernova caught in its first day: not there on 23 December 2026, shining on the 24th, far brighter on the 25th"
claim: "Roman images show a point source 1.0 arcsec from the centre of a galaxy at photometric redshift about 0.17 that was fainter than F087 magnitude 26.6 on 23 December 2026 at 06:22 UTC and at 24.18 +- 0.03 by 24 December 04:22 UTC; Rubin's public alert puts it at i = 22.47 +- 0.08 on 25 December 01:33 UTC. It is probably a supernova whose light first appeared within a 22-hour window."
claim_type: new discovery
kind: supernova candidate
uat:
  - Supernovae
  - Time domain astronomy
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/roman-j021930-newborn-supernova/before.webp"
      label: "Roman, 23 December 2026 (F087, F146)"
    - src: "findings/assets/roman-j021930-newborn-supernova/now.webp"
      label: "Roman, 24 December 2026 (F087, F146)"
  crosshair: false
  fov_arcsec: 10
  scale_label: "10 arcsec wide, new star at the centre, north up, east left"
coords:
  ra_deg: 34.87583
  dec_deg: -4.15188
  epoch_mjd: 61398.18
identifiers:
  - "Rubin diaObject 171387479750344832"
  - "Roman programme 1400"
summary_rows:
  - label: switched on between
    value: "23 Dec 06:22 and 24 Dec 04:22 UTC"
  - label: F087, 23 Dec
    value: "fainter than 26.6"
    dim: "3 sigma"
  - label: F087, 24 Dec
    value: "24.18 ± 0.03"
  - label: Rubin i, 25 Dec
    value: "22.47 ± 0.08"
    dim: "public alert"
  - label: galaxy redshift
    value: "about 0.17"
    dim: "photometric"
viewer_data:
  plot:
    mode: scatter
    x_label: "Hours after 23 December 2026, 00:00 UTC"
    y_label: "Brightness (nanojansky)"
    series:
      - label: "Roman F087"
        points: [[6.2, 10], [6.4, 29], [28.4, 750], [28.5, 765], [28.9, 814]]
      - label: "Roman F106"
        points: [[51.2, 2538], [51.3, 2578], [54.9, 2796], [70.0, 3338], [70.1, 3140]]
      - label: "Roman F129"
        points: [[46.5, 1653], [49.8, 1735], [49.9, 1661], [68.0, 2325], [68.5, 2545]]
      - label: "Roman F146"
        points: [[14.2, 106], [14.6, 100], [29.8, 552], [29.8, 553], [29.9, 536]]
      - label: "Rubin i (public alert)"
        points: [[49.6, 3727]]
reproduce:
  command: null
  files:
    - path: findings/code/roman-j021930-newborn-supernova/photometry.csv
      label: "Brightness in every Roman exposure and in Rubin's alert"
  repo: null
  data_inputs: "Roman programme 1400 level 2 images from MAST; Rubin public alert 171387479750344832 (ALeRCE, Fink)"
credit:
  observed_by: "Nancy Grace Roman Space Telescope (NASA/STScI), programme 1400; NSF-DOE Vera C. Rubin Observatory (public alert)"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic); detected independently by Rubin's alert system"
data:
  survey: "Roman High Latitude Wide Area Survey, deep tier; Rubin public alerts"
  release: "Roman level 2 images on MAST, 24 December 2026"
  usage_rules: "Public data."
known_check:
  date: "2026-12-25"
  sources:
    - Transient Name Server (field list of 06:45 UTC)
    - Rubin public alerts (ALeRCE, Fink)
    - Skydex
  result: "Rubin's public alert of 25 December 01:33 UTC is the only other detection found. The Transient Name Server list for this field, downloaded at 06:45 UTC, had nothing here; a later repeat was refused by the server, so an official name may exist by now."
reported_to: "not yet"
---

## Plain-language summary
Two visits by the Roman telescope less than a day apart caught a new star appearing in a galaxy about two billion light years away. It is probably a supernova seen in its first day, a stage that is rarely photographed.

## Introduction
The first hours of a supernova carry the imprint of the star that exploded and its surroundings, and they fade quickly. Few supernovae have a starting time known to better than a day.

## Methods
We compared the F146 images of Roman's wide-area survey from 23 and 24 December 2026 over 9.7 square degrees, looking for points present in every exposure of one visit and missing in the other. This was the only convincing one; the other 13 were faint spots seen in only two exposures, which chance cosmic-ray hits can explain, and one was the streak of a bright star. We then measured its brightness at a fixed position in every F087 and F146 exposure and looked it up in Rubin's public alerts.

## Results
| UTC | filter | flux (nJy) | AB magnitude |
|---|---|---|---|
| 23 Dec 06:10 to 06:27 | Roman F087 | 20 ± 21 | fainter than 26.6 |
| 23 Dec 14:09 to 14:37 | Roman F146 | 103 ± 16 | 26.4, may be galaxy light |
| 24 Dec 04:22 to 04:56 | Roman F087 | 776 ± 22 | 24.18 |
| 24 Dec 05:43 to 05:59 | Roman F146 | 547 ± 13 | 24.56 |
| 24 Dec 22:28 | Roman F129 | 1,653 ± 50 | 23.35 |
| 25 Dec 01:33 | Rubin i | 3,727 ± 273 | 22.47 |
| 25 Dec 01:44 to 01:55 | Roman F129 | 1,696 ± 34 | 23.33 |
| 25 Dec 03:10 to 03:21 | Roman F106 | 2,558 ± 39 | 22.88 |
| 25 Dec 06:50 | Roman F106 | 2,796 ± 59 | 22.78 |
| 25 Dec 19:59 to 20:34 | Roman F129 | 2,354 ± 50 | 22.97 |
| 25 Dec 21:55 to 22:06 | Roman F106 | 3,179 ± 53 | 22.64 |

It stays at the same place in all six exposures of 24 December, spread over 97 minutes, and Rubin's position a day later agrees within 0.15 arcsec, so it is not a Solar System object. At redshift 0.17 the absolute magnitude is about −15.2 on 24 December and −16.9 on 25 December. Its colours on 25 December are blue, matching a surface near 20,000 K (16,000 to 30,000 K), and over the next 19 hours it kept rising but more slowly, by about a quarter in F106. Hot, blue early light like this is common when a massive star collapses.

## Discussion
Update, 26 December: ten newer Roman exposures were added. The first version listed Roman fluxes on the pipeline's own scale, 10 to 15% too low; the magnitudes were right and have not changed.

The type is still unknown, and no spectrum exists that we know of. The temperature compares two telescopes and ignores dust, and the F106 and F129 flux scales are interpolated from our F087 and F146 calibration, good to about 5%. The galaxy's redshift is an estimate from its colours; a compact neighbour 2.4 arcsec away has a measured but not fully secure redshift of 0.178. The faint F146 signal on 23 December may be the first light of the explosion or a clump in the galaxy. A spectrum in the next few days would settle the type and distance.
