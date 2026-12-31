---
id: gct-neptune-trojans-l4
name: "7 L4 Neptune Trojans in the GCT catalogue"
batch_count: 7
short_description: "Seven Neptune Trojans found in archival images"
claim: "Seven objects of the GCT survey are Neptune Trojans around L4. In integrations of one billion years, five of them keep all their test orbits at L4; GCT0015 keeps 24 of 25 and GCT0339 17 of 25."
claim_type: measurement
status: candidate
kind: neptune-trojans
uat:
  - Neptune trojans
  - Trans-Neptunian objects
  - Orbital resonances
moving: true
discoverer: "Gioele Cerati (@gioelecerati)"
discovered_date: "2026-12-29"
viewer: data-plot
identifiers:
  - "GCT0741"
  - "GCT0015"
  - "GCT0339"
  - "GCT0014"
  - "GCT0077"
  - "GCT0044"
  - "GCT0276"
  - "2026 WM7 (GCT0044)"
summary_rows:
  - label: where
    value: "all around L4, 60° ahead of Neptune"
  - label: inclination
    value: "13° to 30°"
    dim: "6 of 7 above 20°"
  - label: size
    value: "about 60 to 260 km"
    dim: "from the brightness, for an albedo between 5% and 15%"
  - label: observed for
    value: "8 to 25 years"
  - label: after one billion years
    value: "five keep all their test orbits at L4"
    dim: "GCT0015 keeps 24 of 25 · GCT0339 keeps 17 of 25"
viewer_data:
  export_pill: "7 Neptune Trojans · GCT survey · 24 or 25 orbits x 1 billion years each"
  plot: {"mode": "scatter", "x_label": "inclination (degrees)", "y_label": "swing around the point (\u00b1 degrees)", "series": [{"label": "this survey, L4 (7)", "points": [[29.8, 17.7], [25.1, 11.1], [24.2, 20.9], [22.8, 17.8], [20.7, 26.5], [20.3, 8.4], [13.2, 6.7]]}, {"label": "known, L4 (31)", "points": [[53.9, 23.8], [38.9, 14.7], [35.7, 3.8], [33.7, 3.9], [31.3, 6.9], [30.8, 32.1], [30.8, 17.6], [29.5, 11.7], [28.3, 25.0], [28.1, 16.4], [25.0, 9.5], [24.1, 21.9], [22.3, 18.2], [20.8, 14.3], [20.5, 23.6], [19.4, 3.8], [18.8, 15.8], [18.6, 29.9], [17.1, 16.1], [16.8, 25.7], [13.2, 14.7], [10.1, 18.0], [9.6, 24.4], [8.2, 9.1], [7.4, 24.2], [6.6, 18.1], [5.3, 16.1], [5.0, 24.3], [4.3, 25.7], [1.4, 17.8], [1.3, 32.5]]}, {"label": "known, L5 (14)", "points": [[33.7, 10.2], [29.7, 11.9], [29.4, 11.9], [28.8, 17.1], [28.0, 8.8], [27.6, 18.7], [27.5, 13.8], [20.2, 23.9], [10.3, 8.5], [9.9, 18.2], [6.7, 27.7], [6.0, 19.5], [5.5, 22.2], [2.5, 27.2]]}]}
images:
  fov_arcsec: 12.2
  scale_label: "GCT0741, 12.2″ fields, north up, east left, slightly smoothed"
  cutouts:
    - src: findings/assets/gct-neptune-trojans-l4/2014-09-26_object.webp
      label: "GCT0741 · Subaru HSC g · 2014-09-26 · 100 s · S/N 28"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-neptune-trojans-l4/2014-09-26_empty.webp
      label: "The same place on another night: nothing at the centre"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-neptune-trojans-l4/2014-09-27_object.webp
      label: "GCT0741 · Subaru HSC i · 2014-09-27 · 60 s · S/N 15"
      crosshair: [0.5, 0.5]
    - src: findings/assets/gct-neptune-trojans-l4/2014-09-27_empty.webp
      label: "The same place on another night: nothing at the centre, a faint fixed source 2.2″ away"
      crosshair: [0.5, 0.5]
  figure: findings/assets/gct-neptune-trojans-l4/figure.webp
  figure_caption: "Top: each Trojan's path over 12,000 years, turning with Neptune. Bottom: inclination and swing of known Trojans and of these."
reproduce:
  command: null
  files:
    - path: findings/code/gct-neptune-trojans-l4/trojans.csv
      label: "One row per object: orbit, size, swing around L4, orbits left after one billion years"
    - path: findings/code/gct-neptune-trojans-l4/integrate.py
      label: "REBOUND integration"
  repo: null
  data_inputs: "GCT survey astrometry; JPL DE440 planet positions; MPC list of distant objects of 2026-12-28"
credit:
  observed_by: "DECam, CFHT MegaCam, Subaru HSC, Pan-STARRS and SDSS programmes in public archives; Telescopio Nazionale Galileo in December 2026; Sormano (587) for GCT0044"
  measured_by: "G. Cerati"
  found_by: "GCT survey (G. Cerati). GCT0044 = 2026 WM7 was also found independently by J. Jongma (arXiv:2611.16046) and was designated from the Sormano observations."
