---
parent: carina-red-clump-background-group-candidate
id: red-sources-sit-on-small-dust-clouds
title: "27 rebuilt red sources sit on small cold dust clouds; the declination is near -59.15, not -58.68"
kind: correction
author: "Haden Wasserbaech (@spartanhaden)"
date: '2026-12-28'
summary: "Herschel shows small cold dust clouds where the red Roman sources crowd. Stars behind them may explain it without a galaxy group, but the dust seen is about 11 times too thin for the colours. The printed declination is about half a degree off. Single galaxies are not excluded."
coords:
  ra_deg: 159.29
  dec_deg: -59.153
evidence:
  - label: Place
    value: "RA 159.29, Dec about -59.15 (worked out from the entry's own text), not -58.68"
  - label: Extra 500 micron light under the red sources
    value: "5.6 to 5.8 MJy/sr for 27 red sources; 0.2 to 0.3 for 3,153 ordinary stars in the same circle"
  - label: Under 12 knots of red sources
    value: "7 MJy/sr in each of two Herschel scans; 0.2 ± 1.0 when the pattern of knots is moved"
  - label: Temperature of the extra dust
    value: "about 15 K; nothing extra at 70 micron"
  - label: Not shown
    value: "that no galaxy is among the red sources; this needs spectra"
images:
  cutout: findings/followups/carina-red-clump-background-group-candidate/assets/red-sources-sit-on-small-dust-clouds/cutout.webp
  cutout_label: "Roman F106, F158, F213, October 2026: J103706.5-590743 and the stars around it"
  fov_arcsec: 40
  scale_label: 10"
  crosshair: false
  figure: findings/followups/carina-red-clump-background-group-candidate/assets/red-sources-sit-on-small-dust-clouds/figure.webp
  figure_caption: "Left: 368 red point sources on the Herschel map. In the thick cloud at the upper left nearly all stars are reddened, so few stand out from their neighbours. The lower right edge has little Roman coverage. The dust under the small knots shows only faintly on this grey scale. The galaxy is drawn at its near-infrared counterpart, 1.6 arcmin from the radio position that the distances in the text refer to. Right: how much redder than usual the sources in one knot are."
reproduce:
  command: "cd findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/ && uv run --with numpy,pandas,scipy python check.py"
  files:
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/README.md
      label: "What each file and column is"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/check.py
      label: "Prints the measured numbers of this page"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/members_27.csv
      label: "The rebuilt list of 27 red sources"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/knots.csv
      label: "The 12 knots and their Herschel brightness"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/stars_rebuilt_circle_and_knot.csv
      label: "All point sources in the corrected circle and around one knot"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/stars_printed_place.csv
      label: "All point sources at the printed place"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/red_stars_8arcmin.csv
      label: "368 red point sources within 8 arcmin"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/red_stars_thick_clouds.csv
      label: "Red stars behind thick clouds, as a colour reference"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/herschel_500_a.csv
      label: "Herschel 500 micron, first scan"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/herschel_500_b.csv
      label: "Herschel 500 micron, second scan"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/herschel_250_a.csv
      label: "Herschel 250 micron, first scan"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/herschel_250_b.csv
      label: "Herschel 250 micron, second scan"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/herschel_70_a.csv
      label: "Herschel 70 micron"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/build_tables.py
      label: "Makes the tables and cut-outs from the public files"
    - path: findings/followups/carina-red-clump-background-group-candidate/code/red-sources-sit-on-small-dust-clouds/make_figure.py
      label: "Draws the figure"
  data_inputs: "Roman programme 1059 source catalogues and coadds (MAST); Herschel observations 1342211615 and 1342255011, PACS and SPIRE maps (IRSA); HIZOA-S catalogue (VizieR J/AJ/151/52)"
---

## Findings
@pmcao's entry found a crowd of very red point sources in Roman images and read it as a possible background galaxy group. An update there withdrew that reading for most of the bright members, but not the statement that no local dust shows. The source list is not public, so we rebuilt one from the public Roman catalogues.

