---
id: ztf-2026-faint-extragalactic-supernovae
name: 'ZTF 2026 Faint Extragalactic Supernova and Transient Catalog (55 WIS-TNS Discoveries)'
batch_count: 55
short_description: '55 bot-missed 2026 ZTF faint extragalactic supernovae and transients vetted via Fink and DECaLS DR10.'
claim: 'Systematic Fink-broker and visual cutout vetting of the 2026 ZTF public alert stream recovered 55 previously unreported faint extragalactic supernovae and transients, all publicly registered on WIS-TNS across bulks #305156 through #305406 (excluding the bright bogus-rescued pair AT 2026arbo/arbp and microlens AT 2026apnr reported separately).'
claim_type: discovery
status: published
kind: transient-catalog
discoverer: '@pmcao'
discovered_date: '2026-12-31'
viewer: data-plot
coords:
  ra_deg: 348.545270
  dec_deg: 27.531180
identifiers:
- '55 objects, see catalog.csv'
- 'AT 2026aubi'
- 'AT 2026auaf'
- 'AT 2026atst'
- 'AT 2026auao'
- 'AT 2026auah'
related_findings:
- ztf-epessto-bright-bogus-rescue
- ztf-at2026apnr-bulge-microlensing
summary_rows:
- label: 'Objects registered'
  value: '55 WIS-TNS discoveries (36 PSN, 19 Other)'
  dim: 'Bulk reports: #302618, #302642, #305156, #305159, #305160, #305244 (+5 more)'
- label: 'Peak brightness'
  value: '18.35 to 20.53 AB (median 20.00 AB)'
  dim: 'Brightest: AT 2026aubi (r=18.351 AB)'
- label: 'Light-curve baseline'
  value: '2.0 to 33.9 d (median 8.9 d)'
  dim: 'Multi-night positive difference detections; median 4 dets'
- label: 'Survey & broker'
  value: 'ZTF public alert stream via Fink (gold_v25-v31 + deep 2026 PSN)'
  dim: 'DECaLS DR10 host imaging & SNAD/HEASARC vetoed'
uat:
- Supernovae
- Transient sources
- Time domain astronomy
- Extragalactic astronomy
viewer_data:
  plot:
    made_from: {"file": "findings/code/ztf-2026-faint-extragalactic-supernovae/catalog.csv", "x": "span_days", "y": ["peak_mag"], "by": "obj_class"}
    mode: "scatter"
    x_label: "span days"
    y_label: "Peak AB magnitude"
    invert_y: true
    series:
      - label: "PSN"
        style: points
        points:
          [[30.97, 18.351], [9.11, 19.715], [11.06, 19.777], [10.99, 19.834], [3.02, 19.841], [8.95, 19.842], [3.96, 19.854], [7.95, 19.883],
           [8, 19.886], [13.98, 19.894], [6.03, 19.896], [8, 19.899], [9.08, 19.901], [33.9, 19.901], [7.05, 19.92], [11.06, 19.93],
           [17, 19.933], [4.99, 19.933], [11.87, 19.947], [9.99, 19.949], [1.97, 19.952], [9.96, 19.986], [4.92, 19.988], [5.94, 19.996],
           [3.04, 20.008], [8.93, 20.032], [12, 20.05], [5.97, 20.126], [11.99, 20.13], [11.04, 20.138], [3.99, 20.206], [7.02, 20.22],
           [24.99, 20.265], [9.9, 20.3], [6.07, 20.372], [9.02, 20.532]]
      - label: "Other"
        style: points
        points:
          [[13.84, 19.775], [15.97, 19.889], [9.07, 19.905], [4.95, 19.921], [1.98, 20.025], [3.98, 20.026], [2.06, 20.039], [5.04, 20.079],
           [7.01, 20.086], [23.9, 20.131], [9.01, 20.137], [16.91, 20.162], [9.98, 20.198], [5.99, 20.21], [14.82, 20.22], [13.96, 20.226],
           [4.07, 20.268], [3.99, 20.335], [5.98, 20.487]]
reproduce:
  files:
    - path: findings/code/ztf-2026-faint-extragalactic-supernovae/catalog.csv
      label: The numbers in the chart
---

## Summary

Systematic Fink-broker and visual cutout vetting of the 2026 ZTF public alert stream recovered 55 previously unreported faint extragalactic supernovae and transients, all publicly registered on WIS-TNS across bulks #305156 through #305406 (excluding the bright bogus-rescued pair AT 2026arbo/arbp and microlens AT 2026apnr reported separately).

## Selection and Vetting

All candidates were recovered from the public ZTF alert stream via the Fink broker (`api.ztf.fink-portal.org`) using a multi-stage extragalactic vetting pipeline: multi-night positive difference detections (`>=3` detections across `>=2` nights with sub-arcsecond pairwise astrometric stability), pre-discovery upper limits with zero contradicting deeper intermediate non-detections, `30 arcsec` live WIS-TNS and archival cross-checks to exclude previously reported transients, `3 arcsec` Gaia DR3 stellar parallax/proper-motion and AllWISE/CatWISE AGN color (`W1-W2`) vetoes, SNAD historical light-curve baseline checks, positive-controlled HEASARC Milliquas/4XMM/CSC/Swift/RASS active-galaxy checks, and direct visual inspection of science, template, and difference PSF cutouts alongside DECaLS DR10 host imaging. Unambiguous off-nuclear galaxy-hosted transients are labeled `PSN`; hostless, faint-host, and nuclear extragalactic transients are conservatively labeled `Other`.

