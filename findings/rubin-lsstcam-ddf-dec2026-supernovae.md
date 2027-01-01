---
id: rubin-lsstcam-ddf-dec2026-supernovae
name: 'Rubin/LSSTCam Deep Drilling Field Supernovae from Dec 24-26, 2026 (16 WIS-TNS Discoveries)'
batch_count: 16
short_description: '16 multi-band Rubin/LSSTCam EDFS, COSMOS, ELAIS-S1, and ECDF-S supernovae registered Dec 24-26, 2026.'
claim: 'Targeted vetting of Vera C. Rubin Observatory / LSSTCam Deep Drilling Field alerts (EDFS, COSMOS, ELAIS-S1, and ECDF-S) via ANTARES and Fink yielded 16 multi-band extragalactic supernovae and rising transients (AT 2026apwh through AT 2026aqoc), all cutout-verified and registered on WIS-TNS on 2026 December 24-26.'
claim_type: discovery
status: published
kind: transient-catalog
discoverer: '@pmcao'
discovered_date: '2026-12-26'
viewer: data-plot
coords:
  ra_deg: 52.168330
  dec_deg: -28.669979
identifiers:
- 'AT 2026aqoe'
- 'AT 2026aqgz'
- 'AT 2026aqha'
- 'AT 2026apwn'
- 'AT 2026apwh'
related_findings:
- rubin-lsstcam-tier-s-bright-supernovae
- euclid-dr1-edfs-7-rubin-hosts
summary_rows:
- label: 'Objects registered'
  value: '16 WIS-TNS discoveries (8 PSN, 8 Other)'
  dim: 'Bulk reports: #302322, #302327, #302330, #302431, #302532, #302533'
- label: 'Peak brightness'
  value: '22.57 to 24.19 AB (median 23.55 AB)'
  dim: 'Brightest: AT 2026aqoe (r=22.572 AB)'
- label: 'Light-curve baseline'
  value: '5.0 to 53.0 d (median 7.0 d)'
  dim: 'Multi-night positive difference detections; median 13 dets'
- label: 'Fields'
  value: 'EDFS, COSMOS, ELAIS-S1, and ECDF-S Deep Drilling Fields'
  dim: 'ANTARES + Fink LSST multi-band (g,r,i,z) photometry'
uat:
- Supernovae
- Transient sources
- Time domain astronomy
- Extragalactic astronomy
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-lsstcam-ddf-dec2026-supernovae/catalog.csv", "x": "span_days", "y": ["peak_mag"], "by": "obj_class"}
    mode: "scatter"
    x_label: "span days"
    y_label: "Peak AB magnitude"
    invert_y: true
    series:
      - label: "PSN"
        style: points
        points:
          [[19.9, 22.572], [17.99, 22.59], [5, 23.16], [8.92, 23.179], [5, 23.33], [5, 23.562], [17.99, 23.649], [5, 24.168]]
      - label: "Other"
        style: points
        points:
          [[17.99, 22.851], [5, 23.04], [53, 23.544], [5, 23.617], [15, 23.647], [39, 23.683], [5, 23.708], [5, 24.191]]
reproduce:
  files:
    - path: findings/code/rubin-lsstcam-ddf-dec2026-supernovae/catalog.csv
      label: The numbers in the chart
---

## Summary

Targeted vetting of Vera C. Rubin Observatory / LSSTCam Deep Drilling Field alerts (EDFS, COSMOS, ELAIS-S1, and ECDF-S) via ANTARES and Fink yielded 16 multi-band extragalactic supernovae and rising transients (AT 2026apwh through AT 2026aqoc), all cutout-verified and registered on WIS-TNS on 2026 December 24-26.

## Selection and Vetting

All candidates were discovered in the public Vera C. Rubin Observatory / LSSTCam alert stream via the Fink and ANTARES brokers and vetted through multi-epoch science/template/difference cutout inspection (requiring clean, circular, positive difference PSFs with zero dipole residuals and sub-arcsecond astrometric stability), Legacy Surveys DR10 host-galaxy identification, Gaia DR3 stellar and proper-motion rejection, AllWISE/CatWISE mid-IR AGN color checks (`W1-W2`), Minor Planet Checker moving-object checks, and live WIS-TNS `30 arcsec` deduplication prior to public registration. All catalogs are strictly disjoint from the previously filed Rubin bright Tier-S (`rubin-lsstcam-tier-s-bright-supernovae`), blank-template (`rubin-lsstcam-blank-template-live-transients`), and forced-photometry (`rubin-lsstcam-forced-photometry-2026-sne`) SkyDex entries.

## Brightest Registered Discoveries

