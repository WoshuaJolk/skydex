---
id: euclid-j101734-672502-m81-dwarf-candidate
name: "Euclid J101734.6+672502"
batch_count: null
short_description: "A tight group of faint stars 2.7 degrees from M81; a later test found too few fainter stars, so it may be chance"
claim: "Euclid DR1 resolves a compact group of 12 star-like sources with old red-giant colours within 0.3 arcmin of RA 154.3943, Dec +67.4172, against 0.51 expected; the brightness of the stars fits the distance of the M81 group, but a later test found fewer fainter giants than a real dwarf should have, so this is a doubtful ultra-faint dwarf galaxy candidate."
claim_type: new discovery
status: candidate
kind: resolved-ultrafaint-dwarf-galaxy-candidate
uat:
  - Dwarf galaxies
  - Galaxy groups
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-27"
viewer: figure
images:
  cutout: null
  fov_arcsec: 72
  survey: auto
  figure: findings/assets/euclid-j101734-672502-m81-dwarf-candidate/figure.webp
  figure_caption: "Top left: Euclid VIS. Top middle: positions of sharp sources; red ones have old-giant colours, blue circle 0.3 arcmin. Top right: colour and brightness, corrected for dust. Bottom: the same patch in Euclid VIS and in seven stacked CFHT r photos, same scale; green stars are seen by both, the red one only by Euclid."
coords:
  ra_deg: 154.3943
  dec_deg: 67.4172
  epoch_mjd: null
identifiers:
  - "Euclid J101734.6+672502"
summary_rows:
  - label: "Faint-star test"
    value: "Not passed: 5 faint giants"
    dim: "2.6 expected from the surroundings, about 9 to 12 if it were a real dwarf"
  - label: "Second telescope"
    value: "11 of 12 stars seen in stacked CFHT r"
    dim: "median 5.6 sigma; the same pattern shifted sideways gives 0.17 +- 0.34"
  - label: "Old-giant stars"
    value: "12 inside 0.3 arcmin"
    dim: "0.51 expected from the surroundings"
  - label: "Strength of fit"
    value: "TS = 59 (about 7.7 sigma)"
    dim: "Plummer profile, 12.4 stars; not corrected for the size of the search"
  - label: "Half-light radius"
    value: "about 13 arcsec"
    dim: "about 230 pc at 3.7 Mpc"
  - label: "Ellipticity"
    value: "about 0.56"
    dim: "uncertain with this few stars"
  - label: "Brightest giants"
    value: "VIS 24.7, 24.8, 24.8, 24.9"
    dim: "none brighter than 24.2; consistent with the M81 group"
reproduce:
  command: null
  files:
    - path: findings/code/euclid-j101734-672502-m81-dwarf-candidate/star_list.csv
      label: "Star-like sources with old-giant colours within 0.6 arcmin"
  repo: null
  data_inputs: "Euclid DR1 MER wide-survey catalogue and VIS mosaic"
credit:
  observed_by: "ESA Euclid; CFHT MegaCam archive"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "Euclid Wide Survey"
  release: "Euclid DR1"
  usage_rules: "Public ESA archive data"
known_check:
  date: "2026-12-27"
  sources:
    - "Local Volume Database (nearest entry DDO 78, 53 arcmin away)"
    - "Gatto et al. 2026 (arXiv:2611.16025) Euclid DR1 dwarf list"
    - "Bell et al. 2022 M81 candidates; text of the December 2026 M81 halo map (arXiv:2612.17248)"
    - "NED within 1.2 arcmin"
    - "ADS/SciX full text by coordinate-style names"
    - "Skydex findings and attached data tables (nearest unrelated position 6 arcmin away)"
  result: "No earlier report found. SIMBAD (28 December 2026, within 60 arcsec, allowing for star motion) lists nothing here. That does not rule out a report in a paper it has not indexed."
reported_to: "not yet"
---

## Plain-language summary
Euclid's camera is sharp enough to pick out single giant stars in galaxies 12 million light years away. Here a dozen of them sit in one small patch of sky near the galaxy M81, which could make this one of its faintest known companions. A later check found too few fainter stars in the same spot, so the group may be a coincidence.

## Introduction
Ultra-faint dwarf galaxies are among the smallest galaxies known, and very few have been found outside the Milky Way's own neighbourhood.

## Methods
I searched the Euclid DR1 wide catalogue for tight groups of faint, star-like sources. I then recounted this one using only sharp sources (MUMAX_MINUS_MAG below -2.6) with old-giant VIS-H colours, and ran the same count on about 10,000 nearby positions, on sources of the wrong colour, and on fuzzy sources. The same test was run on confirmed M81 dwarfs.

## Results
| Test | This object | Confirmed dwarf d0944+69 |
|---|---|---|
| Right-colour stars, 0.3 arcmin circle on a fixed grid | 8, with 0.24 expected | 8, with 0.24 expected |
| Best score anywhere else nearby | 3.4, against 7.0 here | 3.6, against 7.0 |
| Wrong-colour stars | No significant excess (score 1.0) | none |
| Fuzzy sources | No significant excess (score 1.6) | none |
| Plummer fit | TS 59 | TS 59 |

In the VIS image the sources are as sharp as stars: 0.741 +- 0.011 of their light within 0.5 arcsec falls in the central 0.16 arcsec radius, against 0.30 for faint galaxies in the same field.

### Second telescope
I stacked seven archival CFHT MegaCam r-band exposures and measured the light at each Euclid position. Eleven of the 12 stars are above 3 sigma, with a median of 5.6 sigma against 4.5 expected from their Euclid brightness. None of 72 sideways shifts of the pattern came close. The two 548 s exposures and the five later ones each show 10 of the 12 stars on their own. Euclid-M81-UFD1 passes the same test.

### Faint-star test, added 27 December 2026
This test was run after the page went up, and the candidate does not pass it. A real dwarf should also hold fainter giants, just below the brightness range used in the search. I counted star-like sources with old-giant colours at VIS 25.7 to 26.2 within 0.5 arcmin.

| Object | Faint giants found | Expected from the surroundings |
|---|---|---|
| This candidate | 5 | 2.6 |
| Five other M81-area dwarfs and dwarf candidates | 12, 12, 12, 12 and 19 | 2.2 to 2.7 |

Scaling from those five, a real dwarf with this many bright giants should show about 9 to 12 faint ones. The chance of seeing this few would be about 3 to 11%. The five are a small and possibly richer comparison set, so this is strong doubt, not proof. The total number of catalogue sources in the circle is normal, and no Gaia star brighter than G = 15 lies within 2.8 arcmin, so I found no sign that a gap or glare hid the faint stars.

## Discussion
The faint-star test makes a chance grouping of stars a serious possibility. A distant galaxy cluster would show fuzzy sources, which are not in excess here. The distance rests on only a few bright giants, so it is rough. No diffuse glow is detected, and Subaru's legacy archive has no g or i image at this position. The CFHT detection shows that the sources are real and fixed on the sky, but it does not by itself show that they are one galaxy. The wide search covered thousands of fields, so the quoted strength is higher than the true odds. Deeper two-colour imaging that shows a clear giant branch would confirm or reject it.
