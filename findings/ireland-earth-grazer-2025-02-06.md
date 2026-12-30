---
id: ireland-earth-grazer-2025-02-06
name: The Ireland meteor of 6 February 2025
short_description: A pebble skimmed Earth’s atmosphere. If it survived, it had enough speed to escape the Solar System.
discoverer: Naelis (@NaelisSegal)
status: candidate
viewer: figure
reported_to: not yet
claim_type: follow-up
claim: Two GMN solutions for the same atmospheric grazer give an unbound outgoing heliocentric orbit if the body survived with little deceleration. Its incoming energy is uncertain.
kind: meteor
uat:
- Meteors
- Celestial mechanics
identifiers:
- 20250206191023_IX1vn
- 20250206191021_suZ6K
discovered_date: '2026-12-27'
moving: true
summary_rows:
- label: Lowest point
  value: 114.5 km
- label: Observed climb
  value: 1.5 km
credit:
  observed_by: Global Meteor Network observers
  measured_by: Claude (Anthropic), directed by Naelis
  found_by: Claude (Anthropic), directed by Naelis
data:
  survey: Global Meteor Network
  release: February 2025 monthly trajectories
known_check:
  date: '2026-12-29'
  sources:
  - Skydex
  - arXiv
  - DataCite
  - GitHub
  - Global Meteor Network
  result: The two trajectories are public. No matching escape calculation located. WGN coverage incomplete.
images:
  figure: findings/assets/ireland-earth-grazer-2025-02-06/figure.webp
  figure_caption: Both 95% ranges span the escape boundary before the encounter. After the encounter, both 95% ranges lie entirely on the escape side. The calculation assumes survival and neglects atmospheric drag.
reproduce:
  command: python3 findings/code/ireland-earth-grazer-2025-02-06/check.py
  files:
  - path: findings/code/ireland-earth-grazer-2025-02-06/check.py
    label: Check the derived measurements
  - path: findings/code/ireland-earth-grazer-2025-02-06/measurements.csv
    label: Measurements used in this note
  data_inputs: GMN February 2025 trajectory summary (https://globalmeteornetwork.org/data/traj_summary_data/monthly/traj_summary_monthly_202502.txt), the two IDs in measurements.csv. Orbital values and 95% bounds in inverse au.
---

## Plain-language summary

At 19:10 UTC, cameras in Ireland and Britain saw a meteor skim the air off the south coast of Ireland. It was brightest at the bottom of its path, 114.5 km up. By the time it faded from view, it had climbed another 1.5 km.

If the pebble was bound to the Sun and survived the encounter, the cameras may have caught the moment Earth sent it on a one-way trip into interstellar space.

## Introduction

A rock passing Earth can pick up speed relative to the Sun, just as a spacecraft does on a gravity assist. This meteor gives us a chance to ask whether that push was enough to send a small rock away for good.

## Methods

We searched 3.85 million entries in the Global Meteor Network tables for paths that dipped and rose again. Two groups of cameras recorded this event. We used each group’s speed and direction separately to calculate the orbit before and after the encounter, then repeated the calculation while varying the measurements within their estimated errors.

## Results

Four cameras tracked the meteor for 384 km at 53.9 km/s. Eight others gave 54.2 km/s. Both calculations put the outgoing orbit on the escape side of the line. To keep the rock bound to the Sun, both speeds would have to be too high by about 1.4 km/s or more, or the air would have to slow it much more than we estimated.

## Discussion

Did Earth tip it over the line? The incoming orbit is close enough to the boundary that the rock could already have been escaping. We also don’t know how much of it survived.

The eight-camera record lists 10.87 seconds for a path that takes about 6.5 seconds at the reported speed. We used the path and speed, so this second estimate falls outside our usual duration cut. The most useful check would be to measure any slowdown directly from the original videos.