## Brightest Registered Discoveries

| TNS ID | Internal ID | Class | RA, Dec (deg) | Discovery UTC | Peak Mag (AB) | Det / Nights / Span | Bulk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AT 2026aubi](https://www.wis-tns.org/object/2026aubi) | `ZTF26aarhdxj` | PSN | `348.54527, +27.53118` | `2026-04-07 12:22:20` | `r=18.351` | 14 / 7 nt / 31.0 d | `#305406` |
| [AT 2026auaf](https://www.wis-tns.org/object/2026auaf) | `ZTF26aarjjbc` | PSN | `139.26635, -2.92443` | `2026-04-07 04:04:06` | `r=19.715` | 6 / 5 nt / 9.1 d | `#305374` |
| [AT 2026atst](https://www.wis-tns.org/object/2026atst) | `ZTF26acjnrun` | Other | `19.77700, +19.77500` | `2026-12-05 10:08:24` | `g=19.775` | 4 / 4 nt / 13.8 d | `#305159` |
| [AT 2026auao](https://www.wis-tns.org/object/2026auao) | `ZTF26aaetogv` | PSN | `58.86068, +28.30932` | `2026-02-03 02:43:07` | `g=19.777` | 5 / 4 nt / 11.1 d | `#305374` |
| [AT 2026auah](https://www.wis-tns.org/object/2026auah) | `ZTF26aaaoyqr` | PSN | `125.47689, +17.24263` | `2026-01-14 08:13:51` | `r=19.834` | 4 / 4 nt / 11.0 d | `#305374` |
| [AT 2026auar](https://www.wis-tns.org/object/2026auar) | `ZTF26aaovklu` | PSN | `186.00365, +15.14489` | `2026-04-07 06:40:36` | `g=19.841` | 4 / 4 nt / 3.0 d | `#305374` |
| [AT 2026auay](https://www.wis-tns.org/object/2026auay) | `ZTF26acegxlb` | PSN | `75.45244, -15.25900` | `2026-11-03 09:16:56` | `r=19.842` | 6 / 6 nt / 8.9 d | `#305376` |
| [AT 2026auaj](https://www.wis-tns.org/object/2026auaj) | `ZTF26aabmpsg` | PSN | `35.12951, +18.22963` | `2026-01-16 04:41:15` | `r=19.854` | 4 / 3 nt / 4.0 d | `#305374` |
| [AT 2026auax](https://www.wis-tns.org/object/2026auax) | `ZTF26acehoth` | PSN | `63.78931, +20.32353` | `2026-11-03 09:46:46` | `r=19.883` | 5 / 5 nt / 8.0 d | `#305376` |
| [AT 2026auag](https://www.wis-tns.org/object/2026auag) | `ZTF26aamuwlq` | PSN | `228.90615, -10.64293` | `2026-03-18 10:04:56` | `r=19.886` | 4 / 4 nt / 8.0 d | `#305374` |
| [AT 2026aran](https://www.wis-tns.org/object/2026aran) | `ZTF26abhnmid` | Other | `8.12979, +2.96002` | `2026-07-03 10:41:19` | `r=19.889` | 7 / 4 nt / 16.0 d | `#302642` |
| [AT 2026auam](https://www.wis-tns.org/object/2026auam) | `ZTF26aagarop` | PSN | `182.54169, +11.17082` | `2026-02-09 09:58:27` | `g=19.894` | 4 / 2 nt / 14.0 d | `#305374` |
| [AT 2026auap](https://www.wis-tns.org/object/2026auap) | `ZTF26aaofrkm` | PSN | `237.52912, -3.40162` | `2026-03-21 10:44:36` | `r=19.896` | 5 / 4 nt / 6.0 d | `#305374` |
| [AT 2026atsu](https://www.wis-tns.org/object/2026atsu) | `ZTF26acgvsen` | PSN | `79.13372, -11.21057` | `2026-11-10 09:06:28` | `g=19.899` | 3 / 2 nt / 8.0 d | `#305160` |
| [AT 2026aubk](https://www.wis-tns.org/object/2026aubk) | `ZTF26aasabvl` | PSN | `149.40641, +23.78831` | `2026-04-09 05:38:34` | `g=19.901` | 5 / 4 nt / 9.1 d | `#305406` |

*All 55 objects with exact ICRS coordinates, photometry, and TNS bulk IDs are listed in `findings/code/ztf-2026-faint-extragalactic-supernovae/catalog.csv`.*


## Reproducibility

The complete 55-object catalog (IAU TNS name, internal survey ID, ICRS coordinates, PSN/Other class, discovery UTC, discovery and peak AB magnitudes, detection counts, night counts, baseline span in days, and WIS-TNS bulk report ID) is archived in `findings/code/ztf-2026-faint-extragalactic-supernovae/catalog.csv`. Every object is publicly registered on the [Transient Name Server](https://www.wis-tns.org/) (`https://www.wis-tns.org/object/<suffix>`).
