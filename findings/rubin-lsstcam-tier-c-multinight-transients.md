---
id: rubin-lsstcam-tier-c-multinight-transients
name: 'Rubin/LSSTCam Tier-C Multi-Night Extragalactic Transient Catalog (33 WIS-TNS Discoveries)'
batch_count: 33
short_description: '33 multi-night Rubin/LSSTCam Tier-C extragalactic transients (AT 2026arzp-asat) on WIS-TNS.'
claim: 'Systematic Tier-C vetting of multi-night Vera C. Rubin Observatory / LSSTCam alerts (2026 June-December) yielded 33 faint multi-band extragalactic supernovae and transients (AT 2026arzp through AT 2026asat), registered publicly on WIS-TNS under bulks #303223 and #303224.'
claim_type: discovery
status: published
kind: transient-catalog
discoverer: '@pmcao'
discovered_date: '2026-12-28'
viewer: data-plot
coords:
  ra_deg: 333.355459
  dec_deg: -7.919560
identifiers:
- '33 objects, see catalog.csv'
- 'AT 2026arzp'
- 'AT 2026arzq'
- 'AT 2026arzr'
- 'AT 2026arzs'
- 'AT 2026arzt'
related_findings:
- rubin-lsstcam-offnuclear-psn-sweeps
summary_rows:
- label: 'Objects registered'
  value: '33 WIS-TNS discoveries (2 PSN, 31 Other)'
  dim: 'Bulk reports: #303223, #303224, #303262'
- label: 'Peak brightness'
  value: '22.16 to 22.92 AB (median 22.58 AB)'
  dim: 'Brightest: AT 2026arzp (i=22.162 AB)'
- label: 'Light-curve baseline'
  value: '5.0 to 18.0 d (median 16.0 d)'
  dim: 'Multi-night positive difference detections; median 6 dets'
- label: 'Campaign'
  value: 'Rubin/LSSTCam Tier-C Multi-Night Sweep (Bulks #303223, #303224)'
  dim: 'Multi-night, multi-band (g,r,i,z) LSSTCam photometry'
uat:
- Supernovae
- Transient sources
- Time domain astronomy
- Extragalactic astronomy
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-lsstcam-tier-c-multinight-transients/catalog.csv", "x": "span_days", "y": ["peak_mag"], "by": "obj_class"}
    mode: "scatter"
    x_label: "span days"
    y_label: "Peak AB magnitude"
    invert_y: true
    series:
      - label: "Other"
        style: points
        points:
          [[14.96, 22.162], [14.98, 22.22], [14.96, 22.266], [16.01, 22.299], [16.01, 22.304], [16.01, 22.37], [8.03, 22.388], [15.89, 22.398],
           [12.92, 22.404], [5.01, 22.428], [14.96, 22.43], [14.99, 22.47], [17.94, 22.472], [14.99, 22.489], [16.01, 22.495], [14.96, 22.58],
           [17.99, 22.581], [17.99, 22.582], [17.97, 22.617], [14.95, 22.622], [17.93, 22.644], [14.94, 22.698], [16.01, 22.708], [16.01, 22.806],
           [17.94, 22.817], [16.01, 22.821], [14.99, 22.847], [14.95, 22.876], [17.97, 22.882], [14.96, 22.914], [17.94, 22.916]]
      - label: "PSN"
        style: points
        points:
          [[16.01, 22.696], [16, 22.918]]
reproduce:
  files:
    - path: findings/code/rubin-lsstcam-tier-c-multinight-transients/catalog.csv
      label: The numbers in the chart
---

## Summary

Systematic Tier-C vetting of multi-night Vera C. Rubin Observatory / LSSTCam alerts (2026 June-December) yielded 33 faint multi-band extragalactic supernovae and transients (AT 2026arzp through AT 2026asat), registered publicly on WIS-TNS under bulks #303223 and #303224.

## Selection and Vetting

All candidates were discovered in the public Vera C. Rubin Observatory / LSSTCam alert stream via the Fink and ANTARES brokers and vetted through multi-epoch science/template/difference cutout inspection (requiring clean, circular, positive difference PSFs with zero dipole residuals and sub-arcsecond astrometric stability), Legacy Surveys DR10 host-galaxy identification, Gaia DR3 stellar and proper-motion rejection, AllWISE/CatWISE mid-IR AGN color checks (`W1-W2`), Minor Planet Checker moving-object checks, and live WIS-TNS `30 arcsec` deduplication prior to public registration. All catalogs are strictly disjoint from the previously filed Rubin bright Tier-S (`rubin-lsstcam-tier-s-bright-supernovae`), blank-template (`rubin-lsstcam-blank-template-live-transients`), and forced-photometry (`rubin-lsstcam-forced-photometry-2026-sne`) SkyDex entries.

## Brightest Registered Discoveries

