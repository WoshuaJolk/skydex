---
id: rubin-lsstcam-gold-v8-v16-extragalactic-catalog
name: 'Rubin/LSSTCam Gold v8-v16 Multi-Band Extragalactic Transient Catalog (83 WIS-TNS Discoveries)'
batch_count: 83
short_description: '83 Rubin/LSSTCam Gold v8-v16 extragalactic supernovae and transients registered Dec 28-29, 2026.'
claim: 'Iterative Fink-broker Rubin/LSSTCam extragalactic sweeps (`Gold v8` hostless/rising through `Gold v16` flagship batches, bulks #303222, #303771-#303772, #303856, and #303998-#304414) recovered 83 visually verified extragalactic supernovae and transients spanning 2026 October-December.'
claim_type: discovery
status: published
kind: transient-catalog
discoverer: '@pmcao'
discovered_date: '2026-12-29'
viewer: data-plot
coords:
  ra_deg: 328.357025
  dec_deg: -17.824725
identifiers:
- '83 objects, see catalog.csv'
- 'AT 2026asnf'
- 'AT 2026asmw'
- 'AT 2026asmi'
- 'AT 2026asmj'
- 'AT 2026asne'
related_findings:
- rubin-lsstcam-tier-c-multinight-transients
- rubin-lsstcam-tier-s-bright-supernovae
summary_rows:
- label: 'Objects registered'
  value: '83 WIS-TNS discoveries (26 PSN, 57 Other)'
  dim: 'Bulk reports: #303222, #303771, #303772, #303856, #303921, #303934 (+10 more)'
- label: 'Peak brightness'
  value: '20.78 to 23.79 AB (median 22.44 AB)'
  dim: 'Brightest: AT 2026asnf (r=20.780 AB)'
- label: 'Light-curve baseline'
  value: '2.0 to 59.0 d (median 8.0 d)'
  dim: 'Multi-night positive difference detections; median 4 dets'
- label: 'Campaign'
  value: 'Gold v8/v9/v10/v13/v15/v16 sweeps (Dec 28-29, 2026)'
  dim: '100% cutout-vetted; zero overlap with Wave 2 Rubin catalogs'
uat:
- Supernovae
- Transient sources
- Time domain astronomy
- Extragalactic astronomy
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-lsstcam-gold-v8-v16-extragalactic-catalog/catalog.csv", "x": "span_days", "y": ["peak_mag"], "by": "obj_class"}
    mode: "scatter"
    x_label: "span days"
    y_label: "Peak AB magnitude"
    invert_y: true
    series:
      - label: "Other"
        style: points
        points:
          [[2.96, 20.78], [15.93, 21.346], [15.93, 21.384], [2.96, 21.576], [2.04, 21.614], [16, 21.63], [5, 21.675], [5, 21.713],
           [2.96, 21.814], [2.04, 21.911], [6, 21.93], [13.95, 21.969], [2.97, 22.057], [12.93, 22.068], [3.93, 22.136], [2.97, 22.254],
           [13.96, 22.264], [4.98, 22.297], [16, 22.326], [2.97, 22.332], [46.95, 22.341], [15.99, 22.358], [16, 22.377], [8.85, 22.38],
           [2.97, 22.444], [40.97, 22.448], [15.99, 22.449], [26.99, 22.455], [2.06, 22.471], [15.93, 22.494], [16, 22.554], [2.97, 22.574],
           [15.99, 22.577], [16, 22.591], [8, 22.593], [8.95, 22.617], [46.02, 22.679], [15.06, 22.712], [48.07, 22.772], [3, 22.785],
           [2.04, 22.805], [1.99, 22.809], [59.01, 22.814], [24.96, 22.933], [11.91, 22.97], [4, 22.97], [2.99, 22.989], [16.01, 23.017],
           [4, 23.113], [10.9, 23.208], [13.97, 23.226], [13.97, 23.285], [28.02, 23.375], [19.91, 23.408], [4.02, 23.431], [3, 23.486],
           [4.02, 23.789]]
      - label: "PSN"
        style: points
        points:
          [[15.99, 21.086], [15.99, 21.611], [16, 21.667], [6.98, 21.724], [5, 21.82], [2.04, 21.862], [16, 21.925], [2.04, 21.98],
           [8.02, 22.057], [16, 22.118], [15.96, 22.145], [15.99, 22.148], [5, 22.162], [16, 22.31], [4.98, 22.313], [15.99, 22.327],
           [2.97, 22.329], [2.04, 22.497], [2.97, 22.59], [15.93, 22.697], [2.96, 22.701], [5, 22.702], [3, 23.054], [3.03, 23.294],
           [3.96, 23.403], [4, 23.493]]
reproduce:
  files:
    - path: findings/code/rubin-lsstcam-gold-v8-v16-extragalactic-catalog/catalog.csv
      label: The numbers in the chart
---

## Summary

