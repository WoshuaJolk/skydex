---
id: four-stripped-star-orbits-hendrik
name: 'Orbits of four probable stripped stars with heavy unseen companions'
short_description: 'SS 406, LS 1324, TYC 6558-2721-1 and TYC 9028-1282-1: orbits of 14.8 to 111.6 days from Gaia epoch spectra'
claim: 'The cataloged stars SS 406, LS 1324, TYC 6558-2721-1 and TYC 9028-1282-1 are binaries with periods of 111.6, 57.6, 48.17 and 14.83 days, measured from individual Gaia DR4 RVS spectra. The visible stars move with 73 to 85 km/s. The mass functions of about 7.0, 3.1, 1.9 and 0.7 solar masses require companions that are not directly seen in these spectra. The first three probably consist of a stripped star and a Be star with a disk, like LB-1 and HR 6819. The fourth is probably a stripped star with a companion of 2 to 3 solar masses. A black hole is not needed. No earlier orbit was found for any of them.'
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
  cutout: findings/assets/four-stripped-star-orbits-hendrik/context.jpg
  figure: findings/assets/four-stripped-star-orbits-hendrik/figure.webp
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
- 'TYC 6558-2721-1'
- 'Gaia DR4 5698288559376329728'
- 'TYC 9028-1282-1'
- 'Gaia DR4 5873978594694452864'
summary_rows:
- label: 'SS 406'
  value: 'period 111.6 +- 0.2 days, K = 84.5 +- 2.5 km/s'
  dim: 'mass function 7.0 solar masses; 10 usable visits; chi2 2.1 against 897 and 725 at half and twice the period'
- label: 'LS 1324'
  value: 'period 57.59 +- 0.03 days, K = 80 +- 3 km/s'
  dim: 'mass function 3.1 solar masses; 16 visits; chi2 41 against 773 and 1043'
- label: 'TYC 6558-2721-1'
  value: 'period 48.17 +- 0.02 days, K = 73 +- 2 km/s'
  dim: 'mass function 1.9 solar masses; 31 visits; RA 119.55264, Dec -25.12694'
- label: 'TYC 9028-1282-1'
  value: 'period 14.833 +- 0.001 days, K = 77 +- 2 km/s'
  dim: 'mass function 0.7 solar masses; 33 visits, two outliers; RA 223.43603, Dec -63.93739'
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
  command: uv run --with numpy python findings/code/four-stripped-star-orbits-hendrik/reproduce.py
  files:
  - path: findings/code/four-stripped-star-orbits-hendrik/reproduce.py
    label: 'Searches the periods in the velocity table'
  - path: findings/code/four-stripped-star-orbits-hendrik/velocities.csv
    label: 'Velocities of all four stars, relative to the mean spectrum'
  - path: findings/code/four-stripped-star-orbits-hendrik/ss406_spectra.csv
    label: 'Ten spectra of SS 406 around the nitrogen lines'
  - path: findings/code/four-stripped-star-orbits-hendrik/output.txt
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
  - 'VSX (the first three listed as Be or emission-line variables without a period); ASAS-SN variable catalog'
  - 'OpenAlex and Zenodo by names and Gaia numbers'
  - 'Gaia DR4 catalog of double stars and the DR4 list of OB stars with black hole candidates, arXiv 2612.10109'
  - 'Negueruela and Schurch 2006 (SS 406 suspected to contain a Be star and a B giant)'
  result: 'All four stars are cataloged. No orbit was found for any of them. For SS 406 the ASAS-SN catalog lists a brightness period of 55.93 days, half of the orbit.'
reported_to: not yet
---

## Plain-language summary

Four cataloged stars swing around companions that we do not see directly. Probably each companion once pulled most of the gas off the visible star. Three of the companions still spin inside a disk of that gas. In 2019 a similar pair, LB-1, was announced as a very heavy black hole. It was later explained more simply in this way.

## Methods

The search looked at individual Gaia RVS spectra of several million stars. For this entry I loaded the spectra of all four stars again and combined spectra taken within two days. For SS 406 I fitted three nitrogen lines near 8685 angstroms. For the others I compared each visit with the mean of the others, leaving out the calcium lines except for TYC 9028-1282-1. Periods up to 1500 days were tried without prior input.

## Results

One period stands out for each star. Half and twice the period fit far worse. The search also found signals at or near the same periods in the Gaia positions. For TYC 6558-2721-1 that signal is not unique there, since 75.9 days fits the positions equally well.

- **Disks.** In SS 406 and TYC 6558-2721-1 the double-peaked calcium emission hardly moves, so it belongs to the companion.
- **Ultraviolet.** TYC 6558-2721-1 is about 1.6 magnitudes brighter in GALEX than one star alone would be. This is direct light from a hot companion.
- **Nitrogen.** The nitrogen lines of TYC 9028-1282-1 are stronger than in all 132 comparison stars. This suggests former core material.

## Discussion

Reasons for caution:

- **Nature of the companions.** An ordinary star of 9 to 12 solar masses would give only a few percent of the light of SS 406 in this range. The companion is therefore not shown to be dark, and a black hole is neither shown nor excluded.
- **TYC 9028-1282-1.** A normal A star of about 2 solar masses explains the data as well as a dark companion. The stripped nature of the visible star is likely but not certain.
- **Masses.** They depend on the small motion of the emission lines and on models. They are estimates.
- **Velocities.** SS 406 has only ten usable visits. Emission from the disks can disturb the lines. For LS 1324 two methods gave 69 and 80 km/s, for TYC 6558-2721-1 65 to 74 km/s.

Spectra in blue light could show the lines of the companions.

## Corrections

- **2026-12-30:** For SS 406 the ASAS-SN catalog of variable stars (II/366) already lists a period of 55.927 days, almost exactly half of the orbit of 111.6 days, as a semiregular variable and not as a binary.
