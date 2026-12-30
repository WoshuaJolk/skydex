---
id: wallaby-5044-independent-checks
name: A repeat-entry test misses the spiral galaxy NGC 5085 in WALLABY hydrogen data
short_description: Parkes and 6dF spectra match 16 of the 68 hydrogen sources that fail this test.
claim: Across the NGC 5044 field, all 630 TR2 entries match TR3 in 40 of 43 catalog fields. Of 68 TR1 sources without a TR3 match at 30 arcsec and 50 km/s, two match Parkes hydrogen lines and 14 others coincide with 6dF optical redshifts.
claim_type: catalog audit
kind: catalog audit
uat:
- H I line emission
- Radio source catalogs
- Radio astrometry
moving: false
hunt: hi-dark-galaxies
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-29'
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/wallaby-5044-independent-checks/visible.webp
      label: NGC 5085 in visible light • DECam Legacy Surveys DR10 g, r, i
      crosshair: false
    - src: findings/assets/wallaby-5044-independent-checks/uv.webp
      label: Ultraviolet light along the spiral arms • GALEX NUV and FUV, smoothed
      crosshair: false
    - src: findings/assets/wallaby-5044-independent-checks/ir.webp
      label: Infrared light from the same field • unWISE W1 and W2
      crosshair: false
  crosshair: false
  fov_arcsec: 270
coords:
  ra_deg: 200.0786909560408
  dec_deg: -24.43633235591475
identifiers:
- NGC 5085
- WALLABY J132018-242610
- HIPASS J1320-24
summary_rows:
- label: NGC 5044 field
  value: 353 TR1 sources, 630 TR2 entries and 1,326 TR3 entries
- label: Unmatched TR1 sources
  value: 68 within the stated matching limits
- label: Independent associations
  value: 2 Parkes radio lines and 14 other 6dF redshifts
- label: Parkes spectra
  value: 36 target positions and 72 sky controls
reproduce:
  command: python3 findings/code/wallaby-5044-independent-checks/replay.py
  data_inputs: Included derived tables. For the full public-data reconstruction see README.md.
  files:
  - path: findings/code/wallaby-5044-independent-checks/ngc5085.csv
    label: The numbers in the chart
  - path: findings/code/wallaby-5044-independent-checks/README.md
    label: Methods, controls, archives and credits
  - path: findings/code/wallaby-5044-independent-checks/replay.py
    label: Offline geometry, line sums and verification
  - path: findings/code/wallaby-5044-independent-checks/rebuild.py
    label: Fetch the catalogs and 108 Parkes spectra, then rebuild the tables
  - path: findings/code/wallaby-5044-independent-checks/catalog.py
    label: Release comparisons and displaced sky searches
  - path: findings/code/wallaby-5044-independent-checks/radio.py
    label: Independent spectral extraction with velocity controls
  - path: findings/code/wallaby-5044-independent-checks/images.py
    label: Recreate the three views of NGC 5085
  - path: findings/code/wallaby-5044-independent-checks/sources.json
    label: Public archive queries and fingerprints
  - path: findings/code/wallaby-5044-independent-checks/positions.csv
    label: TR1 and TR3 astrometry, velocities and extrema
  - path: findings/code/wallaby-5044-independent-checks/exact.csv
    label: TR2 and TR3 record comparison and product metadata
  - path: findings/code/wallaby-5044-independent-checks/external.csv
    label: Associations with HIPASS, 6dF and higher-resolution ASKAP processing
  - path: findings/code/wallaby-5044-independent-checks/controls.csv
    label: Real and shifted sky counts
  - path: findings/code/wallaby-5044-independent-checks/measurements.csv
    label: Parkes measurements, alternative widths and possible blends
  - path: findings/code/wallaby-5044-independent-checks/profiles.csv
    label: Baseline-subtracted spectra for 36 targets and 72 offset positions
credit:
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
  measured_by: Wentao Li and collaborators compared the catalogs and integrated the public Parkes spectra.
  observed_by: WALLABY with ASKAP, HIPASS with Parkes and the 6dF Galaxy Survey. Images from DECam, GALEX and WISE.
data:
  survey: WALLABY, HIPASS and 6dFGS
  release: ASKAP WALLABY pilot DR2, HIPASS public spectra and HiCAT, 6dFGS final redshifts
  usage_rules: Derived tables and credited cutouts from public data. The supplement lists archive queries and acknowledgments.
known_check:
  date: '2026-12-29'
  sources:
  - Skydex dark galaxy hunt and earlier WALLABY analyses
  - Murugeshan et al. 2024, arXiv 2409.13130
  - CSIRO ASKAP Science Data Archive
  - NASA/IPAC NED
  - Meyer et al. 2004, arXiv astro-ph/0406384
  - VizieR VII/259 and VIII/73
  result: The WALLABY team describes staged source finding and duplicate handling. The galaxies were known. We test how a requirement for repeated entries behaves. Literature coverage is incomplete. We make no priority claim.
