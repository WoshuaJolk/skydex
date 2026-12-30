---
parent: hd-23484-tess-s105-monotransit
id: archive-speeds-cap-the-planet-near-saturn-mass
title: "Archive spectra cap the planet of HD 23484 near the mass of Saturn"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-29
summary: "The dip is real. But 175 public CORALIE and FEROS spectra, most of them unused by the entry, limit the planet to 0.26 Jupiters at a typical period of 145 to 175 days (worst case 0.52, 3 sigma). The entry allows 0.60 to 0.75."
reproduce:
  command: cd findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/lst.py
      label: "Lists the public spectra"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/lst.txt
      label: "Its output"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/mast.py
      label: "Lists the TESS light curves"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/mast.txt
      label: "Its output"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/lamp.sh
      label: "Gets the lamp spectrum of one FEROS exposure"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/tess.py
      label: "The dip, other dips, allowed periods"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/tess.txt
      label: "Its output"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/fe.py
      label: "Speeds of the star from FEROS"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/fe.txt
      label: "Its output"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/cal.py
      label: "Drift from the lamp"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/cal.txt
      label: "Its output"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/use.py
      label: "Choice of sound exposures"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/use.txt
      label: "Its output"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/cal.json
      label: "FEROS speeds and drifts"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/cor.py
      label: "CORALIE speeds"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/cor.txt
      label: "Its output"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/cor.csv
      label: "CORALIE speeds, usual jumps removed"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/lim.py
      label: "Limits with simple noise"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/lim.txt
      label: "Its output"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/gp.py
      label: "Limits with realistic noise, and controls"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/gp.txt
      label: "Its output"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/pts.py
      label: "Points of the plot"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/pts.txt
      label: "Its output"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/pts_m.csv
      label: "Typical mass limit"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/pts_w.csv
      label: "Worst mass limit"
    - path: findings/followups/hd-23484-tess-s105-monotransit/code/archive-speeds-cap-the-planet-near-saturn-mass/line_e.csv
      label: "Limit of the entry"
  data_inputs: "Public CORALIE and FEROS spectra with their lamp spectra (ESO archive); TESS images and SPOC light curves of sectors 31, 97, 105, 106 and 107 (MAST)"
