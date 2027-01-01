---
id: rubin-lsstcam-offnuclear-psn-sweeps
name: 'Rubin/LSSTCam Off-Nuclear Galaxy-Hosted Supernova Sweeps (30 WIS-TNS Discoveries)'
batch_count: 30
short_description: '30 off-nuclear galaxy-hosted Rubin/LSSTCam supernova candidates (Tier B2 & Gold v8) on WIS-TNS.'
claim: 'Three off-nuclear Rubin/LSSTCam extragalactic sweeps on 2026 December 27-28 (bulk #302618, Tier B2 bulk #302647, and Gold v8 Tier 1 bulk #303221) recovered 30 multi-epoch extragalactic supernova candidates offset from resolved Legacy Surveys DR10 host galaxies, all publicly registered on WIS-TNS.'
claim_type: discovery
status: published
kind: transient-catalog
discoverer: '@pmcao'
discovered_date: '2026-12-28'
viewer: data-plot
coords:
  ra_deg: 334.579526
  dec_deg: -6.402042
identifiers:
- '30 objects, see catalog.csv'
- 'AT 2026arze'
- 'AT 2026aqyj'
- 'AT 2026aqyk'
- 'AT 2026aqyn'
- 'AT 2026aqyp'
related_findings:
- rubin-lsstcam-tier-s-bright-supernovae
summary_rows:
- label: 'Objects registered'
  value: '30 WIS-TNS discoveries (21 PSN, 9 Other)'
  dim: 'Bulk reports: #302618, #302647, #303221'
- label: 'Peak brightness'
  value: '20.70 to 23.04 AB (median 22.34 AB)'
  dim: 'Brightest: AT 2026arze (i=20.700 AB)'
- label: 'Light-curve baseline'
  value: '3.0 to 18.0 d (median 15.0 d)'
  dim: 'Multi-night positive difference detections; median 6 dets'
- label: 'Campaign'
  value: 'Dec 27-28 Off-Nuclear Sweeps (Bulks #302618, #302647, #303221)'
  dim: 'Resolved DR10 host galaxies with clean difference PSFs'
uat:
- Supernovae
- Transient sources
- Time domain astronomy
- Extragalactic astronomy
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-lsstcam-offnuclear-psn-sweeps/catalog.csv", "x": "span_days", "y": ["peak_mag"], "by": "obj_class"}
    mode: "scatter"
    x_label: "span days"
    y_label: "Peak AB magnitude"
    invert_y: true
    series:
      - label: "PSN"
        style: points
        points:
          [[16.01, 20.7], [17.95, 21.653], [5.01, 21.879], [12.94, 21.901], [11.01, 21.905], [11.98, 22.131], [4.99, 22.146], [3.97, 22.155],
           [13, 22.236], [14.97, 22.24], [16, 22.296], [14.96, 22.301], [13.95, 22.366], [2.97, 22.525], [17.93, 22.733], [16, 22.751],
           [15.97, 22.816], [2.97, 22.847], [14.98, 22.849], [14.96, 22.858], [16.01, 23.036]]
      - label: "Other"
        style: points
        points:
          [[16.01, 22.065], [13.99, 22.198], [14.98, 22.311], [12, 22.364], [17.99, 22.426], [14.07, 22.676], [16.01, 22.81], [14.98, 22.865],
           [17.94, 22.998]]
reproduce:
  files:
    - path: findings/code/rubin-lsstcam-offnuclear-psn-sweeps/catalog.csv
      label: The numbers in the chart
---

## Summary

