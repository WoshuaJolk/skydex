---
id: gaia-false-quasar-redshift-luminous-stars
name: 'Four luminous stars in nearby galaxies that Gaia had given false quasar redshifts'
short_description: False quasar redshifts in Gaia led to luminous stars in four galaxies, three with strong hydrogen light, one brightening
claim: 'Four luminous stars in nearby galaxies stand in Gaia DR3''s list of quasar candidates with a false redshift near 4.36. Josh Ludan had shown before us why Gaia gives such values to luminous stars with strong hydrogen light. Public spectra show strong hydrogen emission (Hα 11 to 17 times the starlight) from the stars in NGC 253, NGC 300 and NGC 5023; their nitrogen and doubly ionised oxygen lines are together too weak for an ordinary nebula. The one in NGC 1313, listed as a likely young star cluster in 2004, brightened by about 0.8 mag from 2003 to 2016 in Hubble images; we found no reduced spectrum of it. Which kind of luminous star they are is open, and a small cluster around each is not excluded. Three were already massive-star candidates from their colours. The one in NGC 300 was also published as a variable star in 2004, among a few stars discussed as possible luminous blue variables or yellow hypergiants, and was a target of an ESO programme on such stars in 2013.'
claim_type: 'measurement: hydrogen emission of three catalogued sources and brightening of a fourth, in public data (novelty provisional, SIMBAD was offline on 2026-12-26)'
kind: luminous stars in nearby galaxies, three with strong hydrogen emission
uat:
- Massive stars
- Emission line stars
- Quasars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
batch_count: 4
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-false-quasar-redshift-luminous-stars/figure.webp
  figure_caption: 'Public spectra of three stars (MUSE 2022, MUSE 2016, SDSS 2017), divided by their starlight; the hydrogen line Hα runs far off the top. The dip at 589 nm in NGC 253 is at the place of the sodium lines. For the star in NGC 1313 we found no reduced spectrum; its panel shows the change in Hubble brightness against 43 other stars in the same images.'
coords:
  ra_deg: 11.91993
  dec_deg: -25.26822
  epoch_mjd: null
identifiers:
- Gaia DR4 2344030048774095104
- Gaia DR4 5001351156900045056
- NGC_300-700
- '[MPG2004] 82'
- Gaia DR4 1526655814810382080
- SDSS J131208.20+440053.6
- Gaia DR4 4671554155977076480
- NGC_1313-241
- n1313-317
summary_rows:
- label: Hα in NGC 253, NGC 300, NGC 5023
  value: 11 to 14, 11 to 12 and 14 to 17 times the starlight
  dim: VLT/MUSE and SDSS spectra
- label: Star in NGC 1313
  value: about 0.8 mag brighter, 2003 to 2016
  dim: Hubble; 43 field stars -0.02, scatter 0.06; Gaia agrees
reproduce:
  command: 'cd findings/code/gaia-false-quasar-redshift-luminous-stars/ && uv run --with numpy python verify.py'
  files:
  - path: findings/code/gaia-false-quasar-redshift-luminous-stars/README.md
    label: What each file is, how the stars were chosen, second and third checks
  - path: findings/code/gaia-false-quasar-redshift-luminous-stars/verify.py
    label: Recomputes the quoted numbers (seconds)
  - path: findings/code/gaia-false-quasar-redshift-luminous-stars/make_figure.py
    label: Draws the figure
  - path: findings/code/gaia-false-quasar-redshift-luminous-stars/stars.csv
    label: The stars and their false redshifts
  - path: findings/code/gaia-false-quasar-redshift-luminous-stars/spectra.csv
    label: Spectra of the stars in NGC 253, NGC 300 and NGC 5023
  - path: findings/code/gaia-false-quasar-redshift-luminous-stars/line_test_empty_positions.csv
    label: Line strengths against 24 empty positions beside the stars in NGC 253 and NGC 300
  - path: findings/code/gaia-false-quasar-redshift-luminous-stars/ngc300_2013_spectrum.csv
    label: Three lines of the star in NGC 300 in August 2013 (VLT/GIRAFFE)
  - path: findings/code/gaia-false-quasar-redshift-luminous-stars/hubble_ngc1313.csv
    label: The star in NGC 1313 and its field stars, Hubble Source Catalog
  - path: findings/code/gaia-false-quasar-redshift-luminous-stars/hubble_ngc1313_star.csv
    label: All Hubble measurements of that star
  - path: findings/code/gaia-false-quasar-redshift-luminous-stars/hubble_gaia_ngc1313.csv
    label: Gaia and Hubble magnitudes of the star and 30 others
  - path: findings/code/gaia-false-quasar-redshift-luminous-stars/gaia_ngc5023.csv
    label: Gaia DR4 brightness of the star in NGC 5023, 2014 to 2019
  repo: null
  data_inputs: Public survey data, listed under data. Raw images and cubes are not attached.
