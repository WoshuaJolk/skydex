---
id: hde-332077-heavier-companion
name: "The Companion of the S Star HDE 332077 Probably Outweighs It"
short_description: "Unless this red giant is above about 6 Suns, its hotter and fainter companion holds more mass than it does"
claim: "With the orbital tilt from Gaia DR4 (68.5 +/- 0.9 degrees), the companion of the S-type red giant HDE 332077 is the heavier one unless the giant exceeds 6.3 +/- 0.2 Suns. For an orbit seen edge-on, the lowest case, the limit is still 5.1 +/- 0.1 Suns. Gaia's masses for the giant all lie below that: its binary table gives 3.1 to 4.4 Suns, which makes the companion 4.5 to 5.3 Suns, and two other estimates give up to 4.6 and about 1.0. Ultraviolet spectra from 1991 and 1992 fit a hot star behind dust, so no dark object is needed."
claim_type: audit
kind: literature-correction
uat:
  - "S stars"
  - "Astrometric binary stars"
  - "Spectroscopic binary stars"
  - "Stellar masses"
moving: false
coords:
  ra_deg: 304.296061
  dec_deg: 31.555015
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "HD 332077"
  - "V2012 Cyg"
  - "BD+31 4024"
  - "TIC 416869122"
  - "Gaia DR4 2053893497434322048"
summary_rows:
  - label: "Giant mass at which both stars are equal"
    value: "6.3 +/- 0.2 Suns"
    dim: "5.1 +/- 0.1 for an edge-on orbit, the lowest case; below it the companion is heavier"
  - label: "Companion for Gaia's giant mass"
    value: "4.9 Suns (4.5 to 5.3)"
    dim: "for a giant of 3.7 Suns (3.1 to 4.4)"
  - label: "Same number for 12 other S stars"
    value: "0.06 to 0.41 Suns"
    dim: "all have a companion lighter than the giant; a further one, HD 191589, gives 1.67"
  - label: "Ultraviolet light of the companion"
    value: "8000 K or hotter"
    dim: "more dust allows a hotter star; control star 57 Peg returns 8000 K"
reproduce:
  command: "python3 findings/code/hde-332077-heavier-companion/check.py"
  files:
    - path: findings/code/hde-332077-heavier-companion/chart.csv
      label: The numbers in the chart
    - path: findings/code/hde-332077-heavier-companion/check.py
      label: "Recomputes the numbers from the tables (Python with numpy, a few seconds)"
    - path: findings/code/hde-332077-heavier-companion/orbits.csv
      label: "Published orbits and DR4 tilts of 14 S stars"
    - path: findings/code/hde-332077-heavier-companion/uv.csv
      label: "Ultraviolet fluxes of three stars, with star models"
    - path: findings/code/hde-332077-heavier-companion/uv_fits.csv
      label: "Best fit to the ultraviolet light at nine temperatures, for two dust laws"
    - path: findings/code/hde-332077-heavier-companion/uv_model.py
      label: "Functions that made the model fluxes (numpy, scipy, astropy; needs the spectra and the Castelli and Kurucz model files)"
  data_inputs: "Gaia DR4 tables rvs_two_body_orbit, nss_two_body_orbit, nss_masses, ap_xp, gaia_source and vari_long_period_variable; orbits from Jorissen et al. (1998, 2019); IUE low-resolution spectra and Castelli and Kurucz star models (MAST)."
credit:
  observed_by: "ESA Gaia; CORAVEL; International Ultraviolet Explorer"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "The orbit is by Jorissen and co-workers (1998, A&A 332, 877). T. Ake and H. Johnson found the A-type companion with IUE (1992, cited there). Gaia DR4 (nss_masses) already lists 4.9 Suns for the companion. Mass comparison and new fit of the ultraviolet light by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "Gaia DR4; IUE"
  release: "Gaia DR4; IUE spectra SWP 33854 and 45113, LWP 21504 and 23479"
  usage_rules: "Public Gaia data, ESA/Gaia/DPAC. Public IUE data, NASA/MAST."
