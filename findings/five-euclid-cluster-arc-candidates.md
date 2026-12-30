---
id: five-euclid-cluster-arc-candidates
name: "5 Lensed-Arc Candidates in Euclid Clusters"
batch_count: 5
short_description: "Five clusters in Euclid DR1 with thin arcs around the central galaxy, probably background galaxies bent by gravity"
claim: "Five galaxy clusters in Euclid DR1 imaging show thin arcs or streaks 4 to 7 arcsec from the central galaxy; they are strong-lens candidates with no reliable redshift for any arc; E1 and E2 pass a shape test at its faintest cut only, E3 to E5 do not pass; no match was found in the lists checked on 29 December 2026, except that a second galaxy 13 arcsec from E1 is already a listed candidate."
claim_type: new discovery
status: candidate
kind: strong-lens-candidate
uat:
  - Strong gravitational lensing
  - Galaxy clusters
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-29"
viewer: figure
images:
  cutout: null
  fov_arcsec: 20
  survey: legacy
  figure: findings/assets/five-euclid-cluster-arc-candidates/figure.webp
  figure_caption: "E1-E5 in Euclid VIS, 20 arcsec across, north up, east left; cyan arrows mark the arcs. Bottom right: E2 in colour from DESI Legacy Imaging Surveys DR10."
coords:
  ra_deg: 41.7675
  dec_deg: -55.6399
  epoch_mjd: null
summary_rows:
  - label: "E1 (41.7675 -55.6399)"
    value: "arcs on both sides, 6.3 arcsec out"
    dim: "cluster z 0.642; two pieces at z_phot 4.36 and 4.38 with the same VIS-H colour (0.76, 0.78)"
  - label: "E2 (74.9021 -40.2373)"
    value: "arc 6.4 arcsec long, 6 arcsec out"
    dim: "cluster z 0.539; VIS-H 0.58 against 1.90 for the central galaxy; z_phot 0.61"
  - label: "E3 (52.8662 -51.1942)"
    value: "faint pieces forming a broken ring, 5 arcsec out"
    dim: "cluster z 0.577; one piece has z_phot 0.51"
  - label: "E4 (67.6761 -20.9017)"
    value: "two nested arcs, 4 and 6 arcsec out"
    dim: "cluster z 0.684; inner arc z_phot 0.93"
  - label: "E5 (32.5317 -60.0379)"
    value: "nearly straight streak, 4.3 arcsec out"
    dim: "cluster z 0.712; streak z_phot 0.81; a knot near its end has a Euclid grism z of 1.164"
  - label: "Shape test in Euclid VIS"
    value: "E1 and E2 pass 1 of 3 cuts, E3, E4 and E5 0 of 3"
    dim: "at the faintest cut: 51% of expert arcs, 3% of control streaks"
reproduce:
  command: null
  files:
    - path: findings/code/five-euclid-cluster-arc-candidates/catalog.csv
      label: "Lens and arc positions, redshifts, colours and test results"
  repo: null
  data_inputs: "Euclid DR1 VIS mosaics, source catalogue, photometric redshifts and grism redshifts; Wen & Han cluster catalogue; Ma et al. (arXiv 2612.39596) lens and parent samples; DESI DR1 redshifts"
credit:
  observed_by: "ESA Euclid, DESI Legacy Imaging Surveys (DECam)"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "Euclid, DESI Legacy Imaging Surveys"
  release: "Euclid DR1, Legacy DR10"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-29"
  sources:
    - "lenscat and other saved lens lists"
    - "ECLIPSE Euclid DR1 lens catalogue"
    - "Euclid DR1 faint-lens catalogue (arXiv 2612.10219)"
    - "Euclid DR1 cluster-lens catalogue (arXiv 2612.39596) and its 33,101 searched fields"
    - "VizieR lens tables"
    - "NED (E1 to E5)"
    - "arXiv by coordinate-style names and web search (E1 to E5)"
    - "Skydex findings"
  result: "No match for the five central galaxies. A second galaxy 13 arcsec from E1, at 41.76272 -55.64241, is candidate 116220 (possible) in arXiv 2612.10219. SIMBAD was offline and has not been checked."