data:
  survey: "GCT survey (gct-archive-407-tnos)"
  release: "2026-12-29"
  usage_rules: "Orbits only; no astrometry in this entry."
known_check:
  date: "2026-12-29"
  sources: ["MPC list of distant objects", "GCT survey page", "Skydex"]
  result: "Apart from GCT0044 = 2026 WM7, none of them matches a designated object. Six of them are already on the GCT survey page; GCT0741 is added here."
reported_to: "GCT0741 was submitted to the Minor Planet Center on 2026-12-29 and accepted for processing (44 positions; the three of 2017 were found later and are not in that submission). No new astrometry of the others in this entry."
---

## Plain-language summary
Two places on Neptune's orbit, 60° ahead of the planet and 60° behind it, can hold small bodies for billions of years. They are called L4 and L5, and the bodies are Neptune's Trojans. Only a few tens are known. My survey has 7, all at L4, and most of them can stay there for at least a billion years.

## Introduction
Neptune Trojans go around the Sun in the same time as Neptune, so they never come close to it. They were probably captured when Neptune moved outwards, long ago. Many of their orbits are strongly inclined, which is hard to explain if they formed in place in a flat disc.

The resonance page (gct-neptune-resonances) already showed that six objects of the survey stay in the 1:1 resonance with Neptune for 10 million years. This entry follows the Trojans a hundred times longer and compares them with the known ones.

## Methods
For each object I took the best orbit and 24 more drawn from the uncertainty of the fit (23 for GCT0741). I integrated them all for one billion years with the Sun and the four giant planets (REBOUND, WHFast, step 0.4 years; largest relative energy error 1e-06). An orbit counts as lost when the object leaves the side of L4, that is when its mean longitude is no longer between 0° and 180° ahead of Neptune.

For the comparison I took every object of the MPC list with a semimajor axis close to Neptune's and integrated its published orbit for one million years. 31 stay at L4 and 14 at L5. 6 of those at L5 were seen in a single season, so their orbits are less certain.

## Results

| object | inclination | eccentricity | swing around L4 | H | size | observed for | orbits still at L4 after 1 billion years |
|---|---:|---:|---:|---:|---:|---:|---:|
| GCT0741 | 29.8° | 0.072 | ±18° | 8.8 | 60–103 km | 8 years, 13 nights | 24 of 24 |
| GCT0015 | 25.1° | 0.080 | ±11° | 7.8 | 95–165 km | 25 years, 29 nights | 24 of 25 |
| GCT0339 | 24.2° | 0.074 | ±21° | 7.8 | 97–168 km | 9 years, 11 nights | 17 of 25 |
| GCT0014 | 22.8° | 0.043 | ±18° | 7.7 | 101–175 km | 19 years, 23 nights | 25 of 25 |
| GCT0077 | 20.7° | 0.030 | ±27° | 7.8 | 96–167 km | 21 years, 23 nights | 25 of 25 |
| GCT0044 | 20.3° | 0.065 | ±8° | 6.8 | 152–263 km | 17 years, 23 nights | 25 of 25 |
| GCT0276 | 13.2° | 0.024 | ±7° | 8.2 | 78–134 km | 8 years, 14 nights | 25 of 25 |

The swing is measured on the best orbit over the first million years.

- Five objects keep all their orbits. GCT0015 loses one, after 213 million years.
- GCT0339 is the weakest: it loses 8 of 25 orbits, the first after 206 million years.
- 6 of the 7 are inclined by more than 20°. Among the known Trojans at L4 they are 15 of 31.

### GCT0741
GCT0741 was not on the survey page before. I found it in public CFHT images of June and July 2022. From that orbit I predicted where it had to be in September 2014 and looked there in public Subaru images: it is in all ten exposures that cover the place, on two nights. Three public CFHT images of 2017 show it again, within 0.3″ of the prediction (S/N 22 together), and that is a third opposition. I have no image of those places on other dates to exclude a fixed source directly; the chance of a false source, from displaced places, is 0.075 %. The orbit now rests on 47 positions on 13 nights over almost eight years. It is the most inclined of the seven, at 29.8°, and moves around L4 with the same swing as GCT0014.

## Discussion
One billion years is about a fifth of the age of the Solar System. The result says that these orbits are long-lived; it does not prove that the objects have been there since the beginning. The integrations go forward in time and have only the Sun and the four giant planets.

The high share of inclined orbits is not a measurement of the real population. The images I used cover some latitudes much better than others, and that changes which inclinations can be found. The same is true for the absence of L5 objects: in the years of most of the images L5 was in front of the crowded star fields of the Milky Way.

The MPC orbit of 2026 WM7 (GCT0044) still uses only the eight days of its discovery, so it does not look like a Trojan there. With all the observations, over 17 years, it clearly is one.

## Corrections
- 2026-12-29: shorter title.
- 2026-12-31: GCT0741 now has 47 positions on 13 nights in three oppositions (44, 11 and two before). The orbit and the result of the long integration do not change. The long integration was run with the orbit from the first 44 positions.
