---
parent: gaia-dr4-5266565932888683904
id: j2239-calcium
title: Public SDSS-V spectra of J2239+6655 show calcium absorption (Ca II H and K)
kind: follow-up
author: "Haden Wasserbaech (@spartanhaden)"
date: 2026-12-09
summary: "Two public SDSS-V spectra of the white dwarf J2239+6655 (Gaia DR4 2212797391765189760) show Ca II K at about 5 Å in 2022 (7.3σ) and 2024 (8.4σ), and no H-beta. SDSS software lists it as metal-polluted, at low probability. Whether the calcium is in the star or around it is open."
evidence:
  - label: Data checked
    value: "SDSS-V BOSS: DR19 MJD 59897 and DR20 MJD 60615, single 900 s exposures, S/N about 5 per pixel"
  - label: Ca II K equivalent width
    value: "5.21 ± 0.72 Å (2022) and 5.27 ± 0.62 Å (2024), statistical errors"
  - label: H-beta
    value: "not detected, below 1.67 Å (2σ, both epochs combined)"
  - label: Already in SDSS tables
    value: "SnowWhite class DBZ/DBAZ (DR19) and DBZ: (DR20), probability 0.23 and 0.29"
---

## Findings

The parent entry names spectroscopy as the top follow-up for its four white dwarfs and found no spectra in SPARCL (DESI, SDSS DR17). SDSS-V, which that search did not cover, has three public spectra of J2239+6655. SDSS's automated SnowWhite classifier already labels the star DBZ at low probability. This follow-up measures the calcium lines and asks what they can say about the star's 2015 fade.

| Line (vacuum) | Nov 2022, MJD 59897 | Nov 2024, MJD 60615 |
| --- | ---: | ---: |
| Ca II K 3934.8 Å | 5.21 ± 0.72 Å (7.3σ) | 5.27 ± 0.62 Å (8.4σ) |
| Ca II H 3969.6 Å | 4.52 ± 0.75 Å (6.1σ) | 4.71 ± 0.65 Å (7.2σ) |
| H-beta 4862.7 Å | −0.19 ± 1.48 Å | −0.65 ± 1.01 Å |

![The Ca II K and H region of the two spectra, normalised to the continuum. Both lines are present in both years.](assets/j2239-calcium/ca_lines.png)

Each step is one pixel and the band is the 1σ pipeline error. Equivalent widths are summed over ±6 Å (±15 Å for H-beta) against a straight-line continuum. Errors are statistical: the pipeline errors scaled by the scatter of the same measurement at 200 random wavelengths between 4080 and 5700 Å.

## Checks and limits

- **Method.** A second analysis with Gaussian and Voigt fits gives Ca II K of 5.5 to 7.6 Å, so the equivalent width depends on method by about 30%. Its significance against line-free control windows is about 6 to 7σ per epoch.
- **Sky.** The lines appear on two nights reduced with two pipeline versions. A 10% sky-subtraction error would add at most 0.4 Å.
- **Interstellar gas.** Interstellar lines would be narrow and unresolved here. These are about 7 Å wide against 2.5 Å instrumental, and several times stronger than a rough estimate of the interstellar contribution (under about 1 Å).
- **A second star.** A cool star would have to supply at least 60% of the light at 3935 Å, but no G band, Mg b, Na D or TiO is seen, and a star-plus-white-dwarf fit limits one to under 5% of the light at 5500 Å. The fibres were placed within 0.15 arcsec of the Gaia position, and the nearest other Gaia source is 7.9 arcsec away. An unresolved companion inside the fibre is not excluded.
- **Not claimed.** The third spectrum (MJD 60624, S/N 2.7) gives Ca II K of 2.59 ± 1.98 Å and is not used. H-alpha (2.4σ) and He I 5877 Å (4.2σ, with He I 4473 Å absent) are marginal. The data do not separate DBZ from DZ, do not exclude a trace of hydrogen, and cannot tell photospheric calcium from circumstellar gas.

## What it does and does not show

Calcium at a white dwarf is the usual sign that it has accreted rocky material. In a helium-dominated atmosphere that record covers a long time, and such pollution is common among white dwarfs. So the spectra are consistent with a debris origin for the 2015 fade, but they do not test it and do not show debris crossing the star now.

## Data and reproduction

The three spectra are at https://data.sdss.org/sas/ under `dr19/spectro/boss/redux/v6_1_3/spectra/full/101715/59897/spec-101715-59897-27021597837098647.fits`, `dr20/spectro/boss/redux/v6_2_1/spectra/daily/full/101XXX/101715/60615/spec-101715-60615-63050395051489433.fits`, and the same DR20 path with `60624` in both places. Their checksums are in [inputs.sha256.txt](code/j2239-calcium/inputs.sha256.txt).

```sh
python3 findings/followups/gaia-dr4-5266565932888683904/code/j2239-calcium/measure_lines.py spec-101715-59897-27021597837098647.fits spec-101715-60615-63050395051489433.fits spec-101715-60624-63050395051489433.fits
```

[measure_lines.py](code/j2239-calcium/measure_lines.py) prints [lines.json](code/j2239-calcium/lines.json), the source of every equivalent width, error and significance above. [extract_region.py](code/j2239-calcium/extract_region.py) and [plot.py](code/j2239-calcium/plot.py) make the figure from [ca_region.csv](code/j2239-calcium/ca_region.csv).

Known-object check, 2026-12-09: SIMBAD (CfA mirror), a 3-arcsec VizieR cone over all catalogues, AAVSO VSX, the SDSS valis API, arXiv, and this repository and its pull requests. No paper or catalogue was found that reports the Ca II lines themselves or connects them to the dimming. NASA ADS full text and the Montreal White Dwarf Database could not be searched.

The analysis was done with Claude AI agents. The "second analysis" and the contamination checks are separate agent runs using different methods on the same spectra, not another group's work.

## Corrections
- 2026-12-27: The summary said flatly that the star is a metal-polluted white dwarf. It now says that SDSS software lists it so, at low probability, and that the calcium may be in the star or in gas around it. The measurements are unchanged.
