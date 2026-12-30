---
id: at-1994ar-radio-counterpart
name: AT 1994ar
short_description: A forgotten flash of January 1994 in a nearby dwarf galaxy left a radio source that has since faded away
claim: 'Candidate: FIRST J111124.0+261426, a radio source that faded more than tenfold at 1.4 GHz between 1995 and 2021, is the counterpart of the January 1994 transient AT 1994ar, 0.1 arcsec away in a star-forming dwarf galaxy at z = 0.004 (17 to 21 Mpc). Together they fit a core-collapse supernova. No earlier report of the link was found.'
claim_type: link
kind: radio-transient
uat:
- Core-collapse supernovae
- Radio transient sources
- Dwarf galaxies
moving: false
discoverer: Misha Sychoff (@misha-sychoff)
discovered_date: '2026-12-30'
viewer: data-plot
images:
  cutouts:
  - {src: findings/assets/at-1994ar-radio-counterpart/red_1992.webp, label: 'Palomar red plate, April 1992'}
  - {src: findings/assets/at-1994ar-radio-counterpart/blue_1994.webp, label: 'Palomar blue plate, 16 January 1994'}
  - {src: findings/assets/at-1994ar-radio-counterpart/sdss_g_2004.webp, label: 'SDSS g band, 2004'}
  fov_arcsec: 144
  survey: auto
  figure: null
  figure_caption: null
coords: {ra_deg: 167.85031, dec_deg: 26.24079, epoch_mjd: 49368}
identifiers: [AT 1994ar, 'FIRST J111124.0+261426', 'LAMOST J111124.07+261426.8', 'NVSS 111123+261432']
summary_rows:
- {label: flash, value: 'B_J = 14.1 on 1994-01-16', dim: 'ordinary 18th-magnitude galaxy in April 1992 and April 1995'}
- {label: radio then, value: '6.53 ± 0.14 mJy on 1995-11-18', dim: 'FIRST, 1.4 GHz, a point; NVSS 5.0 ± 0.5 mJy, 1993 to 1996'}
- {label: radio now, value: 'below 0.6 mJy on 2021-01-02', dim: 'RACS-mid, 1.37 GHz; VLASS below 0.4 mJy at 3 GHz in 2019, 2021 and 2024'}
- {label: distance, value: 17 to 21 Mpc, dim: 'LAMOST z = 0.0038 and 0.0040, two spectra with strong emission lines'}
- {label: at that distance, value: 'M_B = -17.1 to -17.5; radio 2.3 to 3.5e27 erg/s/Hz', dim: 'blue plate and 1.4 GHz, no extinction correction'}
- {label: search, value: '642 transients before 1996 inside FIRST', dim: '3 within 2 arcsec of a source; 2 of them faded, this one and SN 1979C'}
reproduce:
  command: null
  files:
  - {path: findings/code/at-1994ar-radio-counterpart/radio.csv, label: 'Radio fluxes and 3 sigma limits in the chart'}
  - {path: findings/code/at-1994ar-radio-counterpart/optical.csv, label: 'Optical magnitudes with plates and dates'}
  repo: null
  data_inputs: 'DSS2 and SDSS images (CDS), USNO-B1, APASS DR9, FIRST and NVSS catalogues (VizieR), RACS (CSIRO), VLASS quick look images (CADC), LoTSS DR3 (ASTRON), LAMOST spectra 219202183 and 389613138'
credit:
  observed_by: 'Palomar Observatory (POSS-II), VLA (NRAO), ASKAP (CSIRO), LOFAR (ASTRON), LAMOST, SDSS'
  measured_by: 'Survey catalogues; plate photometry and limits by Misha Sychoff with Claude (Anthropic)'
  found_by: 'Flash: AT 1994ar, Galaxy Zoo. Radio fading: Jacob West-Roberts (Skydex). Link between them: Misha Sychoff with Claude (Anthropic)'
data:
  survey: 'DSS2, FIRST, NVSS, RACS, VLASS, LoTSS, LAMOST'
  release: 'DSS2, FIRST 14Dec17, RACS-low and RACS-mid DR1, VLASS 1.2 to 3.2, LoTSS DR3, LAMOST DR5'
  usage_rules: 'Public data. The Digitized Sky Survey was produced at STScI from plates of the Palomar Observatory Sky Survey.'