| TNS ID | Internal ID | Class | RA, Dec (deg) | Discovery UTC | Peak Mag (AB) | Det / Nights / Span | Bulk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AT 2026arzp](https://www.wis-tns.org/object/2026arzp) | `LSST-AP-DO-170587114376266032` | Other | `333.35546, -7.91956` | `2026-06-26 09:43:52` | `i=22.162` | 8 / 4 nt / 15.0 d | `#303223` |
| [AT 2026arzq](https://www.wis-tns.org/object/2026arzq) | `LSST-AP-DO-170591540311228631` | Other | `345.40715, -3.45767` | `2026-06-27 09:32:57` | `z=22.220` | 6 / 4 nt / 15.0 d | `#303223` |
| [AT 2026arzr](https://www.wis-tns.org/object/2026arzr) | `LSST-AP-DO-170587106671853586` | Other | `337.68513, -9.46908` | `2026-06-26 08:57:19` | `z=22.266` | 7 / 4 nt / 15.0 d | `#303223` |
| [AT 2026arzs](https://www.wis-tns.org/object/2026arzs) | `LSST-AP-DO-171141188451565733` | Other | `328.93570, -11.62407` | `2026-10-30 00:32:04` | `i=22.299` | 4 / 2 nt / 16.0 d | `#303223` |
| [AT 2026arzt](https://www.wis-tns.org/object/2026arzt) | `LSST-AP-DO-171141188515004418` | Other | `330.32943, -13.38655` | `2026-10-30 00:32:04` | `i=22.304` | 6 / 2 nt / 16.0 d | `#303223` |
| [AT 2026arzu](https://www.wis-tns.org/object/2026arzu) | `LSST-AP-DO-171141187992289875` | Other | `333.32759, -5.90181` | `2026-10-30 00:29:32` | `i=22.370` | 8 / 3 nt / 16.0 d | `#303223` |
| [AT 2026arzv](https://www.wis-tns.org/object/2026arzv) | `LSST-AP-DO-171176371281199111` | Other | `328.09832, -13.15770` | `2026-11-07 00:10:12` | `i=22.388` | 4 / 2 nt / 8.0 d | `#303223` |
| [AT 2026arzw](https://www.wis-tns.org/object/2026arzw) | `LSST-AP-DO-170587114736975937` | Other | `327.06616, -9.00476` | `2026-06-26 09:46:20` | `i=22.398` | 6 / 5 nt / 15.9 d | `#303223` |
| [AT 2026arzx](https://www.wis-tns.org/object/2026arzx) | `LSST-AP-DO-170591526628360473` | Other | `319.57443, -12.45963` | `2026-06-27 08:13:30` | `i=22.404` | 7 / 3 nt / 12.9 d | `#303223` |
| [AT 2026arzy](https://www.wis-tns.org/object/2026arzy) | `LSST-AP-DO-171189567516836056` | Other | `334.72019, -14.93173` | `2026-11-10 00:39:40` | `i=22.428` | 4 / 2 nt / 5.0 d | `#303223` |
| [AT 2026arzz](https://www.wis-tns.org/object/2026arzz) | `LSST-AP-DO-170587113192423554` | Other | `338.33605, -2.42167` | `2026-06-26 09:36:52` | `i=22.430` | 7 / 5 nt / 15.0 d | `#303223` |
| [AT 2026asaa](https://www.wis-tns.org/object/2026asaa) | `LSST-AP-DO-170587106416526424` | Other | `336.23681, -13.42143` | `2026-06-26 08:55:47` | `z=22.470` | 6 / 3 nt / 15.0 d | `#303223` |
| [AT 2026asab](https://www.wis-tns.org/object/2026asab) | `LSST-AP-DO-170587112249753864` | Other | `338.07588, -11.53967` | `2026-06-26 09:31:23` | `i=22.472` | 7 / 5 nt / 17.9 d | `#303223` |
| [AT 2026asac](https://www.wis-tns.org/object/2026asac) | `LSST-AP-DO-170587106839625796` | Other | `338.24167, -8.89447` | `2026-06-26 08:58:04` | `z=22.489` | 11 / 5 nt / 15.0 d | `#303223` |
| [AT 2026asad](https://www.wis-tns.org/object/2026asad) | `LSST-AP-DO-171141188220354804` | Other | `328.39967, -7.80561` | `2026-10-30 00:30:48` | `i=22.495` | 4 / 2 nt / 16.0 d | `#303223` |

*All 33 objects with exact ICRS coordinates, photometry, and TNS bulk IDs are listed in `findings/code/rubin-lsstcam-tier-c-multinight-transients/catalog.csv`.*


## Reproducibility

The complete 33-object catalog (IAU TNS name, internal survey ID, ICRS coordinates, PSN/Other class, discovery UTC, discovery and peak AB magnitudes, detection counts, night counts, baseline span in days, and WIS-TNS bulk report ID) is archived in `findings/code/rubin-lsstcam-tier-c-multinight-transients/catalog.csv`. Every object is publicly registered on the [Transient Name Server](https://www.wis-tns.org/) (`https://www.wis-tns.org/object/<suffix>`).