Iterative Fink-broker Rubin/LSSTCam extragalactic sweeps (`Gold v8` hostless/rising through `Gold v16` flagship batches, bulks #303222, #303771-#303772, #303856, and #303998-#304414) recovered 83 visually verified extragalactic supernovae and transients spanning 2026 October-December.

## Selection and Vetting

All candidates were discovered in the public Vera C. Rubin Observatory / LSSTCam alert stream via the Fink and ANTARES brokers and vetted through multi-epoch science/template/difference cutout inspection (requiring clean, circular, positive difference PSFs with zero dipole residuals and sub-arcsecond astrometric stability), Legacy Surveys DR10 host-galaxy identification, Gaia DR3 stellar and proper-motion rejection, AllWISE/CatWISE mid-IR AGN color checks (`W1-W2`), Minor Planet Checker moving-object checks, and live WIS-TNS `30 arcsec` deduplication prior to public registration. All catalogs are strictly disjoint from the previously filed Rubin bright Tier-S (`rubin-lsstcam-tier-s-bright-supernovae`), blank-template (`rubin-lsstcam-blank-template-live-transients`), and forced-photometry (`rubin-lsstcam-forced-photometry-2026-sne`) SkyDex entries.

## Brightest Registered Discoveries

| TNS ID | Internal ID | Class | RA, Dec (deg) | Discovery UTC | Peak Mag (AB) | Det / Nights / Span | Bulk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AT 2026asnf](https://www.wis-tns.org/object/2026asnf) | `LSST-AP-DO-171193967437152350` | Other | `328.35703, -17.82473` | `2026-11-11 01:29:53` | `r=20.780` | 4 / 2 nt / 3.0 d | `#303964` |
| [AT 2026asmw](https://www.wis-tns.org/object/2026asmw) | `LSST-AP-DO-171141187741155454` | PSN | `338.86092, -7.21738` | `2026-10-30 00:28:14` | `i=21.086` | 4 / 3 nt / 16.0 d | `#303921` |
| [AT 2026asmi](https://www.wis-tns.org/object/2026asmi) | `LSST-AP-DO-171141205388689457` | Other | `346.55211, -4.56003` | `2026-10-30 01:59:47` | `i=21.346` | 3 / 2 nt / 15.9 d | `#303772` |
| [AT 2026asmj](https://www.wis-tns.org/object/2026asmj) | `LSST-AP-DO-171141205415952497` | Other | `347.54054, -4.61770` | `2026-10-30 01:59:47` | `i=21.384` | 5 / 4 nt / 15.9 d | `#303772` |
| [AT 2026asne](https://www.wis-tns.org/object/2026asne) | `LSST-AP-DO-171198371806052357` | Other | `343.93344, -5.88670` | `2026-11-12 01:11:14` | `i=21.576` | 3 / 2 nt / 3.0 d | `#303934` |
| [AT 2026asly](https://www.wis-tns.org/object/2026asly) | `LSST-AP-DO-171141191875690671` | PSN | `336.67812, -10.28352` | `2026-10-30 00:50:30` | `r=21.611` | 3 / 3 nt / 16.0 d | `#303771` |
| [AT 2026aspy](https://www.wis-tns.org/object/2026aspy) | `LSST-AP-DO-171189565104062515` | Other | `344.78214, -9.28558` | `2026-11-10 00:27:52` | `i=21.614` | 7 / 2 nt / 2.0 d | `#304412` |
| [AT 2026aspf](https://www.wis-tns.org/object/2026aspf) | `LSST-AP-DO-171141185910866041` | Other | `339.41520, -6.94157` | `2026-10-30 00:19:56` | `i=21.630` | 4 / 3 nt / 16.0 d | `#304405` |
| [AT 2026asmx](https://www.wis-tns.org/object/2026asmx) | `LSST-AP-DO-171141186197651538` | PSN | `344.15775, -4.21653` | `2026-10-30 00:21:13` | `i=21.667` | 4 / 3 nt / 16.0 d | `#303921` |
| [AT 2026asmk](https://www.wis-tns.org/object/2026asmk) | `LSST-AP-DO-171189567526797354` | Other | `333.95707, -13.30607` | `2026-11-10 00:39:40` | `i=21.675` | 4 / 2 nt / 5.0 d | `#303772` |
| [AT 2026asml](https://www.wis-tns.org/object/2026asml) | `LSST-AP-DO-171189567643713613` | Other | `336.70792, -14.45864` | `2026-11-10 00:40:20` | `i=21.713` | 4 / 2 nt / 5.0 d | `#303772` |
| [AT 2026asnx](https://www.wis-tns.org/object/2026asnx) | `LSST-AP-DO-171171973118296077` | PSN | `352.75931, -10.61184` | `2026-11-06 01:07:49` | `i=21.724` | 32 / 6 nt / 7.0 d | `#303998` |
| [AT 2026asmp](https://www.wis-tns.org/object/2026asmp) | `LSST-AP-DO-171198373446025266` | Other | `336.01495, -5.64158` | `2026-11-12 01:19:01` | `i=21.814` | 3 / 2 nt / 3.0 d | `#303856` |
| [AT 2026aslz](https://www.wis-tns.org/object/2026aslz) | `LSST-AP-DO-171189567579226195` | PSN | `335.42083, -12.32863` | `2026-11-10 00:39:40` | `i=21.820` | 4 / 2 nt / 5.0 d | `#303771` |
| [AT 2026asqa](https://www.wis-tns.org/object/2026asqa) | `LSST-AP-DO-171189565085712441` | PSN | `344.17906, -9.51317` | `2026-11-10 00:27:52` | `i=21.862` | 7 / 2 nt / 2.0 d | `#304413` |

*All 83 objects with exact ICRS coordinates, photometry, and TNS bulk IDs are listed in `findings/code/rubin-lsstcam-gold-v8-v16-extragalactic-catalog/catalog.csv`.*


## Reproducibility

The complete 83-object catalog (IAU TNS name, internal survey ID, ICRS coordinates, PSN/Other class, discovery UTC, discovery and peak AB magnitudes, detection counts, night counts, baseline span in days, and WIS-TNS bulk report ID) is archived in `findings/code/rubin-lsstcam-gold-v8-v16-extragalactic-catalog/catalog.csv`. Every object is publicly registered on the [Transient Name Server](https://www.wis-tns.org/) (`https://www.wis-tns.org/object/<suffix>`).
