---
id: ztf-2023-deep-archival-supernovae
name: 'ZTF 2023 Archival Faint Extragalactic Supernova Catalog (72 WIS-TNS Discoveries)'
batch_count: 72
short_description: '72 bot-missed 2023 ZTF archival extragalactic supernovae and transients registered on WIS-TNS.'
claim: 'Deep archival mining of 2023 ZTF public alerts via Fink (H1/H2 2023 off-nuclear PSN sweeps and gold_v38) uncovered 72 previously unreported extragalactic supernovae and transients, all cutout-verified and registered on WIS-TNS across bulks #305407, #305493, and #305571.'
claim_type: discovery
status: published
kind: transient-catalog
discoverer: '@pmcao'
discovered_date: '2026-12-31'
viewer: data-plot
coords:
  ra_deg: 106.806410
  dec_deg: 33.621230
identifiers:
- '72 objects, see catalog.csv'
- 'AT 2023aeko'
- 'AT 2023aekq'
- 'AT 2023aekb'
- 'AT 2023aekj'
- 'AT 2023aekp'
related_findings:
- ztf-2024-deep-archival-supernovae
summary_rows:
- label: 'Objects registered'
  value: '72 WIS-TNS discoveries (44 PSN, 28 Other)'
  dim: 'Bulk reports: #305407, #305493, #305571'
- label: 'Peak brightness'
  value: '18.92 to 20.31 AB (median 20.01 AB)'
  dim: 'Brightest: AT 2023aeko (r=18.923 AB)'
- label: 'Light-curve baseline'
  value: '1.9 to 65.8 d (median 9.6 d)'
  dim: 'Multi-night positive difference detections; median 5 dets'
- label: 'Survey & broker'
  value: 'ZTF 2023 public alerts via Fink (H1/H2 deep PSN + gold_v38)'
  dim: 'Multi-night PSF-verified extragalactic transients'
uat:
- Supernovae
- Transient sources
- Time domain astronomy
- Extragalactic astronomy
viewer_data:
  plot:
    made_from: {"file": "findings/code/ztf-2023-deep-archival-supernovae/catalog.csv", "x": "span_days", "y": ["peak_mag"], "by": "obj_class"}
    mode: "scatter"
    x_label: "span days"
    y_label: "Peak AB magnitude"
    invert_y: true
    series:
      - label: "PSN"
        style: points
        points:
          [[7.97, 18.923], [14.11, 19.325], [62.97, 19.39], [13.99, 19.397], [14.98, 19.459], [11.95, 19.676], [9.07, 19.801], [23.98, 19.803],
           [18, 19.809], [10.07, 19.82], [32.04, 19.82], [12.04, 19.827], [6, 19.831], [10.97, 19.864], [9.97, 19.869], [8.02, 19.876],
           [9.98, 19.877], [8.98, 19.882], [11.03, 19.911], [11.97, 19.914], [5.99, 19.919], [7.06, 19.923], [9.17, 19.929], [9.07, 19.93],
           [18.07, 19.93], [26.02, 19.964], [5.97, 19.975], [8.03, 19.977], [2.09, 19.999], [1.91, 20.002], [11.95, 20.013], [2.16, 20.018],
           [16.04, 20.079], [22.81, 20.08], [7.94, 20.082], [9.01, 20.104], [21.89, 20.11], [41.94, 20.128], [8, 20.133], [10.06, 20.155],
           [3.96, 20.161], [35.89, 20.165], [7.02, 20.173], [4.07, 20.265]]
      - label: "Other"
        style: points
        points:
          [[12.06, 19.833], [26.05, 19.867], [7.02, 19.88], [10.02, 19.95], [8.11, 19.959], [9, 20.013], [62.96, 20.024], [2.94, 20.024],
           [7.99, 20.034], [5.87, 20.037], [10.06, 20.041], [65.84, 20.046], [6.17, 20.049], [19.88, 20.061], [17.97, 20.069], [8.97, 20.095],
           [4.06, 20.102], [4.01, 20.107], [25.94, 20.11], [8.95, 20.155], [4.07, 20.155], [9.96, 20.213], [7.98, 20.219], [2.08, 20.234],
           [4.06, 20.262], [2.01, 20.264], [16.97, 20.3], [9.94, 20.312]]
reproduce:
  files:
    - path: findings/code/ztf-2023-deep-archival-supernovae/catalog.csv
      label: The numbers in the chart
---

## Summary

Deep archival mining of 2023 ZTF public alerts via Fink (H1/H2 2023 off-nuclear PSN sweeps and gold_v38) uncovered 72 previously unreported extragalactic supernovae and transients, all cutout-verified and registered on WIS-TNS across bulks #305407, #305493, and #305571.

## Selection and Vetting

All candidates were recovered from the public ZTF alert stream via the Fink broker (`api.ztf.fink-portal.org`) using a multi-stage extragalactic vetting pipeline: multi-night positive difference detections (`>=3` detections across `>=2` nights with sub-arcsecond pairwise astrometric stability), pre-discovery upper limits with zero contradicting deeper intermediate non-detections, `30 arcsec` live WIS-TNS and archival cross-checks to exclude previously reported transients, `3 arcsec` Gaia DR3 stellar parallax/proper-motion and AllWISE/CatWISE AGN color (`W1-W2`) vetoes, SNAD historical light-curve baseline checks, positive-controlled HEASARC Milliquas/4XMM/CSC/Swift/RASS active-galaxy checks, and direct visual inspection of science, template, and difference PSF cutouts alongside DECaLS DR10 host imaging. Unambiguous off-nuclear galaxy-hosted transients are labeled `PSN`; hostless, faint-host, and nuclear extragalactic transients are conservatively labeled `Other`.

