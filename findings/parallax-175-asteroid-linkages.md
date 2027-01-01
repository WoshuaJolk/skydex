---
id: parallax-175-asteroid-linkages
name: 332 isolated tracks linked to 175 known asteroids
batch_count: 175
short_description: An observation-by-observation check of 1,107 positions from 26 observatory codes.
claim: All 1,107 positions in this selected sample now match the asteroid designations we proposed to the Minor Planet Center.
claim_type: linkage and confirmation
kind: Asteroid identifications
uat: [Asteroids, Astrometry, Orbit determination]
moving: true
contact: "astro@kutschenator.de"
discoverer: "Conrad Kutsch (@kutschenator)"
discovered_date: '2026-12-20'
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/parallax-175-asteroid-linkages/distribution.csv", "x": "tracklets", "y": ["asteroids"]}
    mode: "scatter"
    x_label: "Tracklets per designation"
    y_label: "Number of designations"
    series:
      - label: "Designations"
        style: points
        points:
          [[1, 51], [2, 105], [3, 10], [4, 4], [5, 5]]
reproduce:
  command: uv run --no-project findings/code/parallax-175-asteroid-linkages/count.py
  files:
    - path: findings/code/parallax-175-asteroid-linkages/distribution.csv
      label: The numbers in the chart
    - path: findings/code/parallax-175-asteroid-linkages/catalog.csv
      label: Tracklets, proposed designations and line ranges in the observation file
    - path: findings/code/parallax-175-asteroid-linkages/positions.mpc
      label: Original MPC 80-column observations
    - path: findings/code/parallax-175-asteroid-linkages/count.py
      label: Check the catalog against the positions and count tracklets
  data_inputs: Minor Planet Center Isolated Tracklet File and MPC observation assignments
credit:
  observed_by: Survey teams at the 26 station codes listed in the catalog
  measured_by: Original contributors of the MPC observations
  found_by: Conrad Kutsch (linkages)
data:
  survey: Minor Planet Center Isolated Tracklet File
  release: November and December 2026
  usage_rules: Public MPC astrometry with original observatory codes
known_check:
  date: '2027-01-01'
  sources: [MPC WAMO]
  result: Every position in this sample was assigned to the proposed object.
reported_to: "Minor Planet Center, 177 submissions from 25 November to 20 December 2026. UTC receipt times in catalog.csv."
---

## Plain-language summary
A moving dot recorded several times in one night leaves a short track called a tracklet. We matched 332 such tracks to known asteroids and checked where the Minor Planet Center (MPC) assigned each measurement.

## Introduction
Our question was whether short tracks in the MPC Isolated Tracklet File could be linked to catalogued objects. The earliest observation in this sample dates to 20 September 1998 and the latest to 12 December 2026.

## Methods
We compared the positions and motion of isolated tracks with predictions from asteroid orbits. We submitted the proposed identifications to the MPC. We selected the 177 reports for which the MPC observation lookup showed every submitted position assigned to the proposed object by 1 January 2027 at 06:35 UTC.

We identified each tracklet by its original label, station and starting date. Two tracks of 2022 QQ128 appeared in two reports each. Counting each once leaves 332 tracks from 334 entries. The catalog lists the UTC time from each MPC receipt, including both receipts for repeated tracks. These times record submission, not the later assignment. Line numbers start at one and include both endpoints. Two tracks cross midnight and retain their measurements on both dates.

## Results
The 1,107 measurements cover 175 designations. Of these, 105 have two tracks in this sample, 51 have one and 19 have three to five. The chart counts designations by the number of distinct tracks.

For example, the four positions of TC28026 on 17 April 2013 and four on 18 April all match asteroid 774022. The station and date distinguish repeated uses of a track label.

## Discussion
This catalog describes fully assigned reports only. It cannot measure the success rate of the search or establish who first made each association. The attached script checks the observation ranges and reproduces the counts. To check the assignments independently, compare each row with the MPC observation history for its listed designation.

## Contact
For questions or independent checks, contact Conrad Kutsch at [astro@kutschenator.de](mailto:astro@kutschenator.de).