known_check:
  date: '2026-12-30'
  sources: ['Rochester supernova list (D. Bishop)', 'VizieR supernova catalogue', 'SIMBAD', 'OpenAlex', 'DataCite and Zenodo', 'Skydex']
  result: 'The Rochester list has the flash as AT 1994ar, type unknown, host z = 0.004, without a radio source. The radio fading is on Skydex without the flash. Not checked: the TNS page itself.'
viewer_data:
  plot:
    made_from: {"file": "findings/code/at-1994ar-radio-counterpart/radio.csv", "x": "year", "y": ["flux_mjy"], "by": "status", "log": "y"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Radio flux (mJy)"
    y_log: true
    series:
      - label: "Detected"
        style: points
        points:
          [[1995.88, 6.53]]
      - label: "Not seen (3 sigma limit)"
        style: points
        points:
          [[2019.31, 0.8], [2019.43, 0.4], [2021.01, 0.6], [2021.77, 0.4], [2024.53, 0.4]]
---

## Plain-language summary

On 16 January 1994 a Palomar plate caught a bright star where only a faint dwarf galaxy had been. It is listed today as AT 1994ar, type unknown. The same spot held a radio source in 1995, and that source has since gone. A star that explodes inside gas it shed earlier can produce both.

## Introduction

An old supernova without a spectrum can still be recognised by its radio glow. I looked for sources that FIRST and NVSS saw in the 1990s and that RACS and VLASS no longer see. Of 316,000 FIRST sources 27 passed. Two are well known, J1419+3940 ([Law et al. 2018](https://doi.org/10.3847/2041-8213/aae5f3)) and J1533+2727 ([Ravi et al. 2022](https://doi.org/10.3847/1538-4357/ac2b33)). The third is this one. Jacob West-Roberts had noticed its fading before me ([Skydex](https://skydex.org/first-j0911-5158-vanished-dwarf-galaxy-radio)), but set it aside as a distant active galaxy because of a photometric redshift of 0.157.

## Methods

I compared the Palomar plates of the field, measured the flash against APASS stars on the same plate, and matched all 642 transients before 1996 in David Bishop's supernova list that fall inside FIRST with its sources. Radio limits are three times the local noise.

## Results

| Date | Light | Radio |
|---|---|---|
| April 1992 | 18.1, red plate | |
| 1993 to 1996 | | 5.0 ± 0.5 mJy, 1.4 GHz, NVSS |
| 16 January 1994 | **14.1, blue plate** | |
| 22 April 1995 | 17.8, blue plate | |
| 18 November 1995 | | **6.53 ± 0.14 mJy**, 1.4 GHz, FIRST |
| 2004 | 18.6, SDSS g | |
| 22 April 2019 | | below 0.8 mJy, 0.89 GHz, RACS |
| 2 January 2021 | | below 0.6 mJy, 1.37 GHz, RACS |
| 2019, 2021, 2024 | | below 0.4 mJy, 3 GHz, VLASS |

The object of 1994 has the profile of a star of its brightness, so it is no plate flaw. It sits within 0.3″ of the galaxy and of the radio source.

Three of the 642 transients lie within 2″ of a FIRST source. One is SN 1979C, a known radio supernova. One is SN 1963X, whose source is still there today. The third is AT 1994ar, 0.07″ away.

Two LAMOST spectra show strong Hα, [O III] and four more lines at z = 0.0038 and 0.0040. The ratios ([N II]/Hα = 0.03, [O III]/Hβ = 2.2 to 2.5) and an Hα equivalent width of 60 to 80 Å are those of a small galaxy forming stars, not of an active nucleus. At 17 to 21 Mpc the flash reached at least M = −17.1 to −17.5, which is normal for a supernova. For comparison, SN 1979C, by then 16 years old, had 5.2 mJy in the same survey at about 16 Mpc.

## Discussion

There is no spectrum of the flash, so "supernova" rests on its brightness, its place among young stars, and the radio. A star torn apart by a small black hole (as proposed for J1533+2727) or an off-axis gamma-ray burst (as proposed for J1419+3940) is not excluded, but in such a galaxy it is much less likely. The explosion happened between April 1992 and 16 January 1994, probably within months before the plate. LoTSS shows 0.31 ± 0.08 mJy at 144 MHz, either from the galaxy or from the last of the remnant.

Two things would settle it: other plates or amateur photographs from the winter of 1993/94, which would give the light curve, and a deep radio image.

The search, the measurements and this text were made together with Claude, an AI model by Anthropic.