known_check:
  date: "2027-01-01"
  sources:
    - "SIMBAD paper list for the star (31 papers, mirror simbad.idia.ac.za), by title"
    - "Text of Jorissen et al. (1998, 2019), Van der Swaelmen et al. (2017), and Decin et al. (2026, arXiv:2612.08306)"
    - "Four DR4 papers on black holes and compact companions, searched for the star: arXiv:2612.30798, 2612.29369, 2612.29017, 2612.41239"
    - "arXiv, Zenodo, DataCite and OpenAlex (8 works) by name, and Zenodo and OpenAlex by topic: S stars with Gaia orbits, giants with heavier companions; Skydex list of findings"
  result: "We found no work that says the companion is the heavier star. Badgujar (2026, Zenodo 25821577) reports two other giants with probably heavier companions from DR4. Jorissen et al. (1998) call an A-type companion consistent with the mass function. The 1992 note and the 1995 NASA report on the ultraviolet spectra could not be opened beyond the abstract of the report. ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/hde-332077-heavier-companion/chart.csv", "x": "giant_mass", "y": ["companion_mass"], "line": ["equal"]}
    mode: "scatter"
    x_label: "Mass of the giant (Suns)"
    y_label: "Mass of the companion (Suns)"
    highlight_x: [3.09, 4.36]
    series:
      - label: "Companion, from the orbit"
        style: points
        points:
          [[1, 2.864], [1.25, 3.099], [1.5, 3.318], [1.75, 3.524], [2, 3.72], [2.25, 3.907], [2.5, 4.087], [2.75, 4.26], [3, 4.428], [3.25, 4.59], [3.5, 4.748], [3.75, 4.902], [4, 5.052], [4.25, 5.198], [4.5, 5.341], [4.75, 5.482], [5, 5.619], [5.25, 5.754], [5.5, 5.887], [5.75, 6.017], [6, 6.145], [6.25, 6.272], [6.5, 6.396], [6.75, 6.519], [7, 6.64]]
      - label: "Equal masses"
        style: line
        points:
          [[1, 1], [7, 7]]
---

## Plain-language summary
A red giant usually outweighs the unevolved star beside it, because heavier stars age faster. In HDE 332077 the giant is probably the lighter of the two.

## Introduction
S stars without technetium normally owe their odd chemistry to a companion that is now a white dwarf. HDE 332077 is an exception. Its orbit asks for a heavy companion, and the IUE satellite showed an A-type star. Without the tilt of the orbit the masses stayed open, although the 1998 orbit already meant a heavier companion for any giant below 5.0 Suns. The binary table of Gaia DR4 lists 3.7 Suns for the giant and 4.9 for the companion. We test how far that order depends on the tilt and on the mass of the giant.

## Methods
Gaia DR4 lists an orbit from its own velocities and a tilt from its positions. We combined them into one number: the giant mass at which both stars weigh the same. We computed it for 13 other S stars whose published orbit has the same period in DR4. We then fitted star models with dust to the IUE spectra, with 57 Peg, an S star with a known A6 companion, as the control.

## Results
The stars are equal at 6.3 +/- 0.2 Suns. An error in the tilt cannot undo this, since an edge-on orbit gives 5.1 +/- 0.1. DR4 gives the giant 3.1 to 4.4 Suns from its light. A second DR4 method allows up to 4.55, and a third gives 1.0, which would leave the companion at 2.9. For 3.1 to 4.55 Suns the companion has 4.5 to 5.4. For 12 other S stars the number is at most 0.41 Suns, so their companions are lighter.

The giant's size gives a second view. Gaia's estimate from its light is 241 to 267 Suns, and its line width allows up to 249. A star that large fits inside its share of the orbit (the Roche lobe) only if it has at least 4.0 to 5.4 Suns. Its light also varies every 334.7 days, close to half the orbit (333.0), as expected for a giant stretched by its neighbour.

Before looking at the ultraviolet spectra we asked whether one normal star could make that light. It can. Between 1700 and 3200 angstroms a star of 8000 to 8500 K fits with the usual dust law, and stars up to 17,000 K fit nearly as well with more dust. The control gives 8000 K.

## Discussion
A heavier star that has not yet become a giant suggests that the giant lost mass to it. The companion could also be a close pair, and then each of its stars could be lighter than the giant. We cannot tell these apart.

All these fits need more dust (E(B-V) of 0.6 or more) than the 0.42 that Gaia finds for the giant, so there may be dust or gas near the companion. Below 1700 angstroms the two measured bands contradict each other: one asks for a cool star, the other for a hot one. The temperature therefore stays open.

A giant above 6.3 Suns is not excluded by the orbit alone. Gaia's masses for it assume a star that never lost or gained gas. Its radius depends on models too, and the line width includes motions in its atmosphere. The giant looks about 1.7 milliarcseconds wide, wider than the radius of its orbit on the sky (1.2), so spots or large gas cells could shift the tilt slightly. The edge-on limit covers that.

HD 191589, the other S star with a visible A-type companion, gives 1.67 Suns. DR4 lists its giant at 0.8 to 1.2, so it may be a second case.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
