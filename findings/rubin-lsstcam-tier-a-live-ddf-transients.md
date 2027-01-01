---
id: rubin-lsstcam-tier-a-live-ddf-transients
name: 'Rubin/LSSTCam Tier-A Live Dec 2026 DDF and Active Rising Transients (17 WIS-TNS Discoveries)'
batch_count: 17
short_description: '17 live December 2026 Rubin/LSSTCam DDF and active rising extragalactic transients on WIS-TNS.'
claim: 'Live monitoring of Vera C. Rubin Observatory / LSSTCam Deep Drilling Field alerts in late December 2026 recovered 17 active, rising extragalactic transients (12 Tier-A Dec 2026 DDF discoveries AT 2026aqzu-arag under bulk #302641, 4 Gold v16 Dec 28 active risers AT 2026astx-asua under bulk #304470, and ECDF-S rising nuclear transient AT 2026atsw under bulk #305161).'
claim_type: discovery
status: published
kind: transient-catalog
discoverer: '@pmcao'
discovered_date: '2026-12-29'
viewer: data-plot
coords:
  ra_deg: 103.602216
  dec_deg: -42.968785
identifiers:
- '17 objects, see catalog.csv'
- 'AT 2026asty'
- 'AT 2026atsw'
- 'AT 2026astx'
- 'AT 2026astz'
- 'AT 2026asua'
related_findings:
- rubin-lsstcam-ddf-dec2026-supernovae
- rubin-lsstcam-blank-template-live-transients
summary_rows:
- label: 'Objects registered'
  value: '17 WIS-TNS discoveries (5 PSN, 12 Other)'
  dim: 'Bulk reports: #302641, #304470, #304471, #305161'
- label: 'Peak brightness'
  value: '21.83 to 23.18 AB (median 23.00 AB)'
  dim: 'Brightest: AT 2026asty (z=21.831 AB)'
- label: 'Light-curve baseline'
  value: '2.0 to 45.9 d (median 15.0 d)'
  dim: 'Multi-night positive difference detections; median 7 dets'
- label: 'Campaign'
  value: 'Tier-A Live Dec 2026 DDF + Gold v16 Dec 28 active risers'
  dim: 'Active spectroscopic-followup window in late Dec 2026'
uat:
- Supernovae
- Transient sources
- Time domain astronomy
- Extragalactic astronomy
viewer_data:
  plot:
    made_from: {"file": "findings/code/rubin-lsstcam-tier-a-live-ddf-transients/catalog.csv", "x": "span_days", "y": ["peak_mag"], "by": "obj_class"}
    mode: "scatter"
    x_label: "span days"
    y_label: "Peak AB magnitude"
    invert_y: true
    series:
      - label: "Other"
        style: points
        points:
          [[2.01, 21.831], [45.9, 22.145], [3.03, 22.214], [10, 22.302], [10, 22.431], [9.97, 22.807], [19.89, 22.95], [14.98, 22.995],
           [14.97, 23.054], [10.96, 23.111], [18.93, 23.155], [18.93, 23.18]]
      - label: "PSN"
        style: points
        points:
          [[38.97, 22.805], [15.85, 23.028], [28.85, 23.074], [11.01, 23.132], [9.96, 23.148]]
reproduce:
  files:
    - path: findings/code/rubin-lsstcam-tier-a-live-ddf-transients/catalog.csv
      label: The numbers in the chart
---

## Summary

