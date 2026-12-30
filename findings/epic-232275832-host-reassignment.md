---
id: epic-232275832-host-reassignment
name: "EPIC 232275832.01, on TIC 24040020"
short_description: "A published planet candidate appears to circle a brighter star than the one it was assigned to"
claim: "K2 pixels show that the published 2.309-day signal EPIC 232275832.01 (Zink et al. 2021) comes from the brighter star TIC 24040020 (G = 13.9), 10 arcsec from its listed host. If that star itself is transited, the candidate has 3.7 ± 0.3 Earth radii. It is not a confirmed planet."
claim_type: host reassignment
status: candidate
kind: exoplanet
uat:
  - Exoplanets
  - Transit photometry
moving: false
discoverer: "cenobyte (@cenobyte)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 257.35481
  dec_deg: -26.48951
  epoch_mjd: null
identifiers:
  - "TIC 24040020"
  - "EPIC 232276422"
  - "Gaia DR3 4108938381077478272"
  - "EPIC 232275832.01"
summary_rows:
  - label: Published host
    value: "EPIC 232275832, G = 17.7"
    dim: "Zink et al. 2021; at most 3% of the lost light is there"
  - label: Host found here
    value: "TIC 24040020, G = 13.9"
    dim: "About 5,840 K, 470 pc (Gaia DR4)"
  - label: Period
    value: "2.30821 ± 0.00008 d"
    dim: "K2 Campaign 11, 28 of 29 transits seen"
  - label: Mid-transit
    value: "BJD_TDB 2457697.4751 ± 0.0007"
  - label: Depth
    value: "1,390 ± 40 ppm"
    dim: "Mean of the 30-minute data in transit; other stars' light not removed"
  - label: Radius
    value: "3.7 ± 0.3 Earth radii"
    dim: "If the transit is on the bright star; up to about 10% larger with other stars' light removed"
viewer_data:
  plot:
    made_from: {"file": "findings/code/epic-232275832-host-reassignment/folded.csv", "x": "hours", "y": ["own", "k2sff", "everest"], "err": "own_err"}
    mode: "scatter"
    x_label: "Hours from mid-transit"
    y_label: "Change in brightness (%)"
    series:
      - label: "TIC 24040020, this work"
        style: points
        points:
          [[-6, -0.0148, 0.0048], [-5.5, 0.0071, 0.005], [-5, -0.0012, 0.0051], [-4.5, 0.0061, 0.0048], [-4, 0.0091, 0.0047], [-3.5, -0.0011, 0.005], [-3, -0.0054, 0.005], [-2.5, -0.0015, 0.0049],
           [-2, 0.0077, 0.0048], [-1.5, -0.0004, 0.0048], [-1, -0.008, 0.0048], [-0.5, -0.0881, 0.0048], [0, -0.1464, 0.0049], [0.5, -0.079, 0.0048], [1, -0.0175, 0.0048], [1.5, -0.0123, 0.0049],
           [2, -0.0269, 0.0047], [2.5, -0.0032, 0.0049], [3, -0.0077, 0.0047], [3.5, -0.0077, 0.0049], [4, -0.001, 0.0049], [4.5, 0.0041, 0.0047], [5, -0.0055, 0.0049], [5.5, -0.0021, 0.0047]]
      - label: "K2SFF"
        style: points
        points:
          [[-6, -0.0523], [-5.5, -0.0537], [-5, -0.0319], [-4.5, -0.0187], [-4, -0.0298], [-3.5, -0.0388], [-3, -0.0295], [-2.5, -0.0099],
           [-2, -0.012], [-1.5, 0.011], [-1, -0.0221], [-0.5, -0.0544], [0, -0.133], [0.5, -0.0604], [1, -0.0244], [1.5, -0.0109],
           [2, 0], [2.5, -0.0078], [3, -0.0053], [3.5, 0.0042], [4, -0.0173], [4.5, -0.0029], [5, -0.0221], [5.5, 0.0202]]
      - label: "EVEREST"
        style: points
        points:
          [[-6, -0.0391], [-5.5, -0.0187], [-5, 0.0022], [-4.5, 0.0412], [-4, -0.0034], [-3.5, -0.0296], [-3, -0.0257], [-2.5, -0.0138],
           [-2, -0.0043], [-1.5, 0.0487], [-1, 0.0064], [-0.5, -0.043], [0, -0.1061], [0.5, -0.0632], [1, -0.021], [1.5, 0.0098],
           [2, -0.0139], [2.5, 0.0011], [3, 0.0248], [3.5, 0.0079], [4, -0.002], [4.5, 0.0021], [5, 0.0176], [5.5, 0.0317]]
