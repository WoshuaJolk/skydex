---
id: double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik
name: 'J1708+1629 very likely shows one quasar four times through a gravitational lens; J1309-0412 is a close double'
short_description: 'Raw Gaia DR4 scans show four points in a lens pattern at J1708+1629 and two points at J1309-0412'
claim: 'J1708+1629 (Gaia DR4 4547610024112302208, z 2.26) consists of four points of light within 0.8 arcsec. The two bright ones, 156 mas apart, vary together over 28 epochs with a correlation of 0.92, and the same gas outflow covers both. A third point has 10 to 12 percent and a fourth about 4 percent of their light. A simple lens model fits all four places and predicts the faintness of the fourth. One quasar seen four times through a gravitational lens is the likely reading. Gaia DR4 itself lists the first three points as separate sources without interpreting them; the fourth point, the common variation and the lens are new as far as found. J1309-0412 (Gaia DR4 3683993973212485376, z 1.28) has two points 174 mas apart; lens or physical pair stays open.'
claim_type: discovery
status: candidate
kind: 'gravitationally lensed quasar candidate'
batch_count: 2
uat:
- Quasars
- Strong gravitational lensing
- Double quasars
- Broad-absorption line quasar
- Light curves
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-30'
viewer: figure
images:
  cutout: findings/assets/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/j1708_context.jpg
  figure: findings/assets/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/j1708_figure.webp
  cutouts:
  - src: findings/assets/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/j1309_figure.webp
    label: 'J1309-0412: average Gaia scan along the line through both points, and brightness of both over five years'
  - src: findings/assets/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/j1309_context.jpg
    label: 'J1309-0412 in the Legacy Surveys, 60 arcsec wide, north up'
  - src: findings/assets/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/j1708_four_images.webp
    label: 'J1708+1629: the third and fourth point, and their share of the light over time'
  cutout_label: 'J1708+1629, Legacy Surveys, north up. The two points blend into one here'
  fov_arcsec: 60
coords:
  ra_deg: 257.0584
  dec_deg: 16.4937
  epoch_mjd: 57936
identifiers:
- 'Gaia DR4 4547610024112302208'
- 'Gaia DR4 3683993973212485376'
summary_rows:
- label: 'J1708+1629 (257.05840 +16.49370), separation'
  value: '156 mas'
  dim: 'the second point lies 14 mas east and 155 mas north of the first; brightness ratio 0.70'
- label: 'J1708+1629, third point'
  value: '10 to 12 percent of the light of the first two'
  dim: '289 mas east and 419 mas south of the first; 28 sigma; at mirrored and turned places at most 1 percent'
- label: 'J1708+1629, fourth point'
  value: 'about 4 percent of the light of the first two'
  dim: '628 mas east and 126 mas north of the first; 10 sigma'
- label: 'J1708+1629, lens model'
  value: 'chi2 1.9 for 1 degree of freedom, Einstein radius 0.39 arcsec'
  dim: 'singular isothermal ellipsoid, axis ratio 0.46; predicts 3.7 percent for the fourth point'
- label: 'J1708+1629, fit'
  value: 'chi2 per degree of freedom 4.08 with one point, 1.30 with two'
  dim: '792 CCD strips; a random quasar needs no second point'
- label: 'J1708+1629, variability'
  value: 'correlation 0.92 over 28 epochs'
  dim: 'two unrelated quasars reach that in fewer than 1 in 1000 simulations'
- label: 'J1708+1629, shared outflow'
  value: '4 percent of the light left in C IV, 11 percent in N V and Ly alpha'
  dim: 'DESI DR1; covering only the first point would leave about 40 percent'
- label: 'J1708+1629, gas in front'
  value: 'Mg II at z 1.698, 0.37 +- 0.05 and 0.14 +- 0.04 Angstrom'
  dim: 'rest equivalent widths, DESI DR1; possibly from the lens galaxy'
- label: 'J1309-0412 (197.26353 -4.21280), separation'
  value: '174 mas'
  dim: '128 mas east and 118 mas south; brightness ratio 0.49; chi2 2.02 with one point, 0.84 with two'
- label: 'J1309-0412, variability'
  value: 'correlation 0.66 over 12 epochs'
  dim: 'unrelated quasars reach that in 2 to 8 percent of simulations'
- label: 'J1309-0412, gas in front'
  value: 'Mg II at z 0.848, 1.04 and 0.71 Angstrom'
  dim: 'rest equivalent widths, errors 0.08, DESI DR1'
