---
id: euclid-j084559-655944-dwarf-galaxy-candidate
name: "Euclid J084559.1+655944"
batch_count: null
short_description: "A stretched group of faint stars that could be a very faint nearby galaxy, or a chance line-up"
claim: "Euclid DR1 shows an excess of star-like sources with old red-giant colours at RA 131.4964, Dec +65.9955: 14 within 0.5 arcmin at VIS 23.4 to 25.7 against 1.9 expected, and 13 at VIS 25.7 to 26.7, fainter than the search used, against 3.6 expected; this is a weak ultra-faint dwarf galaxy candidate, with fewer faint stars than confirmed dwarfs show and an unusually stretched shape."
claim_type: new discovery
status: candidate
kind: resolved-ultrafaint-dwarf-galaxy-candidate
uat:
  - Dwarf galaxies
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: null
  fov_arcsec: 72
  survey: auto
  figure: findings/assets/euclid-j084559-655944-dwarf-galaxy-candidate/figure.webp
  figure_caption: "Euclid VIS, Y and H in colour, 66 arcsec wide, north up. Right: the same photo with star-like, old-giant-coloured sources marked. Blue circles are in the brightness range the search used; orange ones are fainter."
coords:
  ra_deg: 131.4964
  dec_deg: 65.9955
  epoch_mjd: null
identifiers:
  - "Euclid J084559.1+655944"
summary_rows:
  - label: "Stars the search could use"
    value: "14 inside 0.5 arcmin"
    dim: "VIS 23.4 to 25.7; 1.9 expected from the surroundings"
  - label: "Fainter stars, not used by the search"
    value: "13 inside 0.5 arcmin"
    dim: "VIS 25.7 to 26.7; 3.6 expected; confirmed dwarfs show 16 to 61"
  - label: "Fuzzy sources"
    value: "no excess"
    dim: "7 against 6.7 expected at VIS 23 to 25"
  - label: "Shape"
    value: "strongly stretched"
    dim: "the fit hits its limit at ellipticity 0.8"
  - label: "Strength of fit"
    value: "TS = 52"
    dim: "Plummer profile, about 18 stars; not corrected for the size of the search"
  - label: "Distance"
    value: "not measured"
    dim: "the brightest stars would allow a few megaparsecs"
reproduce:
  command: null
  files:
    - path: findings/code/euclid-j084559-655944-dwarf-galaxy-candidate/star_list.csv
      label: "Star-like sources with old-giant colours within 1 arcmin"
  repo: null
  data_inputs: "Euclid DR1 MER wide-survey catalogue; Euclid VIS, Y and H mosaics; CFHT MegaCam archive"
credit:
  observed_by: "ESA Euclid; CFHT MegaCam archive"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "Euclid Wide Survey"
  release: "Euclid DR1"
  usage_rules: "Public ESA archive data"
known_check:
  date: "2026-12-29"
  sources:
    - "Local Volume Database (nearest entry DDO 53, 1.2 degrees away)"
    - "Text of arXiv:2611.16025 (Euclid DR1 dwarfs) and arXiv:2612.17248 (M81 halo map)"
    - "HyperLeda, NGC 2000, open cluster and globular cluster catalogues in VizieR"
    - "Galaxy cluster lists in VizieR within 3 arcmin"
    - "NED (only a background source 11 arcsec away)"
    - "Skydex findings and attached data tables"
  result: "No earlier report found. SIMBAD could not be checked because the service was down."
reported_to: "not yet"
---

## Plain-language summary
The faintest galaxies are so thin that they look like a slight crowding of faint stars. This spot has such a crowding. It could be a tiny galaxy, but it is stretched out and rather sparse, so it may also be stars and distant galaxies that happen to line up.

## Introduction
Ultra-faint dwarf galaxies are the smallest galaxies known. Few have been found beyond the Milky Way's own neighbourhood.

## Methods
I searched the Euclid DR1 wide catalogue for tight groups of faint, star-like sources with old-giant colours. I then ran a second test on 932 spots that had failed my first filter. It counts stars too faint for the search to have used, which a real dwarf should also have. This spot was the strongest one with nothing known beside it.

## Results
| Object | VIS 23.4 to 25.7 | VIS 25.7 to 26.7 |
|---|---|---|
| This candidate | 14 (1.9 expected) | 13 (3.6 expected) |
| d0944+69 | 13 (1.6) | 16 (3.6) |
| d0926+70 | 38 (1.1) | 49 (2.2) |
| d0955+70 | 56 (1.4) | 61 (3.2) |
| d1006+67 | 39 (1.4) | 47 (3.5) |
| d1014+68 | 71 (1.8) | 35 (3.6) |

Counts are inside 0.5 arcmin. The other five are confirmed dwarfs near M81. A sixth, d0944+71, shows no excess at its listed position, so the test can miss a real galaxy.

- **Compared with nearby sky.** The faint count was matched at about 0.01% of random places in the same field.
- **Compared with equally clumpy places.** Among 441 overlapping trial positions with a similar bright clump, 0.2% had as many faint stars.
- **A stricter faint range is weaker.** At VIS 25.7 to 26.2 there are 6 stars against 1.6 expected, while the five dwarfs above have 12 to 38.
- **Second telescope.** Two stacked CFHT r photos show 3 of 8 tested stars above 3 sigma. They are too shallow for the rest.

## Discussion
A chance line-up is a serious possibility. The search covered a large part of the sky, and testing 932 spots makes a few lucky ones certain. The stretched shape is unusual, though a real dwarf pulled by a neighbour can look like that.

A distant galaxy cluster would normally add fuzzy sources, and there is no excess of those. The distance is unknown. The position is 7.3 degrees from M81, so membership of that group is not established. Deeper two-colour imaging that shows a clear giant branch would settle it.