reproduce:
  command: "python3 findings/code/epic-232275832-host-reassignment/check.py && python3 findings/code/epic-232275832-host-reassignment/hosts.py && python3 findings/code/epic-232275832-host-reassignment/fit.py"
  files:
    - path: findings/code/epic-232275832-host-reassignment/folded.csv
      label: The numbers in the chart
    - path: findings/code/epic-232275832-host-reassignment/check.py
      label: Period, depth and control checks
    - path: findings/code/epic-232275832-host-reassignment/hosts.py
      label: Light lost at each star, from the K2 pixels
    - path: findings/code/epic-232275832-host-reassignment/fit.py
      label: Transit fit
    - path: findings/code/epic-232275832-host-reassignment/light_curves.csv
      label: Three detrended light curves
  data_inputs: "K2 target pixel files of EPIC 232275832, Campaign 11 (MAST)"
credit:
  observed_by: "NASA Kepler/K2"
  measured_by: "cenobyte, with Claude (AI)"
  found_by: "Signal: Zink et al. 2021. Host reassignment: cenobyte, with Claude (AI)"
data:
  survey: "K2"
  release: "K2 target pixel files, K2SFF, EVEREST, Gaia DR3 and DR4, TESS Input Catalog"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-29"
  sources: ["Zink et al. 2021 (J/AJ/162/259)", "Hardegree-Ullman et al. 2025 (J/AJ/170/183)", "NASA Exoplanet Archive", "ExoFOP", "Gaia DR4 exoplanet candidates", "VSX", "VizieR", "OpenAlex", "Zenodo", "Skydex"]
  result: "The signal is known: both papers list it as EPIC 232275832.01 at 2.309261 d and assign it to the fainter star. No report placing it on TIC 24040020 was found. SIMBAD could not be reached."
reported_to: "not yet"
---

## Plain-language summary

In 2021 astronomers listed a possible planet that dims a faint star every 2.3 days. The images show that the dimming belongs to a brighter, Sun-like star beside it, which pins down the size of the possible planet better and makes it easier to study.

## Introduction

Zink et al. (2021) found the signal in an automated search and flagged it LPPC in their visual inspection; Hardegree-Ullman et al. (2025) used it in a study of planet occurrence. Both describe the K2 target EPIC 232275832, but TIC 24040020 lies 10" away in the same pixels and is about 35 times brighter.

## Methods

We extracted the light of TIC 24040020 from the pixels and compared it with the K2SFF and EVEREST light curves. For each star we measured the light lost during transits, using images with similar pointing and ten control times per transit. We found the signal in our own search before we saw the 2021 listing.

## Results

| Light lost in transit (electrons per second) | First part (10 transits) | Second part (20 transits) |
|---|---|---|
| TIC 24040020 | 24.1 ± 3.2 | 43.0 ± 2.4 |
| EPIC 232275832, published host | 0.8 ± 0.8 | 1.3 ± 0.5 |

The dips are centered within about 0.2" of TIC 24040020 in the second part. A star 2.7" away (G = 17.6) fits much worse in both parts. The small signal at the published host in the second part is consistent with light spilling over from the brighter star. A blind search finds the period at signal-to-noise 35.6 in our light curve and 23.6 in K2SFF, against at most 18.6 and 18.5 in 20 scrambled copies of each.

## Discussion

A planet is not established. The transit lasts only about 1.1 hours, which fits a Sun-like star only if the object crosses near its edge (impact parameter 0.83 ± 0.03); an unseen companion star could also explain it. Alternate transits differ by 3 to 4 sigma in our data and in K2SFF, but in opposite directions. EVEREST does not detect the signal above its scrambled copies, and a simpler reduction of ours did not find it blind. All light curves share the same pixels. A sharp image of the star and one transit seen from the ground would be the decisive tests.
