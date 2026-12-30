---
id: vvv-wit-10-vanished-a-second-time-in-2021-hendrik
name: 'VVV-WIT-10 vanished a second time in 2021, eight years after its known deep dimming'
short_description: 'NEOWISE: normal in February 2020, missing in all 25 exposures of 2021, back to normal in February 2022'
claim: 'VVV-WIT-10, known for a dimming of 2.5 to 3 mag at 2.1 micron in 2013 (Smith et al. 2021), dimmed again. In NEOWISE it is 0.3 mag fainter in August 2020 at both 3.4 and 4.6 micron, undetected in all 25 exposures of February and August 2021 (at least 2.9 mag fainter in stacked raw images) and back at its normal W1 = 12.2 in February 2022. SkyMapper z images also show the star from 2016 to 2020 but not in August 2021. If the event is periodic, the period is 7.7 to 8.1 years and the next dimming begins between December 2027 and September 2028.'
claim_type: discovery
status: candidate
kind: 'star with repeated deep dimming'
uat:
- Variable stars
- Eclipses
- Circumstellar disks
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/vvv-wit-10-vanished-a-second-time-in-2021-hendrik/context.jpg
  figure: findings/assets/vvv-wit-10-vanished-a-second-time-in-2021-hendrik/fig.webp
  cutouts:
  - src: findings/assets/vvv-wit-10-vanished-a-second-time-in-2021-hendrik/reihe.webp
    label: 'NEOWISE images at 3.4 micron, February 2019 to February 2022'
  cutout_label: 'VVV-WIT-10 in near-infrared light, north up, star in the box'
  fov_arcsec: 120
coords:
  ra_deg: 227.39084
  dec_deg: -59.64515
  epoch_mjd: 59340
identifiers:
- 'VVV-WIT-10'
- '2MASS J15093380-5938425'
summary_rows:
- label: 'normal brightness'
  value: 'W1 = 12.2, W2 = 12.2'
  dim: 'February 2014 to February 2020 and since February 2022'
- label: 'August 2020'
  value: '0.3 mag fainter in W1 and W2'
  dim: 'no color change'
- label: 'February and August 2021'
  value: 'detected in 0 of 25 exposures'
  dim: 'at least 2.9 mag fainter in stacked raw images'
- label: 'stacked raw images'
  value: '100, 62, 0, 0 and 95 percent of the light'
  dim: 'February 2020 to February 2022, from the search'
- label: 'SkyMapper, 0.9 micron'
  value: 'present in four images from 2016 to 2020, missing in August 2021'
  dim: 'image differences against the mean of the other dates; the 2021 residual equals the full light of the star, at 5 to 6 times the scatter'
- label: 'back to normal'
  value: 'July 2022'
  dim: 'VISTA at 2.1 micron, from the search'
- label: 'comparison stars'
  value: '39 stay steady'
  dim: 'from the search'
- label: 'earlier event'
  value: '2013, 2.5 to 3 mag at 2.1 micron'
  dim: 'VISTA; known, Smith et al. 2021'
- label: 'possible period'
  value: '7.7 to 8.1 years'
  dim: 'two events only; shorter fractions are excluded by the data in between'
reproduce:
  command: uv run --with numpy python findings/code/vvv-wit-10-vanished-a-second-time-in-2021-hendrik/reproduce.py
  files:
  - path: findings/code/vvv-wit-10-vanished-a-second-time-in-2021-hendrik/reproduce.py
    label: 'Prints detections and brightness per NEOWISE visit'
  - path: findings/code/vvv-wit-10-vanished-a-second-time-in-2021-hendrik/neowise.csv
    label: 'All NEOWISE detections within 25 arcsec'
  repo: null
  data_inputs: 'NEOWISE single exposures from IRSA; SkyMapper DR4 images; VVV photometry'
credit:
  observed_by: 'NASA NEOWISE; ESO VISTA (VVV); SkyMapper'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while searching long light curves for single stars that were dark for a year or more'
data:
  survey: 'NEOWISE'
  release: 'final data release, 2014 to 2024'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'OpenAlex full text by name'
  - 'Zenodo and arXiv by name'
  - 'NED and SIMBAD through a mirror'
  result: 'The star and its dimming of 2013 are known. No mention of a second dimming was found.'
reported_to: not yet
---

## Plain-language summary

In 2013 this star lost more than 90 percent of its light and came back. Eight years later it happened again: in 2021 it was missing from every infrared image. Something dark seems to pass in front of it, perhaps a companion with a huge disk of dust.

## Results

- **Clearly gone.** The star appears in nearly every exposure before and after, but in none of the 25 exposures of February and August 2021.
- **Not an image fault.** A neighbor 6 arcsec away keeps its brightness.
- **Two telescopes.** SkyMapper also misses the star in August 2021.
- **Almost opaque.** The depth at 3.4 micron in 2021 points to a nearly opaque screen or coarse grains, provided that both events were similarly deep. The first decline in August 2020 does not decide it.

## Discussion

- **Two events are not yet a period.** A third one would settle it.
- **Long for a disk.** Each event lasts about 1.4 years, some 18 percent of the possible period. That is too much for a stable disk on a circular orbit. An eccentric orbit or a trail of dust would be needed.
- **The course of the dimming** between the visits is unknown.

A yearly look in the near infrared from late 2027 on would catch the next event in time to take spectra during it.
