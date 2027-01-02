---
id: matlas-dwarfs-distances-from-desi
name: "Ten MATLAS Dwarf Galaxies Lie at 89 to 220 Mpc, and Six Share the Velocity of Their Assumed Host"
short_description: "DESI spectra give distances to 16 small galaxies: 10 in the background and 6 near their assumed host"
claim: "Redshifts from public DESI spectra, linked to 16 galaxies of the MATLAS dwarf list that had none in NED, SIMBAD or the MATLAS follow-up papers. Ten are at 6,100 to 14,800 km/s, or 89 to 220 Mpc, and so are background galaxies, 2.3 to 16.5 times farther than the assumed host (12 to 40 Mpc). None is clearly brighter than absolute magnitude -18 in g, so they are still small galaxies. Six have velocities within 310 km/s of the assumed host, as expected for satellites. The redshifts are DESI's own, public since 2025, and our line fits agree with them. New here is only the link to the MATLAS names."
claim_type: audit
kind: catalogue-test
batch_count: 16
uat:
  - "Dwarf galaxies"
  - "Redshift surveys"
  - "Galaxy distances"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2027-01-01"
identifiers:
  - "MATLAS-306"
  - "MATLAS-1525"
  - "MATLAS-2207"
  - "MATLAS-819"
  - "MATLAS-2107"
  - "MATLAS-1810"
  - "MATLAS-1666"
  - "MATLAS-355"
  - "MATLAS-1443"
  - "MATLAS-99"
  - "MATLAS-518"
  - "MATLAS-1759"
  - "MATLAS-1405"
  - "MATLAS-1421"
  - "MATLAS-2119"
  - "MATLAS-315"
summary_rows:
  - label: "In the background"
    value: "10 galaxies"
    dim: "89 to 220 Mpc; hosts at 12 to 40 Mpc"
  - label: "At the velocity of the host"
    value: "6 galaxies"
    dim: "within 310 km/s"
  - label: "Control: published redshifts"
    value: "45 of 47 agree"
    dim: "within 300 km/s; both others are radio velocities"
  - label: "Control: lines moved on purpose"
    value: "2 of 2,400 pass"
    dim: "same rule, wrong wavelengths"
reproduce:
  command: "python3 findings/code/matlas-dwarfs-distances-from-desi/check.py"
  files:
    - path: findings/code/matlas-dwarfs-distances-from-desi/galaxies.csv
      label: "28 galaxies with positions, hosts and verdicts"
    - path: findings/code/matlas-dwarfs-distances-from-desi/spectra_background_1.csv
      label: "DESI spectra of six background galaxies, up to 7300 Angstrom"
    - path: findings/code/matlas-dwarfs-distances-from-desi/spectra_background_2.csv
      label: "DESI spectra of the other four"
    - path: findings/code/matlas-dwarfs-distances-from-desi/spectra_at_host.csv
      label: "DESI spectra of the 6 galaxies at their host, up to 7000 Angstrom"
    - path: findings/code/matlas-dwarfs-distances-from-desi/controls.csv
      label: "47 members with a published redshift"
    - path: findings/code/matlas-dwarfs-distances-from-desi/chart.csv
      label: The numbers in the chart
    - path: findings/code/matlas-dwarfs-distances-from-desi/check.py
      label: "Fits the 16 spectra again and recomputes the numbers (numpy and scipy, under a minute)"
  data_inputs: "MATLAS list from VizieR J/MNRAS/506/5494 (table 1, with the 2025 correction) at the IDIA mirror; DESI DR1 redshift catalogue (data.desi.lbl.gov) and spectra (NOIRLab SPARCL); Legacy Surveys DR9 photometry (Astro Data Lab); host velocities from NED. Read on 2027-01-01."
credit:
  observed_by: "DESI, CFHT (MATLAS) and the DESI Legacy Imaging Surveys"
  measured_by: "MATLAS list: Habas et al. (2020) and Poulain et al. (2021). Spectra and redshifts: DESI Collaboration. Line fits by the author."
  found_by: "Link between the list and the spectra by Tim Swanson (@collectrix), with AI assistance disclosed below."
data:
  survey: "DESI"
  release: "DR1"
  usage_rules: "DESI DR1 is public (CC BY 4.0). This research used data from the Dark Energy Spectroscopic Instrument, the SPARCL and Astro Data Lab services of NSF NOIRLab, NED, and SIMBAD and VizieR (CDS) through the IDIA mirrors."
known_check:
  date: "2027-01-01"
  sources:
    - "NED and SIMBAD within 6 arcsec of each galaxy, NED also within 2 arcmin"
    - "Heesters et al. (2023), arXiv:2305.04593; Mueller et al. (2025), arXiv:2411.06795; Southon et al. (2025), arXiv:2507.01362; Lee et al. (2026), arXiv:2612.11140"
    - "DESI DR1 dwarf galaxy catalogue v1.0 (file opened, matched by target number)"
    - "SDSS DR17 spectra through Astro Data Lab"
    - "arXiv, Zenodo, DataCite, one web search and the Skydex index"
  result: "DESI's redshifts of all 16 are public, and 14 of them (all but MATLAS-315 and 2107) are also in the DESI DR1 dwarf galaxy catalogue, without MATLAS names. We found no one linking them to the MATLAS members, and no other redshift. HyperLEDA refused our query, and NASA ADS was not searched."