reported_to: not yet
viewer_data:
  plot:
    made_from: {"file": "findings/code/wallaby-5044-independent-checks/ngc5085.csv", "x": "v", "line": ["flux"]}
    mode: "scatter"
    x_label: "Heliocentric velocity (km/s)"
    y_label: "Flux density (mJy/beam)"
    highlight_x: [1837.914, 2071.211]
    series:
      - label: "NGC 5085, Parkes"
        style: line
        points:
          [[1504.6, -11.5], [1518, -6.3], [1531.3, 0.1], [1544.6, 17.6], [1557.9, -5], [1571.3, -7.4], [1584.6, -1], [1597.9, 8],
           [1611.3, 3.9], [1624.6, 3.1], [1637.9, 28.8], [1651.3, 5.1], [1664.6, -0.1], [1677.9, -7.2], [1691.3, 3.4], [1704.6, -26.9],
           [1731.3, 13.2], [1744.7, -23.4], [1758, 8.6], [1771.3, 5.4], [1784.7, -21.4], [1798, 7.1], [1811.4, -12], [1824.7, -11.8],
           [1838.1, 48.8], [1851.5, 147.9], [1864.8, 274.7], [1878.2, 287], [1891.5, 245.4], [1918.2, 196.6], [1931.6, 189.1], [1945, 171.4],
           [1958.3, 168.4], [1971.7, 160.9], [1985.1, 183.3], [1998.4, 201.5], [2011.8, 202], [2025.2, 245.9], [2038.5, 277.2], [2051.9, 210],
           [2065.3, 119.7], [2078.7, 57], [2092, 5.3], [2105.4, -14], [2118.8, 2.8], [2132.2, -29.4], [2145.5, -8.3], [2158.9, -7.1],
           [2172.3, 4.8], [2185.7, 2.8], [2199.1, -13], [2212.5, -15.3], [2225.8, -3.1], [2239.2, -2.1], [2252.6, -5.9], [2266, 0.2],
           [2279.4, 3.3], [2292.8, 17.5], [2306.2, 5.3], [2319.6, -10], [2333, -12.1], [2359.8, -7.1], [2373.2, 1.6], [2386.6, -2.4],
           [2400, 10.1]]
---

## Plain-language summary

The spiral galaxy NGC 5085 appears in one list of hydrogen sources and has no close match in a later list from the same survey. The Parkes telescope clearly sees its hydrogen line. Counting how often a source appears can mislead searches for gas clouds without visible stars.

## Introduction

An [earlier search for dark galaxies](https://skydex.org/wallaby-dr2-lsdr10-south-hi-udgs-and-dark-audit) reported that six candidates appeared only in the first team release of the NGC 5044 field. The [WALLABY survey team](https://arxiv.org/abs/2409.13130) describes a staged search of overlapping regions. We tested what the three lists (TR1, TR2 and TR3) can establish about independent detections.

## Methods

We compared all entries for this field in the [30 arcsec ASKAP catalog](https://doi.org/10.25919/qw7w-tn96). For the 68 TR1 sources without a TR3 entry within 30 arcsec and 50 km/s, we searched [HIPASS](https://arxiv.org/abs/astro-ph/0406384) within 6 arcmin and 100 km/s and reliable [6dF optical spectra](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=VII/259) within 30 arcsec and 150 km/s. We repeated both tests at 24 sky offsets and measured [Parkes spectra](https://www.atnf.csiro.au/research/multibeam/release/) at the 36 targets between 1,000 and 12,000 km/s, with controls 45 arcmin north and south.

## Results

All 630 TR2 rows agree with TR3 in 40 of 43 fields, including flux, position and noise. Only the row number, release label and sometimes the kinematic model flag differ. Among 285 TR1 matches, 243 share the exact peak flux with TR3, compared with two of 467,793 other pairs.

Two unmatched sources coincide with Parkes lines and 14 others with 6dF redshifts. Across the 24 offset lists we found one Parkes match and zero 6dF matches. Relaxing the TR3 search to 90 arcsec and 2 MHz leaves 13 of 65 unmatched sources with external associations.

For NGC 5085, the Parkes catalog velocity differs by 1.7 km/s from ASKAP. The shaded band marks the ASKAP width at 20% of peak. The Parkes signal integrates to 47.5 Jy km/s there, with a scatter of 1.3 Jy km/s in nearby velocity windows.

## Discussion

These associations show why a missing entry alone cannot rule out real gas. Optical redshifts cannot prove gas ownership, and the Parkes beam also covers a neighbor near the second radio match, UGCA 352. Parkes lacks the sensitivity to resolve the status of dark candidates J134401−240935 and [J132506−212109](https://skydex.org/wallaby-four-isolated-hi-dark-halos). Both need deeper independent radio maps.
