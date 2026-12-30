---
id: asassn-15bl-year-long-outburst-hendrik
name: 'Year-long outburst of ASASSN-15bl, listed as a dwarf nova'
short_description: A faint star stayed bright for about a year instead of a few weeks
claim: 'ASASSN-15bl, listed in VSX as a dwarf nova (type UG), was not visible on 8 January 2015 (fainter than about 19.5 mag), bright on 16 January, stayed near G = 17.0 for at least 340 days and then faded to g = 23.4 by February 2021. The object and its 2015 discovery are known; the new property is the length and depth of the event, which do not fit an ordinary dwarf nova outburst. An unpublished ESO spectrum of 21 June 2015 shows strong emission of ionized iron, calcium, magnesium and silicon, and no hydrogen or helium. The type of the system is open.'
claim_type: 'new property of a known object'
status: candidate
kind: 'variable star, type open'
uat:
- Cataclysmic variable stars
- Transient sources
- Time domain astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutout: findings/assets/asassn-15bl-year-long-outburst-hendrik/context.webp
  figure: findings/assets/asassn-15bl-year-long-outburst-hendrik/figure.webp
  cutouts:
  - src: findings/assets/asassn-15bl-year-long-outburst-hendrik/spectrum.webp
    label: 'ESO spectrum of June 2015, compared with a model and a known helium binary'
  cutout_label: Legacy Survey, 60 arcsec wide, north up, east left
  fov_arcsec: 60
coords:
  ra_deg: 165.443679
  dec_deg: -34.189954
  epoch_mjd: 57040.25
identifiers:
- 'ASASSN-15bl'
- 'Gaia DR4 5401845823482161280'
summary_rows:
- label: 'bright phase'
  value: 'at least 340 days near G = 17.0'
  dim: '9 Gaia visits, February 2015 to January 2016, with gaps of up to 97 days'
- label: 'onset'
  value: 'between 8 and 16 January 2015'
  dim: 'SkyMapper images; ASAS-SN discovery on 18 January at V = 16.8'
- label: 'total range'
  value: 'about 6.4 mag'
  dim: 'from G = 17.0 to g = 23.4 (DECam, February 2021); different filters'
- label: 'distance'
  value: 'about 1,170 parsecs'
  dim: 'Gaia DR3 parallax 0.851 +/- 0.108 mas'
- label: 'infrared'
  value: 'brightened and faded together with the visible light'
  dim: 'NEOWISE; not detected in 2014 or after 2017'
- label: 'photographic plates'
  value: 'about 19.7 mag in the 1980s and 1995'
  dim: 'almost 4 mag brighter than in February 2021'
- label: 'spectrum, 21 June 2015'
  value: 'Fe II 5169 with 11 Angstrom equivalent width; He I 5876, 6678 and 7065 below 3; no H alpha'
  dim: 'EFOSC2 at the NTT, program 095.D-0965 (Breedt et al.), public raw data, own reduction'
- label: 'not checked'
  value: 'SIMBAD could not be checked'
  dim: 'Transient Name Server: no entry in a public copy of 29 December 2026 (20 arcsec)'
reproduce:
  command: uv run --with numpy python findings/code/asassn-15bl-year-long-outburst-hendrik/reproduce.py
  files:
  - path: findings/code/asassn-15bl-year-long-outburst-hendrik/reproduce.py
    label: Recomputes the numbers from the tables
  - path: findings/code/asassn-15bl-year-long-outburst-hendrik/gaia.csv
    label: 'gaia measurements'
  - path: findings/code/asassn-15bl-year-long-outburst-hendrik/neowise.csv
    label: 'neowise measurements'
  - path: findings/code/asassn-15bl-year-long-outburst-hendrik/skymapper_decam.csv
    label: 'skymapper and decam measurements'
  - path: findings/code/asassn-15bl-year-long-outburst-hendrik/eso_spectrum_2015-06-21.csv
    label: 'Reduced ESO spectrum'
  - path: findings/code/asassn-15bl-year-long-outburst-hendrik/lines.py
    label: 'Measures the line strengths in the spectrum'
  - path: findings/code/asassn-15bl-year-long-outburst-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: 'Gaia DR4, SkyMapper DR4, Legacy Survey DR10 exposures, NEOWISE'
credit:
  observed_by: 'Gaia (ESA); SkyMapper; Dark Energy Camera; NEOWISE (NASA); ASAS-SN'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in public Gaia DR4 light curves
