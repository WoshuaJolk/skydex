---
parent: roman-xmm-lss-598-supernova-candidates
id: at-2026assw-detector-checks
title: AT 2026assw brightens in both halves of the Roman detector readout
kind: follow-up
author: Philip Youssef (@phyous)
date: '2026-12-30'
summary: Eight Roman F146 measurements support the rise at J022615.52-051455.97. Splitting the detector reads and checking a neighbor 1.5″ away helps test whether a bad read or a blend explains it.
repo: https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6
reproduce:
  files:
  - path: findings/followups/roman-xmm-lss-598-supernova-candidates/code/at-2026assw-detector-checks/f146.csv
    label: Roman F146 photometry in nJy and exposure IDs
  repo: https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6
  data_inputs: Public Roman WFI program 1400. The linked analysis includes methods, per-exposure references and checks.
viewer_data:
  plot:
    made_from: {"file": "findings/followups/roman-xmm-lss-598-supernova-candidates/code/at-2026assw-detector-checks/f146.csv", "x": "days", "y": ["psf_njy"], "err": "err_njy"}
    mode: "scatter"
    x_label: "Days since Dec 23, 2026 UTC"
    y_label: "F146 flux (nJy)"
    series:
      - label: "Point source"
        style: points
        points:
          [[0.742, 273.38, 10.84], [0.746, 272.32, 10.96], [0.762, 304.68, 11.53], [1.531, 305.32, 10.73], [1.547, 334.43, 11.63], [4.519, 428.66, 11.91], [4.523, 419.95, 11.51], [4.527, 438.24, 11.68]]
---

## Which source brightened?

Our [Roman Field Notes case W53](https://github.com/phyous/roman-1400/blob/05f6d9bc89017c728a8163102176f58492c57fb6/extension/changes/release/W53.md) is 0.04″ from J022615.52-051455.97 in Wentao Li’s catalog above. That catalog identifies it as **AT 2026assw** and already reports the rise. This AI-assisted reanalysis tests the detector behavior and nearby light using the same Roman observations.

## Eight measurements on three dates

On December 23, 24 and 27, the median F146 point-source fluxes were **273, 320 and 429 nJy**. A 0.2″ aperture gave 192, 225 and 301 nJy. The last visit was 0.488 mag brighter than the first. The parent table compares December 27 with both earlier dates combined. A ninth sample failed the fit-quality cut on December 24 and gave 303 nJy. The chart uses catalog fit uncertainties, which omit blending and detector systematics.

In the first parts of the detector ramps the median background-subtracted core rates rose from 15.67 to 16.29 to 21.06 counts per read interval. In the later parts they rose from 14.71 to 16.43 to 21.87. Different detectors can have different gains. Among 10,864 comparison sources of similar brightness, none changed as much in the point-source fits.

## What remains uncertain

A separately resolved neighbor 1.42–1.60″ away stayed near 110 nJy in a 0.2″ aperture. [Archival optical fits](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/extension/independent/release) favor that neighbor as the location of the brighter pre-existing light. Two Roman measurements flag the target as extended. A host association and a supernova classification both remain open. Late-time imaging after the transient fades would help separate the two sources.

[Roman WFI data via STScI MAST](https://mast.stsci.edu/search/ui/#/roman_wfi) · [Exposure list, flags and controls](https://github.com/phyous/roman-1400/tree/05f6d9bc89017c728a8163102176f58492c57fb6/extension/changes/release)
