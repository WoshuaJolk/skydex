# What the 326 rows cover

The first row is SDSS J162109.60+394632.6. The other 325 rows form a targeted literature comparison, assembled on 1 January 2027. The sample includes proposed giants, stars whose type is uncertain, and comparison stars from broader searches. Each row identifies an object in a source study. Read all identifiers as **text** to preserve their full precision. Empty cells mean unavailable or inapplicable. A missing velocity contributes no evidence against a high speed.

## Reproduce the calculation

Run these commands from the folder containing this file. The first command checks the measurements, counts and chart. The second makes the searchable table in a local HTML file. Both use the supplied data. With NumPy and Astropy installed, plain Python can also run the first command offline.

```sh
uv run audit.py
python3 view.py census.csv census.html
```

To rebuild the chart input separately, run `uv run audit.py --chart` in a scratch copy. This writes `motions.csv` in the current directory. The points plot published transverse speed against adjusted transverse speed, with three stars labeled separately. The line indicates equal speeds. The Skydex chart rounds the plotted points. The census preserves the numerical estimates.

The script recomputes 219 Gaia-based speed estimates and 69 infrared fits. The [SDSS line fit](https://github.com/dexes-org/skydex/pull/6540), four [Hubble updates](https://doi.org/10.3847/2041-8213/ae4740), original literature measurements and the selection of objects are inputs. The remaining 33 entries have no updated speed in this comparison. The earlier [counterpart and binary checks](https://github.com/dexes-org/skydex/pull/6545) give further details for the four main Luna 2024 rows and two Pereira stars.

## Selection and velocity definitions

The comparison threshold is strictly above 1,000 km/s in the reported central estimate, taking the absolute value for signed radial velocities. Upper error bounds and alternative luminosity assumptions do not select an entry. The flag `Earlier_above_1000` excludes J162109. The threshold is a way to find earlier extreme estimates. Escape depends on the potential and location.

| Sample | Rows | What was compared |
|---|---:|---|
| [Luna et al. 2024](https://doi.org/10.1093/mnras/stae128) | 69 | Four main-table rows G01–G04 and 65 appendix rows B01–B65, all selected for motion pointing away from the Galactic center. The broader sample after color cuts has 46 + 472 entries. Only the 69 with tabulated individual candidates are covered here. |
| [Luna et al. 2019](https://arxiv.org/abs/1912.02129) | 34 | Seven final Table 3 candidates have tabulated speeds. For the 27 others, retain motion diagnostics only. [Wojtkowska & Poleski 2024](https://arxiv.org/abs/2403.03311) checked 30 using OGLE, including all seven. No. 34 is a nearby foreground star. |
| [de la Fuente Marcos & de la Fuente Marcos 2019](https://arxiv.org/abs/1906.05227) | 31 | Distinct DR2 stars in Tables 3, 5 and 7, counting the first appearance. KIC 8828284 uses the 869 km/s estimate. The larger supergiant distance was an alternative. |
| [Paine & Darling 2022](https://doi.org/10.3847/1538-4357/ac3a87) | 4 | Approximate nuclear 3D speeds in section 5.1, compared with HST proper motions and radio velocities in [Hosek et al. 2026](https://doi.org/10.3847/2041-8213/ae4740). IRS 9 exceeds a local escape estimate. Escape from the entire Milky Way is a different question. |
| [Pereira et al. 2012](https://arxiv.org/abs/1204.4755) | 2 | HD 5223 and CD−62°1346. [Marchetti et al. 2017](https://arxiv.org/abs/1704.07990) had already revised HD 5223. |
| [Fu et al. 2026](https://arxiv.org/abs/2612.25759) | 161 | The full calcium-triplet sample from GaiaDR4_CaII161_physical_parameters.fits in the [v1 source package](https://arxiv.org/src/2612.25759v1). Use the median Galactic speed, with 16th and 84th percentiles retained. A descriptive cut of temperature ≤5,500 K and log g ≤3 selects 156. All 161 remain in the census. |
| [Xu et al. 2026](https://arxiv.org/abs/2608.05814) | 9 | Table 2 giant candidates HVS-1 through HVS-9 with LAMOST radial velocities. |
| [Parthasarathy 2024](https://arxiv.org/abs/2401.10635) | 13 | Selected evolved or variable candidates from Table 1. The reported velocity and the DR3 catalog value are kept separately where they disagree. Three uncertain links and three probable matches lacking a DR4 velocity have no update. |
| [Hattori et al. 2025](https://arxiv.org/abs/2502.20266) and [Marchetti et al. 2022](https://arxiv.org/abs/2206.06962) | 2 | WINERED-HVS1 and Gaia DR3 6023361538639059840. Compare present-day speeds. The latter reported value is approximate. |

`Measure` distinguishes signed heliocentric line-of-sight velocities, solar-corrected transverse speeds, total Galactocentric speeds and speeds in the Galactic nucleus. `Reported_kms` and `Updated_kms` refer to the same type within a row. `RV_DR4_kms` records the separate Gaia radial measurement where available. `Basis` identifies the adopted method. `Source` and `Update_source` point to the reports. Assessments are interpretations. None of the methods assigns a probability of being unbound or coming from another galaxy.

## Gaia and distance checks

The published DR2 identifier maps to the nearest DR3 entry in the Gaia neighborhood table. From DR3, require a unique `probable_match` in DR4. The four uncertain links retain their neighbor IDs only. The 161 Fu stars already have DR4 IDs. There are 248 distinct adopted comparison IDs, plus J162109. Of those 248 comparisons, 202 have published DR4 radial velocities. The largest absolute value is 622 km/s. [Gaia's single-star validation, bit 12](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_all--source_catalogues/ssec_dm_all_source_rvs.html) invalidates velocities outside ±1,000 km/s. Even J162109 lacks a DR4 catalog radial velocity. This comparison cannot measure the abundance of such objects.

`dr4.csv` contains the adopted ESA rows and `links.csv` the neighborhood candidates. For cross-release links, `Separation_arcsec` gives DR3 to DR4 separation when supplied. Positions are in degrees, parallaxes and errors in mas, motions in mas/yr, temperatures in K and distances in kpc except for the raw DR4 photometric distance in pc. In Astropy the solar velocity is (12.9, 245.6, 7.78) km/s, the Sun–center distance is 8.122 kpc and solar height is 20.8 pc.

For de la Fuente Marcos, Pereira and Fu, invert parallax after subtracting Gaia's [tentative bias](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html). Compare against the GSP-Phot distance. For Fu we also raise the corrected parallax by one quoted error at fixed motion and radial velocity. These point estimates test sensitivity to distance and do not reproduce the authors' full posterior. Two de la Fuente Marcos rows retain DR2 radial velocities. For Xu, Hattori and Marchetti use GSP-Phot and show the inverse-parallax alternative when corrected parallax divided by its error exceeds five. Luna 2019 uses DR4 motion at the published distance for the seven final claims. Photometric distances are model estimates. The comparison does not establish each star’s luminosity class.

## The 69 infrared targets

Match the nearest public VIRAC2 source to each published position and check its Ks magnitude. All offsets are under 0.07″ and all absolute Ks differences are under 0.08 mag. The public release differs from the preliminary input catalog. The J−Ks differences exceed 0.1 mag for B12, B16 and B41. B08 and B50 now have unit weight errors over 1.2. The original selection is kept fixed.

Propagate Gaia positions to epoch 2014.0 when proper motions exist. The main Gaia fields have radius 5″ except G01 at 3″. Require reciprocal nearest positions within 0.5″ for a possible match. Flag disagreement when the quadrature sum of the two motion differences normalized by their combined formal errors is at least three. This simple diagnostic neglects covariance and reference frame systematics. Nine possible positions include five motion disagreements. Only B37 and B45 are close among the 25 earlier extreme claims, and both have discrepant motions. `Gaia_DR3` records the original paper ID if supplied. `Neighbor_DR4` and `If_same_Gaia_Vtan_kms` never imply an adopted counterpart. The infrared fits stand on their own.

The two tables of measurements join on row and exposure ID. Keep 8,824 of 8,829 Ks positions to match catalog fit counts, discarding the largest residuals first. Fit two positions, two motions and a common parallax using diagonal errors. The basic fit reproduces both catalog motion components within 0.001 mas/yr. The adjusted fit adds a slope for measured Ks brightness and another for seeing on each axis. It may absorb real motion. Both convert motion to speed at the published distance. The fixed fit additionally imposes parallax equal to the inverse of that distance.

Omit each integer Julian year in turn and predict the omitted positions. The tabulated ranges are extrema over these adjusted fits. They have no confidence level. For 24 of the original 25 extreme claims the adjusted fit lowers the pooled per-coordinate prediction RMS. No images were remeasured at pixel level. Independent imaging and distances could change these results.

## Data credits

`queries.csv` records public ESA and ESO TAP queries. The ADQL can also be run asynchronously. Data from the European Space Agency [Gaia mission](https://www.cosmos.esa.int/gaia) were processed by the Gaia Data Processing and Analysis Consortium (DPAC), funded by national institutions participating in the Gaia Multilateral Agreement. The [VIRAC2](https://arxiv.org/abs/2501.06295) data use VISTA observations at ESO Paranal under VVV and VVVX programmes 179.B-2002 and 198.B-2004. Positions, magnitudes, distances and speeds are selected and adapted from Luna et al. 2024, MNRAS 528, 5495, Tables 2–3 and B1–B2, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Identifiers and units were standardized. The reference measurement uses SDSS DR17 plate 10730, MJD 58244, fiber 850.
