---
id: euclid-type-ia-supernovae-without-a-galaxy
name: "Type Ia supernovae without a galaxy: among 342, Euclid adds no secure host that ground surveys had missed"
short_description: "Euclid pictures of 342 nearby Type Ia supernovae show no secure host galaxy that ground surveys had missed"
claim: "Null result: of 342 typed Type Ia supernovae (redshift 0.01 to 0.08) with a Euclid DR1 picture not taken during the explosion, 17 (5.0%) have no catalogue galaxy within 4 light radii. In the pictures, four of these (1.2%) show nothing at the place: SN 2016itl, 2017iyk, 2021aaga and 2023grm; two of the four have a possible host nearby. Euclid's extra depth gave no secure host that the ground-based Legacy Surveys lack, and one possible one: a source of I_E 25.9, 0.3 arcsec from SN 2017hef. The other 324 catalogue hosts reach I_E 22.9 and are all in the Legacy Surveys catalogue. A dwarf galaxy of ordinary size centred on one of the four places could still be hidden if it is fainter than about absolute magnitude -12.5 to -13."
claim_type: null-result
kind: 'null search: host galaxies of supernovae'
uat:
- Type Ia supernovae
- Galaxies
- Dwarf galaxies
- Surveys
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-26'
viewer: figure
images:
  cutout: null
  fov_arcsec: 12
  survey: auto
  figure: findings/assets/euclid-type-ia-supernovae-without-a-galaxy/figure.webp
  figure_caption: "Top: the four empty places in Euclid's visible light and in red light from the ground. Bottom: brightness of the brightest catalogue galaxy within 4 light radii, for the 325 supernovae that have one. Euclid pictures: ESA Euclid/Euclid Consortium/NASA/DR1-2026, CC BY-NC 3.0 IGO. Ground pictures: Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0."
identifiers:
- SN 2016itl
- SN 2017iyk
- SN 2021aaga
- SN 2023grm
- SN 2017hef
summary_rows:
- label: Supernovae checked
  value: 342 Type Ia
  dim: redshift 0.01 to 0.08; picture before the explosion or over 400 days after
- label: No catalogue galaxy within 4 light radii
  value: 17 (5.0%)
  dim: 95% range 2.9 to 7.8%
- label: Nothing in the picture either
  value: 4 (1.2%)
  dim: "95% range 0.3 to 3.0%; two of the four have a possible host nearby"
- label: Hosts found only by Euclid
  value: none secure, one possible (SN 2017hef)
  dim: the other 324 catalogue hosts reach I_E 22.9; limit at the four places about I_E 26
reproduce:
  command: 'cd findings/code/euclid-type-ia-supernovae-without-a-galaxy/ && python3 check_numbers.py'
  files:
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/README.md
    label: What each file is, controls, second analysis, what was not planned
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/check_numbers.py
    label: Recomputes quoted numbers from the tables
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/supernovae.csv
    label: The 342 supernovae, their nearest galaxies and the verdicts
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/empty_places.csv
    label: Light, limits and neighbours at the four empty places
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/faint_neighbours.csv
    label: Euclid sources above 5 sigma within 10 arcsec of the four places and of SN 2017hef
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/ground_hosts.csv
    label: The 325 catalogue hosts in the ground catalogue
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/ground_check.csv
    label: Faint hosts and empty places in the ground catalogue, in more detail
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/second_analysis.csv
    label: The 466 supernovae of the second analysis
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/sn2025fte_decam.csv
    label: DECam pictures at SN 2025fte, which we left out
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/check_2025fte.py
    label: Measures those pictures
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/get_catalogue.py
    label: Fetches Euclid catalogue rows around a place
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/host_rule.py
    label: The host rule
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/measure_place.py
    label: Light at a place and planted dwarf galaxies (needs a Euclid cut-out)
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/stamps.csv
    label: The small pictures in the figure
  - path: findings/code/euclid-type-ia-supernovae-without-a-galaxy/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: Public pictures, catalogues and lists, given under data. Only eight small cut-outs are attached.
credit:
  observed_by: "ESA Euclid and the Euclid Consortium; DESI Legacy Imaging Surveys; DECam observers; ESA Gaia. The supernovae were found and typed by ATLAS, ASAS-SN, Gaia, ZTF and many others."
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents
data:
  survey: Euclid; Legacy Surveys; DECam; Gaia; Transient Name Server
  release: Euclid DR1 (VIS mosaics, merged catalogue, photometric redshifts); Legacy Surveys DR9 and DR10; DECam pictures of 2016, 2021 and 2025; Gaia DR3 and Gaia science alerts; supernova lists up to 26 December 2026
  usage_rules: "Public data. This work has made use of the Euclid DR1 data from the Euclid mission of the European Space Agency (ESA), 2026, https://doi.org/10.57780/esa-d079c51 (CC BY-NC 3.0 IGO). Legacy Surveys: Dey et al. 2019, AJ 157, 168; pictures Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0; catalogue through Astro Data Lab, NSF NOIRLab, and the Legacy Surveys viewer. DECam: NOIRLab Astro Data Archive, programmes 2012B-0001, 2020B-0053 and 2024A-755342. Gaia: ESA Gaia, DPAC (CC BY-NC 3.0 IGO) and the Photometric Science Alerts Team (http://gsaweb.ast.cam.ac.uk/alerts). Supernova types, redshifts and dates: Transient Name Server, and the lists of D. Bishop at rochesterastronomy.org (second analysis: copies in the Internet Archive); some, with ZTF brightness, through the Fink (Moller et al. 2021) and ALeRCE (Forster et al. 2021) brokers. ASAS-SN catalogue: Holoien et al. 2019, MNRAS 484, 1899. NASA/IPAC Extragalactic Database (NED). MCXC-II clusters (Sadibekova et al. 2024), the ASAS-SN catalogue and Gaia DR3 through VizieR, CDS, Strasbourg."