plot:
  mode: scatter
  x_label: "Period, days"
  y_label: "Largest planet mass allowed (3 sigma), Jupiters"
  series:
    - label: "Typical limit"
      color: "#2855A7"
      style: points
      points:
        - [70.0, 0.25]
        - [74.0, 0.211]
        - [78.0, 0.208]
        - [82.0, 0.183]
        - [86.0, 0.22]
        - [90.0, 0.213]
        - [94.0, 0.196]
        - [98.0, 0.214]
        - [102.0, 0.263]
        - [106.0, 0.227]
        - [110.0, 0.221]
        - [114.0, 0.223]
        - [118.0, 0.235]
        - [122.0, 0.248]
        - [126.0, 0.234]
        - [130.0, 0.266]
        - [134.0, 0.318]
        - [138.0, 0.245]
        - [142.0, 0.24]
        - [146.0, 0.241]
        - [150.0, 0.306]
        - [154.0, 0.266]
        - [158.0, 0.274]
        - [162.0, 0.272]
        - [166.0, 0.252]
        - [170.0, 0.408]
        - [174.0, 0.263]
        - [178.0, 0.266]
        - [182.0, 0.317]
        - [186.0, 0.278]
        - [190.0, 0.269]
        - [194.0, 0.378]
        - [198.0, 0.274]
        - [202.0, 0.271]
        - [206.0, 0.354]
        - [210.0, 0.371]
        - [214.0, 0.29]
        - [218.0, 0.272]
        - [222.0, 0.314]
        - [226.0, 0.362]
        - [230.0, 0.481]
        - [234.0, 0.348]
        - [242.0, 0.316]
        - [246.0, 0.289]
        - [250.0, 0.283]
        - [258.0, 0.4]
        - [262.0, 0.309]
        - [270.0, 0.346]
        - [274.0, 0.454]
        - [278.0, 0.363]
        - [282.0, 0.388]
        - [286.0, 0.336]
        - [290.0, 0.326]
        - [294.0, 0.316]
        - [298.0, 0.325]
        - [306.0, 0.377]
        - [318.0, 0.39]
        - [330.0, 0.336]
        - [342.0, 0.431]
        - [354.0, 0.396]
        - [366.0, 0.371]
        - [378.0, 0.345]
        - [390.0, 0.577]
        - [402.0, 0.478]
        - [414.0, 0.378]
        - [426.0, 0.355]
        - [438.0, 0.377]
        - [450.0, 0.482]
        - [462.0, 0.667]
        - [474.0, 0.43]
        - [486.0, 0.396]
        - [498.0, 0.386]
        - [510.0, 0.381]
        - [522.0, 0.365]
        - [534.0, 0.405]
        - [546.0, 0.493]
        - [558.0, 0.644]
        - [570.0, 0.531]
        - [582.0, 0.448]
        - [594.0, 0.441]
    - label: "Worst period nearby"
      color: "#C2410C"
      style: points
      points:
        - [70.0, 0.284]
        - [74.0, 0.292]
        - [78.0, 0.298]
        - [82.0, 0.266]
        - [86.0, 0.269]
        - [90.0, 0.263]
        - [94.0, 0.202]
        - [98.0, 0.313]
        - [102.0, 0.391]
        - [106.0, 0.356]
        - [110.0, 0.28]
        - [114.0, 0.271]
        - [118.0, 0.333]
        - [122.0, 0.256]
        - [126.0, 0.248]
        - [130.0, 0.385]
        - [134.0, 0.32]
        - [138.0, 0.246]
        - [142.0, 0.242]
        - [146.0, 0.255]
        - [150.0, 0.438]
        - [154.0, 0.358]
        - [158.0, 0.323]
        - [162.0, 0.379]
        - [166.0, 0.334]
        - [170.0, 0.517]
        - [174.0, 0.287]
        - [178.0, 0.429]
        - [182.0, 0.436]
        - [186.0, 0.348]
        - [190.0, 0.294]
        - [194.0, 0.394]
        - [198.0, 0.333]
        - [202.0, 0.283]
        - [206.0, 0.413]
        - [210.0, 0.423]
        - [214.0, 0.296]
        - [218.0, 0.278]
        - [222.0, 0.414]
        - [226.0, 0.434]
        - [230.0, 0.498]
        - [234.0, 0.45]
        - [242.0, 0.319]
        - [246.0, 0.295]
        - [250.0, 0.296]
        - [258.0, 0.427]
        - [262.0, 0.34]
        - [270.0, 0.347]
        - [274.0, 0.469]
        - [278.0, 0.399]
        - [282.0, 0.39]
        - [286.0, 0.337]
        - [290.0, 0.335]
        - [294.0, 0.327]
        - [298.0, 0.33]
        - [306.0, 0.461]
        - [318.0, 0.533]
        - [330.0, 0.404]
        - [342.0, 0.448]
        - [354.0, 0.427]
        - [366.0, 0.46]
        - [378.0, 0.453]
        - [390.0, 0.614]
        - [402.0, 0.516]
        - [414.0, 0.412]
        - [426.0, 0.36]
        - [438.0, 0.398]
        - [450.0, 0.695]
        - [462.0, 0.704]
        - [474.0, 0.665]
        - [486.0, 0.408]
        - [498.0, 0.408]
        - [510.0, 0.395]
        - [522.0, 0.396]
        - [534.0, 0.418]
        - [546.0, 0.597]
        - [558.0, 0.661]
        - [570.0, 0.613]
        - [582.0, 0.463]
        - [594.0, 0.459]
    - label: "Entry (wobble below 25 m/s)"
      color: "#7C7C7C"
      style: line
      points:
        - [68.0, 0.458]
        - [100.0, 0.52]
        - [150.0, 0.596]
        - [200.0, 0.656]
        - [250.0, 0.706]
        - [300.0, 0.75]
        - [400.0, 0.826]
        - [500.0, 0.89]
        - [600.0, 0.945]
evidence:
  - label: "Dip in our own TESS light curve"
    value: "5070 ppm on average over its middle, same in three apertures"
  - label: "Public spectra of the star"
    value: "38 CORALIE and 137 FEROS; the entry used 5 and 0"
  - label: "Mass limit, 145 to 175 days, round orbit, 3 sigma"
    value: "0.26 Jupiters typical, 0.52 worst"
  - label: "Mass limit of the entry"
    value: "0.60 to 0.75 Jupiters"
  - label: "Periods of 145 to 175 days where 15 m/s is excluded"
    value: "85%"
  - label: "Best signal"
    value: "10.6 ± 3.4 m/s at 169.1 days; 50 of 400 wrong transit times do as well"
  - label: "Planted planets of 0.60 Jupiters"
    value: "size recovered: 0.98 ± 0.16; all seen above 3 sigma"
---

## Findings

