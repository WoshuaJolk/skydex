---
id: palomar-2-radial-velocity
name: "Palomar 2's Listed Velocity Appears to Lack the Correction for the Earth's Motion"
short_description: "A star cluster's listed speed is 24 km/s off; raw Keck frames and Gaia agree"
claim: "The Baumgardt globular cluster table lists a radial velocity of -135.97 +/- 1.55 km/s for Palomar 2. Raw Keck/DEIMOS frames of 2008-08-03 give -137.5 km/s as observed from the telescope (14 stars) and -112.7 km/s after the +24.85 km/s correction to the Sun's frame. Geha et al. (2026) publish -111.7 +/- 1.3 km/s, and nine Gaia DR4 stars give -108.6 +/- 2.9 km/s. The listed value therefore appears to lack the correction."
claim_type: audit
kind: literature-correction
uat:
  - "Globular star clusters"
  - "Radial velocity"
moving: false
coords:
  ra_deg: 71.52462
  dec_deg: 31.38150
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "Palomar 2"
  - "Pal 2"
summary_rows:
  - label: "Listed velocity"
    value: "-135.97 +/- 1.55 km/s"
    dim: "Baumgardt table; 16 stars"
  - label: "Raw frames, corrected"
    value: "-112.7 km/s"
    dim: "14 stars, scatter 7 km/s"
  - label: "Gaia DR4, nine stars"
    value: "-108.6 +/- 2.9 km/s"
    dim: "a separate instrument"
  - label: "Motion toward or away from the Galaxy's centre"
    value: "-83 instead of -107 km/s"
    dim: "negative is inward"
reproduce:
  command: "python3 findings/code/palomar-2-radial-velocity/check.py"
  files:
    - path: findings/code/palomar-2-radial-velocity/chart.csv
      label: The numbers in the chart
    - path: findings/code/palomar-2-radial-velocity/check.py
      label: "Recomputes the numbers and orbits from the tables (Python with numpy, a few seconds)"
    - path: findings/code/palomar-2-radial-velocity/measure.py
      label: "Downloads the raw frames and measures the velocities (numpy, scipy, astropy)"
    - path: findings/code/palomar-2-radial-velocity/slits_pal2.csv
      label: "Velocity of every slit on the Palomar 2 mask"
    - path: findings/code/palomar-2-radial-velocity/slits_m2.csv
      label: "Control: the same code on the cluster M2"
    - path: findings/code/palomar-2-radial-velocity/gaia_dr4.csv
      label: "Gaia DR4 stars with a radial velocity within 5 arcmin"
    - path: findings/code/palomar-2-radial-velocity/listed_stars.csv
      label: "The same stars: velocities in the table's star list and ours"
    - path: findings/code/palomar-2-radial-velocity/other_nights.csv
      label: "Control: the star lists of the other clusters, night by night"
    - path: findings/code/palomar-2-radial-velocity/gaia_controls.csv
      label: "Control: Gaia DR4 in six clusters of known velocity"
    - path: findings/code/palomar-2-radial-velocity/other_clusters.csv
      label: "Control: 32 clusters, table against Geha et al."
  data_inputs: "Raw Keck/DEIMOS frames from the Keck Observatory Archive (programs U007D and C171D); they are not attached."
credit:
  observed_by: "Keck II/DEIMOS; ESA Gaia"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "The correct velocity was published by Geha et al. (2026, ApJ 999, 140), who do not discuss the older value. The listed value is from H. Baumgardt and co-workers. Comparison and cause by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Keck Observatory Archive; Gaia DR4"
  release: "Gaia DR4 source table; Baumgardt table read on 2027-01-01"
  usage_rules: "Public Keck archive data. Public Gaia data, ESA/Gaia/DPAC."
