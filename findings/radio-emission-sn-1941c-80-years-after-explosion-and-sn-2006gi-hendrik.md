---
id: radio-emission-sn-1941c-80-years-after-explosion-and-sn-2006gi-hendrik
name: 'Radio emission from SN 1941C almost 80 years after the explosion, and probably from SN 2006gi'
short_description: 'LOFAR shows point sources of 0.7 and 0.8 mJy at 144 MHz on two old supernovae without a reported radio detection'
claim: 'LoTSS images at 144 MHz show compact sources at two old supernovae. At SN 1941C in NGC 4136 the source has 0.7 mJy, 76 to 80 years after the explosion, and lies about 0.2 arcsec from the known optical and X-ray remnant. Fesen and Weil (2020) stated that no radio detection had been reported and that one was to be expected. At SN 2006gi (type Ib) in NGC 3147 the source has 0.76 mJy, 11 to 17 years after the explosion. H II regions cannot explain either. SN 1941C is very likely detected; for SN 2006gi a background source stays possible.'
claim_type: discovery
status: candidate
kind: 'radio emission of old supernovae'
uat:
- Supernovae
- Supernova remnants
- Radio continuum emission
- Core-collapse supernovae
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/radio-emission-sn-1941c-80-years-after-explosion-and-sn-2006gi-hendrik/context.jpg
  figure: findings/assets/radio-emission-sn-1941c-80-years-after-explosion-and-sn-2006gi-hendrik/sn1941c.webp
  cutouts:
  - src: findings/assets/radio-emission-sn-1941c-80-years-after-explosion-and-sn-2006gi-hendrik/sn2006gi.webp
    label: 'SN 2006gi: visible light, 144 MHz and 3 GHz'
  cutout_label: 'Both host galaxies, SDSS and Pan-STARRS, north up. The supernovae were in the boxes'
  fov_arcsec: 240
coords:
  ra_deg: 182.33762
  dec_deg: 29.90883
  epoch_mjd: 58849
identifiers:
- 'SN 1941C'
- 'SN 2006gi'
- 'NGC 4136'
- 'NGC 3147'
summary_rows:
- label: 'SN 1941C (182.33762 +29.90883), 144 MHz'
  value: '0.67 and 0.70 mJy per beam, noise 0.10'
  dim: 'LoTSS DR2 and DR3, own fits; unresolved'
- label: 'SN 1941C, position'
  value: '0.2 arcsec from the optical remnant'
  dim: 'LoTSS against Gaia agrees within 0.1 arcsec in this field'
- label: 'SN 1941C, 3 GHz'
  value: '0.09 +- 0.06 mJy, no detection'
  dim: 'mean of four VLASS passes; spectral index steeper than about -0.4'
- label: 'SN 1941C, luminosity'
  value: 'about 8e25 erg/s/Hz at 144 MHz'
  dim: 'for 9.7 Mpc'
- label: 'SN 2006gi (154.19494 +73.44067), 144 MHz'
  value: '0.76 mJy per beam, noise 0.09'
  dim: 'LoTSS DR3, own fit; unresolved, position error about 0.3 arcsec'
- label: 'SN 2006gi, 3 GHz'
  value: '0.15 to 0.22 mJy, 2.6 to 3.3 sigma'
  dim: 'two separate measurements of four VLASS passes'
- label: 'SN 2006gi, luminosity'
  value: 'about 1.7e27 erg/s/Hz at 144 MHz'
  dim: 'for 42.7 Mpc'
- label: 'chance'
  value: '6 compact matches within 1.5 arcsec at 1055 old supernovae, 0.18 expected'
  dim: 'four of the six are known radio supernovae; the limit for compact was chosen afterwards, without it 9 against 1.55'
reproduce:
  command: uv run --with numpy python findings/code/radio-emission-sn-1941c-80-years-after-explosion-and-sn-2006gi-hendrik/reproduce.py
  files:
  - path: findings/code/radio-emission-sn-1941c-80-years-after-explosion-and-sn-2006gi-hendrik/reproduce.py
    label: 'Fits brightness, width and position in the LOFAR cutouts'
  - path: findings/code/radio-emission-sn-1941c-80-years-after-explosion-and-sn-2006gi-hendrik/sn1941c_lotss_dr2.csv
    label: 'SN 1941C, LoTSS DR2 cutout'
  - path: findings/code/radio-emission-sn-1941c-80-years-after-explosion-and-sn-2006gi-hendrik/sn1941c_lotss_dr3.csv
    label: 'SN 1941C, LoTSS DR3 cutout'
  - path: findings/code/radio-emission-sn-1941c-80-years-after-explosion-and-sn-2006gi-hendrik/sn2006gi_lotss_dr3.csv
    label: 'SN 2006gi, LoTSS DR3 cutout'
  repo: null
  data_inputs: 'LoTSS DR2 and DR3 images; VLASS; Legacy Surveys; J-PLUS H alpha image'
credit:
  observed_by: 'LOFAR (LoTSS team); NRAO; SDSS and Pan-STARRS (images)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), while comparing old outbursts with modern radio surveys'
data:
  survey: 'LoTSS'
  release: 'LoTSS DR2 and DR3'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'NED (SIMBAD through a mirror)'
  - 'OpenAlex and arXiv, including Fesen and Weil 2020 (arXiv 1910.07723)'
  result: 'Both supernovae are known. SN 1941C has a known X-ray and optical remnant; the authors of the 2020 paper knew of no radio detection. No radio detection of SN 2006gi was found either.'
reported_to: not yet
---

## Plain-language summary

What happens in the centuries between a fresh supernova and an old remnant is hardly known, because few supernovae outside our galaxy have been seen in radio light at such an age. The place of SN 1941C still sends out radio waves almost 80 years later. Astronomers had predicted this but not seen it.

## Methods

The search compared the places of 1055 old supernovae in nearby galaxies with LoTSS. I measured the public LOFAR images of both again with separate code. A second check calibrated positions against Gaia and tested other origins of the light.

## Results

- **Points, not clouds.** Both sources are as narrow as the 6 arcsec beam.
- **SN 1941C stands out in its galaxy.** Only two other places in NGC 4136 are as bright. 54 H II regions there, up to 25 times brighter in H alpha, stay below 0.25 mJy.
- **SN 2006gi is far out** in its galaxy. None of 5980 comparison places at the same distance from the center is as bright.

## Discussion

- **One secure frequency each.** Both spectra are poorly known. The limits at 3 GHz fit a remnant.
- **SN 2006gi could be a background source.** There is no deep radio image from before 2006, and the source has not faded measurably. A very faint blue streak runs from the spot about 4 arcsec to the north; it may be a piece of a spiral arm or a distant galaxy.
- **A bright remnant.** SN 2006gi would be roughly ten times as luminous as Cassiopeia A.

A VLA image at 1 to 2 GHz should show SN 1941C at about 0.2 mJy.