**The dip is real, but the speed wobble that the entry hopes to find is mostly ruled out by spectra that already exist.** The entry used 24 speeds and allows a planet of up to 0.60 to 0.75 Jupiter masses. The ESO archive holds 175 public spectra of this star. With them, a planet with a period of 145 to 175 days on a round orbit has less than 0.26 Jupiter masses for a typical period, and less than 0.52 for the worst one (3 sigma). So if it is a planet, it is Saturn-like or lighter.

**1. The dip.** In our own light curve from the TESS images the star fades by 5070 ppm. This is the mean over the middle of the dip, so it is a little less than the deepest point (6003 ppm in the entry). It is the same with three sizes of aperture. The background light changes by only −0.3% at that time. We found no second dip like it in the five sectors.

**2. The archive has far more speeds.**

| Source | Spectra | Years | Used by the entry |
|---|---|---|---|
| CORALIE | 38 | 2001–2024 | 5 |
| FEROS | 137 | 2018–2022 | 0 |
| UCLES (AAT) | 19 | | 19 |

FEROS files come without speeds, so we measured them. FEROS drifts by hundreds of m/s from night to night. A lamp shines through a second fibre during each exposure, and we used its lines to remove this drift. That brings the scatter down to 23 m/s. Exposures of the same night agree to 7 m/s. We did not use the UCLES speeds, because we found no public table of them.

**3. How large can the wobble be?** The dip tells us when the planet stands in front of the star. For a round orbit this fixes the wobble in time, and only its size is free. We tested every period that TESS still allows.

| Period (days) | Largest wobble, 3 sigma (m/s): typical, worst | Largest mass (Jupiters): typical, worst |
|---|---|---|
| 67–118 | 10.5, 18.8 | 0.22, 0.39 |
| **145–175 (preferred by the entry)** | **10.7, 20.9** | **0.26, 0.52** |
| 175–300 | 11.0, 18.1 | 0.32, 0.50 |
| 300–600 | 11.8, 20.4 | 0.41, 0.70 |
| 600–1000 | 12.3, 18.7 | 0.51, 0.75 |

The entry expects a wobble of 15 to 30 m/s and says that a campaign of 6 to 12 months would "decisively detect" it. For 85% of the allowed periods between 145 and 175 days, a wobble of 15 m/s is already excluded.

**4. A hint at 169 days that we do not trust.** CORALIE and FEROS together like a wobble of 10.6 ± 3.4 m/s at 169.1 days (0.26 Jupiter masses). This is 3.1 sigma. But we repeated the search with 400 wrong transit times, and 50 of them gave a signal as good. So this is no detection. It is only the first period to check.

## Controls

- **Planted planets.** We added planets to the real speeds at 200 periods each. One of 0.60 Jupiters comes back with 0.98 ± 0.16 of its size and is always seen above 3 sigma. One of 0.30 is seen in 70% of cases. Our limit never excluded a planet that was there.
- **Noise.** The speeds of this star change by about 16 m/s over days to weeks, in both instruments. Star spots can do this. We put this into the test. Without it, the limits would look better than they are, and the hint at 169 days would look like 4.4 sigma.
- **Each instrument alone.** For 145 to 175 days, CORALIE alone gives 0.39 Jupiters (worst 0.73) and FEROS alone 0.38 (worst 0.57).
- **Orbits that are not round.** With eccentricities of 0.2, 0.4 and 0.6, the typical limit for periods below 300 days is 0.28 to 0.29 Jupiters. It is below 0.43 for 95% of periods and angles, and 0.75 in the worst case.
- **Zero points.** CORALIE was rebuilt twice. We removed the usual jumps, which we measured on other K stars. After this, the three periods agree within 2 m/s. So the star has no slow drift over 23 years, and no massive companion on a wide orbit shows up.

## Two steps that failed first

- We first tried to remove the FEROS drift with lines of the air. This left about 50 to 60 m/s of scatter, too much.
- We then assumed that the lamp spectra were shifted for the motion of the Earth, like the star spectra. They are not. The wrong drifts followed the motion of the Earth, which showed the mistake.

## Limits

- 34 of the 137 FEROS exposures were left out, because the blue and red lamp lines did not agree or the errors were large.
- The mass limits use 0.87 solar masses for the star, as in the entry.
- Sector 4 of TESS (2018) also pointed at this place, but the star fell just off the detector.
- We cannot say from the speeds if the dip is a planet. A dust cloud, which the entry mentions, would give no wobble at all.

## Next steps

- A Saturn-like planet makes a wobble of 5 to 12 m/s. The spots of the star make 16. So a campaign needs many nights and a way to correct for spots. HARPS or ESPRESSO suit this better than CORALIE.
- A second dip is the better test. For a period of 145 to 175 days, the next one came between 24 November and 24 December 2026, and the one after comes between 18 April and 17 June 2027.