- **The place.** The entry's sky cell, 158m61x38y74, spans Dec -59.17 to -59.09, not the printed -58.68. The printed place is 31 arcmin from the galaxy HIZOA J1036-59, not 3.8. The printed RA and those 3.8 arcmin give Dec -59.15. There we count 27 sources over 0.55 mag too red in F146-F213, a cut chosen to give about the entry's 28; at the printed place, 4.
- **Dust under the red sources.** At 500 micron these 27 places are on average 5.6 to 5.8 MJy/sr brighter than their surroundings; those of ordinary stars in the same circle, 0.2 to 0.3. The same pattern moved elsewhere does as well in about 1 of 700 tries. Cuts from 0.5 to 0.7 mag give 4.3 to 5.8.
- **Knots.** Of 368 sources within 8 arcmin that are over 0.5 mag too red in F158-F213, and over 0.1 mag in F184-F213 where that is measured, 137 gather in 12 knots under an arcminute wide. Herschel shows extra dust there in two separate scans, at about 15 K for standard dust. It also works backwards: the 40 brightest spots at 250 micron, chosen without the stars, hold 126 red sources, against 36 ± 14 when moved.
- **A cloud of uneven depth.** In the knot of J103706.5-590743, a red source of the [companion entry](https://skydex.org/intrinsically-red-faint-population-orion-carina), about 50 of the 120 sources within 18 arcsec of the centre are more than 0.2 mag too red in F158-F213, where 5 to 7 are expected. The shifts spread up to 0.9 mag; J103706.5 itself is off by 2.1 mag.

So small dust clouds can account for the crowd if they are denser in places than Herschel can resolve (see Limits); we found nothing in it that requires a galaxy group.

## Ruled out, or unlikely
| Could it be | Result |
| --- | --- |
| Wrong catalogue colours | 26 of the 27 are also too red in F158-F213, by at least 0.3 mag in the catalogue and at least 0.17 mag in our own photometry of the images |
| Colours that dust cannot make | In F106, F129, F146 and F184 the knots' shifts have the same proportions, within about 9%, as those of 1,584 stars behind thick clouds near the printed place |
| Far-infrared light from distant galaxies | Unlikely. 9 of the 12 knots give over 0.1 Jy at 500 micron; 0.01 such sources are expected here (Wardlow et al. 2013) |

## Limits
- **Too little dust.** The colours need more dust than Herschel sees: about 11 times more for the 27 red sources, 5 times for the shifted stars around J103706.5-590743, and 2 times when the shift is averaged over every star there. Herschel blurs over 36 arcsec and the dust properties are assumed, so denser spots may be hidden; we have not shown it.
- **No spectra.** Single galaxies may be among the red sources; colours alone do not exclude them.
- **Only the crowding is addressed.** 200 of the 368 red sources lie clearly outside the knots, on little or no extra dust.
- **Our first test failed.** Fixed in advance, it compared the whole circle with its surroundings and found too little dust. The knots were tested after we saw them on a zoomed map.
- The entry says its F158 colours reject dust. Those in our knots fit dust; our 27 sources fit less well: for the same F158 shift, the 11 we could compare have F146 shifts about 10% larger than stars behind thick clouds.

**Next test:** spectra of a few red sources, or the carbon monoxide data of Rebolledo et al. (2016) at Galactic l 286.44, b -0.63.

## Already known
ESA's Herschel/PACS catalogue (Marton et al. 2017) lists extended 160 micron sources at 4 of the 12 knots. The 60 dust clumps of Duronea et al. (2015) around Gum 31 all lie farther north. Maps of dust temperature and column density by Roccatagliata et al. (2013), from the same observations as our first scan, cover this place; so do the carbon monoxide and Herschel dust maps of Rebolledo et al. (2016). We have not compared our knots with either. On 28 December 2026 we found no earlier dust explanation of this crowd in Skydex, GitHub, ADS, arXiv, VizieR, 22 public result archives or our index of Zenodo. We could not check the Hi-GAL clump list here (Elia et al. 2021).

Measured by Haden Wasserbaech, working with Claude AI agents; two separate agent runs, one of them not told the result, also found the extra dust with their own code. Data: NASA Nancy Grace Roman Space Telescope programme 1059, from MAST at STScI; ESA Herschel (PACS and SPIRE; first scan from the programme of T. Preibisch, second from that of S. Molinari) through the NASA/IPAC Infrared Science Archive, which is funded by NASA and operated by the California Institute of Technology; HIZOA-S (Staveley-Smith et al. 2016) through VizieR, CDS, Strasbourg.