known_check:
  date: "2027-01-01"
  sources:
    - "Full text of Geha et al. (2026), Papers I and II (arXiv:2602.10200, 2602.10202)"
    - "Full text of Baumgardt & Hilker (2018) and Baumgardt et al. (2019); the Baumgardt table and its star lists"
    - "arXiv and Zenodo by name; SIMBAD paper list since 2018, by title"
    - "Skydex list of findings"
  result: "We found no paper that points out the difference. Geha et al. publish the velocity of -111.7 km/s without comparing it with -135.97. NASA ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/palomar-2-radial-velocity/chart.csv", "x": "star", "y": ["deimos", "gaia"], "line": ["listed", "corrected"]}
    mode: "scatter"
    x_label: "Star"
    y_label: "Keck frames, corrected (km/s)"
    series:
      - label: "Keck frames, corrected (km/s)"
        style: points
        points:
          [[1, -130.2], [2, -121.2], [3, -120.2], [4, -118.2], [5, -117.2], [6, -116.2], [7, -114.2], [8, -111.2],
           [9, -111.2], [10, -110.2], [11, -109.2], [12, -109.2], [13, -106.2], [14, -103.2]]
      - label: "Gaia DR4 (km/s)"
        style: points
        points:
          [[15, -120.6], [16, -119], [17, -115.7], [18, -114.5], [19, -113.3], [20, -104.6], [21, -101.9], [22, -87.8],
           [23, -82.7]]
      - label: "Listed value"
        style: line
        points:
          [[1, -135.97], [23, -135.97]]
      - label: "Geha et al. 2026"
        style: line
        points:
          [[1, -111.7], [23, -111.7]]
---

## Plain-language summary
Palomar 2 is a dim globular cluster behind a lot of dust. A widely used table says it approaches us at 136 km/s. Telescope measurements still contain the Earth's own motion, which must be removed. For this cluster that appears not to have happened: the speed is about 112 km/s.

## Methods
The archive holds one DEIMOS star mask on Palomar 2, observed on 2008-08-03. Baumgardt & Hilker (2018) used archival DEIMOS spectra and give -134.9 +/- 1.2 km/s from 16 stars; the later table gives -135.97. The star list beside the table dates all its Keck stars to MJD 54681.62, the night of this mask. The paper names program U039D, which has no Palomar 2 mask in the archive; the mask belongs to U007D. The paper states that a heliocentric correction was applied.

We reduced the three frames ourselves. Night-sky lines give the wavelengths, and the calcium triplet gives each star's velocity. We computed the correction with astropy.

## Results
Fourteen stars form one group at a median of -137.5 km/s as observed, and -112.7 km/s corrected (scatter 7.0). Nine Gaia DR4 stars moving with the cluster give -108.6 +/- 2.9 km/s. They fit -111.7 (chi-square 18) and not -135.97 (104), so they decide between the two values without any Keck data.

Eleven of our stars are in the table's list. Listed minus ours, as observed, has a median of +4.7 km/s; a corrected list would give about +25. We had asked beforehand for a difference within 4 km/s of zero, so that line narrowly failed. We do not know where the 5 km/s comes from. One further slit disagrees (-17 against -147) and is left out.

## Other causes
Field stars in the sample would not move each star by the same amount. Another night is excluded by the dates in the list. Stars placed off-centre in their slits would shift our velocities too, and ours agree with Gaia after the correction.

## Controls
The same code on M2 gives -5.2 km/s after a +28.34 km/s correction; the table has -3.78. Gaia DR4 stars of similar signal in six clusters come within 6 km/s of the table in five, and 6.7 in the sixth.

The table holds up well elsewhere. Of 32 clusters with a Geha velocity, 31 agree within 6 km/s; Palomar 2 differs by 24.3. In the star lists of 137 other clusters, no night with five or more members is off by more than 13 km/s. A cluster observed on one night only could hide such a shift; Palomar 2 is one of those.

## Effect
In a copy of the MWPotential2014 model of the Galaxy (Bovy 2015), the inward speed drops from -107 +/- 2 to -83 +/- 2 km/s. The farthest distance from the centre goes from 40.7 to 38.7 kpc, within its uncertainty of about 3 kpc.

## Limits
The value -111.7 is Geha's; what we add is the comparison and the likely cause. We have not seen the reduction behind the table, so the cause is inferred from the numbers. Our reduction is simple (no flat field). Gaia's velocities are less certain for faint stars in crowded fields.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
