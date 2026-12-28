---
parent: roman-j034145-472204-sn
id: broad-line-hubble-pair-december
title: "Roman VAR J034207.29-471209.5: broad H-alpha at NGC 1433's own speed; Hubble shows two sources"
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "For gwam's variable in NGC 1433: ESO spectra of 2019 show H-alpha about 600 km/s wide at the galaxy's speed. The varying light sits on one of two Hubble sources 0.13 arcsec apart. It faded by 0.36 mag in 11 days and was about 0.2 mag up from that low on 15 December."
coords:
  ra_deg: 55.530365
  dec_deg: -47.202647
evidence:
  - label: Broad H-alpha, 21 and 22 November 2019
    value: "about 600 km/s wide, 1.0e-16 erg/s/cm2, on both nights; not seen at the neighbour or at 150 empty places a night"
  - label: Place of the light lost in November
    value: "within about 0.02 arcsec of Hubble source A; source B is 0.13 arcsec from A"
  - label: 5/6 to 16/17 November 2026
    value: "0.36 mag fainter (mean of five filters); 21 neighbours change by at most 0.10"
  - label: 16/17 November to 15 December 2026
    value: "about 0.2 mag brighter (mean of the same five filters), one visit; 20 neighbours change by at most 0.12; not seen in the two reddest filters"
  - label: Not shown
    value: "whether A or B makes the broad line, and what kind of object it is"
images:
  figure: findings/followups/roman-j034145-472204-sn/assets/broad-line-hubble-pair-december/figure.webp
  figure_caption: "Top left: the Hubble pair A and B; the cross marks the light that Roman lost in November 2026. Top right: brightness on the three Roman dates (the last is one visit) against neighbours. Bottom: the 2019 spectrum of A and B together; the neighbour W shows the narrow lines alone."
reproduce:
  command: "cd findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/ && uv run --with numpy,scipy python check.py"
  files:
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/README.md
      label: "What each file is, and how to start from the public files"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/check.py
      label: "Prints the measured numbers of this page"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/muse_halpha.csv
      label: "MUSE spectra around H-alpha, both nights: the object and the neighbour W"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/muse_blank_places.csv
      label: "The same measurement at 150 empty places a night"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/other_broad_lines.csv
      label: "Search for broad lines at other wavelengths"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/roman_flux.csv
      label: "Roman: 149 exposures, the object and 183 neighbours"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/roman_sources.csv
      label: "Places of the neighbours"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/varying_light_position.csv
      label: "Place of the varying light, five filters"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/hubble_2015.csv
      label: "Hubble cut-outs of July 2015 (F657N, F547M)"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/hubble_2015_info.csv
      label: "Star positions and noise in those cut-outs"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/hubble_2013.csv
      label: "Hubble cut-outs of September 2013, for the figure"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/make_figure.py
      label: "Draws the figure"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/roman_cutouts.py
      label: "Fetches the Roman cut-outs"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/roman_photometry.py
      label: "Measures the Roman cut-outs"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/position.py
      label: "Ties Roman to Hubble and places the varying light"
    - path: findings/followups/roman-j034145-472204-sn/code/broad-line-hubble-pair-december/muse_extract.py
      label: "Takes the spectra out of the MUSE cubes"
  data_inputs: "Roman programme 1089 (MAST); ESO VLT/MUSE programme 1100.B-0651(C); Hubble programmes 13364 and 13773"
---
## Findings
Two Skydex pages listed this source before us, from Roman images. @pmcao, Anna Cao and Alex Cao (12 December, gap1089_2323, [follow-up of their tidal-disruption search](https://skydex.org/roman-commissioning-tde-search-null#followup-artefact-tests-and-9166)) called it a variable galaxy nucleus or a transient. gwam (@novagwamrtx-hub, 13 December, the parent entry) proposed a massive variable star in the galaxy NGC 1433. Neither showed a spectrum. Public ESO spectra favour gwam's view that it belongs to NGC 1433; the kind of object stays open.

- **Broad hydrogen light at the galaxy's speed.** MUSE spectra of 21 and 22 November 2019 show H-alpha about 600 km/s wide (590 to 660, depending on the fit), centred at 1,110 to 1,150 km/s. The narrow lines of the gas cloud around it, region 490 of Groves et al. 2023, sit at 1,000 km/s.
- **The fading light is on one of two sources.** Hubble shows two sources 0.13 arcsec apart. The light that Roman lost in November sits on the redder one, A.
- **It faded, then brightened again.** From 5/6 to 16/17 November 2026 it faded by 0.36 mag (about 28 percent less light); both pages had seen this fade. On 15 December, a visit neither page used, it was about 0.2 mag (about 20 percent) brighter than at that low (our weakest result, see Limits).

## Ruled out, or unlikely
| Could it be | Result |
| --- | --- |
| A quasar or galaxy nucleus far behind | Unlikely. No broad line that would point to another redshift stands out from 4,800 to 9,300 angstrom (a gap at 5,790 to 5,990 left out); some of the 150 empty places show bumps as high as the highest here. A quasar would have to lie by chance within about 0.2 arcsec of whatever makes the line at NGC 1433's speed |
| Light of the gas cloud | Its brighter part W, 0.7 arcsec west, has the same narrow lines and no broad one |
| An ordinary supernova remnant | It would normally show strong light of sulphur ([S II]) too. Broad [S II] is below about 15% of the H-alpha |
| A calibration error in Roman | None of about 20 neighbours with 0.3 to 4 times its flux changed as much in the five-filter mean, in either step |

## Limits
- **The broad line is not tied to A.** MUSE blurs A and B into one, and we could place the line only to about 0.1 arcsec.
- **The line may have changed.** A Hubble H-alpha image of July 2015 shows a smooth glow there. If the cloud is smooth, a point source as strong as the 2019 line fits badly at A or B (chi-square worse by about 20 to 70); half that strength at A fits with one of our two star images but not the other. The line may have grown since, or part of it may come from elsewhere in the blur.
- **The kind of object is open.** A luminous star with strong emission lines fits, but eclipsing hot stars are not excluded.
- **The December brightening rests on one visit**, three exposures per filter at a new roll angle. It is about four times the neighbours' scatter (the fade: ten times), in the mean of the five filters from 0.6 to 1.6 micron. In the two reddest (1.8 and 2.1 micron) the fade was small or absent and we see no recovery, but neighbours scatter by 0.1 to 0.2 mag there. Whether it was fully back is open: on 15 December it was 0.17 mag below its level of 5/6 November, but one of 20 neighbours had changed by nearly as much (0.16).
- Separate agent runs with their own code gave 0.18 to 0.25 mag for the brightening (two to four times the scatter) and 0.34 to 0.38 for the fade (five to thirteen times). They disagree on broad H-beta, so we give no value.

**Next test:** a spectrum or H-alpha image sharp enough to separate A from B.

## Already known
We found no paper on this star and no earlier report of the broad line in Skydex and its pull requests, ADS, arXiv, GitHub, our Zenodo index or VizieR (28 December 2026). SIMBAD did not answer. Egorov et al. 2023 (arXiv:2307.10277) mapped NGC 1433 by H-alpha line width and brightness; this place is in their undisturbed class. We could not get their table.

Measured by Haden Wasserbaech, working with Claude AI agents. Data: Roman programme 1089 and Hubble programmes 13364 (LEGUS) and 13773, from MAST at STScI and the Canadian Astronomy Data Centre; observations collected at the European Southern Observatory under ESO programme 1100.B-0651(C) (VLT/MUSE; PHANGS-MUSE, Emsellem et al. 2022).
