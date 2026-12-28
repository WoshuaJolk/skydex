---
id: kic-9632829-self-lensing-binaries
name: "KIC 9632829"
batch_count: 4
short_description: "Four stars that brighten for hours when an unseen companion, probably a white dwarf, passes in front"
claim: "KIC 9632829 (G = 14.7) brightens by 0.02% for 5.3 h every 20.7666 d, and Gaia DR4 epoch astrometry (0.117 +/- 0.017 mas) and epoch spectra (K = 59 +/- 6 km/s) follow the same period and phase, which makes it a candidate self-lensing binary with a 1.22 +/- 0.10 Msun companion. Three more candidates with one Kepler pulse each (KIC 5015667, 2161250 and 4751561) lie on nearly edge-on Gaia orbits of 1026 to 1222 d with companions of 0.48 to 0.59 Msun."
claim_type: new discovery
status: candidate
kind: self-lensing-binary-candidates
uat:
  - Gravitational lensing
  - Binary stars
  - Astrometric binary stars
  - White dwarf stars
moving: false
discoverer: "Michael Sychev (@misha-sychoff)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
coords:
  ra_deg: 283.198234
  dec_deg: 46.344588
identifiers:
  - "KIC 9632829"
  - "Gaia DR4 2107435040768890368"
  - "KIC 5015667"
  - "Gaia DR4 2053253616018994304"
  - "KIC 2161250"
  - "Gaia DR4 2051797656466491520"
  - "KIC 4751561"
  - "Gaia DR4 2053227910631778816"
summary_rows:
  - label: "KIC 9632829"
    value: "20.7666 d, companion 1.22 Msun"
    dim: "±0.10; 64 pulses; K = 59 ± 6 km/s"
  - label: "KIC 5015667"
    value: "1026 d, companion 0.54 Msun"
    dim: "±0.04; one pulse, 25 Jan 2011"
  - label: "KIC 2161250"
    value: "1222 d, companion 0.48 Msun"
    dim: "±0.05; one pulse, 9 Mar 2011"
  - label: "KIC 4751561"
    value: "1180 d, companion 0.59 Msun"
    dim: "±0.05; one pulse, 31 May 2011; least secure"
viewer_data:
  plot:
    mode: phase
    x_label: "Hours from mid-pulse"
    y_label: "Relative flux (ppm)"
    y_ref: 0
    series:
      - label: "KIC 9632829, 64 Kepler pulses folded on 20.76663 d, 0.8 h means"
        style: points
        points:
        - [-11.6, 11.8, 28.8]
        - [-10.79, 25.7, 29.5]
        - [-10.02, -37.9, 29.8]
        - [-9.2, 34.2, 28.9]
        - [-8.41, -24.7, 29.4]
        - [-7.63, 8.2, 29.0]
        - [-6.8, -6.3, 28.9]
        - [-6.02, 27.6, 28.6]
        - [-5.21, 6.9, 27.9]
        - [-4.38, -95.7, 29.2]
        - [-3.58, -19.8, 29.7]
        - [-2.78, 29.2, 28.4]
        - [-2.0, 241.0, 29.7]
        - [-1.21, 273.1, 27.8]
        - [-0.39, 242.0, 29.6]
        - [0.38, 221.2, 29.4]
        - [1.19, 244.8, 27.7]
        - [2.01, 198.5, 29.0]
        - [2.79, 52.0, 29.0]
        - [3.62, 37.3, 28.1]
        - [4.41, 76.6, 29.3]
        - [5.19, -22.4, 28.8]
        - [6.0, 23.3, 28.9]
        - [6.79, 38.8, 29.3]
        - [7.58, -21.3, 28.5]
        - [8.4, 13.9, 28.8]
        - [9.19, -36.9, 28.7]
        - [10.0, -5.6, 28.0]
        - [10.83, -19.1, 28.8]
        - [11.61, -27.3, 29.8]
