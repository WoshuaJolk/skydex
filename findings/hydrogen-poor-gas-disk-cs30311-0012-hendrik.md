---
id: hydrogen-poor-gas-disk-cs30311-0012-hendrik
name: 'BPS CS 30311-0012: a known star with a disk of metal gas that shows almost no hydrogen'
short_description: 'Double-peaked calcium emission, iron and magnesium lines, strong infrared excess and a 39.4-day cycle'
claim: 'The known star BPS CS 30311-0012 (Gaia DR4 3718095055765579136) is probably surrounded by a rotating gas disk in which calcium, iron and magnesium shine but hydrogen is almost absent. The calcium triplet has two peaks in the Gaia RVS mean spectrum and, independently, in a LAMOST spectrum of 2018. H-alpha emission is only about 1 angstrom, against about 15 angstroms in each calcium line. The star also has a strong infrared excess and a brightness cycle of about 39.4 days. No earlier description of this disk was found. A lithium line in the LAMOST spectrum suggests that the star is young.'
claim_type: discovery
status: candidate
kind: 'star with hydrogen-poor circumstellar gas disk'
uat:
- Circumstellar disks
- Circumstellar gas
- Emission line stars
- Infrared excess
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-29'
viewer: figure
images:
  cutout: findings/assets/hydrogen-poor-gas-disk-cs30311-0012-hendrik/context.webp
  figure: findings/assets/hydrogen-poor-gas-disk-cs30311-0012-hendrik/figure.webp
  cutout_label: Pan-STARRS color image, north up, east left; the star is saturated
  fov_arcsec: 60
coords:
  ra_deg: 201.342806
  dec_deg: 6.007862
  epoch_mjd: 58162
identifiers:
- 'BPS CS 30311-0012'
- 'Gaia DR4 3718095055765579136'
- '2MASS J13252237+0600290'
- 'CSS 110212:132522+060028'
summary_rows:
- label: 'calcium triplet'
  value: 'emission of about 15 angstroms per line, two peaks'
  dim: 'LAMOST, 13 February 2018; peaks about 150 km/s apart in the Gaia RVS mean spectrum'
- label: 'other emission lines'
  value: 'Mg I with Fe II near 5172, Fe II 4925 and 5318, O I 7776'
  dim: 'LAMOST, signal-to-noise about 20'
- label: 'hydrogen'
  value: 'H-alpha emission 0.7 +- 0.2 angstroms, H-beta in absorption'
  dim: 'one LAMOST spectrum'
- label: 'infrared excess'
  value: 'smooth, from 1.2 to 22 micrometers'
  dim: '2MASS and AllWISE; the source moves with the star'
- label: 'brightness cycle'
  value: '39.3 to 39.6 days'
  dim: 'strongest period in ZTF g, r, i and in Gaia G; 13.6 to 15.8 mag in ZTF r'
- label: 'distance and motion'
  value: '229 pc, 107 km/s across the sky'
  dim: 'Gaia DR4; about 210 pc above the Galactic plane'
- label: 'brightness for its color'
  value: 'about 1.7 mag too faint for a main-sequence star'
  dim: 'absolute G = 7.7; dust in front of the star is a possible reason'
- label: 'not checked'
  value: 'SIMBAD could not be checked'
  dim: 'the 2026 paper on HD 152384 was read only as an abstract'
reproduce:
  command: uv run --with numpy python findings/code/hydrogen-poor-gas-disk-cs30311-0012-hendrik/reproduce.py
  files:
  - path: findings/code/hydrogen-poor-gas-disk-cs30311-0012-hendrik/reproduce.py
    label: Recomputes the numbers from the tables
  - path: findings/code/hydrogen-poor-gas-disk-cs30311-0012-hendrik/lamost.csv
    label: 'LAMOST spectrum 645311235, three wavelength ranges'
  - path: findings/code/hydrogen-poor-gas-disk-cs30311-0012-hendrik/gaia_rvs.csv
    label: 'Gaia DR4 RVS mean spectrum; wavelength scale shifted so that the calcium lines are centered'
  - path: findings/code/hydrogen-poor-gas-disk-cs30311-0012-hendrik/photometry.csv
    label: 'ZTF nightly medians and Gaia G per visit'
  - path: findings/code/hydrogen-poor-gas-disk-cs30311-0012-hendrik/sed.csv
    label: 'Brightness from visible light to 22 micrometers'
  - path: findings/code/hydrogen-poor-gas-disk-cs30311-0012-hendrik/output.txt
    label: Printed output of the script
  repo: null
  data_inputs: 'Gaia DR4, LAMOST DR10, ZTF DR22, 2MASS, AllWISE'
