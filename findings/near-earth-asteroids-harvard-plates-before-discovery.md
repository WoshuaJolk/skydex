---
id: near-earth-asteroids-harvard-plates-before-discovery
name: "1998 TU3"
batch_count: 18
short_description: "18 near-Earth asteroids caught on Harvard photographs 4 to 92 years before their first recorded sighting"
claim: "50 digitised Harvard plates of 1895 to 1984 show 18 near-Earth asteroids at the places JPL predicts, 4 to 92 years before the first observation the Minor Planet Center lists. Candidate identifications: nobody has yet examined the glass plates. Three rest on one weak image each."
claim_type: precovery
status: candidate
kind: asteroid
moving: true
known_host: true
uat:
  - Near-Earth objects
  - Asteroids
  - Astrometry
discoverer: "Matt (@millarm), with an AI agent (Claude)"
discovered_date: "2026-12-31"
viewer: solar-orbit
images:
  cutouts:
    - {src: "findings/assets/near-earth-asteroids-harvard-plates-before-discovery/b28425.webp", label: "1998 TU3 · Harvard plate b28425 · 1901-09-04", crosshair: [0.5, 0.5]}
    - {src: "findings/assets/near-earth-asteroids-harvard-plates-before-discovery/mf13652.webp", label: "1998 TU3 · Harvard plate mf13652 · 1929-10-12", crosshair: [0.5, 0.5]}
    - {src: "findings/assets/near-earth-asteroids-harvard-plates-before-discovery/b63680.webp", label: "1998 TU3 · Harvard plate b63680 · 1938-09-16", crosshair: [0.5, 0.5]}
  fov_arcsec: 300
  scale_label: "5 arcmin across, north up, east left"
coords:
  ra_deg: 326.45174
  dec_deg: -49.13479
  epoch_mjd: 29157.9867
identifiers:
  - "4953 (1990 MU)"
  - "5587 (1990 SB)"
  - "65706 (1992 NA)"
  - "52768 (1998 OR2)"
  - "66146 (1998 TU3)"
  - "53319 (1999 JM8)"
  - "68063 (2000 YJ66)"
  - "143992 (2004 AF)"
  - "(887) Alinda"
  - "(1943) Anteros"
  - "(3753) Cruithne"
  - "(4954) Eric"
  - "(3122) Florence"
  - "(3352) McAuliffe"
  - "(1981) Midas"
  - "(66391) Moshup"
  - "(1866) Sisyphus"
  - "(1685) Toro"
summary_rows:
  - label: "Lead asteroid"
    value: "1998 TU3, 9 plates from 1899 to 1945"
    dim: "first listed observation 1982"
  - label: "Longest gap"
    value: "1998 OR2, 1895"
    dim: "92 years early, but one short image"
  - label: "Distance from JPL's prediction"
    value: "8 arcsec (median)"
    dim: "search radius 25 arcsec"
viewer_data:
  el: {a: 0.7875698, e: 0.4836979, i: 5.4152789, node: 101.8773140, peri: 84.9879557, M0: 356.8219579, n: 1.4101668, epoch: 2461200.5}
  obs_jd: [2414941.7652, 2415631.8778, 2418198.8327, 2425896.5253, 2425911.403, 2428464.429, 2429158.4867, 2429162.4214, 2431701.6367]
reproduce:
  command: "python3 findings/code/near-earth-asteroids-harvard-plates-before-discovery/measure.py findings/code/near-earth-asteroids-harvard-plates-before-discovery/targets.csv plates.csv cache"
  files:
    - {path: findings/code/near-earth-asteroids-harvard-plates-before-discovery/measure.py, label: "Prediction, trail filter and controls"}
    - {path: findings/code/near-earth-asteroids-harvard-plates-before-discovery/targets.csv, label: "Plates, times and observatories"}
    - {path: findings/code/near-earth-asteroids-harvard-plates-before-discovery/plates.csv, label: "Measurements, with Ganymed and Ivar included"}
  repo: null
  data_inputs: "Harvard plate cutouts (DASCH DR7 public service); JPL Horizons"
credit:
  observed_by: "Harvard College Observatory and its stations at Arequipa, Bloemfontein, Cambridge, Oak Ridge and Mount John"
  measured_by: "Matt (@millarm) with Claude"
  found_by: "Matt (@millarm) with Claude"
