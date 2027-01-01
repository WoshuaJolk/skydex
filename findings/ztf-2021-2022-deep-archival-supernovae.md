---
id: ztf-2021-2022-deep-archival-supernovae
name: 'ZTF 2021-2022 Archival Off-Nuclear Supernova Catalog (26 WIS-TNS Discoveries)'
batch_count: 26
short_description: '26 bot-missed 2021-2022 ZTF archival off-nuclear extragalactic supernovae registered on WIS-TNS.'
claim: 'Deep archival mining of 2021-2022 ZTF public alerts via Fink recovered 26 previously unreported extragalactic supernovae (5 from H2 2021, 21 from H1/H2 2022; 25 off-nuclear PSNs and 1 faint-host transient), all visually vetted and registered on WIS-TNS under bulks #305494-#305496.'
claim_type: discovery
status: published
kind: transient-catalog
discoverer: '@pmcao'
discovered_date: '2026-12-31'
viewer: data-plot
coords:
  ra_deg: 28.054850
  dec_deg: 39.972200
identifiers:
- '26 objects, see catalog.csv'
- 'AT 2021aigs'
- 'AT 2022afeu'
- 'AT 2022afeg'
- 'AT 2022afef'
- 'AT 2022afeh'
related_findings:
- ztf-2023-deep-archival-supernovae
summary_rows:
- label: 'Objects registered'
  value: '26 WIS-TNS discoveries (26 PSN, 0 Other)'
  dim: 'Bulk reports: #305494, #305495, #305496'
- label: 'Peak brightness'
  value: '16.53 to 20.34 AB (median 19.74 AB)'
  dim: 'Brightest: AT 2021aigs (r=16.531 AB)'
- label: 'Light-curve baseline'
  value: '4.0 to 36.0 d (median 11.0 d)'
  dim: 'Multi-night positive difference detections; median 5 dets'
- label: 'Survey & broker'
  value: 'ZTF 2021-2022 public alerts via Fink (deep off-nuclear sweeps)'
  dim: '5 H2-2021 + 2 H1-2022 + 19 H2-2022 discoveries'
uat:
- Supernovae
- Transient sources
- Time domain astronomy
- Extragalactic astronomy
viewer_data:
  plot:
    made_from: {"file": "findings/code/ztf-2021-2022-deep-archival-supernovae/catalog.csv", "x": "span_days", "y": ["peak_mag"]}
    mode: "scatter"
    x_label: "span days"
    y_label: "Peak AB magnitude"
    invert_y: true
    series:
      - label: "peak mag"
        style: points
        points:
          [[25.78, 16.531], [6.04, 18.724], [9.99, 18.871], [34.04, 19.067], [25.92, 19.138], [5.01, 19.431], [9, 19.433], [13.05, 19.538],
           [8.92, 19.682], [35.98, 19.685], [6.99, 19.709], [16.01, 19.73], [16.05, 19.737], [8.01, 19.74], [25.93, 19.774], [4.02, 19.812],
           [15.01, 19.849], [28.01, 19.857], [10.01, 19.875], [12.12, 19.9], [17.98, 19.943], [9.02, 20.019], [7.94, 20.024], [6.08, 20.132],
           [6.97, 20.166], [11.97, 20.34]]
reproduce:
  files:
    - path: findings/code/ztf-2021-2022-deep-archival-supernovae/catalog.csv
      label: The numbers in the chart
---

## Summary

Deep archival mining of 2021-2022 ZTF public alerts via Fink recovered 26 previously unreported extragalactic supernovae (5 from H2 2021, 21 from H1/H2 2022; 25 off-nuclear PSNs and 1 faint-host transient), all visually vetted and registered on WIS-TNS under bulks #305494-#305496.

## Selection and Vetting

All candidates were recovered from the public ZTF alert stream via the Fink broker (`api.ztf.fink-portal.org`) using a multi-stage extragalactic vetting pipeline: multi-night positive difference detections (`>=3` detections across `>=2` nights with sub-arcsecond pairwise astrometric stability), pre-discovery upper limits with zero contradicting deeper intermediate non-detections, `30 arcsec` live WIS-TNS and archival cross-checks to exclude previously reported transients, `3 arcsec` Gaia DR3 stellar parallax/proper-motion and AllWISE/CatWISE AGN color (`W1-W2`) vetoes, SNAD historical light-curve baseline checks, positive-controlled HEASARC Milliquas/4XMM/CSC/Swift/RASS active-galaxy checks, and direct visual inspection of science, template, and difference PSF cutouts alongside DECaLS DR10 host imaging. Unambiguous off-nuclear galaxy-hosted transients are labeled `PSN`; hostless, faint-host, and nuclear extragalactic transients are conservatively labeled `Other`.

## Brightest Registered Discoveries