Live monitoring of Vera C. Rubin Observatory / LSSTCam Deep Drilling Field alerts in late December 2026 recovered 17 active, rising extragalactic transients (12 Tier-A Dec 2026 DDF discoveries AT 2026aqzu-arag under bulk #302641, 4 Gold v16 Dec 28 active risers AT 2026astx-asua under bulk #304470, and ECDF-S rising nuclear transient AT 2026atsw under bulk #305161).

## Selection and Vetting

All candidates were discovered in the public Vera C. Rubin Observatory / LSSTCam alert stream via the Fink and ANTARES brokers and vetted through multi-epoch science/template/difference cutout inspection (requiring clean, circular, positive difference PSFs with zero dipole residuals and sub-arcsecond astrometric stability), Legacy Surveys DR10 host-galaxy identification, Gaia DR3 stellar and proper-motion rejection, AllWISE/CatWISE mid-IR AGN color checks (`W1-W2`), Minor Planet Checker moving-object checks, and live WIS-TNS `30 arcsec` deduplication prior to public registration. All catalogs are strictly disjoint from the previously filed Rubin bright Tier-S (`rubin-lsstcam-tier-s-bright-supernovae`), blank-template (`rubin-lsstcam-blank-template-live-transients`), and forced-photometry (`rubin-lsstcam-forced-photometry-2026-sne`) SkyDex entries.

## Brightest Registered Discoveries

| TNS ID | Internal ID | Class | RA, Dec (deg) | Discovery UTC | Peak Mag (AB) | Det / Nights / Span | Bulk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AT 2026asty](https://www.wis-tns.org/object/2026asty) | `LSST-AP-DO-171391935930433717` | Other | `103.60222, -42.96878` | `2026-12-26 06:35:20` | `z=21.831` | 3 / 2 nt / 2.0 d | `#304470` |
| [AT 2026atsw](https://www.wis-tns.org/object/2026atsw) | `LSST-AP-DO-171207220497219662` | Other | `51.76093, -29.59987` | `2026-11-14 06:32:42` | `z=22.145` | 7 / 6 nt / 45.9 d | `#305161` |
| [AT 2026astx](https://www.wis-tns.org/object/2026astx) | `LSST-AP-DO-171387531495473516` | Other | `110.12810, -48.88433` | `2026-12-25 06:36:02` | `z=22.214` | 3 / 2 nt / 3.0 d | `#304470` |
| [AT 2026astz](https://www.wis-tns.org/object/2026astz) | `LSST-AP-DO-171361157822022047` | Other | `125.54212, -66.83897` | `2026-12-19 08:10:47` | `i=22.302` | 4 / 4 nt / 10.0 d | `#304471` |
| [AT 2026asua](https://www.wis-tns.org/object/2026asua) | `LSST-AP-DO-171361157820449405` | Other | `126.29592, -66.07292` | `2026-12-19 08:10:47` | `i=22.431` | 4 / 3 nt / 10.0 d | `#304471` |
| [AT 2026arag](https://www.wis-tns.org/object/2026arag) | `LSST-AP-DO-171202835249102927` | PSN | `151.07192, +3.18646` | `2026-11-13 08:01:07` | `i=22.805` | 18 / 4 nt / 39.0 d | `#302641` |
| [AT 2026arae](https://www.wis-tns.org/object/2026arae) | `LSST-AP-DO-171308319379554367` | Other | `10.49188, -42.63981` | `2026-12-15 02:20:23` | `g=22.807` | 6 / 4 nt / 10.0 d | `#302641` |
| [AT 2026aqzu](https://www.wis-tns.org/object/2026aqzu) | `LSST-AP-DO-171273167481340024` | Other | `52.31141, -27.99547` | `2026-12-06 05:25:10` | `z=22.950` | 11 / 8 nt / 19.9 d | `#302641` |
| [AT 2026arac](https://www.wis-tns.org/object/2026arac) | `LSST-AP-DO-171303968607567907` | Other | `151.38612, +1.60929` | `2026-12-06 06:47:13` | `r=22.995` | 48 / 8 nt / 15.0 d | `#302641` |
| [AT 2026aqzz](https://www.wis-tns.org/object/2026aqzz) | `LSST-AP-DO-171317159069220952` | PSN | `53.64231, -29.71654` | `2026-12-09 07:19:35` | `i=23.028` | 6 / 4 nt / 15.8 d | `#302641` |
| [AT 2026arad](https://www.wis-tns.org/object/2026arad) | `LSST-AP-DO-171303965899096160` | Other | `149.91457, +1.16657` | `2026-12-06 06:30:10` | `g=23.054` | 11 / 5 nt / 15.0 d | `#302641` |
| [AT 2026aqzx](https://www.wis-tns.org/object/2026aqzx) | `LSST-AP-DO-171264337337385050` | PSN | `51.57486, -27.38758` | `2026-11-27 06:20:38` | `i=23.074` | 10 / 9 nt / 28.9 d | `#302641` |
| [AT 2026aqzy](https://www.wis-tns.org/object/2026aqzy) | `LSST-AP-DO-171343511363780629` | Other | `52.76442, -29.18407` | `2026-12-15 03:43:57` | `i=23.111` | 7 / 6 nt / 11.0 d | `#302641` |
| [AT 2026araf](https://www.wis-tns.org/object/2026araf) | `LSST-AP-DO-171312771417243743` | PSN | `151.90584, +2.24012` | `2026-12-08 07:17:14` | `i=23.132` | 11 / 3 nt / 11.0 d | `#302641` |
| [AT 2026arab](https://www.wis-tns.org/object/2026arab) | `LSST-AP-DO-171308318430068786` | PSN | `8.86125, -44.22772` | `2026-12-15 02:21:00` | `g=23.148` | 5 / 4 nt / 10.0 d | `#302641` |

*All 17 objects with exact ICRS coordinates, photometry, and TNS bulk IDs are listed in `findings/code/rubin-lsstcam-tier-a-live-ddf-transients/catalog.csv`.*


## Reproducibility

The complete 17-object catalog (IAU TNS name, internal survey ID, ICRS coordinates, PSN/Other class, discovery UTC, discovery and peak AB magnitudes, detection counts, night counts, baseline span in days, and WIS-TNS bulk report ID) is archived in `findings/code/rubin-lsstcam-tier-a-live-ddf-transients/catalog.csv`. Every object is publicly registered on the [Transient Name Server](https://www.wis-tns.org/) (`https://www.wis-tns.org/object/<suffix>`).
