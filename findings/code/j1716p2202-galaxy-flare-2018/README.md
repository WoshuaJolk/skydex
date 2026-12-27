# The 2018 flare in J171627.00+220237.2: data and code

`uv run --with numpy python measure.py` rebuilds every number (about 15 seconds) and writes `numbers.json` and `series.csv`. `uv run --with numpy,matplotlib,pillow python make_figure.py` draws the figure.

| File | Content |
|---|---|
| `gaia_epochs.csv` | Gaia DR4 epoch photometry of source 4567591242766801664, 199 passes, Vega magnitudes. `clean`: at least 3 CCDs and no rejection flag (198). Times are barycentric MJD on Gaia's own scale (TCB) |
| `gaia_positions.csv` | One row per pass from the epoch astrometry: mean position along the scan, its error, scan angle |
| `ztf.csv` | ZTF DR24 light curves, field 586, from the SNAD copy; times already corrected to the Sun |
| `ztf_alerts.csv` | The 1,082 exposures in which ZTF's public alerts hold a detection of the galaxy, from ALeRCE. ALeRCE lists 1,408 entries under the names ZTF18aazzeum and ZTF18adkhppq, many of them the same exposure twice. `own_alert` 1: ALeRCE holds the alert of this exposure with its images (745, the first of 2018-09-28); 0: ALeRCE lists it only through the history of another alert. At least 47 of these had an alert of their own too, the earliest on 2018-07-09. `sign` -1: fainter than the comparison image |
| `ztf_references.csv` | ZTF's comparison ("reference") images here, with the dates of the first and last exposure in each (IRSA) |
| `decam.csv` | DECam: magnitude of the galaxy inside 3.2 arcsec against the median of the quiet years, measured against 68 to 158 field stars in the same images |
| `desi_spectrum.csv` | DESI DR1 spectrum of 2021-06-20 (target 39628308089930020), three stretches |
| `colour_controls.csv` | g - r of the added light 60 to 130 days after peak (own frames, dust of our Galaxy removed) for published events, by two agents with separate code. Empty: that agent found too few or too faint points. "AGN flare": outbursts of active nuclei, a small hand-picked set with rough peak dates. Types, peak dates and redshifts of the supernovae: ZTF Bright Transient Survey (Fremling et al. 2020, ApJ 895, 32; Perley et al. 2020, ApJ 904, 35). Those of the disruptions: manyTDE v0.7 (Mummery et al. 2024, MNRAS 527, 2452); discovery papers: van Velzen et al. 2021 (ApJ 908, 4), Hammerstein et al. 2023 (ApJ 942, 9), Short et al. 2020 (MNRAS 498, 4119; AT 2018hyz), Nicholl et al. 2020 (MNRAS 499, 482; AT 2019qiz) and Wise et al. 2026 (MNRAS 546, stag130; AT 2019cmw) |
| `steadiness.csv` | Scatter of the yearly ZTF g medians, 2019 to 2025: this galaxy, 14 nuclei with broad lines in SDSS, 13 starburst galaxies |
| `series.csv` | What the figure shows |

## The same quantities from separate analyses

| | `measure.py` | First agent | Second agent | Third agent, not told the result |
|---|---|---|---|---|
| Added light on the brightest Gaia visit (microjansky, AB) | 116 | 116 | 117 | 115 |
| Time to fall by a factor e (days, as seen from Earth) | 63 to 80, by band | 72 +- 5 | | 67 to 78, by band |
| Black body, galaxy's frame, March to August (K) | 12,600 to 19,000 | 12,000 to 19,200 | | 13,000 to 20,700 |
| Peak luminosity (erg/s) | 1.1 to 2.4e44 | 1.7e44 (corrected for a missing factor pi) | 1.7e44 | 1.2 to 2.4e44 |
| Energy (erg) | 1.0e51 | 1.1e51 (corrected) | 1.1e51 | 0.7 to 1.3e51, decline only |
| Offset from the light centre (mas) | 9.0 | 8.3 | 7.6 to 9.2, six models | 9.4 |

Errors of the offset are 0.7 to 1.1 mas per axis. False offsets, from giving quiet visits the shares of the flare, stay below 2.9 to 3.8 mas in 95% of trials. Thirteen published disruptions measured the same way: two lie farther from the light centres of their galaxies than their own 95% false-offset limit (AT 2018bsi and AT 2019dsg, both 16 mas).

## Limits of the tests
- **Colour:** the cut g - r = -0.1 was chosen after the colours had been seen. The bluest supernova of the comparison (SN 2021lhy) is only 1.6 to 1.9 sigma redder than this flare. No supernova out of 20 still allows up to 14% (95%). Published disruptions were themselves partly selected for staying blue.
- **Place:** in four quiet DECam images the centre of the galaxy moves 20 to 45 mas to the south, compared with stars, when the measuring window grows from 1 to 3.4 arcsec. The galaxy is that lopsided, so its light centre need not be its nucleus.
- **Alerts:** ALeRCE and Fink give MJD 58232.46 (2018-04-24) as the start of ZTF's own detection history here (`jdstarthist`). The public alerts do not contain those first detections, so their sign is unknown.
- **Black body:** three broad bands of visible light measure such heat poorly. Luminosity and energy depend on it.
- **Broad lines:** H-alpha falls at 7,640 A, inside the oxygen band of our own atmosphere (7,594 to 7,700 A). In the [N II] diagram the galaxy lies between star formation and active nuclei; in the [S II] and [O I] diagrams it lies with star formation.
- **DECam:** the zero points in the archive headers differ from the field stars by 0.04 to 0.7 mag, so only comparisons with field stars are used.
- **Not used:** ATLAS photometry, which should cover the rise between 22 January and 16 March 2018. WISE shows no infrared echo that we can claim.
