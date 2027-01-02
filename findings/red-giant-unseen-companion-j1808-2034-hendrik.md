---
id: red-giant-unseen-companion-j1808-2034-hendrik
name: 'Red giant in a 52-day orbit around an unseen companion of about 4 to 6 solar masses'
short_description: 'Velocities and brightness agree; a black hole is possible but not proven'
claim: 'The red giant Gaia DR4 4094164247651404928 moves in a 52.06-day orbit with about 78 km/s. Its brightness varies at exactly half this period, with minima when giant and companion are in line, as expected for a star stretched by a close companion. The mass function is about 2.6 solar masses (range 1.7 to 3.8). The companion probably has 4 to 6 solar masses and is not seen in the light of the system. It may be a black hole. Two close stars of about 2 solar masses each are not excluded.'
claim_type: discovery
status: candidate
kind: 'red giant with unseen companion'
uat:
- Spectroscopic binary stars
- Ellipsoidal variable stars
- Red giant stars
- Black holes
- Compact objects
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/red-giant-unseen-companion-j1808-2034-hendrik/context.jpg
  figure: findings/assets/red-giant-unseen-companion-j1808-2034-hendrik/figure.webp
  cutout_label: 'Pan-STARRS color image, north up, east left'
  fov_arcsec: 60
coords:
  ra_deg: 272.07621
  dec_deg: -20.580099
  epoch_mjd: 57936
identifiers:
- 'Gaia DR4 4094164247651404928'
- '2MASS J18081830-2034486'
summary_rows:
- label: 'orbit'
  value: '52.06 days, K = 78 +- 2 km/s'
  dim: 'period from brightness; the velocities alone give 52.18 days without prior input'
- label: 'mass function'
  value: '2.6 solar masses'
  dim: 'range 1.7 to 3.8 over three methods'
- label: 'brightness'
  value: 'period 26.03 days, half amplitude about 0.08 mag'
  dim: 'Gaia G, BP, RP and ZTF g, r'
- label: 'giant'
  value: '4250 to 4500 K, about 28 solar radii, probably about 1.1 solar masses'
  dim: 'from colors, distance and orbit; model dependent'
- label: 'distance'
  value: 'about 3.2 kpc'
  dim: 'Gaia DR4 parallax 0.314 +- 0.018 mas'
- label: 'not checked'
  value: 'ADS and all SDSS-V and DESI spectra; no ultraviolet image exists'
  dim: 'SIMBAD answered only part of the time'
reproduce:
  command: uv run --with numpy python findings/code/red-giant-unseen-companion-j1808-2034-hendrik/reproduce.py
  files:
  - path: findings/code/red-giant-unseen-companion-j1808-2034-hendrik/reproduce.py
    label: 'Searches the periods in velocities and brightness'
  - path: findings/code/red-giant-unseen-companion-j1808-2034-hendrik/velocities.csv
    label: '18 velocities, relative to the mean spectrum'
  - path: findings/code/red-giant-unseen-companion-j1808-2034-hendrik/photometry.csv
    label: 'Nightly brightness from Gaia and ZTF'
  - path: findings/code/red-giant-unseen-companion-j1808-2034-hendrik/output.txt
    label: 'Printed output of the script'
  repo: null
  data_inputs: 'Gaia DR4 RVS epoch spectra and epoch photometry, ZTF DR22'
credit:
  observed_by: 'Gaia (ESA); Zwicky Transient Facility; Pan-STARRS (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a search of individual Gaia RVS spectra
data:
  survey: 'Gaia DR4, ZTF'
  release: Gaia DR4 (December 2026)
  usage_rules: Derived values, parts of public spectra and small images; no raw files included
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch and pull request texts'
  - 'VSX, ASAS-SN and ZTF variable catalogs (not listed there); ATLAS lists only the 26-day variation'
  - 'OpenAlex and Zenodo by names and Gaia number, including recent papers on dormant black holes in Gaia DR4'
  - 'Gaia DR4 catalog of double stars'
  result: 'The star is cataloged. No orbit and no description of the companion was found. The ATLAS catalog of 2018 lists the brightness rhythm of 26.07 and 51.97 days.'
reported_to: not yet
---

## Plain-language summary

This giant star circles something heavy that we cannot see. The companion pulls the giant into an egg shape, so it looks brighter twice per orbit. The companion could be a black hole. It could also be a tight pair of ordinary stars whose light is lost in the glow of the giant.

## Methods

The search looked at 289 million individual Gaia RVS spectra of 7.7 million stars. For this entry I loaded the spectra of the star again, combined spectra taken within two days and compared each visit with the mean of the others. The brightness was measured from Gaia and ZTF data.

## Results

The velocities give 52.18 days without prior input. Half and twice this period fit far worse. The brightness repeats every 26.03 days in five bands. The minima fall when the giant stands in front of or behind the companion. The search also found a period of 51.98 days in the Gaia positions.

## Discussion

Reasons for caution:

- **Scatter.** The spectra are noisy and the velocities scatter about three times more than their errors. The mass function is uncertain.
- **Two hidden stars.** Two A-type stars of about 2 solar masses each could weigh as much as the companion and stay hidden. The brightness changes are about equally strong in blue and red light, a weak hint of extra blue light.
- **Mass of the giant.** It follows from its size and the orbit, not from a direct measurement.

An ultraviolet image or a sharp spectrum in blue light could decide between the two explanations.

## Corrections

- **2026-12-30:** The brightness rhythm was already cataloged. Heinze et al. 2018 (J/AJ/156/241) list ATO J272.0762-20.5801 with periods of 26.073 and 51.973 days in the class NSINE. Orbit and companion are not mentioned there.
