---
id: rubin-lsstcam-high-latitude-hostless-transients
name: 'Rubin/LSSTCam High-Latitude, Hostless, and Long-Baseline Transients (16 WIS-TNS Discoveries)'
batch_count: 16
short_description: '16 high-latitude, hostless, and multi-month Rubin/LSSTCam transients (incl. 62-day AT 2026auba).'
claim: 'Targeted Rubin/LSSTCam searches for high-latitude, hostless, nuclear, and long-baseline extragalactic transients (Tier 2 bulk #302642, Gold v15 hostless, Pool B high-latitude and rising batches, and the 62-day 3-band transient AT 2026auba under bulk #305377) recovered 16 vetted WIS-TNS discoveries.'
claim_type: discovery
status: published
kind: transient-catalog
discoverer: '@pmcao'
discovered_date: '2026-12-31'
viewer: data-plot
coords:
  ra_deg: 130.909519
  dec_deg: -67.322615
identifiers:
- 'AT 2026auaa'
- 'AT 2026auac'
- 'AT 2026aram'
- 'AT 2026auat'
- 'AT 2026auau'
related_findings:
- rubin-lsstcam-gold-v8-v16-extragalactic-catalog
- rubin-lsstcam-forced-photometry-2026-sne
summary_rows:
- label: 'Objects registered'
  value: '16 WIS-TNS discoveries (1 PSN, 15 Other)'
  dim: 'Bulk reports: #302642, #305371, #305372, #305373, #305375, #305377'
- label: 'Peak brightness'
  value: '21.25 to 23.10 AB (median 22.27 AB)'
  dim: 'Brightest: AT 2026auaa (i=21.252 AB)'
- label: 'Light-curve baseline'
  value: '3.0 to 62.0 d (median 12.0 d)'
  dim: 'Multi-night positive difference detections; median 7 dets'
- label: 'Standout long-baseline'
  value: 'AT 2026auba (22 detections, 61.95 d, 17 nights, g/r/i-LSST)'
  dim: 'Bulk #305377; clean 3-band extragalactic evolution'
uat:
- Supernovae
- Transient sources
- Time domain astronomy
- Extragalactic astronomy
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-lsstcam-high-latitude-hostless-transients/catalog.csv", "x": "span_days", "y": ["peak_mag"], "by": "obj_class"}
    mode: "scatter"
    x_label: "span days"
    y_label: "Peak AB magnitude"
    invert_y: true
    series:
      - label: "Other"
        style: points
        points:
          [[10, 21.252], [15.97, 21.765], [7, 21.832], [7, 21.935], [12, 21.971], [12.01, 22.109], [14, 22.24], [14, 22.296],
           [6, 22.367], [17.93, 22.378], [3, 22.66], [14.94, 22.67], [12.01, 22.751], [61.95, 22.966], [2.96, 23.099]]
      - label: "PSN"
        style: points
        points:
          [[14, 21.457]]
reproduce:
  files:
    - path: findings/code/rubin-lsstcam-high-latitude-hostless-transients/catalog.csv
      label: The numbers in the chart
---

## Summary

