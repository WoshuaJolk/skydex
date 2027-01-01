---
id: gaia-dr4-four-low-latitude-groups
name: "Four candidate stellar groups near the Galactic plane"
batch_count: 4
short_description: "In four patches of sky, small groups of stars move together"
claim: "Four candidate co-moving groups in Gaia DR4 have 12 to 22 stars within fixed sky and kinematic windows, against local expectations of 0.97 to 7.63. No group has two recurrent members with usable radial velocities."
claim_type: candidate
kind: star-cluster
uat: ["Star clusters", "Open star clusters", "Proper motions"]
moving: false
discoverer: "@yizhizhangxiu"
discovered_date: "2027-01-01"
viewer: data-plot
images:
  cutout: null
  survey: dss2
  fov_arcsec: 1200
  crosshair: false
coords:
  ra_deg: 226.132505
  dec_deg: -53.612022
  epoch_mjd: null
identifiers: ["G52-160-L-HA-081", "G43-019-L-HC-038", "G44-157-DA-079", "G43-170-B-DB-059"]
summary_rows:
  - label: Candidate lists
    value: "89 stars"
    dim: "68 recurrent"
  - label: Lead field
    value: "G52-160-L-HA-081"
    dim: "26 of 31 recurrent"
  - label: Lead aperture
    value: "16 stars"
    dim: "3.67 expected"
  - label: Lead parallax
    value: "0.353 mas"
    dim: "0.056 mas scatter"
viewer_data:
  plot:
    made_from: {"file": "findings/code/gaia-dr4-four-low-latitude-groups/sequence.csv", "x": "bp_rp", "y": ["phot_g_mean_mag"], "by": "sample_name"}
    mode: "scatter"
    x_label: "BP - RP (mag)"
    y_label: "G (mag)"
    invert_y: true
    series:
      - label: "Candidate"
        style: points
        points:
          [[1.9217, 15.297], [1.4892, 18.31], [1.5567, 17.453], [1.407, 15.821], [1.5242, 17.42], [1.7131, 18.521], [1.418, 16.61], [1.6281, 17.564],
           [1.4703, 17.081], [1.4968, 17.779], [1.4912, 16.47], [1.4163, 17.351], [1.4804, 17.548], [1.4725, 17.585], [1.3445, 15.716], [1.781, 17.179],
           [1.3763, 17.229], [1.9785, 17.29], [1.4828, 17.777], [1.5341, 17.454], [1.4559, 17.384], [1.5009, 18.413], [1.5113, 16.864], [1.4228, 16.734],
           [1.5464, 18.364], [1.6072, 18.364], [1.4294, 17.619], [1.4966, 17.503], [1.5092, 17.811], [1.5165, 16.855], [1.8977, 16.659]]
      - label: "Field"
        style: points
        points:
          [[1.6175, 17.851], [1.7067, 17.704], [1.8613, 17.703], [1.268, 15.16], [1.6547, 18.232], [1.5109, 17.742], [1.5273, 16.981], [1.8966, 16.901],
           [1.8336, 17.527], [2.0222, 17.632], [1.5813, 15.808], [1.7774, 17.856], [1.4092, 16.186], [1.7749, 17.243], [1.6584, 16.332], [1.7198, 18.264],
           [1.6856, 17.7], [1.538, 18.535], [1.7181, 17.517], [1.5535, 17.746], [1.8885, 18.009], [1.471, 17.688], [1.6832, 18.554], [1.5034, 16.955],
           [1.6096, 17.845], [1.6594, 18.11], [2.0318, 18.112], [1.6038, 17.966], [1.9077, 17.444], [1.8644, 15.088], [1.712, 16.91], [1.3928, 16.703],
           [1.5253, 16.617], [1.5177, 17.72], [2.122, 18.169], [1.5618, 17.487], [1.7173, 18.407], [1.2299, 18.183], [1.5691, 17.19], [1.9325, 18.737],
           [1.8115, 13.426], [1.6539, 18.14], [1.4744, 17.187], [1.5341, 16.859], [1.8112, 18.608], [1.8745, 18.286], [1.9149, 13.075], [1.8804, 18.696],
           [2.0799, 14.182], [1.826, 18.101], [1.7414, 18.265], [1.6592, 17.968], [1.5518, 16.793], [1.5897, 17.948], [1.598, 18.614], [2.0439, 17.219],
           [1.8221, 18.216], [1.6021, 17.737], [1.6088, 18.198], [1.5315, 17.082], [2.018, 14.328], [1.7316, 17.046], [1.7117, 17.749], [1.5743, 17.814],
           [1.3978, 16.853], [1.7673, 18.61], [1.2986, 16.465], [2.0035, 12.777], [1.5851, 18.523], [1.6869, 17.712], [1.5176, 17.884], [1.6506, 17.113],
           [1.6733, 18.968], [1.5168, 18.127], [1.502, 17.594], [1.9118, 17.672], [1.5648, 17.641], [1.5916, 18.229], [1.8148, 15.96], [1.946, 17.66],
           [1.9669, 16.948], [1.5777, 17.786], [1.7569, 18.012], [1.3984, 16.777], [1.3403, 16.976], [1.292, 15.576], [1.5267, 17.524], [1.4016, 16.931],
           [1.5507, 17.82], [2.2292, 16.386], [1.6759, 18.004], [1.4168, 16.689], [1.8264, 17.777], [1.3884, 17.23], [1.6779, 18.668], [1.7156, 18.482],
           [1.4654, 16.913], [1.1814, 16.254], [1.7708, 16.568], [1.5707, 18.088], [1.9263, 17.686], [1.2802, 16.694], [1.5249, 18.278], [1.569, 18.253],
           [1.5319, 16.793], [1.3991, 16.925], [1.524, 18.457], [1.7852, 18.432], [1.4688, 18.095], [1.4106, 18.418]]
