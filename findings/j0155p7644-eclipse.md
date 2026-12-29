---
id: j0155p7644-eclipse
name: 'J0155+7644: a red dwarf that loses three quarters of its green light for 18 minutes every 3.48 hours'
short_description: 'Something small and blue hides behind a faint red dwarf for 18 minutes in every 3.48 hours'
claim: 'The faint red dwarf Gaia DR4 560319371852457728 (G 19.3) loses about three quarters of its green light for 18 ± 2 minutes once in every 3.4754 hours. Red light falls by 28 ± 4% and Gaia''s broad G band by 16 ± 2% at the same time. No such drop is seen half an orbit later. So a small blue light source passes behind the red dwarf. It is small and faint enough to be a white dwarf, but no spectrum confirms it. The green light also swells and fades twice per orbit, more than a red dwarf with a steady white dwarf would show.'
claim_type: small blue companion found in a listed variable star
kind: eclipsing pair of a red dwarf and a small blue object
uat:
- Eclipsing binary stars
- Close binary stars
- M dwarf stars
- White dwarf stars
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: null
  fov_arcsec: 40
  survey: auto
  figure: findings/assets/j0155p7644-eclipse/figure.webp
  figure_caption: 'Left: light on the 3.4754-hour orbit in green, red and Gaia G. Grey: single measurements; blue: averages; line: fit; dashed: the curve without the eclipse. Right: size of the two-per-orbit humps in green light, against what a steady hidden source would give, for two known pairs and for J0155+7644.'
coords:
  ra_deg: 28.854130
  dec_deg: 76.737698
  epoch_mjd: null
identifiers:
- Gaia DR4 560319371852457728
summary_rows:
- label: Orbit
  value: 0.1448087 ± 0.0000001 days (3.4754 hours)
  dim: 'mid-eclipse at BJD (TDB) 2459500.1302 ± 0.0006'
- label: Light lost, green
  value: about three quarters (76 ± 10%)
  dim: '116 ZTF pictures, 28 of them in eclipse'
- label: Light lost, red and Gaia G
  value: 28 ± 4% and 16 ± 2%
  dim: 'ZTF catalogue; Gaia DR4'
- label: Humps in green light
  value: 33 ± 4% of the mean; 9% expected
  dim: 'expected for a steady hidden source'
reproduce:
  command: 'cd findings/code/j0155p7644-eclipse/ && uv run --with numpy python measure.py'
  files:
  - path: findings/code/j0155p7644-eclipse/README.md
    label: What each file is, method and further checks
  - path: findings/code/j0155p7644-eclipse/measure.py
    label: Orbit, eclipse, humps and controls
  - path: findings/code/j0155p7644-eclipse/numbers.json
    label: The numbers quoted here
  - path: findings/code/j0155p7644-eclipse/images.csv
    label: The star in 194 single ZTF pictures
  - path: findings/code/j0155p7644-eclipse/ztf.csv
    label: ZTF catalogue light curves
  - path: findings/code/j0155p7644-eclipse/gaia.csv
    label: Gaia DR4 light curve
  - path: findings/code/j0155p7644-eclipse/ztf_listed_stars.csv
    label: ZTF light curves of the two known pairs
  - path: findings/code/j0155p7644-eclipse/make_figure.py
    label: Draws the figure
  - path: findings/code/j0155p7644-eclipse/photometry.py
    label: How the pictures were measured
  - path: findings/code/j0155p7644-eclipse/prepare.py
    label: How the light-curve tables were made
  repo: null
  data_inputs: Public survey data, listed under data. The pictures themselves are not attached.
credit:
  observed_by: Zwicky Transient Facility (Palomar Observatory); ESA Gaia (DPAC)
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'The orbital period, with a machine label for a touching eclipsing pair: ZTF Source Classification Project (Healy et al. 2024, arXiv:2312.00143). Half the period: Gaia DR4, automatic table. The narrow eclipse of a small blue source: Haden Wasserbaech, working with Claude AI agents. The two comparison pairs: J. van Roestel, ZTF list of eclipsing white dwarfs (doi:10.5281/zenodo.15007293).'
data:
  survey: ZTF; Gaia DR4
  release: ZTF DR24 light curves (via SNAD) and public single pictures, June 2018 to January 2026 (via IRSA); Gaia DR4 epoch photometry 2014 to 2020, source and variability tables
  usage_rules: 'Public data. ZTF: Bellm et al. 2019, Masci et al. 2019; Samuel Oschin 48-inch Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; data via the NASA/IPAC Infrared Science Archive and the SNAD ZTF viewer (Malanchev et al. 2023). Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Searches used NASA ADS, arXiv, VizieR (CDS), AAVSO VSX, SDSS and DESI.'