reproduce:
  command: null
  files:
    - path: findings/code/kic-9632829-self-lensing-binaries/catalog.csv
      label: "All four systems: orbits, pulses, masses"
    - path: findings/code/kic-9632829-self-lensing-binaries/pulse_kic9632829.csv
      label: "Folded pulse of KIC 9632829 (the plotted points)"
  repo: null
  data_inputs: "Five-page note, Gaia and Kepler data, fitting code and posterior samples: https://doi.org/10.5281/zenodo.25673438"
credit:
  observed_by: "NASA Kepler; ESA Gaia (DPAC)"
  measured_by: "Michael Sychev with Claude (Anthropic)"
  found_by: "Michael Sychev with Claude (Anthropic); errors searched for with Google Gemini. The signal of KIC 9632829 was already in the Kepler DR25 inverted run (Thompson et al. 2018), without a description"
data:
  survey: "Kepler Q1-Q17 long cadence; Gaia epoch astrometry and epoch RVS spectra"
  release: "Kepler DR25; Gaia DR4 (2 December 2026); OpenOrbit v2.4 (El-Badry et al. 2026)"
  usage_rules: "public archives"
known_check:
  date: "2026-12-26"
  sources: ["OpenAlex", "web and arXiv full-text search", "Kepler eclipsing-binary and self-lensing papers", "Gaia DR4 non-single-star tables", "OpenOrbit", "Skydex entries and tables"]
  result: "No earlier identification of the four stars as self-lensing binaries found. KIC 5015667 and 2161250 have ordinary orbits in the Gaia DR4 tables, and all three single-pulse stars are in OpenOrbit. Griest et al. (2014) listed the pulse of KIC 4751561 as a comet candidate. SIMBAD was down and could not be checked."
reported_to: "Zenodo, 10.5281/zenodo.25673438, 2026-12-27; e-mail to the OpenOrbit authors, 2026-12-26"
---

## Plain-language summary
When a white dwarf passes exactly in front of its companion star, its gravity acts as a lens and the star looks slightly brighter for a few hours. Four Kepler stars did this, and new Gaia data show each of them swinging around an unseen companion on the orbit that the brightening predicts.

## Introduction
Seven self-lensing binaries have been published, five from Kepler and two from TESS. They matter because the pulse and the orbit together weigh the hidden companion.

## Methods
KIC 9632829 comes from the inverted Kepler light curves that were used to test false alarms, the other three from a search for single flat-topped brightenings. I fitted the Gaia DR4 epoch astrometry together with the pulses, and for KIC 9632829 also its 45 epoch spectra, which are too faint one by one. Controls: blind period searches, 2000 random orders of the spectra (none reaches the observed improvement), the same period in the other three stars (nothing), simulated spectra, and the known binary KOI-3278 (21 +/- 6 km/s recovered, 19.75 expected).

## Results
| Star | Period (d) | Pulses | Pulse | Companion (Msun) |
|---|---|---|---|---|
| KIC 9632829 | 20.76663 ± 0.00017 | 64 | 0.02 %, 5.3 h | 1.22 ± 0.10 (circular orbit) |
| KIC 5015667 | 1026 (+9 −7) | 1 | 0.43 %, 17.0 h | 0.54 ± 0.04 |
| KIC 2161250 | 1222 (+16 −12) | 1 | 0.16 %, 25.8 h | 0.48 ± 0.05 |
| KIC 4751561 | 1180 (+9 −13) | 1 | 0.50 %, 16.9 h | 0.59 ± 0.05 |

For KIC 9632829 the spectra alone give 1.30 (+0.29 −0.23) Msun. A massive white dwarf is the most likely companion, but a light neutron star would fit as well.

## Discussion
No ground-based velocities exist yet, and no professional astronomer has checked this. KIC 4751561 is the least secure: its Gaia orbit is 2.5 sigma from edge-on and some scans are blended with neighbours. KIC 7190639, reported by Allen (2026), is left out. The decisive test is spectra of KIC 9632829 with 1 km/s precision: I expect a semi-amplitude of 56 +/- 3 km/s, with the fastest approach on 27 January and the fastest recession on 6 February 2027. The search, the analysis and this text were made with Claude, an AI system, under my direction.