known_check:
  date: '2026-12-27'
  sources:
  - Skydex (text of 2,718 entries, titles of about 180 newer ones, pull requests), for the supernova names, for hostless supernovae and for Euclid supernovae
  - ADS full text, by the names of the four supernovae and of SN 2017hef and by topic; arXiv, by topic; a local index of Zenodo records; GitHub code search by name (first ten hits each)
  - The published list of the Fink ELEPHANT search for hostless transients, and the part of the table of Qin et al. (arXiv:2409.13804) printed in the paper; their full table was not read
  - The ASAS-SN catalogue of supernovae of 2017 (Holoien et al., arXiv:1811.08904)
  - The paper on the host galaxies of the TITAN supernova sample (Tweddle et al., arXiv:2611.13195); its host table was not yet on the TITAN website
  result: "No study of supernova hosts with Euclid DR1 found. ADS full text has only discovery and classification reports for the four supernovae and SN 2017hef. The ASAS-SN catalogue lists SN 2017iyk with a host galaxy (see Results). Not checked: SIMBAD (offline) and VSX (no answer)."
reported_to: not yet
---

## Plain-language summary
Some stars explode where ground pictures show no galaxy. Euclid sees several times fainter. At 342 nearby Type Ia supernovae (exploded white dwarfs) it showed one possible host galaxy that ground surveys had missed, and none that is secure. Four places stay empty.

## Method
We took typed supernovae at redshift 0.01 to 0.08 with a Euclid picture from over 30 days before discovery or over 400 days after. A host is a catalogue galaxy within 4 of its own light radii, measured toward the supernova. (The light radius is the size of the ellipse the catalogue gives the galaxy, roughly the radius that holds half of its light.) We looked at the pictures of the supernovae without one.

## Results
Of the 17 without a catalogue galaxy, nine lie in or near a bright galaxy, four at or beside a galaxy that the picture shows better than the catalogue, and four show nothing.

The faintest catalogue host has I_E 25.9 (Euclid's visible-light magnitude), 0.3 arcsec from SN 2017hef. The chance of an unrelated source that close is about 1% at one place, but roughly 10 to 20% somewhere among the 18 places without another catalogue galaxy. The ground catalogue's entry at SN 2017hef is most likely the supernova's own light. A galaxy of I_E 20.5, 8.6 arcsec away, may be the host instead.

For each of the other 324 we count the brightest galaxy within 4 light radii; these hosts reach I_E 22.9, and all are in the Legacy Surveys catalogue. One of these supernovae, SN 2022cbw, 31 kpc from a large galaxy, also has a catalogue source of I_E 25.3 only 0.8 arcsec away that the Legacy Surveys lack. With the galaxy's halo subtracted it is only 2 to 4.5 times the noise, depending on the method, and dozens of specks in that picture are as bright. We do not count it as a possible host, though it is not excluded.

The empty places:
- SN 2021aaga and SN 2017iyk are the firmest, though each has a galaxy 25 to 28 kpc away if at the same distance (9 and 47 light radii). The ASAS-SN catalogue names the one near SN 2017iyk as its host.
- SN 2016itl may belong to a source of I_E 24.5, 1.6 arcsec away (chance 5%). The Legacy Surveys list it too, in data release 9 but not in 10.
- SN 2023grm may belong to NGC 2892, about 50 kpc away. A second analysis by another AI agent chose it, and agrees on the other three.

## Ruled out at the four places
| Explanation | Check |
|---|---|
| A compact host brighter than about I_E 26 | Euclid light within 2 sigma of zero |
| A host seen only from the ground | no red light; weak green light only at SN 2016itl (2 to 5 sigma depending on data release and method, unexplained) |
| A badly wrong redshift | supernova brightness fits (absolute magnitude -18.5 to -19.7) |

Not ruled out: a dwarf galaxy of ordinary size fainter than about absolute magnitude -12.5 to -13, an unusually spread-out one fainter than about -13.5 to -14.5, a dwarf a few kpc away, the outskirts of a neighbour, or loose stars between the galaxies of a group.

## Limits
- We removed a fifth empty place, SN 2025fte: in DECam pictures its discovery detection is sharper than a star and gone two minutes later, like a cosmic-ray hit. We did not check every supernova for this.
- A random place has a catalogue galaxy within 4 light radii in 9.5% of cases, so one or two hosts may be chance.
- The sample mixes many surveys: 1.2% is not a rate. The verdicts by eye came after the count.
- One control failed: we recovered 85% of named hosts, not the planned 90%.

## Earlier work
Tweddle et al. (TITAN, arXiv:2611.13195, November 2026) searched ground surveys for the hosts of 8,378 nearby Type Ia supernovae and found no candidate for 259 (3.1%). Their rule is wider: it accepts galaxies out to 12 light radii, and three of our four places (all but SN 2017iyk) have a galaxy within that distance. Their host table was not yet on their website on 27 December 2026, so some of our four may be among the 259. Burgaz et al. (arXiv:2412.14262) found 6 of 1,523 ZTF supernovae without a host, leaving out 12 unclear ones; our share does not differ significantly (p = 0.09). Graham et al. (arXiv:1505.03407) confirmed two empty places with Hubble. Qin et al. (arXiv:2409.13804) studied 161 supernovae without a catalogued host. Duffy et al. (arXiv:2503.15334) found faint Euclid sources at 11 transients without a host in ground pictures, five of them probable hosts.
