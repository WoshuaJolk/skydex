---
id: quasar-j0039-2632-two-points-fading-in-step-hendrik
name: 'Quasar J0039-2632 is two points of light 0.12 arcseconds apart that fade in step'
short_description: 'Raw Gaia DR4 scans show two points; both lost at least a third of their light in five years (z = 2.57)'
claim: 'The cataloged quasar J0039-2632 (redshift about 2.57, G about 19.7) consists of two points of light 118 milliarcseconds apart. A fit of two points to the raw Gaia DR4 scans lowers chi2 per degree of freedom from 2.7 to 1.0. Over five years the points lost 39 and 33 percent of their light, with a correlation of 0.86, or 0.94 from July 2015 on. A gravitational lens is the most likely reading, two quasars 1 kpc apart the alternative. No earlier mention of the second point was found.'
claim_type: discovery
status: candidate
kind: 'gravitationally lensed quasar candidate'
uat:
- Quasars
- Strong gravitational lensing
- Double quasars
- Astrometry
- Light curves
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/quasar-j0039-2632-two-points-fading-in-step-hendrik/context.jpg
  figure: findings/assets/quasar-j0039-2632-two-points-fading-in-step-hendrik/figure.webp
  cutout_label: 'Legacy Surveys, north up, east left. The two points blend into one here'
  fov_arcsec: 60
coords:
  ra_deg: 9.89782
  dec_deg: -26.54398
  epoch_mjd: 57936
identifiers:
- 'WISEA J003935.48-263238.4'
- 'Gaia DR4 2343526055836615168'
summary_rows:
- label: 'separation'
  value: '118 mas'
  dim: 'the second point lies 105 mas east and 54 mas south of the first; brightness ratio 0.64'
- label: 'fit'
  value: 'chi2 per degree of freedom 2.67 with one point, 0.97 with two'
  dim: '509 CCD strips; none of 12 random quasars needs a second point'
- label: 'variability'
  value: 'correlation 0.86 over 19 epochs'
  dim: '0.94 for the 14 epochs after June 2015; two unrelated quasars reach that in at most 0.14 percent of simulations, over all epochs in at most 1.2 percent'
- label: 'steady second point'
  value: 'ruled out, chi2 481 for 18 degrees of freedom'
  dim: 'a fixed ratio of both points gives 67, and 26 for 13 after June 2015'
- label: 'redshift'
  value: 'about 2.57'
  dim: 'Lyman alpha, C IV and C III] in the Gaia spectrum; a catalog estimate of 2.21 does not fit'
reproduce:
  command: uv run --with numpy python findings/code/quasar-j0039-2632-two-points-fading-in-step-hendrik/reproduce.py
  files:
  - path: findings/code/quasar-j0039-2632-two-points-fading-in-step-hendrik/reproduce.py
    label: 'Fits one and two points to the raw scans, compares the light curves, finds the lines'
  - path: findings/code/quasar-j0039-2632-two-points-fading-in-step-hendrik/scans_j0039.csv
    label: 'Raw Gaia DR4 samples of J0039-2632, one row per CCD strip'
  - path: findings/code/quasar-j0039-2632-two-points-fading-in-step-hendrik/scans_random.csv
    label: 'The same for a random quasar'
  - path: findings/code/quasar-j0039-2632-two-points-fading-in-step-hendrik/profile.csv
    label: 'Light profile of a single point, measured from eight ordinary quasars'
  - path: findings/code/quasar-j0039-2632-two-points-fading-in-step-hendrik/light_curves_j0039.csv
    label: 'Brightness of both points at 18 epochs'
  - path: findings/code/quasar-j0039-2632-two-points-fading-in-step-hendrik/gaia_spectrum.csv
    label: 'Gaia DR4 mean spectrum'
  repo: null
  data_inputs: 'Gaia DR4 epoch images (window samples), epoch photometry and mean spectra'
credit:
  observed_by: 'ESA/Gaia/DPAC; Legacy Surveys (image)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a search for quasars whose Gaia position moves
data:
  survey: 'Gaia, Legacy Surveys'
  release: Gaia DR4; Legacy Surveys DR10
  usage_rules: Public Gaia data; reduced extract and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror (no entry) and NED (WISE entry only)'
  - 'OpenAlex and Zenodo by name'
  result: 'Quasar candidate known, second point not described as far as we found. Gaia DR3 (2.588) and Gaia DR4 (2.572) already give the right redshift.'
reported_to: not yet
---

## Plain-language summary

Every quasar flickers in its own way, like a fingerprint. This one shows two points next to each other with the same flicker. Both lost about a third of their light in five years. Most likely it is one quasar, and a mass in front of it bends its light so that we see it twice.

## Methods

The search looked for quasars in Gaia DR4 whose position moves or shifts with brightness, and took the raw one-dimensional scans of the noticeable ones apart. I checked this object with separately written code. The profile of a single point comes from eight ordinary quasars. Then I fitted one and two points to every strip, with free position, brightness and background each time. Only the separation and the ratio are common to all strips.

The light curves use the scans along the line through both points and come straight from the raw counts. Gaia's G magnitudes can't be used, because they miss part of the light of such a double, depending on the scan angle. The Gaia telescopes also lost up to 21 percent of the light before June 2015. I measured that loss with 28 ordinary quasars and divided it out.

## Results

One point fails, two points fit down to the noise. Both points fade together from 2016 to 2019. The search got the same separation with its own code.

An extended patch of light fits worse than two points, according to the search.

## Discussion

- **Lens.** One quasar seen twice explains the matching fading. For an Einstein radius near 59 mas the lens needs roughly 1e9 solar masses, as in the center of a small galaxy.
- **Two quasars.** Independent quasars can fade alike by chance. The search looked at hundreds of objects, which makes such a coincidence more likely.
- **Shared errors.** Both points are measured in the same scans, so a calibration error moves both. From the scatter of the ordinary quasars that is about 2.5 percent, far below the changes seen here.

There is no spectrum of each point, no sharp image and no sign yet of a galaxy in front. One Hubble image and separate spectra would settle it.

## Corrections

- **2026-12-30:** The redshift of about 2.57 is not new. Gaia DR3 gives 2.588, Gaia DR4 2.572 and Yang and Shen 2023 (J/ApJS/264/9) 2.60. New is only the second point.