reported_to: null
---

## Plain-language summary
A cluster of galaxies is heavy enough to bend light, so a galaxy far behind it can look stretched into a thin arc. These are five clusters where sharp pictures from the Euclid space telescope show streaks like that. I could not find an earlier report of them, apart from a neighbour of the first one. None is confirmed.

## Introduction
Lensed arcs show how much mass a cluster holds, including its dark matter, and magnify galaxies that would otherwise be too faint to study. Ma et al. (arXiv 2612.39596) searched 33,101 cluster fields in Euclid DR1. This search covers clusters in the same area of sky that are not in their sample.

## Methods
I took 9,919 clusters that lie more than 1 arcmin from every field in the Ma et al. sample. For each one I collected thin objects from the Euclid catalogue within 24 arcsec, with their size, direction and photometric redshift. A classifier trained on 1,051 lens candidates from Ma et al. and 2,500 of their fields without one then ranked the clusters. I looked at the pictures of about the first 320 and picked these five by eye.

The classifier is weak. In cross-validation its area under the ROC curve is 0.65, and at a cut that passes 4% of the fields without a lens it finds 22% of the lenses. It did rank three of my earlier arc candidates and at least three catalogued lens candidates in the first 170, without being told about them.

As a control, I counted long thin objects with photometric redshifts at least 0.3 above the cluster. Among the 9,919 clusters, 331 lie sideways to the central galaxy and 235 point at it. Unlensed galaxies should give equal numbers, so some of the sideways ones are probably lensed, but most are not.

I then measured each arc with the same shape test used for [my earlier five candidates](https://skydex.org/five-cluster-lensed-arc-candidates). To pass a brightness cut, a streak must curve around the galaxy, be at least 3.5 arcsec long and be at least 6 times longer than wide.

## Results
| ID | Arc | Cuts passed | Main reason for doubt |
|---|---|---|---|
| E1 | 3.9 arcsec piece, bend 1.02 +- 0.25 (a circle gives 1) | 1 of 3 | Photometric redshifts above 4 are often wrong for faint galaxies |
| E2 | 6.4 arcsec long, bend 0.87 +- 0.06, blue | 1 of 3 | Its photometric redshift is close to the cluster's, so it could be a stretched cluster member |
| E3 | Several faint pieces around the galaxy | 0 of 3 | Each piece is too short or faint to measure, and one has a photometric redshift near the cluster's |
| E4 | Two nested arcs | 0 of 3 | Faint, and could be shells or tails of the galaxy itself |
| E5 | 3.8 arcsec long, bend 0.22 +- 0.09 | 0 of 3 | Nearly straight, so it could be an edge-on galaxy |

| Comparison group | Streaks | Pass the faintest cut | Pass at least 2 of 3 |
|---|---|---|---|
| Arcs graded A by experts, 6 to 16 arcsec from the lens | 67 | 51% | 28% |
| Streaks that point at the galaxy, so they cannot be arcs | 134 | 3% | 1% |
| Sideways streaks from my own search, picked at random | 65 | 3% | 0 |

The knot near the end of E5's streak has a Euclid grism redshift of 1.164 with a reliability of 0.82, which puts it behind the cluster at 0.712. I compared Euclid grism redshifts with DESI for galaxies beyond redshift 0.88: all 24 with a reliability above 0.5 agreed. Those galaxies are brighter than this knot. The streak itself has a value of 1.179, but its reliability is 0.09, too low to use.

## Discussion
E1 is the strongest case, because it has arcs on opposite sides and two pieces that match in colour and photometric redshift. E2 is next. E3 looks the most like a ring by eye, but none of its pieces can be measured well. E5 is the weakest.

The neighbour of E1 has its own beaded arc and was already listed as a possible lens. The arcs around E1's central galaxy are not in that list, but the two may belong to one system.

A sixth pick was dropped because its streak has the colour of the cluster's own galaxies and a photometric redshift in front of the cluster. All five clusters are fairly light, at 1.07 to 1.24 x 10^14 Suns (M500). These five were chosen by eye from about 320 pictures, and I have not measured how often such picks are wrong. A redshift for each arc, higher than its cluster's, is the test that would settle it.