credit:
  observed_by: ESA Gaia (DPAC); ESO VLT with MUSE and GIRAFFE; SDSS; NASA/ESA Hubble
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. False redshifts of luminous blue variables and their explanation: Josh Ludan (Skydex). Star in NGC 300: variable star no. 82 of Mennickent, Pietrzyński & Gieren 2004 (MNRAS 350, 679), who discuss it among possible luminous blue variables and yellow hypergiants; target of ESO programme 091.D-0015 (Mehner, Humphreys, de Wit), 2013. Star in NGC 1313: listed as star cluster n1313-317 by Larsen 2004 (A&A 416, 537). Massive-star candidates by colour: Maravelias et al. 2026 (A&A 709, A218; NGC 300, NGC 1313) and Tranin et al. 2025 (A&A 695, A226; NGC 5023, NGC 1313).'
data:
  survey: Gaia; VLT/MUSE; VLT/GIRAFFE; SDSS; Hubble
  release: Gaia DR3 and DR4 quasar tables, Gaia DR4 brightness measurements (epoch photometry); MUSE cubes of ESO programmes 098.B-0193 and 108.2289; reduced GIRAFFE spectra of ESO programme 091.D-0015; SDSS DR17 spectrum (plate 8377, MJD 57783, fibre 778); Hubble Source Catalog v3 (programmes 5446, 9774, 9796, 13364, 13773)
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). MUSE and GIRAFFE: based on observations collected at the European Southern Observatory under ESO programmes 091.D-0015, 098.B-0193 and 108.2289, from the ESO Science Archive Facility (CC BY 4.0). SDSS (www.sdss.org). Hubble: NASA/ESA Hubble Space Telescope; Hubble Source Catalog (Whitmore et al. 2016), via MAST at STScI. VizieR, CDS, Strasbourg.'
known_check:
  date: '2026-12-26'
  sources:
  - Skydex, 26 December, 2,773 entries and their files by Gaia number, name and position (two known stars as controls); its open and merged pull requests; GitHub code by Gaia number
  - ADS full text, by Gaia number and coordinate name; arXiv listings by galaxy
  - VizieR (copy of October 2026), all journal tables within 2 arcsec of each star, about 30,000 tables per star, every reply checked for completeness; the AAVSO variable star index; NED within 6 arcsec
  - ESO archive, spectra and cubes at the places of the three southern stars
  - Zenodo by Gaia number, records of December 2026 that mention Gaia DR4 (complete to 22 December, partly to 24 December)
  - About 45 papers, most on massive stars in nearby galaxies, scanned by position
  result: 'Known before: the star in NGC 300 as variable no. 82 of Mennickent et al. 2004 (MNRAS 350, 679; mean V 18.62, scatter 0.10 mag, 1999-2000), who place it on the red extension of the line for luminous blue variables at minimum light; the stars in NGC 300 and NGC 1313 in Maravelias et al. 2026, those in NGC 5023 (no. 125736) and NGC 1313 (no. 75266) as yellow supergiant candidates in Tranin et al. 2025, who quote the SIMBAD type star cluster for the last; that one also as likely young star cluster n1313-317 in Larsen 2004 (A&A 416, 537). The one in NGC 5023 was a quasar candidate by colour in D''Abrusco et al. 2009 (MNRAS 396, 223). The star in NGC 300 was observed in 2013 for ESO programme 091.D-0015 on luminous blue variables and hypergiants; we found no paper with the result. We found no report of the MUSE and SDSS spectra as those of stars, or of the brightening in NGC 1313. Not checked: SIMBAD (offline), the Transient Name Server, and "A Possible LBV in NGC 1313?" (Schlegel, Colbert & Petre 1993, ASPC 35, 416), of which we saw only the title.'
reported_to: not yet
---

## Plain-language summary
Glowing hydrogen around a star can pass for light from a distant quasar, and Gaia then gives a false redshift. We used this to pick out four very luminous stars in other galaxies. Three glow strongly in hydrogen; the fourth, once listed as a star cluster, doubled its brightness some time between 2003 and 2016. They may be luminous blue variables, rare, very massive and unstable stars that brighten and fade over years, or relatives of these; which kind is still open.