Targeted Rubin/LSSTCam searches for high-latitude, hostless, nuclear, and long-baseline extragalactic transients (Tier 2 bulk #302642, Gold v15 hostless, Pool B high-latitude and rising batches, and the 62-day 3-band transient AT 2026auba under bulk #305377) recovered 16 vetted WIS-TNS discoveries.

## Selection and Vetting

All candidates were discovered in the public Vera C. Rubin Observatory / LSSTCam alert stream via the Fink and ANTARES brokers and vetted through multi-epoch science/template/difference cutout inspection (requiring clean, circular, positive difference PSFs with zero dipole residuals and sub-arcsecond astrometric stability), Legacy Surveys DR10 host-galaxy identification, Gaia DR3 stellar and proper-motion rejection, AllWISE/CatWISE mid-IR AGN color checks (`W1-W2`), Minor Planet Checker moving-object checks, and live WIS-TNS `30 arcsec` deduplication prior to public registration. All catalogs are strictly disjoint from the previously filed Rubin bright Tier-S (`rubin-lsstcam-tier-s-bright-supernovae`), blank-template (`rubin-lsstcam-blank-template-live-transients`), and forced-photometry (`rubin-lsstcam-forced-photometry-2026-sne`) SkyDex entries.

## Brightest Registered Discoveries

| TNS ID | Internal ID | Class | RA, Dec (deg) | Discovery UTC | Peak Mag (AB) | Det / Nights / Span | Bulk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AT 2026auaa](https://www.wis-tns.org/object/2026auaa) | `LSST-AP-DO-171361157765398597` | Other | `130.90952, -67.32261` | `2026-12-19 08:10:48` | `i=21.252` | 5 / 5 nt / 10.0 d | `#305372` |
| [AT 2026auac](https://www.wis-tns.org/object/2026auac) | `LSST-AP-DO-171141200155246717` | PSN | `350.99764, -9.02406` | `2026-10-30 01:34:20` | `i=21.457` | 30 / 5 nt / 14.0 d | `#305373` |
| [AT 2026aram](https://www.wis-tns.org/object/2026aram) | `LSST-AP-DO-171141236513046605` | Other | `37.11998, -6.01122` | `2026-10-30 05:02:25` | `i=21.765` | 4 / 4 nt / 16.0 d | `#302642` |
| [AT 2026auat](https://www.wis-tns.org/object/2026auat) | `LSST-AP-DO-171176374101868799` | Other | `321.80551, -12.76101` | `2026-11-07 00:23:41` | `i=21.832` | 3 / 2 nt / 7.0 d | `#305375` |
| [AT 2026auau](https://www.wis-tns.org/object/2026auau) | `LSST-AP-DO-171176374039478470` | Other | `320.91718, -14.70418` | `2026-11-07 00:23:41` | `i=21.935` | 2 / 2 nt / 7.0 d | `#305375` |
| [AT 2026arah](https://www.wis-tns.org/object/2026arah) | `LSST-AP-DO-170591539915391056` | Other | `349.36105, -5.36867` | `2026-06-27 09:30:42` | `z=21.971` | 8 / 4 nt / 12.0 d | `#302642` |
| [AT 2026arai](https://www.wis-tns.org/object/2026arai) | `LSST-AP-DO-170591538210406575` | Other | `352.95823, -11.11114` | `2026-06-27 09:21:10` | `z=22.109` | 8 / 4 nt / 12.0 d | `#302642` |
| [AT 2026auad](https://www.wis-tns.org/object/2026auad) | `LSST-AP-DO-171141200151576662` | Other | `350.72459, -9.07791` | `2026-10-30 01:34:20` | `i=22.240` | 27 / 6 nt / 14.0 d | `#305373` |
| [AT 2026auae](https://www.wis-tns.org/object/2026auae) | `LSST-AP-DO-171141200158916765` | Other | `351.43292, -9.38197` | `2026-10-30 01:34:20` | `i=22.296` | 36 / 7 nt / 14.0 d | `#305373` |
| [AT 2026auav](https://www.wis-tns.org/object/2026auav) | `LSST-AP-DO-171180769437810800` | Other | `321.03380, -23.17455` | `2026-11-08 00:21:13` | `i=22.367` | 2 / 2 nt / 6.0 d | `#305375` |
| [AT 2026araj](https://www.wis-tns.org/object/2026araj) | `LSST-AP-DO-170587115280138304` | Other | `333.45843, -12.10629` | `2026-06-26 09:49:26` | `i=22.378` | 7 / 4 nt / 17.9 d | `#302642` |
| [AT 2026atzy](https://www.wis-tns.org/object/2026atzy) | `LSST-AP-DO-171189565154918506` | Other | `346.27862, -9.64662` | `2026-11-10 00:27:52` | `i=22.660` | 8 / 3 nt / 3.0 d | `#305371` |
| [AT 2026arak](https://www.wis-tns.org/object/2026arak) | `LSST-AP-DO-170587115444240487` | Other | `331.60023, -10.95139` | `2026-06-26 09:50:10` | `i=22.670` | 6 / 4 nt / 14.9 d | `#302642` |
| [AT 2026aral](https://www.wis-tns.org/object/2026aral) | `LSST-AP-DO-170591538815959124` | Other | `351.73239, -8.08882` | `2026-06-27 09:24:59` | `z=22.751` | 7 / 4 nt / 12.0 d | `#302642` |
| [AT 2026auba](https://www.wis-tns.org/object/2026auba) | `LSST-AP-DO-171141218437169221` | Other | `65.23471, -47.48871` | `2026-10-30 03:23:14` | `g=22.966` | 22 / 17 nt / 62.0 d | `#305377` |

*All 16 objects with exact ICRS coordinates, photometry, and TNS bulk IDs are listed in `findings/code/rubin-lsstcam-high-latitude-hostless-transients/catalog.csv`.*


## Reproducibility

The complete 16-object catalog (IAU TNS name, internal survey ID, ICRS coordinates, PSN/Other class, discovery UTC, discovery and peak AB magnitudes, detection counts, night counts, baseline span in days, and WIS-TNS bulk report ID) is archived in `findings/code/rubin-lsstcam-high-latitude-hostless-transients/catalog.csv`. Every object is publicly registered on the [Transient Name Server](https://www.wis-tns.org/) (`https://www.wis-tns.org/object/<suffix>`).
