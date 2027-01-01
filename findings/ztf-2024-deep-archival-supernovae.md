---
id: ztf-2024-deep-archival-supernovae
name: 'ZTF 2024 Archival Faint Extragalactic Supernova Catalog (90 WIS-TNS Discoveries)'
batch_count: 90
short_description: '90 bot-missed 2024 ZTF archival extragalactic supernovae and transients registered on WIS-TNS.'
claim: 'Deep archival mining of 2024 ZTF public alerts via Fink (H1/H2 2024 off-nuclear PSN sweeps and gold_v36-v37b) uncovered 90 previously unreported extragalactic supernovae and transients, all cutout-verified and registered on WIS-TNS across six bulk reports (#305400-#305510).'
claim_type: discovery
status: published
kind: transient-catalog
discoverer: '@pmcao'
discovered_date: '2026-12-31'
viewer: data-plot
coords:
  ra_deg: 352.836810
  dec_deg: 44.410170
identifiers:
- '90 objects, see catalog.csv'
- 'AT 2024aior'
- 'AT 2024aioq'
- 'AT 2024aipl'
- 'AT 2024aipm'
- 'AT 2024aiqn'
related_findings:
- ztf-2025-faint-extragalactic-supernovae
summary_rows:
- label: 'Objects registered'
  value: '90 WIS-TNS discoveries (52 PSN, 38 Other)'
  dim: 'Bulk reports: #305400, #305401, #305421, #305473, #305492, #305510'
- label: 'Peak brightness'
  value: '18.96 to 20.66 AB (median 19.97 AB)'
  dim: 'Brightest: AT 2024aior (r=18.960 AB)'
- label: 'Light-curve baseline'
  value: '1.9 to 70.8 d (median 9.5 d)'
  dim: 'Multi-night positive difference detections; median 4 dets'
- label: 'Survey & broker'
  value: 'ZTF 2024 public alerts via Fink (H1/H2 deep PSN + gold_v36-v37b)'
  dim: 'Zero overlap with prior TNS or SkyDex catalogs'
uat:
- Supernovae
- Transient sources
- Time domain astronomy
- Extragalactic astronomy
viewer_data:
  plot:
    made_from: {"file": "findings/code/ztf-2024-deep-archival-supernovae/catalog.csv", "x": "span_days", "y": ["peak_mag"], "by": "obj_class"}
    mode: "scatter"
    x_label: "span days"
    y_label: "Peak AB magnitude"
    invert_y: true
    series:
      - label: "PSN"
        style: points
        points:
          [[12, 18.96], [59.9, 19.703], [15.92, 19.807], [4.08, 19.81], [7.98, 19.821], [2.05, 19.824], [1.99, 19.827], [8.97, 19.83],
           [14.9, 19.831], [13.02, 19.846], [8.02, 19.848], [15.98, 19.856], [3.99, 19.857], [10.04, 19.859], [11.06, 19.885], [15.93, 19.888],
           [3.02, 19.89], [19.94, 19.89], [3.89, 19.893], [19.01, 19.906], [5.11, 19.92], [1.97, 19.94], [3, 19.947], [12.11, 19.948],
           [4.14, 19.961], [34.99, 19.963], [28.04, 19.977], [25.92, 19.977], [18.05, 19.981], [5.08, 19.989], [5.13, 19.992], [54.95, 20.012],
           [7.97, 20.02], [2.08, 20.02], [28.79, 20.021], [10.09, 20.022], [14.96, 20.041], [5, 20.045], [13, 20.056], [4, 20.086],
           [48.93, 20.098], [70.8, 20.105], [5.06, 20.117], [13.98, 20.144], [8.94, 20.164], [5.12, 20.186], [22.04, 20.203], [5.02, 20.21],
           [1.98, 20.253], [16.96, 20.291], [15.04, 20.349], [6.01, 20.46]]
      - label: "Other"
        style: points
        points:
          [[28.92, 19.812], [5.98, 19.827], [17.97, 19.851], [17.98, 19.854], [28.04, 19.856], [4.94, 19.86], [6, 19.869], [17.02, 19.869],
           [10.02, 19.87], [4, 19.885], [2.03, 19.886], [15.12, 19.889], [15.01, 19.894], [5.08, 19.901], [9.07, 19.91], [15.92, 19.927],
           [27.96, 19.941], [24.92, 19.946], [4.01, 19.962], [8.91, 19.97], [12.95, 19.985], [29.05, 19.998], [1.94, 20.059], [2.04, 20.08],
           [30.94, 20.083], [5.04, 20.085], [12, 20.086], [5.15, 20.102], [44, 20.126], [2.96, 20.127], [8.09, 20.143], [8.01, 20.18],
           [5.05, 20.19], [2.04, 20.197], [17.01, 20.248], [17, 20.257], [8, 20.284], [1.91, 20.656]]
reproduce:
  files:
    - path: findings/code/ztf-2024-deep-archival-supernovae/catalog.csv
      label: The numbers in the chart
---

## Summary

