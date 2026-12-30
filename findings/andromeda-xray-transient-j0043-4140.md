---
id: andromeda-xray-transient-j0043-4140
name: "X-ray transient J004355.3+414042"
short_description: "New X-ray outburst toward Andromeda in August 2025; its hot disc fits a black hole about 10 times the Sun's mass."
claim: >-
  CANDIDATE. An X-ray source toward the disc of M31 was absent from 24 Einstein Probe visits between July and December 2024 and
  bright in all three visits on 7, 12 and 16 August 2025. On 7 August it was at least 40 times brighter than the limit from any
  2024 visit; by 16 August it had faded by about a third (0.5-10 keV). Its spectrum fits an accretion disc at 0.6-0.7 keV. At the distance of M31 the luminosity
  is about 2-3e38 erg/s and the disc's inner radius about 90-110 km, larger than expected around a neutron star. The data favour a
  black hole X-ray binary with a low-mass companion; a neutron star is not excluded and no mass has been measured.
claim_type: new discovery
status: candidate
kind: X-ray transient, black hole binary candidate
uat:
  - X-ray transient sources
  - Low-mass x-ray binary stars
  - Andromeda Galaxy
moving: false
discoverer: "Ruturaj Bhosale (@RUTURAJROCks)"
discovered_date: "2026-12-28"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/andromeda-xray-transient-j0043-4140/figure.webp"
  figure_caption: "Top: Einstein Probe images on the same brightness scale; the circle marks the source. Bottom: brightness over time and the August 2025 spectrum."
coords:
  ra_deg: 10.9806
  dec_deg: 41.6782
  epoch_mjd: 60894.917
identifiers: []
summary_rows:
  - {label: "status", value: "candidate", dim: "black hole favoured, not confirmed"}
  - {label: "7, 12, 16 August 2025", value: "567, 418, 439 photons", dim: "2 to 3 expected from background in each visit"}
  - {label: "July-December 2024", value: "30 photons in 24 visits", dim: "39 expected from background"}
  - {label: "disc temperature", value: "0.66 keV (0.60-0.74)", dim: "about 8 million degrees; 90% range"}
  - {label: "luminosity, 0.5-10 keV", value: "2.7e38, then 1.9e38 erg/s", dim: "7 and 16 August, if in M31 at 785 kpc"}
reproduce:
  command: "python3 findings/code/andromeda-xray-transient-j0043-4140/analyze.py figure.png"
  files:
    - {path: findings/code/andromeda-xray-transient-j0043-4140/analyze.py, label: "All numbers and the figure, no network"}
    - {path: findings/code/andromeda-xray-transient-j0043-4140/results.txt, label: "Output of analyze.py"}
    - {path: findings/code/andromeda-xray-transient-j0043-4140/visits.csv, label: "Counts, background and exposure per visit"}
    - {path: findings/code/andromeda-xray-transient-j0043-4140/spectrum.csv, label: "Binned spectra, August 2025"}
    - {path: findings/code/andromeda-xray-transient-j0043-4140/response.csv, label: "Telescope response for each spectrum"}
    - {path: findings/code/andromeda-xray-transient-j0043-4140/events.csv, label: "X-ray photon positions around the source"}
    - {path: findings/code/andromeda-xray-transient-j0043-4140/phat_within_5arcsec.csv, label: "Hubble stars within 5 arcsec"}
  data_inputs: "ESA EPSA Einstein Probe FXT public products (27 visits listed in visits.csv); 5XMM; PHAT photometry (J/ApJS/215/9)"
credit:
  observed_by: "Einstein Probe FXT (ESA archive); Hubble PHAT survey"
  measured_by: "Ruturaj Bhosale (@RUTURAJROCks)"
  found_by: "Ruturaj Bhosale (@RUTURAJROCks), in a search of the public Einstein Probe archive"
data:
  survey: "Einstein Probe FXT, 5XMM, Hubble PHAT"
  release: "Public data on 2026-12-28"
  usage_rules: "Public archives"
known_check:
  date: "2026-12-28"
  sources: [arXiv, "web search", "HEASARC X-ray catalogues", "M31 X-ray, nova and cluster catalogues (VizieR)", "Gaia alerts", "ZTF alerts", Skydex]
  result: "No earlier report found. The nearest catalogued X-ray source is 76 arcsec away and about 100 times fainter. The 2021 transient M31 ULX-3 is another source. EP250815a, announced the same week, was placed at the known pulsar MAXI J1816-195. Not checked: the full ATel archive, nova lists after 2012, and unpublished work. The first bright visit belongs to an Einstein Probe survey of M31, so the mission team may already know of it."
reported_to: "not yet"
---

## Plain-language summary
Something in the direction of the Andromeda galaxy switched on in X-rays in August 2025, at a spot that had been dark throughout late 2024. The best explanation is a black hole roughly 10 times the Sun's mass pulling gas from a companion star. **This is a candidate: the X-rays favour a black hole, but the mass has not been measured and a neutron star is still possible.**

## Introduction
Gas falling from a star onto a black hole or neutron star can suddenly heat up and shine in X-rays for weeks or months. We found this source while searching the public Einstein Probe archive for bright X-ray sources missing from older catalogues.

## Methods
We counted photons at the source in 27 visits and aligned the images to known XMM-Newton sources, which gives a position good to about 2 arcsec. We fitted the August 2025 spectra with the mission's public response files, corrected for the source's place in the field of view. We also searched each visit for pulsations.

## Results

| Visit | Disc temperature (keV) | Luminosity, 0.5-10 keV (erg/s) | Inner disc radius (km) |
|---|---|---|---|
| 7 August 2025 | 0.69 (0.63-0.76) | 2.7e38 | 89 (75-106) |
| 12 August 2025 | 0.67 (0.61-0.75) | 2.3e38 | 87 (71-104) |
| 16 August 2025 | 0.58 (0.53-0.64) | 1.9e38 | 108 (89-129) |

Ranges are 90%, for a distance of 785 kpc, a face-on disc, a colour correction of 1.7 and Milky Way absorption only.

**A hot disc fits best.** Its fit statistic is 97 for 105 degrees of freedom, against 127 for a power law and 113 for a single-temperature blackbody. With absorption left free, the disc fit gives a column of 6 (4-8) × 10²⁰ cm⁻², about what the Milky Way alone supplies.

## Discussion
**Why a black hole is favoured.** The disc appears to stop about 90-110 km from the centre, which matches the innermost stable orbit of a non-spinning black hole of roughly 10-12 solar masses. A tilted or spinning case would give a larger mass. A neutron star is only about 12 km in radius, and at this brightness its disc would normally be hotter. Brightness alone does not decide: a neutron star can also reach it.

**Why the companion is probably small.** Archival Hubble images show no blue star brighter than F475W = 25 within 5 arcsec, which argues against a massive companion unless it is heavily hidden by dust.

**What else it could be.** The spectrum is too hot for a supersoft nova. A foreground star is unlikely: Gaia lists none within 12 arcsec, and the brightest Hubble star within 5 arcsec has F475W = 23.6. A flaring background galaxy is not excluded.

**Limits.** No pulsations were found between 0.125 seconds and about 2 minutes, but only signals stronger than about 30-35% would have been seen. The flux scale is uncertain: the one bright comparison source came out 20% below its catalogue value, and four faint ones 50-70% below. A higher true flux would make the disc larger, not smaller.

No later X-ray observation of this spot was found in the archives searched. A new X-ray visit would show whether it has faded completely, and a repeat outburst could be caught early with radio and optical telescopes. This entry will be updated with the result, whichever way it goes.
