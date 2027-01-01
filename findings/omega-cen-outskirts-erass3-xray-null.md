---
id: omega-cen-outskirts-erass3-xray-null
name: "X-ray sources in the outskirts of Omega Centauri"
short_description: "No excess of X-ray sources among omega Cen's outer stars in the eROSITA all-sky survey"
claim: "The eRASS:3 catalogue shows no excess of X-ray counterparts among Gaia proper-motion members of omega Centauri 10 to 48 arcmin from its centre: 264 pairs, against 273.3 +/- 12.4 when the catalogue is rotated about the cluster and 266.8 +/- 4.6 when member labels are shuffled. The 3 sigma sensitivity is about 5.9e31 erg/s (0.2-2.3 keV, 5.49 kpc)."
claim_type: null-result
kind: xray-counterpart-search
uat:
  - "X-ray surveys"
  - "Globular star clusters"
  - "X-ray point sources"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-18"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 1800
  survey: auto
coords:
  ra_deg: 201.697
  dec_deg: -47.479472
identifiers:
  - "NGC 5139"
  - "eRASS:3 main catalogue (SRG/eROSITA DR2)"
  - "Research note, doi:10.5281/zenodo.25872544"
summary_rows:
  - label: Pairs found
    value: "264"
    dim: "10 to 48 arcmin"
  - label: Expected, rotation
    value: "273.3 +/- 12.4"
    dim: "21 angles"
  - label: Expected, shuffle
    value: "266.8 +/- 4.6"
    dim: "21 realisations"
  - label: Sensitivity
    value: "about 5.9e31 erg/s"
    dim: "3 sigma, 0.2-2.3 keV, 5.49 kpc"
viewer_data:
  plot:
    mode: scatter
    x_label: "Middle of annulus (arcmin from centre)"
    y_label: "X-ray and member pairs"
    series:
      - label: "observed"
        color: "#2563eb"
        style: points
        points: [[5.0, 165.0], [15.0, 212.0], [27.5, 48.0], [41.5, 4.0], [69.0, 5.0]]
      - label: "rotated catalogue, mean and standard deviation"
        color: "#ea580c"
        style: points
        points: [[5.8, 186.05, 12.1], [15.8, 206.52, 13.12], [28.3, 59.76, 6.93], [42.3, 7.05, 2.03], [69.8, 7.71, 2.6]]
      - label: "shuffled members, mean and standard deviation"
        color: "#00856b"
        style: points
        points: [[6.6, 168.19, 5.47], [16.6, 208.52, 3.05], [29.1, 51.9, 1.87], [43.1, 5.9, 2.02], [70.6, 6.14, 2.03]]
reproduce:
  command: "python3 -c \"import csv; r=list(csv.DictReader(open('findings/code/omega-cen-outskirts-erass3-xray-null/pair_counts.csv'))); [print(x['annulus_arcmin'], x['observed_pairs'], round((float(x['observed_pairs'])-float(x['rotation_mean']))/float(x['rotation_sd']),2)) for x in r]\""
  files:
    - path: findings/code/omega-cen-outskirts-erass3-xray-null/pair_counts.csv
      label: "Observed and control pair counts with luminosity limits, by annulus"
    - path: findings/code/omega-cen-outskirts-erass3-xray-null/check_sensitivity.py
      label: "The sensitivity in each annulus (Python alone)"
    - path: findings/code/omega-cen-outskirts-erass3-xray-null/xray_sources.csv
      label: "Distance from the centre, flux, counts and exposure of the 761 eRASS:3 sources"
  repo: "https://github.com/PostOakLabs/OCS"
  data_inputs: "eRASS:3 main catalogue (SRG/eROSITA DR2, 2026-07-31), 1.5 degree cone; Gaia DR3 gaia_source."
credit:
  observed_by: "SRG/eROSITA; ESA Gaia"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "eRASS:3 and Gaia DR3"
  release: "SRG/eROSITA DR2 (public 2026-07-31)"
  usage_rules: "Public archive data; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (dexes-org/skydex main f9f2e39c, all entries in findings/, 2026-12-22; entries added up to fce0d87, 2026-12-24)"
    - "arXiv, OpenAlex and Zenodo title/abstract searches (2026-12-22, repeated 2026-12-24)"
    - "Henleywillis et al. 2018; Haggard et al. 2009; Gendre et al. 2003 (pointed X-ray surveys of the cluster)"
  result: "No Skydex entry or paper found that combines eROSITA with omega Centauri. The Skydex entry omega-cen-residual-xray-census-post-trapum covers a different data set (Chandra) and the inner field. An ADS full-text search was not run."
reported_to: "Zenodo doi:10.5281/zenodo.25539850 (2026-12-24), corrected in doi:10.5281/zenodo.25872544 (2027-01-01); no journal submission yet"
---

## Plain-language summary
White dwarfs and neutron stars that pull gas from a companion glow in X-rays, and some could sit in the outer parts of the globular cluster Omega Centauri. An all-sky X-ray survey finds no more X-ray sources lined up with the cluster's outer stars than chance would give.

## Introduction
Deep Chandra and XMM-Newton pointings cover the inner part of NGC 5139. The outskirts, 10 to 48 arcmin from the centre, have only shallow all-sky X-ray data.

## Methods
We paired 761 eRASS:3 sources with Gaia DR3 members (76,700 in the 10-48 arcmin zone) within three times the X-ray position error and at most 15 arcsec. Two controls give the chance count: rotating the X-ray catalogue about the cluster centre through 21 angles, and shuffling the member labels 21 times while keeping the count in each annulus.

## Results
The 10-48 arcmin zone has 264 pairs, below both control means. No annulus from 0 to 90 arcmin reaches a 2 sigma excess. The 3 sigma sensitivity is 5.7e31 to 5.9e31 erg/s across the annuli. A source of that brightness gives 10 counts in the aperture on a background of about 3, which chance does in 0.14 to 0.25 percent of cases, and the aperture holds 75 percent of its light (Merloni et al. 2024, arXiv:2401.17274). The faintest listed sources, 3.9e31 to 5.3e31 erg/s, reach down to about a third below this level because the catalogue accepts weaker detections. The survey therefore reaches only the bright tail of any faint accreting population.

## Discussion
Members were matched by position only, and most pairs are expected to be chance alignments. A narrower comparison cell in magnitude and colour gives 8 low-probability pairs against 2.6 +/- 1.3 expected, but we tried five cells after seeing the first result and do not count this as a detection. No public exposure map could be opened, so the limits come from catalogue backgrounds and exposures. The CV candidate OCS-DS-01 ranks ninth of the 264 pairs, which is not significant. Deeper pointed X-ray observations of the outskirts would test for a faint population.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