Three off-nuclear Rubin/LSSTCam extragalactic sweeps on 2026 December 27-28 (bulk #302618, Tier B2 bulk #302647, and Gold v8 Tier 1 bulk #303221) recovered 30 multi-epoch extragalactic supernova candidates offset from resolved Legacy Surveys DR10 host galaxies, all publicly registered on WIS-TNS.

## Selection and Vetting

All candidates were discovered in the public Vera C. Rubin Observatory / LSSTCam alert stream via the Fink and ANTARES brokers and vetted through multi-epoch science/template/difference cutout inspection (requiring clean, circular, positive difference PSFs with zero dipole residuals and sub-arcsecond astrometric stability), Legacy Surveys DR10 host-galaxy identification, Gaia DR3 stellar and proper-motion rejection, AllWISE/CatWISE mid-IR AGN color checks (`W1-W2`), Minor Planet Checker moving-object checks, and live WIS-TNS `30 arcsec` deduplication prior to public registration. All catalogs are strictly disjoint from the previously filed Rubin bright Tier-S (`rubin-lsstcam-tier-s-bright-supernovae`), blank-template (`rubin-lsstcam-blank-template-live-transients`), and forced-photometry (`rubin-lsstcam-forced-photometry-2026-sne`) SkyDex entries.

## Brightest Registered Discoveries

| TNS ID | Internal ID | Class | RA, Dec (deg) | Discovery UTC | Peak Mag (AB) | Det / Nights / Span | Bulk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AT 2026arze](https://www.wis-tns.org/object/2026arze) | `LSST-AP-DO-171141187809837208` | PSN | `334.57953, -6.40204` | `2026-10-30 00:28:54` | `i=20.700` | 6 / 4 nt / 16.0 d | `#303221` |
| [AT 2026aqyj](https://www.wis-tns.org/object/2026aqyj) | `LSST-AP-DO-170587110092308593` | PSN | `330.16260, -14.20372` | `2026-06-26 09:16:45` | `z=21.653` | 7 / 4 nt / 17.9 d | `#302618` |
| [AT 2026aqyk](https://www.wis-tns.org/object/2026aqyk) | `LSST-AP-DO-171189567521030168` | PSN | `334.48200, -14.42475` | `2026-11-10 00:39:40` | `i=21.879` | 6 / 4 nt / 5.0 d | `#302618` |
| [AT 2026aqyn](https://www.wis-tns.org/object/2026aqyn) | `LSST-AP-DO-170591523136077949` | PSN | `324.56140, -15.07653` | `2026-06-27 07:54:23` | `i=21.901` | 6 / 4 nt / 12.9 d | `#302618` |
| [AT 2026aqyp](https://www.wis-tns.org/object/2026aqyp) | `LSST-AP-DO-170595940381491289` | PSN | `358.20686, -1.34684` | `2026-06-28 09:35:45` | `z=21.905` | 6 / 4 nt / 11.0 d | `#302618` |
| [AT 2026arba](https://www.wis-tns.org/object/2026arba) | `LSST-AP-DO-171141188471488683` | Other | `329.86194, -11.73240` | `2026-10-30 00:32:04` | `i=22.065` | 4 / 2 nt / 16.0 d | `#302647` |
| [AT 2026aqyo](https://www.wis-tns.org/object/2026aqyo) | `LSST-AP-DO-170591540348453747` | PSN | `347.21093, -4.47283` | `2026-06-27 09:32:57` | `z=22.131` | 7 / 4 nt / 12.0 d | `#302618` |
| [AT 2026arzg](https://www.wis-tns.org/object/2026arzg) | `LSST-AP-DO-171189569045659792` | PSN | `347.47533, -4.43815` | `2026-11-10 00:49:00` | `r=22.146` | 4 / 4 nt / 5.0 d | `#303221` |
| [AT 2026arat](https://www.wis-tns.org/object/2026arat) | `LSST-AP-DO-171193967301361726` | PSN | `331.40784, -17.09367` | `2026-11-11 01:29:05` | `r=22.155` | 4 / 2 nt / 4.0 d | `#302647` |
| [AT 2026arbe](https://www.wis-tns.org/object/2026arbe) | `LSST-AP-DO-170604740738023487` | Other | `11.22810, -44.68227` | `2026-06-30 09:59:58` | `i=22.198` | 16 / 6 nt / 14.0 d | `#302647` |
| [AT 2026aqym](https://www.wis-tns.org/object/2026aqym) | `LSST-AP-DO-170587117066911780` | PSN | `58.30404, -49.94418` | `2026-06-26 10:01:11` | `i=22.236` | 7 / 4 nt / 13.0 d | `#302618` |
| [AT 2026arau](https://www.wis-tns.org/object/2026arau) | `LSST-AP-DO-170591545170329713` | PSN | `344.18406, -8.51995` | `2026-06-27 10:02:00` | `i=22.240` | 6 / 4 nt / 15.0 d | `#302647` |
| [AT 2026arzd](https://www.wis-tns.org/object/2026arzd) | `LSST-AP-DO-171141191155843109` | PSN | `329.15247, -3.77035` | `2026-10-30 00:47:16` | `r=22.296` | 4 / 4 nt / 16.0 d | `#303221` |
| [AT 2026aqyl](https://www.wis-tns.org/object/2026aqyl) | `LSST-AP-DO-170587106843295897` | PSN | `338.23507, -8.01106` | `2026-06-26 08:58:04` | `z=22.301` | 10 / 4 nt / 15.0 d | `#302618` |
| [AT 2026arbf](https://www.wis-tns.org/object/2026arbf) | `LSST-AP-DO-170591539497009382` | Other | `352.91514, +1.52880` | `2026-06-27 09:28:32` | `z=22.311` | 6 / 4 nt / 15.0 d | `#302647` |

*All 30 objects with exact ICRS coordinates, photometry, and TNS bulk IDs are listed in `findings/code/rubin-lsstcam-offnuclear-psn-sweeps/catalog.csv`.*


## Reproducibility

The complete 30-object catalog (IAU TNS name, internal survey ID, ICRS coordinates, PSN/Other class, discovery UTC, discovery and peak AB magnitudes, detection counts, night counts, baseline span in days, and WIS-TNS bulk report ID) is archived in `findings/code/rubin-lsstcam-offnuclear-psn-sweeps/catalog.csv`. Every object is publicly registered on the [Transient Name Server](https://www.wis-tns.org/) (`https://www.wis-tns.org/object/<suffix>`).