data:
  survey: "Harvard plates (DASCH)"
  release: "DR7"
  usage_rules: "Public scans; credit DASCH at the Center for Astrophysics | Harvard & Smithsonian"
known_check:
  date: "2026-12-31"
  sources: ["Minor Planet Center observation lists", "JPL Small-Body Database", "Skydex", "OpenAlex", "Zenodo and arXiv records through web search"]
  result: "None of the 18 has an earlier observation in the Minor Planet Center lists. Qianghao Wu already reported Ganymed (1898) and Ivar (1901) on Harvard plates, so they are not counted here. Harvard's printed bulletins and Zenodo's own search could not be read."
reported_to: "not yet"
---

## Plain-language summary
Old glass photographs kept at Harvard show 18 near-Earth asteroids long before anyone recorded them, one of them as early as 1895. Each asteroid moved during the exposure, so most left short streaks where today's orbits say they should be.

## Introduction
Searches for early images of near-Earth asteroids have used the Palomar, ESO and French plates ([Perlbarg et al. 2023](https://doi.org/10.1051/0004-6361/202347100)). Qianghao Wu was first to report two on Harvard plates: [Ganymed in 1898](https://doi.org/10.5281/zenodo.24600764) and [Ivar in 1901](https://doi.org/10.5281/zenodo.24691137). We ran a wide search before we knew of that work, and count only other asteroids here.

## Methods
We traced 6,750 near-Earth asteroids (H below 20.5) back to 1888, matched them to 443,000 Harvard exposures, measured 1,012 cutouts and looked at every hit. We then re-measured the chosen plates with JPL Horizons positions for the recorded observatory, using a filter with the length and direction of the predicted trail. As a control we moved each prediction 110 arcsec to four sides. Claude (Anthropic) ran the analysis.

## Results
48 of the 50 plates give a filter signal-to-noise above 5 at the predicted place, against 12 of 200 control places. The images lie a median of 8 arcsec from JPL's prediction.

| Asteroid | Earliest plate | Plates | First listed | Years early |
|---|---|---|---|---|
| 1998 OR2* | 1895-05-14 | 1 | 1987 | 92 |
| 1992 NA* | 1903-09-03 | 1 | 1992 | 89 |
| 1998 TU3 | 1899-10-14 | 9 | 1982 | 83 |
| Cruithne | 1901-07-26 | 2 | 1973 | 72 |
| Florence | 1930-08-01 | 3 | 1979 | 49 |
| 1990 MU | 1930-06-18 | 1 | 1974 | 44 |
| 2004 AF | 1945-07-31 | 1 | 1985 | 40 |
| Eric | 1939-08-10 | 3 | 1975 | 36 |
| Anteros | 1937-05-02 | 7 | 1968 | 31 |
| Midas | 1947-03-17 | 1 | 1973 | 26 |
| 2000 YJ66* | 1939-08-09 | 1 | 1964 | 25 |
| McAuliffe | 1945-03-19 | 1 | 1963 | 18 |
| Toro | 1932-07-27 | 2 | 1948 | 16 |
| 1990 SB | 1938-05-03 | 2 | 1953 | 16 |
| Moshup | 1984-05-27 | 1 | 1998 | 14 |
| 1999 JM8 | 1981-08-31 | 1 | 1990 | 9 |
| Sisyphus | 1946-05-02 | 12 | 1955 | 9 |
| Alinda | 1913-11-27 | 1 | 1918 | 4 |

\* One weak image each. We also find Ganymed on 15 plates (1898 to 1924) and Ivar on 9 (1901 and 1929).

## Discussion
- The plates were chosen because something showed, so the counts above describe the chosen plates and are not a detection rate. The controls do not remove stars, which cause most of their high values.
- 1998 OR2 is a 17 arcsec image, 12 arcsec from its predicted place. 1992 NA is blurred and lies 15 arcsec to the side of its path, more than we can explain. 2000 YJ66 is faint. Ten asteroids rest on a single plate.
- Most of the larger offsets run along the trail, as a clock error of minutes would cause. Cruithne's two images lie 11 and 15 arcsec to the side, for a reason we do not know. JPL's positions are already better than these plates for all 18, so the orbits do not improve.
- We left out Geographos in 1926 (too faint).
- Examining the original glass of the single-plate cases would settle them.