data:
  survey: 'Gaia DR4, SkyMapper DR4, Legacy Survey DR10 exposures, NEOWISE'
  release: Gaia DR4 (December 2026)
  usage_rules: Derived values and small images from public data; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex main branch and all retrievable pull request heads'
  - 'VSX and other VizieR catalogues through the CfA mirror'
  - 'NED'
  - 'Transient Name Server, public copy of 29 December 2026'
  - 'ASAS-SN transient list'
  - 'OpenAlex, web search'
  - 'Superhump surveys by Kato et al. (VII-IX) and papers on AM CVn outbursts 2021-2026'
  result: 'The object and its 2015 outburst are known. No description of the length or depth of the event was found. SIMBAD could not be checked.'
reported_to: not yet
viewer_data:
  plot:
    mode: scatter
    x_label: Year
    y_label: 'Brightness (magnitudes)'
    invert_y: true
    series:
      - label: 'Gaia, visible light'
        style: points
        points: [[2015.088, 17.193], [2015.132, 16.763], [2015.315, 17.261], [2015.362, 17.146], [2015.57, 17.223], [2015.612, 17.023], [2015.877, 17.0], [2015.93, 16.912], [2016.018, 16.929], [2016.344, 17.864], [2016.408, 18.21], [2016.498, 18.3], [2016.61, 18.615], [2016.638, 18.652], [2016.967, 19.028], [2017.047, 19.678], [2017.374, 19.537], [2017.45, 19.886], [2017.528, 19.624]]
      - label: 'Dark Energy Camera, green'
        style: points
        points: [[2017.084, 19.748, 0.03], [2021.097, 23.405, 0.108]]
---

## Plain-language summary

A very faint star about 3,800 light-years away flared up in January 2015. Such outbursts usually end after a few weeks. This one stayed bright for about a year and then took more than two years to fade away.

## Introduction

In a dwarf nova, gas from a companion star collects around a white dwarf and lights up for days or weeks. Outbursts of a year or more are known from a few very compact pairs of white dwarfs, but the published ones brightened by only one or two magnitudes. Magnetic systems can also stay bright for years.

## Methods

The curve stood out in a search for unusual Gaia DR4 light curves. I measured the star again in the original SkyMapper and Dark Energy Camera images against field stars, and checked the infrared with NEOWISE.

## Results

| Date | Brightness | Source |
|---|---:|---|
| 8 January 2015 | not visible (limit about 19.5) | SkyMapper |
| 16 January 2015 | 16.8 (g) | SkyMapper |
| February 2015 to January 2016 | about 17.0 (G) | Gaia |
| 31 January 2017 | 19.75 (g) | Dark Energy Camera |
| April 2018 | about 22.6 (g), barely detected | SkyMapper |
| 5 February 2021 | 23.4 (g) | Dark Energy Camera |

The proper motion is measured at more than 100 sigma, so this is a star in the Milky Way.

## Discussion

Reasons for caution:

- **A spectrum without hydrogen or helium.** The ESO archive holds an unpublished spectrum taken during the plateau. Iron, calcium, magnesium and silicon glow, hydrogen and helium do not. That rules out an ordinary dwarf nova. Known compact pairs with a helium donor show strong helium lines; ASASSN-14ei, observed with the same instrument, has 29 Angstrom at 5876. Helium could still be present: below about 8500 K it would stay invisible in this gas, and the best simple models lie at 7500 to 8500 K. A very compact pair of white dwarfs is the more likely reading. A second reduction gives limits of 2.2 to 3.0 Angstrom for helium and 3.8 for H alpha; the strengths of the metal lines are uncertain by about a third. X-ray binaries without visible hydrogen and helium are known, for example 4U 0614+09. Rock from a shattered body would give a similar mix, but it would have to fall in far faster than at any polluted white dwarf known to me, and the star was already brighter in the 1980s. A magnetic system is not excluded: two known variables in the same search stayed bright for similarly long times.
- **Earlier brightness.** Photographic plates show the star almost 4 mag brighter than in February 2021, so it may change slowly between several states.
- **Sparse coverage.** Gaia visited only 19 times; short dips or returns would have been missed.
- **Unexplained colour.** On 31 January 2017 the star was 0.67 mag brighter in g than in r within two minutes, either very blue or rapidly variable.

A deep spectrum of the faint state, or fast photometry to find the orbital period, would decide between the types.

## Corrections

- **2026-12-30:** The first version said that there is no spectrum. An unpublished one exists in the ESO archive (EFOSC2, 1800 s, 21 June 2015, program 095.D-0965). It is now reduced and included.