reported_to: "not yet"
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/matlas-dwarfs-distances-from-desi/chart.csv", "x": "host_velocity", "y": ["background", "at_host"], "line": ["equal"]}
    mode: "scatter"
    x_label: "Velocity of the assumed host (km/s)"
    y_label: "Velocity of the listed dwarf (km/s)"
    series:
      - label: "In the background"
        style: points
        points:
          [[1051, 13701], [1163, 6865], [1807, 14090], [1877, 7255], [2059, 12262], [2403, 14840],
           [2407, 7135], [2653, 7285], [2792, 6146], [3219, 8334]]
      - label: "At the velocity of the host"
        style: points
        points:
          [[1781, 1769], [1905, 2009], [2764, 2938], [2822, 2518], [2822, 2518], [2832, 2788]]
      - label: "Same velocity as the host"
        style: line
        points:
          [[1051, 1051], [3219, 3219]]
---

## Plain-language summary
The MATLAS survey took very deep pictures around massive nearby galaxies and listed 2,210 small, faint galaxies in those fields. Most have no measured distance, so each is given the distance of the big galaxy in its field, and the team says clearly that some will turn out to be farther away. Their own follow-up supports the approach: of 65 dwarfs measured with the MUSE instrument, 51 lie within the distance range of the survey. DESI has since taken spectra of some members for other reasons. We linked DESI's redshifts to the list and checked each spectrum ourselves. Ten galaxies lie in the background, and six have nearly the same velocity as their big neighbour.

## Methods
We matched the list to DESI DR1 within 3 arcsec and kept spectra without a pipeline warning: 220 galaxies. The rule, written before we opened a spectrum:

- **Redshift.** A blind scan with 14 lines, without DESI's templates, finds two or more lines at 5 sigma, within 300 km/s of DESI's value.
- **Right object.** The fibre is within 1.5 arcsec of the centre of the listed galaxy, checked on the image.
- **Background.** Above 5,000 km/s and more than 1,000 km/s beyond the assumed host. **Near the host:** within 500 km/s.

Of 75 secure galaxies, 47 have a published redshift from elsewhere, and 45 agree. With every line moved to a wrong wavelength, 2 of 2,400 scans passed.

**Stricter step, added afterwards.** A second AI agent fetched and measured the spectra again. MATLAS-170, 968 and 1529 show only one clear line, with a weak sulphur line beside it, and were taken out. The 16 that remain have strong lines in two separate parts of the spectrum.

**Seen before.** DESI's redshifts were known to us before the rule was written, and eight of the ten background galaxies came from an earlier look at the same data. That look asked whether the list has more background galaxies than its authors state, and found no sign of it. This entry is about single galaxies and gives no rate. DESI also prefers galaxies with bright emission lines.

## Results

**In the background**

| Galaxy | Velocity (km/s) | Distance (Mpc) | Assumed host, distance (Mpc) | Absolute g |
|---|---|---|---|---|
| MATLAS-306 | 6,146 | 89 | NGC 1289, 38.4 | -16.9 |
| MATLAS-1525 | 6,865 | 100 | NGC 4753, 22.9 | -16.4 |
| MATLAS-2207 | 7,135 | 104 | NGC 7710, 34.0 | -16.8 |
| MATLAS-819 | 7,255 | 106 | NGC 3458, 30.9 | -16.5 |
| MATLAS-2107 | 7,285 | 106 | PGC 56772, 39.5 | -15.4 |
| MATLAS-1810 | 8,334 | 122 | NGC 5557, 38.8 | -16.0 |
| MATLAS-1666 | 12,262 | 181 | UGC 8876, 33.9 | -17.0 |
| MATLAS-355 | 13,701 | 203 | NGC 2549, 12.3 | -18.0 |
| MATLAS-1443 | 14,090 | 208 | NGC 4623, 17.4 | -16.8 |
| MATLAS-99 | 14,840 | 220 | NGC 524, 23.3 | -17.9 |

At the distance of the host these galaxies would have absolute magnitudes of -11.4 to -15.1. At their own distance they are about two to six magnitudes brighter, and still small galaxies.

**At the velocity of the assumed host**

| Galaxy | Velocity (km/s) | Assumed host, velocity (km/s) |
|---|---|---|
| MATLAS-518 | 1,769 | NGC 2852, 1,781 |
| MATLAS-1759 | 2,009 | NGC 5500, 1,905 |
| MATLAS-1405 | 2,518 | PGC 42549, 2,822 |
| MATLAS-1421 | 2,518 | PGC 42549, 2,822 |
| MATLAS-2119 | 2,788 | NGC 6278, 2,832 |
| MATLAS-315 | 2,938 | PGC 16060, 2,764 |

These are good satellite candidates, but not proven to be bound, or to belong to this host and not to another galaxy nearby. MATLAS-1405 and 1421, for example, are closer in velocity to NGC 4602 (2,539 km/s) in the same region. The hosts have similar velocities: of our 11 nearby galaxies, about four would lie within 400 km/s of a host picked at random.

**Not counted.** MATLAS-242, 908, 1159, 2097 and 2108 have secure redshifts but lie about 900 to 1,800 km/s from their assumed host. For MATLAS-314 and 2153 the fibre is off the centre. MATLAS-338 and 1739 differ from a published radio velocity. Eleven more from the earlier look may be background too, but show too few strong lines.

## Limits
- Velocities are good to about 50 km/s. Distances assume pure cosmic expansion with a Hubble constant of 70, which is rough for the nearer group.
- A small galaxy can hide another one behind it. Against that we have only an image and one spectrum. The weakest case is MATLAS-1443, a faint round galaxy with a small bright centre that gives much of the light in the fibre; centre and outskirts have the same colour, which fits one galaxy.
- Two strong lines alone are weak evidence: with moved lines, 5 per cent of spectra without real lines pass. Agreement with DESI's redshift makes the result secure, so the two readings are not fully independent.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from large language models (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