credit:
  observed_by: 'Gaia (ESA); LAMOST; Zwicky Transient Facility; WISE (NASA)'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: Hendrik (@Ginandstocks) with Claude (Anthropic), in a search for stars with too much infrared light
data:
  survey: 'Gaia DR4, LAMOST, ZTF, AllWISE'
  release: Gaia DR4 (December 2026)
  usage_rules: Derived values, parts of public spectra and small images; no raw files included
known_check:
  date: '2026-12-29'
  sources:
  - 'Skydex main branch and pull request texts'
  - 'Transient Name Server, public copy; VSX (listed as a variable of unknown type); ASAS-SN variable catalog (listed as YSO, probability 0.5)'
  - 'OpenAlex, arXiv, Zenodo by all names'
  - 'Norris et al. 1999 (candidate metal-poor star); Pelisoli et al. 2025, arXiv 2505.04693 (listed as YSO after Gagne et al. 2015, no spectrum described in the parts read)'
  - 'van den Ancker et al. 2021, arXiv 2105.08327 (HD 152384, the closest known relative)'
  result: 'The star is known. No description of the gas disk, its lack of hydrogen or the 39.4-day cycle was found. SIMBAD could not be checked.'
reported_to: not yet
---

## Plain-language summary

This star has been in catalogs for decades. Its light shows that a disk of gas turns around it. The disk glows in calcium, iron and magnesium, but hydrogen, by far the most common element in space, hardly shows. Such disks can form when solid bodies are ground up or evaporate. Only a few are known.

## Methods

The star stood out in a search for stars with too much infrared light. I downloaded the LAMOST spectrum, the Gaia RVS mean spectrum and the ZTF and Gaia light curves again and measured lines and periods with separate code.

## Results

The three calcium lines have two peaks in both spectra, as expected from a rotating disk. In LAMOST each has an equivalent width of about 15 angstroms. H-alpha reaches only 0.7 +- 0.2 angstroms and H-beta is in absorption. Hydrogen is therefore present in the star itself but hardly visible in the disk.

The strongest period is 39.3 to 39.6 days in four separate data sets. Neither half nor twice this value fits comparably well. The scatter around the cycle is large. The star also became fainter overall between 2018 and 2024.

## Discussion

The closest known relative is HD 152384, an A-type star about 5 million years old with a ring of metal gas. Some white dwarfs have similar gas disks. This star fits neither group well.

Reasons for caution:

- **Hydrogen.** The visible-light measurement comes from one spectrum with a signal-to-noise ratio of about 20. H-alpha may vary, and weak emission can be hidden by absorption in the star.
- **Age.** The LAMOST spectrum shows a line at 6708 angstroms with 0.6 +- 0.1 angstroms, which fits lithium. Cool stars keep lithium this strong only for about 20 million years, so a young star is now the likeliest reading, and the literature lists it as a young object. It would be unusual: far from any star-forming region and fast. The line rests on one spectrum.
- **Type of star.** LAMOST gives F3, which is probably wrong. Lines of calcium, iron and potassium in the same spectrum fit a cooler star, roughly type K. That also explains the color without much dust.
- **Gaia velocity scale.** The absolute wavelength scale of the Gaia spectrum was not usable, only distances between peaks.

A high-resolution spectrum covering H-alpha and lithium would test the lack of hydrogen and the age.

## Corrections

- **2026-12-30:** Lithium line added, "age not measured" removed, and the catalog type F3 marked as unreliable. An independent check gives 0.71 +- 0.09 angstroms for the lithium line, my own code 0.6 +- 0.1. The gas disk itself holds.