known_check:
  date: '2026-12-29'
  sources:
  - 'J. van Roestel, catalogue of eclipsing white dwarfs from ZTF (1,349 stars in its online browser): not listed; nearest entry 2.4 degrees away, none with this period'
  - 'Skydex entries, code files and pull requests (29 December, 14:05 UT); GitHub code search; copies of 21 public archives of Gaia DR4 results; an index of Zenodo records up to 28 December, 19:49 UT: not found'
  - 'NASA ADS full text by Gaia number and four forms of the name; arXiv by topic: no paper on this star found'
  - 'Gaia DR4 tables: not in vari_eclipsing_binary or vari_classifier_result; vari_classifier_feature lists 13.8113 cycles a day, twice the orbital frequency'
  - 'ZTF Source Classification Project (SCoPe, Healy et al. 2024, Zenodo record 20057104): listed, 0.1448079 days in red light, machine label eclipsing (0.93 to 0.94) and EW (0.90 to 0.91). The ZTF Variability Archive (Graham et al. 2026) needs a login and was not searched'
  - 'VizieR (Harvard copy): not in AAVSO VSX, the ZTF periodic stars (Chen et al. 2020), the ATLAS variable stars (Heinze et al. 2018), Arevalo et al. 2026, Ritter and Kolb, or the Gaia DR3 variability classes'
  - 'Magnetic pairs: not in PolarCat (2025 and 2026) or van Roestel et al. 2025'
  - 'Spectra: none in SDSS DR20 or DESI DR1; Gaia DR4 has very coarse per-visit spectra, not used here'
  - 'SIMBAD: not checked (closed to scripts)'
  result: 'The orbital period was already public: the ZTF Source Classification Project (SCoPe) lists it, and its software labels the star eclipsing, of the touching-pair type (EW). Gaia DR4 lists half the period. We found no report of the narrow eclipse or of a small blue companion.'
reported_to: not yet
---

## Plain-language summary
A small blue light hides behind a faint red star for 18 minutes in every 3.5 hours. While it is hidden, three quarters of the green light is gone, but only a quarter of the red. The hidden object may be a white dwarf, the burnt-out core of a star like the Sun. The orbital period was already listed by the ZTF Source Classification Project (Healy et al. 2024).

## Results
- **The eclipse.** The drop comes once per orbit. With the same orbit and width, the ZTF pictures, the ZTF catalogue and Gaia each put its middle within half a minute of the others.
- **The hidden source is small.** Seven Gaia visits, from 8.7 minutes before the middle to 8.6 after it, all lack 14 to 17% of the light, so the bottom is flat. The light falls within about 3 minutes, which limits the radius to about 0.06 Suns (total mass up to 1.8 Suns).
- **It is faint.** At Gaia's distance of about 1,250 light-years, the missing light has an absolute G magnitude of about 13.6, like a cool white dwarf (dust not corrected).
- **The green humps are too strong.** A companion pulls the red dwarf out of round, which makes two humps per orbit. A steady white dwarf adds constant blue light and should make them weaker in green. Two known pairs follow this: 11% and 8% expected, 12 ± 1% and 7 ± 1% measured. For J0155+7644 we expect 9% but measure 33 ± 4% in the pictures and 22 ± 3% in the catalogue, which lists mostly the brighter moments and so reads low. So the hidden source, or something near it, must also brighten and fade with the orbit. Part of the missing light may then not come from a white dwarf's surface, and the 13.6 above would not be its own brightness. The cause is open. Some strongly magnetic white dwarfs vary with the orbit (van Roestel et al. 2025, arXiv:2412.15153), but nothing here shows a magnetic field.

## Known before
The ZTF Source Classification Project (Healy et al. 2024, arXiv:2312.00143) already lists the orbital period, and its software labels the star as two touching stars that eclipse each other. This page adds the short, deep green eclipse and the small blue source it points to. White dwarfs eclipsed by red dwarfs are a known class: J. van Roestel's ZTF list of about 1,350 eclipsing white dwarfs has hundreds of them. The two comparison pairs, J0011-2033 and J0151+0456, came up in our search too, but are on that list. Our eclipse times match it to 0.4 minutes after 2,956 and 5,494 orbits.

## Ruled out
| Could it be | Result |
|---|---|
| Chance | The drop is 15.3 times its error, all colours together; the best of 1,000 wrong periods reaches 7.2 |
| Two similar stars | The drop would be alike in all colours |
| A wide disc of gas | A slow fall of 12 minutes fits worse by 21 in chi-squared |
| A fault in the pictures | A steady star beside it changes by 2% |

## Limits
- "White dwarf" is an inference. We found no spectrum in SDSS or DESI, and did not use Gaia's very coarse ones. A proper spectrum would test it.
- The ± of the orbit, the mid-eclipse time and the width is a 95% range; every other ± is one standard error.
- The expected humps assume that the red dwarf changes equally in green and red.
- The star just missed both conditions of our automatic search rule: strength 7.9 (8 needed) and lead over the best false signal 2.2 (2.5 needed). We did not move the rule; the star was measured separately in pictures and with Gaia.
- A separate AI agent, not told the result, found the same period, a width of 17.6 minutes and losses of 69 to 77% in green.