Deep archival mining of 2024 ZTF public alerts via Fink (H1/H2 2024 off-nuclear PSN sweeps and gold_v36-v37b) uncovered 90 previously unreported extragalactic supernovae and transients, all cutout-verified and registered on WIS-TNS across six bulk reports (#305400-#305510).

## Selection and Vetting

All candidates were recovered from the public ZTF alert stream via the Fink broker (`api.ztf.fink-portal.org`) using a multi-stage extragalactic vetting pipeline: multi-night positive difference detections (`>=3` detections across `>=2` nights with sub-arcsecond pairwise astrometric stability), pre-discovery upper limits with zero contradicting deeper intermediate non-detections, `30 arcsec` live WIS-TNS and archival cross-checks to exclude previously reported transients, `3 arcsec` Gaia DR3 stellar parallax/proper-motion and AllWISE/CatWISE AGN color (`W1-W2`) vetoes, SNAD historical light-curve baseline checks, positive-controlled HEASARC Milliquas/4XMM/CSC/Swift/RASS active-galaxy checks, and direct visual inspection of science, template, and difference PSF cutouts alongside DECaLS DR10 host imaging. Unambiguous off-nuclear galaxy-hosted transients are labeled `PSN`; hostless, faint-host, and nuclear extragalactic transients are conservatively labeled `Other`.

## Brightest Registered Discoveries

| TNS ID | Internal ID | Class | RA, Dec (deg) | Discovery UTC | Peak Mag (AB) | Det / Nights / Span | Bulk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AT 2024aior](https://www.wis-tns.org/object/2024aior) | `ZTF24aaikxgz` | PSN | `352.83681, +44.41017` | `2024-04-07 12:06:39` | `r=18.960` | 13 / 6 nt / 12.0 d | `#305401` |
| [AT 2024aioq](https://www.wis-tns.org/object/2024aioq) | `ZTF24aagnffk` | PSN | `141.51865, +17.37371` | `2024-02-29 07:36:03` | `r=19.703` | 7 / 7 nt / 59.9 d | `#305401` |
| [AT 2024aipl](https://www.wis-tns.org/object/2024aipl) | `ZTF24aavphde` | PSN | `242.50250, -6.09815` | `2024-07-13 07:05:31` | `g=19.807` | 3 / 3 nt / 15.9 d | `#305473` |
| [AT 2024aipm](https://www.wis-tns.org/object/2024aipm) | `ZTF24abydhlm` | PSN | `345.83595, +30.86936` | `2024-12-19 02:22:02` | `g=19.810` | 4 / 3 nt / 4.1 d | `#305473` |
| [AT 2024aiqn](https://www.wis-tns.org/object/2024aiqn) | `ZTF24aaijnrj` | Other | `216.53397, +57.84052` | `2024-04-08 07:47:34` | `g=19.812` | 4 / 4 nt / 28.9 d | `#305492` |
| [AT 2024aioh](https://www.wis-tns.org/object/2024aioh) | `ZTF24abiivcm` | PSN | `319.44121, -9.35935` | `2024-09-22 04:34:47` | `r=19.821` | 7 / 4 nt / 8.0 d | `#305400` |
| [AT 2024aipq](https://www.wis-tns.org/object/2024aipq) | `ZTF24abyejty` | PSN | `55.60765, +4.74832` | `2024-12-19 07:08:49` | `r=19.824` | 3 / 2 nt / 2.0 d | `#305473` |
| [AT 2024aiph](https://www.wis-tns.org/object/2024aiph) | `ZTF24abdzxdv` | Other | `278.04508, +65.86552` | `2024-08-30 07:16:21` | `g=19.827` | 4 / 3 nt / 6.0 d | `#305421` |
| [AT 2024aips](https://www.wis-tns.org/object/2024aips) | `ZTF24abtecsq` | PSN | `306.74698, -6.72168` | `2024-11-21 02:57:46` | `g=19.827` | 3 / 2 nt / 2.0 d | `#305473` |
| [AT 2024airf](https://www.wis-tns.org/object/2024airf) | `ZTF24aaglwvb` | PSN | `139.77940, -10.54865` | `2024-02-29 06:16:06` | `g=19.830` | 3 / 2 nt / 9.0 d | `#305510` |
| [AT 2024aiot](https://www.wis-tns.org/object/2024aiot) | `ZTF24aabpvnw` | PSN | `145.59945, +42.26595` | `2024-01-15 09:50:13` | `g=19.831` | 4 / 3 nt / 14.9 d | `#305401` |
| [AT 2024aiop](https://www.wis-tns.org/object/2024aiop) | `ZTF24abmkyie` | PSN | `109.62790, +36.29488` | `2024-10-12 11:41:16` | `r=19.846` | 4 / 3 nt / 13.0 d | `#305400` |
| [AT 2024aioj](https://www.wis-tns.org/object/2024aioj) | `ZTF24abzqvca` | PSN | `6.80316, +38.07406` | `2024-12-29 03:09:59` | `r=19.848` | 4 / 4 nt / 8.0 d | `#305400` |
| [AT 2024airn](https://www.wis-tns.org/object/2024airn) | `ZTF24aahiccm` | Other | `210.86166, -3.12492` | `2024-03-21 10:21:36` | `r=19.851` | 3 / 3 nt / 18.0 d | `#305510` |
| [AT 2024aipe](https://www.wis-tns.org/object/2024aipe) | `ZTF24abtltbc` | Other | `10.82377, +37.17708` | `2024-12-05 04:47:34` | `g=19.854` | 6 / 4 nt / 18.0 d | `#305421` |

*All 90 objects with exact ICRS coordinates, photometry, and TNS bulk IDs are listed in `findings/code/ztf-2024-deep-archival-supernovae/catalog.csv`.*


## Reproducibility

The complete 90-object catalog (IAU TNS name, internal survey ID, ICRS coordinates, PSN/Other class, discovery UTC, discovery and peak AB magnitudes, detection counts, night counts, baseline span in days, and WIS-TNS bulk report ID) is archived in `findings/code/ztf-2024-deep-archival-supernovae/catalog.csv`. Every object is publicly registered on the [Transient Name Server](https://www.wis-tns.org/) (`https://www.wis-tns.org/object/<suffix>`).
