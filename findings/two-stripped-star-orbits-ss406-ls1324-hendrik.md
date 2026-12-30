---
id: two-stripped-star-orbits-ss406-ls1324-hendrik
name: 'SS 406 and LS 1324: orbits of two probable stripped stars with heavy unseen companions'
short_description: 'Orbits of 111.6 and 57.6 days from Gaia epoch spectra, similar to LB-1 and HR 6819'
claim: 'The known emission-line stars SS 406 and LS 1324 are binaries with periods of 111.6 and 57.6 days, measured from individual Gaia DR4 RVS spectra. The visible stars move with 85 and 80 km/s. The mass functions of about 7.0 and 3.1 solar masses require heavy companions that are not directly seen. Both probably consist of a stripped star and a Be star with a disk, like LB-1 and HR 6819. A black hole is not needed. No earlier orbit was found for either star.'
claim_type: discovery
status: candidate
kind: 'stripped star binaries'
uat:
- Spectroscopic binary stars
- Be stars
- Stellar evolution
- Emission line stars
- Close binary stars
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/two-stripped-star-orbits-ss406-ls1324-hendrik/context.jpg
  figure: findings/assets/two-stripped-star-orbits-ss406-ls1324-hendrik/figure.webp
  cutout_label: 'LS 1324 (RA 143.477776, Dec -54.554301) in DECaPS color, north up, east left'
  fov_arcsec: 60
coords:
  ra_deg: 280.195356
  dec_deg: -5.680629
  epoch_mjd: 57936
identifiers:
- 'SS 406'
- 'Gaia DR4 4253473896214500096'
- 'LS 1324'
- 'Gaia DR4 5308928058635868928'
- 'Wray 15-399'
summary_rows:
- label: 'SS 406'
  value: 'period 111.6 +- 0.2 days, K = 84.5 +- 2.5 km/s'
  dim: 'mass function 7.0 solar masses; 10 usable visits; chi2 2.1 against 897 and 725 at half and twice the period'
- label: 'LS 1324'
  value: 'period 57.59 +- 0.03 days, K = 80 +- 3 km/s'
  dim: 'mass function 3.1 solar masses; 16 visits; chi2 41 against 773 and 1043'
- label: 'independent period'
  value: 'ASAS-SN lists 55.93 days in brightness for SS 406'
  dim: 'half of the orbit, as expected for a slightly stretched star'
- label: 'companion of SS 406'
  value: 'roughly 9 to 13 solar masses'
  dim: 'preliminary, from the mass function and the small motion of the calcium emission'
- label: 'not checked'
  value: 'ADS and all SDSS-V and DESI spectra'
  dim: 'SIMBAD answered only part of the time'
reproduce:
  command: uv run --with numpy python findings/code/two-stripped-star-orbits-ss406-ls1324-hendrik/reproduce.py
  files:
  - path: findings/code/two-stripped-star-orbits-ss406-ls1324-hendrik/reproduce.py
    label: 'Searches the periods in the velocity table'
  - path: findings/code/two-stripped-star-orbits-ss406-ls1324-hendrik/velocities.csv
    label: 'Velocities of both stars, relative to the mean spectrum'
  - path: findings/code/two-stripped-star-orbits-ss406-ls1324-hendrik/ss406_spectra.csv
    label: 'Ten spectra of SS 406 around the nitrogen lines'
  - path: findings/code/two-stripped-star-orbits-ss406-ls1324-hendrik/output.txt
    label: 'Printed output of the script'
  repo: null
  data_inputs: 'Gaia DR4 RVS epoch spectra'
credit:
  observed_by: 'Gaia (ESA); DECaPS (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a search of individual Gaia RVS spectra
data:
  survey: 'Gaia DR4'
  release: Gaia DR4 (December 2026)
  usage_rules: Derived values, parts of public spectra and small images; no raw files included
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch and pull request texts'
  - 'VSX (both listed as Be variables without a period); ASAS-SN variable catalog'
  - 'OpenAlex and Zenodo by names and Gaia numbers'
  - 'Gaia DR4 catalog of double stars and the DR4 list of OB stars with black hole candidates, arXiv 2612.10109'
  - 'Negueruela and Schurch 2006 (SS 406 suspected to contain a Be star and a B giant)'
  result: 'Both stars are known. No orbit was found for either of them.'
reported_to: not yet
---

## Plain-language summary

Two long-known stars swing around heavy companions that we do not see directly. Probably each companion once pulled most of the gas off the visible star and now spins fast inside a disk of that gas. In 2019 a similar pair, LB-1, was announced as a very heavy black hole. It was later explained more simply in this way.

## Methods

The search looked at 289 million individual Gaia RVS spectra of 7.7 million stars. For this entry I loaded the spectra of both stars again and combined spectra taken within two days. For SS 406 I fitted three nitrogen lines near 8685 angstroms. For LS 1324 I compared each visit with the mean of the others, leaving out the calcium lines. Periods from 2 to 1500 days were tried without prior input.

## Results

One period stands out for each star. Half and twice the period fit far worse. The search also found the same periods in the Gaia positions of both stars (111.56 and 57.60 days). In SS 406 the double-peaked calcium emission hardly moves, so it belongs to the companion.

## Discussion

Reasons for caution:

- **Nature of the companions.** An ordinary star of 9 to 12 solar masses would give only a few percent of the light of SS 406 in this range. The companion is therefore not shown to be dark, and a black hole is neither shown nor excluded.
- **Masses.** They depend on the small motion of the emission lines and on models. They are estimates.
- **Few visits.** SS 406 has only ten usable visits.
- **LS 1324.** Emission from the disk can disturb the velocities. Two methods gave 69 and 80 km/s, which changes the mass function from about 2 to 3.

Spectra in blue light could show the lines of the companions.
