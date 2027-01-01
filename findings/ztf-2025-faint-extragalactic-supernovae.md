---
id: ztf-2025-faint-extragalactic-supernovae
name: 'ZTF 2025 Faint Extragalactic Supernova and Transient Catalog (153 WIS-TNS Discoveries)'
batch_count: 153
short_description: '153 bot-missed 2025 ZTF faint extragalactic supernovae and transients vetted via Fink and DECaLS DR10.'
claim: 'Archival Fink-broker sweeps across H1 and H2 2025 ZTF public alerts recovered 153 previously unreported faint (~19.5-20.6 AB) extragalactic supernovae and transients, verified with multi-epoch difference-image cutouts, DECaLS DR10 hosts, and SNAD/WISE/HEASARC vetoes, and registered on WIS-TNS across 11 bulk reports (#305384-#305413).'
claim_type: discovery
status: published
kind: transient-catalog
discoverer: '@pmcao'
discovered_date: '2026-12-31'
viewer: data-plot
coords:
  ra_deg: 271.486980
  dec_deg: 47.994890
identifiers:
- '153 objects, see catalog.csv'
- 'AT 2025anna'
- 'AT 2025anou'
- 'AT 2025ansc'
- 'AT 2025anmp'
- 'AT 2025anqw'
related_findings:
- ztf-2026-faint-extragalactic-supernovae
summary_rows:
- label: 'Objects registered'
  value: '153 WIS-TNS discoveries (109 PSN, 44 Other)'
  dim: 'Bulk reports: #305384, #305385, #305386, #305391, #305393, #305398 (+5 more)'
- label: 'Peak brightness'
  value: '19.62 to 20.50 AB (median 20.02 AB)'
  dim: 'Brightest: AT 2025anna (g=19.624 AB)'
- label: 'Light-curve baseline'
  value: '1.9 to 90.9 d (median 8.0 d)'
  dim: 'Multi-night positive difference detections; median 4 dets'
- label: 'Survey & broker'
  value: 'ZTF 2025 public alerts via Fink (gold_v32-v35d + H1 deep PSN)'
  dim: 'All 153 objects verified against live TNS & DECaLS DR10'