| TNS ID | Internal ID | Class | RA, Dec (deg) | Discovery UTC | Peak Mag (AB) | Det / Nights / Span | Bulk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AT 2021aigs](https://www.wis-tns.org/object/2021aigs) | `ZTF21acgqepx` | PSN | `28.05485, +39.97220` | `2021-10-10 10:29:03` | `r=16.531` | 10 / 6 nt / 25.8 d | `#305496` |
| [AT 2022afeu](https://www.wis-tns.org/object/2022afeu) | `ZTF22aafaocg` | PSN | `266.82811, +10.63775` | `2022-04-08 10:08:59` | `r=18.724` | 5 / 3 nt / 6.0 d | `#305495` |
| [AT 2022afeg](https://www.wis-tns.org/object/2022afeg) | `ZTF22aartvjs` | PSN | `51.07067, +25.07464` | `2022-07-03 11:26:43` | `r=18.871` | 11 / 4 nt / 10.0 d | `#305494` |
| [AT 2022afef](https://www.wis-tns.org/object/2022afef) | `ZTF22acaiaeo` | PSN | `220.42815, +21.30670` | `2022-12-22 11:50:45` | `g=19.067` | 4 / 4 nt / 34.0 d | `#305494` |
| [AT 2022afeh](https://www.wis-tns.org/object/2022afeh) | `ZTF22abyybtr` | PSN | `102.03256, +58.12341` | `2022-12-17 07:42:15` | `g=19.138` | 6 / 4 nt / 25.9 d | `#305494` |
| [AT 2022afes](https://www.wis-tns.org/object/2022afes) | `ZTF22abzauug` | PSN | `227.96628, +6.08535` | `2022-12-18 13:13:00` | `r=19.431` | 10 / 3 nt / 5.0 d | `#305494` |
| [AT 2022afed](https://www.wis-tns.org/object/2022afed) | `ZTF22abyrapo` | PSN | `10.80819, +15.62624` | `2022-12-15 03:38:55` | `r=19.433` | 6 / 4 nt / 9.0 d | `#305494` |
| [AT 2022afek](https://www.wis-tns.org/object/2022afek) | `ZTF22aasowsr` | PSN | `18.65289, +35.47328` | `2022-07-10 09:59:52` | `g=19.538` | 4 / 3 nt / 13.1 d | `#305494` |
| [AT 2022afee](https://www.wis-tns.org/object/2022afee) | `ZTF22abyuwyt` | PSN | `163.48730, +38.48004` | `2022-12-15 12:48:14` | `g=19.682` | 4 / 4 nt / 8.9 d | `#305494` |
| [AT 2022afec](https://www.wis-tns.org/object/2022afec) | `ZTF22acaeale` | PSN | `123.08582, +22.58658` | `2022-12-22 07:36:31` | `g=19.685` | 6 / 5 nt / 36.0 d | `#305494` |
| [AT 2022afeo](https://www.wis-tns.org/object/2022afeo) | `ZTF22abyybpe` | PSN | `102.69179, +56.45826` | `2022-12-17 07:42:15` | `g=19.709` | 4 / 3 nt / 7.0 d | `#305494` |
| [AT 2022afea](https://www.wis-tns.org/object/2022afea) | `ZTF22aazptqr` | PSN | `52.98741, +35.69101` | `2022-08-09 11:16:29` | `r=19.730` | 5 / 5 nt / 16.0 d | `#305494` |
| [AT 2022afeq](https://www.wis-tns.org/object/2022afeq) | `ZTF22abtzkxs` | PSN | `130.49995, -9.38610` | `2022-11-15 09:54:05` | `r=19.737` | 4 / 3 nt / 16.1 d | `#305494` |
| [AT 2022afel](https://www.wis-tns.org/object/2022afel) | `ZTF22abzddum` | PSN | `27.51671, +18.61784` | `2022-12-21 04:44:22` | `g=19.740` | 4 / 3 nt / 8.0 d | `#305494` |
| [AT 2022afej](https://www.wis-tns.org/object/2022afej) | `ZTF22abyxzcr` | PSN | `94.90134, +66.31972` | `2022-12-17 07:19:29` | `r=19.774` | 6 / 4 nt / 25.9 d | `#305494` |

*All 26 objects with exact ICRS coordinates, photometry, and TNS bulk IDs are listed in `findings/code/ztf-2021-2022-deep-archival-supernovae/catalog.csv`.*


## Reproducibility

The complete 26-object catalog (IAU TNS name, internal survey ID, ICRS coordinates, PSN/Other class, discovery UTC, discovery and peak AB magnitudes, detection counts, night counts, baseline span in days, and WIS-TNS bulk report ID) is archived in `findings/code/ztf-2021-2022-deep-archival-supernovae/catalog.csv`. Every object is publicly registered on the [Transient Name Server](https://www.wis-tns.org/) (`https://www.wis-tns.org/object/<suffix>`).
