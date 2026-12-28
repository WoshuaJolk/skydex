---
id: euclid-j102317-691254-m81-dwarf-candidate
name: "Euclid J102317.0+691254"
batch_count: null
short_description: "A loose group of faint stars 2.5 degrees from M81; a later test suggests it is probably a chance grouping"
claim: "Euclid DR1 resolves a loose group of 11 star-like sources with old red-giant colours within 0.5 arcmin of RA 155.8209, Dec +69.2150, against 1.12 expected; the brightness of the stars fits the distance of the M81 group, but a later test found no clear excess of the fainter giants a real dwarf should have, so this is probably a chance grouping."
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
  fov_arcsec: 90
  survey: auto
  figure: findings/assets/euclid-j102317-691254-m81-dwarf-candidate/figure.webp
  figure_caption: "Left: Euclid VIS. Middle: positions of sharp sources; red ones have old-giant colours, blue circle 0.5 arcmin. Right: colour and brightness, corrected for dust."
coords:
  ra_deg: 155.8209
  dec_deg: 69.2150
  epoch_mjd: null
identifiers:
  - "Euclid J102317.0+691254"
summary_rows:
  - label: "Faint-star test"
    value: "Not passed: 4 faint giants"
    dim: "2.8 expected from the surroundings, about 10 to 13 if it were a real dwarf"
  - label: "Second telescope"
    value: "8 of 11 stars seen in stacked CFHT r"
    dim: "median 3.7 sigma; the same pattern shifted sideways gives 0.15 +- 0.34"
  - label: "Old-giant stars"
    value: "11 inside 0.5 arcmin"
    dim: "1.12 expected from the surroundings"
  - label: "Strength of fit"
    value: "TS = 34 (about 5.8 sigma)"
    dim: "Plummer profile, 11.7 stars; not corrected for the size of the search"
  - label: "Half-light radius"
    value: "about 25 arcsec"
    dim: "about 440 pc at 3.7 Mpc"
  - label: "Ellipticity"
    value: "about 0.63"
    dim: "uncertain with this few stars"
  - label: "Brightest giants"
    value: "VIS 24.4, 24.7, 24.7, 24.9"
    dim: "one brighter source at the edge; consistent with the M81 group"
reproduce:
  command: null
  files:
    - path: findings/code/euclid-j102317-691254-m81-dwarf-candidate/star_list.csv
      label: "Star-like sources with old-giant colours within 0.8 arcmin"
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
    - "Local Volume Database (nearest entry d1015+69, 45 arcmin away)"
    - "Gatto et al. 2026 (arXiv:2611.16025) Euclid DR1 dwarf list"
    - "Bell et al. 2022 M81 candidates; text of the December 2026 M81 halo map (arXiv:2612.17248)"
    - "NED within 3 arcmin, nearby galaxies and clusters only"
    - "ADS/SciX full text by coordinate-style names"
    - "Skydex findings and attached data tables (no position within 2 arcmin)"
  result: "No earlier report found. SIMBAD (28 December 2026, within 60 arcsec, allowing for star motion) lists nothing here. That does not rule out a report in a paper it has not indexed."
reported_to: "not yet"
---

## Plain-language summary
Euclid's camera is sharp enough to pick out single giant stars in galaxies 12 million light years away. Here eleven of them sit in one small patch of sky near the galaxy M81, which could make this one of its faintest known companions. A later check found almost no extra fainter stars in the same spot, so the group is probably a coincidence.

## Introduction
Ultra-faint dwarf galaxies are among the smallest galaxies known, and very few have been found outside the Milky Way's own neighbourhood.

## Methods
I searched the Euclid DR1 wide catalogue for tight groups of faint, star-like sources. I then recounted this one using only sharp sources (MUMAX_MINUS_MAG below -2.6) with old-giant VIS-H colours, and ran the same count on about 10,000 nearby positions, on sources of the wrong colour, and on fuzzy sources. The same test was run on confirmed M81 dwarfs.

## Results
| Test | This object | Confirmed dwarf d0944+69 |
|---|---|---|
| Best circle | 11 stars, with 0.69 expected (0.5 arcmin) | 8 stars, with 0.24 expected (0.3 arcmin) |
| Best score anywhere else nearby | 4.1, against 7.9 here | 3.6, against 7.0 |
| Wrong-colour stars | No excess | none |
| Fuzzy sources | No excess (score 0.7) | none |
| Plummer fit | TS 34 | TS 59 |

In the VIS image the sources are as sharp as stars: 0.681 +- 0.018 of their light within 0.5 arcsec falls in the central 0.16 arcsec radius, against 0.73 for bright stars in the same field.

### Second telescope
I stacked archival CFHT MegaCam r-band exposures (12 files) and measured the light at each Euclid position. Eight of 11 stars are above 3 sigma, with a median of 3.7 sigma against 2.0 expected. None of 72 sideways shifts of the pattern came close.

### Faint-star test, added 27 December 2026
This test was run after the page went up, and the candidate does not pass it. A real dwarf should also hold fainter giants, just below the brightness range used in the search. I counted star-like sources with old-giant colours at VIS 25.7 to 26.2 within 0.5 arcmin.

| Object | Faint giants found | Expected from the surroundings |
|---|---|---|
| This candidate | 4 | 2.8 |
| Five other M81-area dwarfs and dwarf candidates | 12, 12, 12, 12 and 19 | 2.2 to 2.7 |

Scaling from those five, a real dwarf with this many bright giants should show about 10 to 13 faint ones. The chance of seeing this few would be about 0.4 to 3%. The five are a small and possibly richer comparison set, so this is strong doubt, not proof. The total number of catalogue sources in the circle is normal, and no Gaia star brighter than G = 15 lies within 1.1 arcmin, so I found no sign that a gap or glare hid the faint stars.

## Discussion
After the faint-star test, a chance grouping of stars is the more likely explanation. A distant galaxy cluster would show fuzzy sources, which are not in excess here. The distance rests on only a few bright giants, so it is rough. No diffuse glow is detected, and Subaru's legacy archive has only a shallow i image at this position. The CFHT detection shows that the sources are real and fixed on the sky, but it does not by itself show that they are one galaxy. The wide search covered thousands of fields, so the quoted strength is higher than the true odds. The stars are spread more loosely than in a typical compact dwarf, so a chance grouping of M81 halo stars is a real alternative. Deeper two-colour imaging that shows a clear giant branch would confirm or reject it.