reproduce:
  command: uv run --with numpy python findings/code/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/reproduce.py
  files:
  - path: findings/code/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/reproduce.py
    label: 'Fits one and two points to the raw scans, compares the light curves, measures the absorption'
  - path: findings/code/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/four_images.py
    label: 'Measures the third and fourth point of J1708+1629 with control places and fits the lens model'
  - path: findings/code/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/scans_j1708.csv
    label: 'Raw Gaia DR4 samples of J1708+1629, one row per CCD strip'
  - path: findings/code/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/scans_j1309.csv
    label: 'The same for J1309-0412'
  - path: findings/code/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/scans_random.csv
    label: 'The same for a random quasar'
  - path: findings/code/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/profile.csv
    label: 'Light profile of a single point, measured from eight ordinary quasars'
  - path: findings/code/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/light_curves_j1708.csv
    label: 'Brightness of both points of J1708+1629'
  - path: findings/code/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/light_curves_j1309.csv
    label: 'Brightness of both points of J1309-0412'
  - path: findings/code/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/desi_j1708.csv
    label: 'DESI DR1 spectrum of J1708+1629, 3850 to 5250 and 7480 to 7640 Angstrom'
  - path: findings/code/double-quasars-j1708-1629-likely-lens-and-j1309-0412-hendrik/desi_j1309.csv
    label: 'DESI DR1 spectrum of J1309-0412, 4700 to 5300 Angstrom'
  repo: null
  data_inputs: 'Gaia DR4 epoch images (window samples); DESI DR1 spectra'
credit:
  observed_by: 'ESA/Gaia/DPAC; DESI; Legacy Surveys (images)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), in a search for quasars whose image changes shape with the scan direction'
data:
  survey: 'Gaia, DESI'
  release: 'Gaia DR4; DESI DR1'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-30'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror and NED'
  - 'VizieR lens catalogs'
  - 'OpenAlex, arXiv and Zenodo'
  result: 'SIMBAD has no entry for either. NED lists only the infrared sources. Gaia DR4 lists J1708+1629 as up to three separate sources (gaia_source_environment: 19.56, 20.02 and 20.90 mag), without calling it a lens; it is missing in the list of 63 lens candidates from the Gaia lens catalog (arXiv 2612.05683). For J1309-0412 that table has no second source. No description as a lens and no mention of the fourth point was found.'
reported_to: not yet
---

## Plain-language summary

A large mass between us and a quasar can bend its light onto two paths. We then see the same quasar twice, or even four times, and all images flicker alike. J1708+1629 shows that: two bright points with the fingerprint of the same gas, and two faint ones just where a lens would put them. The second object, J1309-0412, is just as close a double, but the evidence for a lens is weaker.

## Methods

The search looked for quasars whose Gaia image depends on the scan direction. I checked both with separately written code: one and two points fitted to every raw scan, with free position, brightness and background each time. Only separation and ratio are common to all scans. The profile of a single point comes from eight ordinary quasars.

The light curves come from the raw counts. A loss of light in the Gaia telescopes before June 2015, measured with 28 ordinary quasars, is divided out. One faulty visit of J1708+1629 in March 2015 is left out, because both points drop by 1.5 mag for a single scan pair. From mid-2016 on alone, where the correction plays no role, the correlation is still 0.87, which unrelated quasars reach in fewer than 1 in 100 simulations. A separate check with 34 neighboring stars finds a common scatter of only 2 percent per visit, far too little to imitate the changes.

For the two faint points of J1708+1629 the two bright ones, the background and a small shift were fitted to every scan, and the rest was compared with the profile of a single point. The same was done at places where nothing should be. The lens model was fitted to the four places only, not to the brightness.

## Results

- **J1708+1629.** One point fails, two points fit much better, though not quite down to the noise. The C IV trough is blueshifted and almost black. If the gas stood in front of the first point alone, the light of the second would fill the trough to about 40 percent. The third and fourth point are clearly above the control places. The third follows the brightness of the quasar over the years; for the fourth this is only partly shown. A weak Mg II pair at redshift 1.698 comes from a galaxy in between, which could be the lens.
- **J1309-0412.** Two points fit down to the noise. The DESI spectrum shows one quasar at redshift 1.277, no lines of a star, and Mg II and Fe II of a galaxy in front at 0.848.

## Discussion

- **Lens or pair, J1708+1629.** The ratio of both points varies between about 0.55 and 0.85. Stars in the lens galaxy or a delay between the images can cause that. The third point is fainter than the simple model says (12 instead of 20 percent), and the model needs a very flat mass or a neighbor galaxy that pulls as well. A faint star that happens to lie at the third place would not flicker along. The twelve separate magnitudes that Gaia itself lists for the third point do not follow the first two (correlation 0.15), probably because of their stray light; the measurement from the raw scans does (0.997 in seven time bins, according to the search). A chance position of the fourth point fits the model as well in only about 0.5 percent of simulated cases.
- **Lens or pair, J1309-0412.** The search looked at hundreds of objects, so a chance correlation of 0.66 is not surprising. As two quasars they would be about 1.5 kpc apart.
- **The gas in front of J1309-0412 proves nothing.** Magnesium absorption of this strength is common in front of quasars.

No lens galaxy has been seen. No time delay could be measured. There is no spectrum of each point and no sharp image yet. Because the four images are so close together, the lens would be a light galaxy, which is what makes the system useful for weighing dark matter. One Hubble image or adaptive optics would show the lens galaxy or its absence.