uat:
- Supernovae
- Transient sources
- Time domain astronomy
- Extragalactic astronomy
viewer_data:
  plot:
    made_from: {"file": "findings/code/ztf-2025-faint-extragalactic-supernovae/catalog.csv", "x": "span_days", "y": ["peak_mag"], "by": "obj_class"}
    mode: "scatter"
    x_label: "span days"
    y_label: "Peak AB magnitude"
    invert_y: true
    series:
      - label: "PSN"
        style: points
        points:
          [[15.01, 19.624], [15.88, 19.712], [10.06, 19.749], [2.02, 19.774], [9.88, 19.784], [19.96, 19.822], [3.92, 19.824], [17.98, 19.829],
           [3.95, 19.833], [8.12, 19.835], [6.95, 19.835], [20.13, 19.84], [6.99, 19.843], [7.07, 19.848], [7.91, 19.852], [7.03, 19.857],
           [9.99, 19.866], [8.95, 19.87], [6.03, 19.872], [6, 19.872], [5.02, 19.876], [11.02, 19.885], [4.09, 19.886], [5.01, 19.888],
           [16.01, 19.889], [10.06, 19.893], [33.96, 19.896], [3.91, 19.904], [8.09, 19.905], [11.01, 19.905], [2.03, 19.912], [11.08, 19.918],
           [8.03, 19.935], [5.87, 19.935], [4, 19.935], [11.06, 19.936], [4.06, 19.941], [90.92, 19.942], [6.97, 19.947], [8.05, 19.959],
           [10, 19.963], [7.96, 19.966], [5.02, 19.97], [6.93, 19.973], [6.02, 19.976], [16, 19.977], [4.97, 19.981], [16.1, 19.983],
           [9.96, 19.986], [24.03, 19.999], [20.94, 20.015], [1.95, 20.022], [10.08, 20.03], [10.03, 20.03], [3.98, 20.036], [9.98, 20.042],
           [8.05, 20.048], [41.96, 20.059], [9.99, 20.071], [11.04, 20.072], [7.96, 20.088], [9.97, 20.097], [3.98, 20.1], [13.99, 20.112],
           [5.02, 20.129], [1.94, 20.13], [11.95, 20.131], [5.99, 20.139], [28.85, 20.145], [8.06, 20.145], [2.09, 20.15], [5.03, 20.152],
           [9, 20.152], [1.98, 20.155], [18.11, 20.157], [4.02, 20.158], [11.08, 20.162], [7.1, 20.163], [22.97, 20.163], [23.02, 20.182],
           [9.94, 20.184], [5.97, 20.186], [6.92, 20.187], [4.06, 20.193], [5, 20.196], [6.97, 20.196], [8.01, 20.214], [8.06, 20.218],
           [2.81, 20.223], [8, 20.233], [18.05, 20.235], [14.04, 20.243], [7.89, 20.244], [26.87, 20.253], [4.96, 20.257], [8.96, 20.259],
           [6.13, 20.273], [5.14, 20.274], [4.08, 20.279], [11.04, 20.288], [8.96, 20.309], [11.98, 20.31], [7.93, 20.343], [3.95, 20.379],
           [6.03, 20.443], [6.11, 20.446], [6.01, 20.462], [3.98, 20.466], [7.96, 20.5]]
      - label: "Other"
        style: points
        points:
          [[89.92, 19.725], [8.03, 19.766], [14.97, 19.815], [6.05, 19.818], [5.01, 19.83], [15.09, 19.84], [2.04, 19.848], [7.96, 19.857],
           [9, 19.863], [4.02, 19.863], [11.01, 19.866], [15.96, 19.868], [33.04, 19.871], [31.04, 19.886], [5.94, 19.887], [4.02, 19.888],
           [6.02, 19.917], [4.94, 19.923], [8.05, 19.927], [18.98, 19.957], [8, 19.987], [7.99, 19.991], [4.06, 19.999], [8, 20.006],
           [10.09, 20.011], [14.91, 20.02], [3.02, 20.029], [2.1, 20.03], [7.97, 20.066], [2.04, 20.123], [60.99, 20.132], [7.93, 20.138],
           [3.98, 20.139], [12.05, 20.149], [3.97, 20.171], [4, 20.228], [9.01, 20.233], [11.1, 20.236], [6.04, 20.242], [3.96, 20.248],
           [4.01, 20.277], [7.97, 20.282], [24.92, 20.287], [19.03, 20.442]]
reproduce:
  files:
    - path: findings/code/ztf-2025-faint-extragalactic-supernovae/catalog.csv
      label: The numbers in the chart
---

## Summary