## Introduction
Josh Ludan showed that Gaia gives luminous blue variables such redshifts, and why ([M94](https://skydex.org/m94-massive-star-listed-as-quasar)). He has since reported others, one in [NGC 253](https://skydex.org/ngc-253-j004717-star-listed-as-quasar) and one in [NGC 300](https://skydex.org/ngc-300-j005513-star-listed-as-quasar); ours are different stars.

The star in NGC 300 had been picked before. Mennickent, Pietrzyński and Gieren ([2004](https://academic.oup.com/mnras/article/350/2/679/1119839)) found it variable (no. 82, mean V 18.6) and discussed it among a few stars that could be luminous blue variables or yellow hypergiants; only spectra, they wrote, could tell. Mehner, Humphreys and de Wit observed it in August 2013 for ESO programme 091.D-0015, on luminous blue variables and hypergiants in that galaxy. We found no paper with the result.

## Methods
As Ludan explained, Hα read as Lyman alpha would mean a redshift near 4.40 (Gaia gives about 4.36). We took Gaia DR3 sources with that redshift inside nearby galaxies and looked for public spectra and Hubble images at their places. About 40 of them had no published type that we knew of; we report four and have not finished the rest. In DR4 none of the four has that redshift any more.

## Results
| Galaxy | Gaia DR4 | RA, Dec (deg) | G, absolute | What public data show |
|---|---|---|---|---|
| NGC 253 | 2344030048774095104 | 11.91993, -25.26822 | 19.3, -8.7 | MUSE 2022: Hα 11 to 14 times the starlight, weak lines of ionised iron; +60 km/s (gas beside it +70) |
| NGC 300 | 5001351156900045056 | 13.70817, -37.67366 | 18.5, -8.2 | MUSE 2016: Hα 11 to 12 times, helium, [N II] at 575.5 nm, no Fe II emission; +180 km/s (gas +165). GIRAFFE 2013: Hβ, helium and [N II] at +160 to +175 km/s |
| NGC 5023 | 1526655814810382080 | 198.03420, +44.01478 | 19.6, -9.5 | SDSS 2017 (filed as a quasar): Hα 14 to 17 times, ionised calcium; +330 to +360 km/s |
| NGC 1313 | 4671554155977076480 | 49.54417, -66.50852 | 18.2, -9.8 | Hubble: magnitude 19.37 in November 2003, 19.23 in December 2004, 18.59 in February 2016 |

Gaia, observing from 2014 on, confirms the change in NGC 1313: the star is 0.77 mag brighter than expected from Hubble in 2003, while 18 other stars scatter by 0.07 mag.

From infrared colours alone, Maravelias et al. (2026) had sorted the star in NGC 300 as a Wolf-Rayet star and the one in NGC 1313 as a luminous blue variable; they call their predictions for these two galaxies highly uncertain. Tranin et al. (2025) list those in NGC 5023 and NGC 1313 as yellow supergiant candidates. Larsen ([2004](https://arxiv.org/abs/astro-ph/0312338)) had listed the last as a likely young star cluster (n1313-317), though hardly wider than a star in his Hubble image (0.7 ± 0.6 parsecs).

## Ruled out
| Explanation | Evidence against it |
|---|---|
| Quasars (first three) | lines at their galaxy's speed |
| Quasar at Gaia's redshift (NGC 1313) | seen at 275 and 336 nm, where it would be dark |
| Ordinary nebulae as the source of the hydrogen light (first three) | [N II] at 658.3 nm is 1 to 6% of Hα, against 50% in the gas beside the star in NGC 253 and 19% in NGC 300, where Hα is also narrower. In NGC 5023 no gas was measured, but doubly ionised oxygen (501 nm) is only a tenth of Hβ; a metal-poor nebula with so little nitrogen would normally show it strongly |
| Star cluster without a dominant star (NGC 1313) | its light doubled, and the added light alone equals one star of absolute magnitude about -8.7 |
| Hubble calibration (NGC 1313) | 43 field stars: median -0.02 mag, scatter 0.06; one changed as much, but faded. Four stars about as bright as ours changed by at most 0.17 mag from 2004 to 2016 |

## Limits
- The kind of star is open: luminous blue variable, B[e] supergiant, yellow hypergiant (the glowing calcium of the star in NGC 5023 would suit one) or, in NGC 300, a cool Wolf-Rayet star. A close group of stars, or a small cluster around the star, cannot be excluded: one Hubble pixel covers 0.5 to 1.6 parsecs.
- The star in NGC 5023 shows no swings so far: in Gaia DR4 its yearly median stayed within 0.03 mag from 2014 to 2019. A luminous blue variable can rest that long, but this is no evidence for one.
- We found no reduced spectrum of the star in NGC 1313. That it shines in hydrogen is inferred from Gaia's false redshift. That it belongs to the galaxy is inferred from its place, its colours and Gaia, which measures no parallax (0.05 ± 0.11 mas) and hardly any motion (0.14 mas per year). Its two Hubble filters differ, which adds about 0.1 mag of doubt.
- Absolute magnitudes use distances from Karachentsev et al. (2013), without dust.

## Corrections
- 2026-12-27: The claim now states only what was measured and leaves the kind of star open; the tag for luminous blue variables is gone. It also names Josh Ludan, who explained such false redshifts first. The measurements are unchanged.