## Brightest Registered Discoveries

| TNS ID | Internal ID | Class | RA, Dec (deg) | Discovery UTC | Peak Mag (AB) | Det / Nights / Span | Bulk |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [AT 2023aeko](https://www.wis-tns.org/object/2023aeko) | `ZTF23aacykba` | PSN | `106.80641, +33.62123` | `2023-03-10 05:36:48` | `r=18.923` | 5 / 3 nt / 8.0 d | `#305493` |
| [AT 2023aekq](https://www.wis-tns.org/object/2023aekq) | `ZTF23aabvxbj` | PSN | `104.98331, +49.36319` | `2023-02-05 06:08:53` | `g=19.325` | 4 / 3 nt / 14.1 d | `#305493` |
| [AT 2023aekb](https://www.wis-tns.org/object/2023aekb) | `ZTF23aadcbeh` | PSN | `291.83548, +65.25929` | `2023-03-13 10:53:38` | `g=19.390` | 8 / 6 nt / 63.0 d | `#305493` |
| [AT 2023aekj](https://www.wis-tns.org/object/2023aekj) | `ZTF23aabvktc` | PSN | `51.93159, +20.53107` | `2023-02-05 04:14:40` | `r=19.397` | 4 / 4 nt / 14.0 d | `#305493` |
| [AT 2023aekp](https://www.wis-tns.org/object/2023aekp) | `ZTF23aadrmsa` | PSN | `321.42350, +25.70881` | `2023-03-18 12:48:19` | `r=19.459` | 8 / 3 nt / 15.0 d | `#305493` |
| [AT 2023aekm](https://www.wis-tns.org/object/2023aekm) | `ZTF23aacdmyh` | PSN | `219.44467, +46.43634` | `2023-02-09 12:26:38` | `r=19.676` | 5 / 3 nt / 11.9 d | `#305493` |
| [AT 2023aekr](https://www.wis-tns.org/object/2023aekr) | `ZTF23absfojt` | PSN | `27.12395, +14.03877` | `2023-12-09 04:36:39` | `g=19.801` | 4 / 4 nt / 9.1 d | `#305493` |
| [AT 2023aekf](https://www.wis-tns.org/object/2023aekf) | `ZTF23aaiecco` | PSN | `161.57682, +31.51984` | `2023-04-28 05:38:15` | `g=19.803` | 5 / 5 nt / 24.0 d | `#305493` |
| [AT 2023aejx](https://www.wis-tns.org/object/2023aejx) | `ZTF23aandrhi` | PSN | `200.66522, +17.52576` | `2023-06-08 05:36:29` | `g=19.809` | 9 / 8 nt / 18.0 d | `#305493` |
| [AT 2023aekd](https://www.wis-tns.org/object/2023aekd) | `ZTF23aaeqixe` | PSN | `217.28915, +9.24466` | `2023-04-10 06:58:53` | `r=19.820` | 6 / 5 nt / 10.1 d | `#305493` |
| [AT 2023aekh](https://www.wis-tns.org/object/2023aekh) | `ZTF23aagetvy` | PSN | `283.66693, +66.05309` | `2023-04-23 10:16:26` | `r=19.820` | 4 / 4 nt / 32.0 d | `#305493` |
| [AT 2023aejn](https://www.wis-tns.org/object/2023aejn) | `ZTF23aascunm` | PSN | `356.83771, +3.98465` | `2023-07-15 09:55:38` | `g=19.827` | 7 / 5 nt / 12.0 d | `#305407` |
| [AT 2023aejq](https://www.wis-tns.org/object/2023aejq) | `ZTF23abkhhlo` | PSN | `71.26939, -24.87459` | `2023-10-15 11:33:35` | `r=19.831` | 5 / 4 nt / 6.0 d | `#305407` |
| [AT 2023aemj](https://www.wis-tns.org/object/2023aemj) | `ZTF23abnidxo` | Other | `142.11273, +58.21974` | `2023-10-25 10:56:29` | `r=19.833` | 5 / 2 nt / 12.1 d | `#305571` |
| [AT 2023aejm](https://www.wis-tns.org/object/2023aejm) | `ZTF23aaqoyxp` | PSN | `318.18973, +23.73111` | `2023-07-08 07:58:03` | `g=19.864` | 8 / 5 nt / 11.0 d | `#305407` |

*All 72 objects with exact ICRS coordinates, photometry, and TNS bulk IDs are listed in `findings/code/ztf-2023-deep-archival-supernovae/catalog.csv`.*


## Reproducibility

The complete 72-object catalog (IAU TNS name, internal survey ID, ICRS coordinates, PSN/Other class, discovery UTC, discovery and peak AB magnitudes, detection counts, night counts, baseline span in days, and WIS-TNS bulk report ID) is archived in `findings/code/ztf-2023-deep-archival-supernovae/catalog.csv`. Every object is publicly registered on the [Transient Name Server](https://www.wis-tns.org/) (`https://www.wis-tns.org/object/<suffix>`).