Archival Fink-broker sweeps across H1 and H2 2025 ZTF public alerts recovered 153 previously unreported faint (~19.5-20.6 AB) extragalactic supernovae and transients, verified with multi-epoch difference-image cutouts, DECaLS DR10 hosts, and SNAD/WISE/HEASARC vetoes, and registered on WIS-TNS across 11 bulk reports (#305384-#305413).

## Selection and Vetting

All candidates were recovered from the public ZTF alert stream via the Fink broker (`api.ztf.fink-portal.org`) using a multi-stage extragalactic vetting pipeline: multi-night positive difference detections (`>=3` detections across `>=2` nights with sub-arcsecond pairwise astrometric stability), pre-discovery upper limits with zero contradicting deeper intermediate non-detections, `30 arcsec` live WIS-TNS and archival cross-checks to exclude previously reported transients, `3 arcsec` Gaia DR3 stellar parallax/proper-motion and AllWISE/CatWISE AGN color (`W1-W2`) vetoes, SNAD historical light-curve baseline checks, positive-controlled HEASARC Milliquas/4XMM/CSC/Swift/RASS active-galaxy checks, and direct visual inspection of science, template, and difference PSF cutouts alongside DECaLS DR10 host imaging. Unambiguous off-nuclear galaxy-hosted transients are labeled `PSN`; hostless, faint-host, and nuclear extragalactic transients are conservatively labeled `Other`.

## Brightest Registered Discoveries

| TNS ID | Internal ID | Class | RA, Dec (deg) | Discovery UTC | Peak Mag (AB) | Det / Nights / Span | Bulk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AT 2025anna](https://www.wis-tns.org/object/2025anna) | `ZTF25aamctks` | PSN | `271.48698, +47.99489` | `2025-04-09 10:38:02` | `g=19.624` | 6 / 4 nt / 15.0 d | `#305386` |
| [AT 2025anou](https://www.wis-tns.org/object/2025anou) | `ZTF25acdkpkn` | PSN | `133.61594, +49.34468` | `2025-11-09 11:36:54` | `g=19.712` | 4 / 4 nt / 15.9 d | `#305399` |
| [AT 2025ansc](https://www.wis-tns.org/object/2025ansc) | `ZTF25aadlquw` | Other | `228.82837, -12.76497` | `2025-01-31 11:24:58` | `g=19.725` | 4 / 4 nt / 89.9 d | `#305413` |
| [AT 2025anmp](https://www.wis-tns.org/object/2025anmp) | `ZTF25aanjifw` | PSN | `184.16942, +72.90717` | `2025-04-20 05:37:32` | `r=19.749` | 6 / 4 nt / 10.1 d | `#305385` |
| [AT 2025anqw](https://www.wis-tns.org/object/2025anqw) | `ZTF25aajagkc` | Other | `109.42078, +34.34896` | `2025-03-19 03:38:13` | `r=19.766` | 4 / 3 nt / 8.0 d | `#305411` |
| [AT 2025anrs](https://www.wis-tns.org/object/2025anrs) | `ZTF25aarherm` | PSN | `311.51738, -10.23289` | `2025-05-23 10:02:15` | `r=19.774` | 3 / 2 nt / 2.0 d | `#305413` |
| [AT 2025anmx](https://www.wis-tns.org/object/2025anmx) | `ZTF25aavqurz` | PSN | `269.35347, +59.51570` | `2025-06-18 10:18:35` | `g=19.784` | 6 / 5 nt / 9.9 d | `#305386` |
| [AT 2025anpx](https://www.wis-tns.org/object/2025anpx) | `ZTF25aavgvnx` | Other | `210.48348, +23.39364` | `2025-06-16 05:53:58` | `g=19.815` | 8 / 6 nt / 15.0 d | `#305405` |
| [AT 2025anrz](https://www.wis-tns.org/object/2025anrz) | `ZTF25aarqosn` | Other | `320.70018, +3.98997` | `2025-05-24 10:00:16` | `r=19.818` | 3 / 3 nt / 6.0 d | `#305413` |
| [AT 2025anpq](https://www.wis-tns.org/object/2025anpq) | `ZTF25aairoct` | PSN | `248.32871, +18.36215` | `2025-03-05 11:33:40` | `r=19.822` | 3 / 3 nt / 20.0 d | `#305405` |
| [AT 2025anrl](https://www.wis-tns.org/object/2025anrl) | `ZTF25aajwqjy` | PSN | `140.77173, +14.30208` | `2025-03-22 08:27:29` | `g=19.824` | 5 / 3 nt / 3.9 d | `#305413` |
| [AT 2025annz](https://www.wis-tns.org/object/2025annz) | `ZTF25abwgkwe` | PSN | `350.61114, +42.17762` | `2025-10-09 05:16:30` | `r=19.829` | 14 / 10 nt / 18.0 d | `#305393` |
| [AT 2025anpk](https://www.wis-tns.org/object/2025anpk) | `ZTF25abmknsi` | Other | `353.12869, -18.79244` | `2025-08-27 07:48:43` | `g=19.830` | 3 / 3 nt / 5.0 d | `#305403` |
| [AT 2025anov](https://www.wis-tns.org/object/2025anov) | `ZTF25acivoni` | PSN | `142.10100, +33.14952` | `2025-12-18 10:19:40` | `g=19.833` | 3 / 3 nt / 4.0 d | `#305399` |
| [AT 2025annb](https://www.wis-tns.org/object/2025annb) | `ZTF25aavakjy` | PSN | `297.12013, +62.54893` | `2025-06-14 05:41:34` | `g=19.835` | 5 / 4 nt / 8.1 d | `#305386` |

*All 153 objects with exact ICRS coordinates, photometry, and TNS bulk IDs are listed in `findings/code/ztf-2025-faint-extragalactic-supernovae/catalog.csv`.*


## Reproducibility

The complete 153-object catalog (IAU TNS name, internal survey ID, ICRS coordinates, PSN/Other class, discovery UTC, discovery and peak AB magnitudes, detection counts, night counts, baseline span in days, and WIS-TNS bulk report ID) is archived in `findings/code/ztf-2025-faint-extragalactic-supernovae/catalog.csv`. Every object is publicly registered on the [Transient Name Server](https://www.wis-tns.org/) (`https://www.wis-tns.org/object/<suffix>`).
