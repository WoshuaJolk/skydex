---
id: nsv-4926-short-outbursts-micronova-candidate-hendrik
name: 'NSV 4926: seven outbursts of about half a day and a 1208-second pulse, a micronova candidate'
short_description: 'A known variable with outbursts lasting half a day and a steady 20.1-minute pulse'
claim: 'The known variable NSV 4926 (ASASSN-16nk) shows seven outbursts in TESS sectors 9, 10, 63, 90, 100 and 110. They stay above a tenth of the peak for 10 to 26 hours and above half of it for only 2 to 7 hours. In quiet times the star pulses with a steady period of 1208.1 s. Together with the known X-ray emission this fits a magnetic white dwarf turning once in 20 minutes. The outbursts may be micronovae, small nuclear explosions near the magnetic pole. Accretion bursts are not excluded.'
claim_type: discovery
status: candidate
kind: 'micronova candidate'
uat:
- Cataclysmic variable stars
- DQ Herculis stars
- Stellar flares
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/nsv-4926-short-outbursts-micronova-candidate-hendrik/context.jpg
  figure: findings/assets/nsv-4926-short-outbursts-micronova-candidate-hendrik/outbursts.webp
  cutout_label: 'The star in the box, SkyMapper survey, north up'
  fov_arcsec: 120
coords:
  ra_deg: 159.8139
  dec_deg: -49.051
  epoch_mjd: 60739
identifiers:
- 'NSV 4926'
- 'HV 8296'
- 'ASASSN-16nk'
- '2SXPS J103915.3-490302'
- 'Gaia DR4 5364403368050904576'
summary_rows:
- label: 'outbursts in TESS'
  value: '7, between March 2019 and December 2026'
  dim: 'the first is cut by a data gap'
- label: 'time above a tenth of the peak'
  value: '10 to 26 hours'
  dim: ''
- label: 'time above half of the peak'
  value: '2 to 7 hours'
  dim: ''
- label: 'pulse period'
  value: '1208.1 s in sectors 99, 100 and 111'
  dim: '27 to 34 times the median amplitude'
- label: 'Gaia'
  value: 'median G = 17.2, brightest value 14.1'
  dim: ''
reproduce:
  command: uv run --with numpy python findings/code/nsv-4926-short-outbursts-micronova-candidate-hendrik/reproduce.py
  files:
  - path: findings/code/nsv-4926-short-outbursts-micronova-candidate-hendrik/reproduce.py
    label: 'Measures height and length of the outbursts and the pulse period'
  - path: findings/code/nsv-4926-short-outbursts-micronova-candidate-hendrik/outbursts.csv
    label: 'The seven outbursts in TESS images, light above the quiet level'
  - path: findings/code/nsv-4926-short-outbursts-micronova-candidate-hendrik/quiet_s99.csv
    label: 'TESS sector 99 without outburst, slow trends removed'
  - path: findings/code/nsv-4926-short-outbursts-micronova-candidate-hendrik/quiet_s100.csv
    label: 'TESS sector 100, slow trends removed'
  - path: findings/code/nsv-4926-short-outbursts-micronova-candidate-hendrik/quiet_s111.csv
    label: 'TESS sector 111, slow trends removed'
  - path: findings/code/nsv-4926-short-outbursts-micronova-candidate-hendrik/gaia_g.csv
    label: 'Gaia DR4 single measurements'
  repo: null
  data_inputs: 'TESS full-frame images and target cutouts; Gaia DR4 epoch photometry; Swift X-ray catalog'
credit:
  observed_by: 'TESS; Gaia; Swift'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), search for short repeated outbursts'
data:
  survey: 'TESS'
  release: 'public images, 2019 to 2026'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror'
  - 'VSX'
  - 'list of known intermediate polars'
  - 'OpenAlex and arXiv'
  result: 'Cataloged as a variable since the Harvard plates and as a dwarf nova with outbursts of 3 magnitudes in VSX. No report of the short duration, the 1208-second pulse or a magnetic white dwarf was found (31 Dec 2026). Swift pointed at the star nine times in 2025, so another team may be working on it.'
reported_to: not yet
---

## Plain-language summary

This star flares up to more than ten times its brightness and is back to normal within about a day. Micronovae look like this: gas piles up at the magnetic pole of a white dwarf and ignites. Only about eight stars are known for them.

## Results

- **Outbursts on the star.** In the TESS images the extra light sits on the star in all seven cases.
- **A steady pulse.** The same period is the strongest signal in three separate sectors.

## Discussion

- **Other causes.** Outbursts of the gas disk or bursts of infalling gas can look similar. Experts still argue about how to tell them apart.
- **No spectrum.** The magnetic white dwarf is inferred from X-rays, pulse and outbursts.
- **Energy.** It depends on the distance, which is uncertain by about a quarter, and was not used as an argument here.

A spectrum and X-ray data during an outburst would settle the case.