| TNS ID | Internal ID | Class | RA, Dec (deg) | Discovery UTC | Peak Mag (AB) | Det / Nights / Span | Bulk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AT 2026aqoe](https://www.wis-tns.org/object/2026aqoe) | `LSST-AP-DO-171303954853920931` | PSN | `52.16833, -28.66998` | `2026-12-06 05:21:45` | `r=22.572` | 14 / 4 nt / 19.9 d | `#302533` |
| [AT 2026aqgz](https://www.wis-tns.org/object/2026aqgz) | `LSST-AP-DO-170587116796903521` | PSN | `7.97462, -44.11271` | `2026-06-26 09:59:26` | `i=22.590` | 14 / 4 nt / 18.0 d | `#302431` |
| [AT 2026aqha](https://www.wis-tns.org/object/2026aqha) | `LSST-AP-DO-170587116811059289` | Other | `10.55089, -45.28950` | `2026-06-26 09:59:26` | `i=22.851` | 12 / 4 nt / 18.0 d | `#302431` |
| [AT 2026apwn](https://www.wis-tns.org/object/2026apwn) | `LSST-AP-DO-171343551426199574` | Other | `150.36760, +0.60346` | `2026-12-15 07:20:16` | `i=23.040` | 6 / 4 nt / 5.0 d | `#302327` |
| [AT 2026apwh](https://www.wis-tns.org/object/2026apwh) | `LSST-AP-DO-171141218178170893` | PSN | `57.33958, -49.73407` | `2026-10-30 03:22:31` | `g=23.160` | 20 / 4 nt / 5.0 d | `#302322` |
| [AT 2026aqoc](https://www.wis-tns.org/object/2026aqoc) | `LSST-AP-DO-171352332852265094` | PSN | `52.29556, -28.16601` | `2026-12-17 04:54:35` | `i=23.179` | 6 / 4 nt / 8.9 d | `#302532` |
| [AT 2026apwl](https://www.wis-tns.org/object/2026apwl) | `LSST-AP-DO-171303966033838112` | PSN | `149.87959, +1.25632` | `2026-12-06 06:31:26` | `g=23.330` | 47 / 4 nt / 5.0 d | `#302327` |
| [AT 2026apxd](https://www.wis-tns.org/object/2026apxd) | `LSST-AP-DO-171141221740183561` | Other | `11.32652, -42.73986` | `2026-10-30 03:42:28` | `i=23.544` | 9 / 4 nt / 53.0 d | `#302330` |
| [AT 2026apxb](https://www.wis-tns.org/object/2026apxb) | `LSST-AP-DO-171352297379463278` | PSN | `9.26130, -45.16949` | `2026-12-17 01:28:04` | `g=23.562` | 4 / 4 nt / 5.0 d | `#302330` |
| [AT 2026apwp](https://www.wis-tns.org/object/2026apwp) | `LSST-AP-DO-171343555460071476` | Other | `151.53700, +1.65443` | `2026-12-15 07:40:22` | `i=23.617` | 9 / 4 nt / 5.0 d | `#302327` |
| [AT 2026apxc](https://www.wis-tns.org/object/2026apxc) | `LSST-AP-DO-171312723296518203` | Other | `10.01405, -43.88197` | `2026-12-07 01:40:50` | `i=23.647` | 10 / 4 nt / 15.0 d | `#302330` |
| [AT 2026aqgy](https://www.wis-tns.org/object/2026aqgy) | `LSST-AP-DO-170587116798476407` | PSN | `7.84666, -44.37533` | `2026-06-26 09:59:26` | `i=23.649` | 11 / 4 nt / 18.0 d | `#302431` |
| [AT 2026apwq](https://www.wis-tns.org/object/2026apwq) | `LSST-AP-DO-171185213361094734` | Other | `53.78112, -28.81664` | `2026-11-09 05:46:16` | `i=23.683` | 26 / 4 nt / 39.0 d | `#302327` |
| [AT 2026apwo](https://www.wis-tns.org/object/2026apwo) | `LSST-AP-DO-171343554436661283` | Other | `149.14605, +3.03006` | `2026-12-15 07:35:36` | `i=23.708` | 18 / 4 nt / 5.0 d | `#302327` |
| [AT 2026apwi](https://www.wis-tns.org/object/2026apwi) | `LSST-AP-DO-171312768329187439` | PSN | `151.75897, +2.14553` | `2026-12-08 06:58:45` | `r=24.168` | 32 / 4 nt / 5.0 d | `#302322` |

*All 16 objects with exact ICRS coordinates, photometry, and TNS bulk IDs are listed in `findings/code/rubin-lsstcam-ddf-dec2026-supernovae/catalog.csv`.*


## Reproducibility

The complete 16-object catalog (IAU TNS name, internal survey ID, ICRS coordinates, PSN/Other class, discovery UTC, discovery and peak AB magnitudes, detection counts, night counts, baseline span in days, and WIS-TNS bulk report ID) is archived in `findings/code/rubin-lsstcam-ddf-dec2026-supernovae/catalog.csv`. Every object is publicly registered on the [Transient Name Server](https://www.wis-tns.org/) (`https://www.wis-tns.org/object/<suffix>`).
