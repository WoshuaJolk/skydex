---
id: omega-cen-hi-cloud-gass-null
name: "Hydrogen cloud near Omega Centauri"
short_description: "A hydrogen cloud near omega Cen moves 40 km/s off the cluster and is probably not part of it"
claim: "GASS 21 cm spectra show no atomic hydrogen at the velocity of omega Centauri (v_LSR = 229.5 km/s): M_HI < 9e2 Msun within 48 arcmin at 5.49 kpc, for a 20 km/s line at 3 sigma. The known HI feature 15 arcmin southeast of the cluster sits at 189.6 km/s, and the centroid velocity rises to 200.1 km/s toward a cloud 4.4 degrees away associated with the Magellanic Stream."
claim_type: null-result
kind: neutral-hydrogen-limit
uat:
  - "Interstellar atomic gas"
  - "Magellanic Stream"
  - "High-velocity clouds"
  - "Globular star clusters"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-20"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 900
  survey: auto
coords:
  ra_deg: 201.95944
  dec_deg: -47.65598
identifiers:
  - "NGC 5139"
  - "Boyer et al. 2008 HI cloud (AJ 135, 1395)"
  - "Smith et al. 1990 (ApJ 353, 168)"
  - "Research note, doi:10.5281/zenodo.25848220"
summary_rows:
  - label: HI at cluster velocity
    value: "< 9e2 Msun"
    dim: "within 48 arcmin, 3 sigma peak, 20 km/s line"
  - label: Feature velocity
    value: "189.6 km/s"
    dim: "cluster is at 229.5 km/s (LSR)"
  - label: Peak column
    value: "1.24e19 cm^-2"
    dim: "15 arcmin southeast"
  - label: Toward Stream cloud
    value: "200.1 km/s"
    dim: "4.4 degrees away"
viewer_data:
  plot:
    mode: scatter
    x_label: "Distance from cluster centre (degrees)"
    y_label: "HI centroid velocity, LSR (km/s)"
    y_ref: 229.5
    series:
      - label: "GASS centroids from the feature to the Stream cloud"
        color: "#2563eb"
        style: points
        points: [[0.25, 189.57], [1.109, 191.98], [2.219, 196.79], [3.328, 195.01], [4.438, 200.1]]
      - label: "omega Centauri, 229.5 km/s"
        color: "#ea580c"
        style: line
        points: [[0, 229.5], [4.6, 229.5]]
reproduce:
  command: "python3 -c \"import csv; r=list(csv.DictReader(open('findings/code/omega-cen-hi-cloud-gass-null/gass_positions_47.csv'))); m=max(r,key=lambda x: float(x['NHI_cm2'])); print(len(r), m['tag'], m['NHI_cm2'], m['centroid_vlsr_kms'])\""
  files:
    - path: findings/code/omega-cen-hi-cloud-gass-null/gass_positions_47.csv
      label: "GASS peak brightness, column density and centroid velocity at the 47 sampled positions"
    - path: findings/code/omega-cen-hi-cloud-gass-null/check_limit.py
      label: "The limit at the cluster velocity (Python alone)"
    - path: findings/code/omega-cen-hi-cloud-gass-null/spectrum_center.csv
      label: "GASS spectrum at the cluster centre, 95 to 335 km/s"
  repo: "https://github.com/PostOakLabs/OCS"
  data_inputs: "GASS first data release spectra (ATNF spectrum service), 47 positions."
credit:
  observed_by: "Parkes 64 m, Galactic All-Sky Survey (CSIRO/ATNF)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "GASS (McClure-Griffiths et al. 2009)"
  release: "GASS first data release (not corrected for stray radiation)"
  usage_rules: "Public archive data; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (dexes-org/skydex main f9f2e39c, all entries in findings/, 2026-12-22; entries added up to fce0d87, 2026-12-24)"
    - "arXiv, OpenAlex and Zenodo title/abstract searches (2026-12-22, repeated 2026-12-24)"
    - "Smith et al. 1990; Boyer et al. 2008; Wang et al. 2025 (oMEGACat VII)"
  result: "The HI feature is not a new detection: Smith et al. (1990) and Boyer et al. (2008) reported it and both raised the Magellanic Stream origin. New here are the GASS limit at the cluster velocity and the velocity trend toward the Stream cloud. No Skydex entry or later paper found on this gas."
reported_to: "Zenodo doi:10.5281/zenodo.25539856 (2026-12-24), corrected in doi:10.5281/zenodo.25848220 (2026-12-31); no journal submission yet"
---

## Plain-language summary
Astronomers have debated whether a hydrogen cloud seen next to the globular cluster Omega Centauri belongs to it. Survey spectra show the cloud moving 40 km/s differently from the cluster and matching gas farther along the Magellanic Stream, and they show no hydrogen at the cluster's own velocity.

## Introduction
Dying stars in a globular cluster shed gas, but very little has been found. Smith et al. (1990) and Boyer et al. (2008) reported 21 cm emission near omega Centauri and discussed both a cluster and a Magellanic Stream origin.

## Methods
We took GASS spectra (16 arcmin resolution, 1 km/s channels) at 47 positions: a 20 arcmin grid around the cluster and a path from the feature to the Stream cloud, 4.6 degrees long. Column densities assume optically thin gas over 170-215 km/s. The limit assumes a Gaussian line of 20 km/s width with a peak at three times the channel noise. The zero level and the noise come from channels with no line, at 100-160 and 260-330 km/s.

## Results
Emission is strongest 15 arcmin southeast of the centre, with a column of 1.24e19 cm^-2 and a centroid of 189.6 km/s. The band around the cluster velocity has a mean of 0.011 K, and the line-free channels have an rms of 0.051 K. This gives N_HI < 6e18 cm^-2 and M_HI < 9e2 Msun. Along the path the centroids run 189.6, 192.0, 196.8, 195.0 and 200.1 km/s.

## Discussion
The feature is most consistent with Stream-associated gas seen in projection, although the trend rests on five positions and has one small dip. The spectra are not corrected for stray radiation, typically 5-15% of the column, and the mass limit averages over the aperture without a clumping correction. A narrower planned window (170-210 km/s) gives the same picture, with a path less smooth at the third point. Deeper 21 cm mapping at arcminute resolution would test for gas at the cluster velocity.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