reproduce:
  command: "python3 findings/code/gaia-dr4-four-low-latitude-groups/verify.py"
  files:
    - path: findings/code/gaia-dr4-four-low-latitude-groups/catalog.csv
      label: "Four centres, astrometry, velocity coverage and counts"
    - path: findings/code/gaia-dr4-four-low-latitude-groups/members.csv
      label: "Selected sources, recurrence flags and radial velocity data"
    - path: findings/code/gaia-dr4-four-low-latitude-groups/controls.csv
      label: "Four central and 32 comparison apertures"
    - path: findings/code/gaia-dr4-four-low-latitude-groups/sequence.csv
      label: "Colour and magnitude for the lead group and its comparison stars"
    - path: findings/code/gaia-dr4-four-low-latitude-groups/verify.py
      label: "Recompute astrometry, velocity eligibility and eight-control contrasts"
    - path: findings/code/gaia-dr4-four-low-latitude-groups/audit.py
      label: "Run displaced-position, displaced-motion and shuffle controls"
    - path: findings/code/gaia-dr4-four-low-latitude-groups/targets.csv
      label: "Audit parameters for four candidates and two known groups"
    - path: findings/code/gaia-dr4-four-low-latitude-groups/results.csv
      label: "All ranks, including the wide and narrow tests"
    - path: findings/code/gaia-dr4-four-low-latitude-groups/README.md
      label: "Reproduction steps, catalogue checks and limitations"
  data_inputs: "Public Gaia DR4 gaiadr4.gaia_source. Run audit.py --queries for six ADQL field queries. The default check uses only the supplied tables."
credit:
  observed_by: "ESA Gaia mission"
  measured_by: "Gaia Data Processing and Analysis Consortium (DPAC)"
  found_by: "@yizhizhangxiu with OpenAI Codex assistance for search, analysis, checks and writing"
data:
  survey: "Gaia"
  release: "DR4"
  usage_rules: "Public catalogue via China-VO NADC and ESA Gaia Archive. Gaia acknowledgement and references in README.md."
known_check:
  date: "2027-01-01"
  sources:
    - "CCATS I v26.1, Hunt et al. (10.5281/zenodo.25562149)"
    - "AstroLink II (10.5281/zenodo.24863117), Sharma and Ramakrishnan lists"
    - "UCC, Hunt & Reffert, Theia (J/AJ/160/279), SIMBAD via IDIA"
    - "Skydex, arXiv, OpenAlex and Zenodo"
  result: "No shared DR4 source with CCATS or the checked DR4 group lists. No match within 3 arcsec among 370 members of six nearby Theia groups. Projected overlaps and incomplete coverage remain. See README.md."
reported_to: "not yet"
---

## Plain-language summary

We found stars moving together in four crowded patches of the Milky Way. They may have formed together, but we still need measurements of their motion toward or away from us to tell whether they belong together.

## Introduction

In the Galactic disc, stars at different distances can overlap in projection. We looked for small groups whose parallaxes, motions and colours distinguish them from nearby stars.

## Methods

We used DBSCAN and HDBSCAN on sky position, parallax and proper motion in Gaia DR4, then reviewed 322 detections for repeatability, colour–magnitude structure and catalogue overlap. For each of four shortlisted candidates, we compared the fraction of stars within 0.085 mas of its median parallax and 0.25 mas/yr of its motion with eight equal apertures nearby. We also tested displaced positions, offset motions and shuffles within magnitude bins, using 4,096 trials per test and two previously catalogued groups as positive controls.

## Results

Of 89 selected stars, 68 recur across three clustering settings, and none shares a Gaia DR4 identifier with a [CCATS I](https://doi.org/10.5281/zenodo.25562149) member. The image and colour–magnitude diagram show group A, whose recurrent stars have a median parallax of 0.353 mas and a robust scatter of 0.056 mas. Each central fraction exceeds all eight controls, including when we widen both kinematic limits.

| Candidate | Recurrent / listed | Radius (arcmin) | In window | Expected |
|---|---:|---:|---:|---:|
| A · G52-160-L-HA-081 | 26/31 | 7.29 | 16 | 3.67 |
| B · G43-019-L-HC-038 | 22/30 | 9.89 | 22 | 7.63 |
| C · G44-157-DA-079 | 12/15 | 4.80 | 14 | 3.69 |
| D · G43-170-B-DB-059 | 8/13 | 4.80 | 12 | 0.97 |

## Discussion

A projects onto the outskirts of NGC 5822, but their parallaxes differ by 0.832 mas, while D has the largest contrast and the weakest agreement between algorithms. These post-selection tests cannot estimate the survey-wide false-positive rate, and the signal largely disappears when we remove the original lists. Only five velocities pass our quality cuts, at most one recurrent star per group, so repeated spectroscopy of several recurrent stars in each group is the decisive next test.
