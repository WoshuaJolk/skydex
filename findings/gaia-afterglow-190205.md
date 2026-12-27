---
id: gaia-afterglow-190205
name: 'A light that faded by 2.2 magnitudes in six hours, first seen by Gaia an hour after a gamma-ray burst'
short_description: A light first seen 64 minutes after a gamma-ray burst in February 2019, where deep images show nothing to r 24.3
claim: 'On 2019-02-05 Gaia DR4 1893517047765503872, a point of light at a place blank to r about 24.3, faded from G 18.36 to 20.51 in 6 hours. Gaia first saw it 1.07 hours after a gamma-ray burst that Konus-Wind and INTEGRAL had recorded at 06:55:23 UT. Mars Odyssey counts show a weak signal (about 4 sigma, searched for with the shape of the burst) within about 1 s of the arrival time that the Gaia position demands, out of a possible range of 777 s either way. The chance that an unrelated burst fits this well is 1 in 2,400 to 4,500 for the four fading sources we checked; this does not count that we picked this source by hand. Whether the light belongs to the burst is open: a single power law counted from the burst does not fit the fade, and a rare giant flare of an unseen red dwarf is not excluded. We found no published position for this burst. There is no spectrum, distance or X-ray detection.'
claim_type: 'measurement: fast fading light found in archive data (no prior report found as of 2026-12-26)'
kind: fast fading transient
uat:
- Gamma-ray bursts
- Transient sources
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-afterglow-190205/figure.webp
  figure_caption: 'Top: Gaia G on 5 February 2019; grey bars are passes that recorded nothing (limit between G 20 and 20.7). The blue curves join each pair of points by a power law counted from the burst; they are not a fit. Second: the burst at Konus-Wind, read from the published plot; gaps are bins that could not be read. Third: Mars Odyssey counts, moved by the delay that the Gaia position demands. Bottom: the Konus shape searched for in the Mars Odyssey counts at every possible delay; the gap is a gap in the data.'
coords:
  ra_deg: 331.190222
  dec_deg: 28.599983
  epoch_mjd: 58519.333
identifiers:
- Gaia DR4 1893517047765503872
summary_rows:
- label: Fade
  value: G 18.36, 19.32, 20.51
  dim: 1.07, 2.84 and 7.07 hours after the burst
- label: Burst
  value: 2019-02-05 06:55:23 UT, 24 s long
  dim: Konus-Wind waiting-mode list; not the events of 09:24 and 22:30 UT that day
- label: Delay at Mars Odyssey
  value: -486.5 ± 1.3 s measured
  dim: -487.5 s demanded by the Gaia position
- label: Unrelated pair fitting this well
  value: chance 1 in 9,000 to 18,000
  dim: 1 in 2,400 to 4,500 for the four fades checked
reproduce:
  command: 'cd findings/code/gaia-afterglow-190205/ && uv run --with numpy python recheck.py'
  files:
  - path: findings/code/gaia-afterglow-190205/README.md
    label: What each file is, where the raw data are, how separate calculations compare
  - path: findings/code/gaia-afterglow-190205/recheck.py
    label: Recomputes fade, delay, strength, sky share, chance and ATLAS numbers from the tables
  - path: findings/code/gaia-afterglow-190205/make_figure.py
    label: Draws the figure
  - path: findings/code/gaia-afterglow-190205/gaia_passes.csv
    label: The six Gaia passes of that day
  - path: findings/code/gaia-afterglow-190205/chance_pairs.csv
    label: Sixteen other pairs of a Gaia flash and a burst, the same test
  - path: findings/code/gaia-afterglow-190205/konus_curve.csv
    label: Konus-Wind count rates read from the published plot
  - path: findings/code/gaia-afterglow-190205/mars_odyssey_counts.csv
    label: Mars Odyssey HEND outer scintillator, 0.25 s counts
  - path: findings/code/gaia-afterglow-190205/odyssey_orbit.csv
    label: Position of Mars Odyssey around Mars
  - path: findings/code/gaia-afterglow-190205/control_bursts.csv
    label: Ten bursts of known position, the same test
  - path: findings/code/gaia-afterglow-190205/atlas_exposures.csv
    label: ATLAS difference-image flux at the place, 5,126 exposures, 2015 to 2026
  - path: findings/code/gaia-afterglow-190205/integral_counts.csv
    label: INTEGRAL SPI-ACS, 1 s counts
  - path: findings/code/gaia-afterglow-190205/swift_counts.csv
    label: Swift BAT, 1.6 s counts in four energy bands
  - path: findings/code/gaia-afterglow-190205/geometry.json
    label: Where the spacecraft and Mars were
  repo: null
  data_inputs: Public data, listed under data. The raw files are not attached.
credit:
  observed_by: ESA Gaia (DPAC); Konus-Wind (Ioffe Institute); INTEGRAL SPI-ACS; Mars Odyssey HEND; Swift BAT; Fermi GBM; DESI Legacy Imaging Surveys; ATLAS
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. The burst itself was found and listed by the Konus-Wind team (waiting-mode search by D. Svinkin and colleagues) and the Interplanetary Network.
data:
  survey: Gaia DR4; Konus-Wind; Mars Odyssey; INTEGRAL; Swift; Fermi; DESI Legacy Imaging Surveys; ATLAS; ZTF
  release: 'Gaia DR4 epoch photometry, on-board detections and all-source tables; Konus-Wind waiting-mode list for 2019 (Ioffe Institute); Mars Odyssey raw HEND data, ODY-M-GRS-2-EDR-V1.0 (doi:10.17189/1519560), 2019-02-05 and the days of the control bursts; INTEGRAL SPI-ACS, revolution 2053; Swift BAT rates, observation 00032898189; Fermi GBM position file of 2019-02-05; Wind orbit files (wi_or_pre) from NASA SPDF; Legacy Surveys images of 2014 to 2018; ATLAS forced photometry, October 2015 to December 2026; ZTF light curves of a neighbouring star, from the SNAD mirror'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Konus-Wind: Aptekar et al. 1995, Ioffe Institute; waiting-mode events: Svinkin et al., in preparation, and Tsvetkova et al. 2021 (arXiv:2012.14849). HEND: I. Mitrofanov and the HEND team; instrument suite: Boynton et al. 2004; NASA PDS Geosciences Node. Wind orbit: NASA Space Physics Data Facility (CDAWeb). INTEGRAL SPI-ACS: von Kienlin et al. 2003. Swift BAT: Barthelmy et al. 2005. Fermi GBM: Meegan et al. 2009. INTEGRAL, Swift and Fermi files via NASA HEASARC. Legacy Surveys: Dey et al. 2019. ATLAS: Tonry et al. 2018, Smith et al. 2020, Heinze et al. 2018, Shingles et al. 2021. ZTF: Bellm et al. 2019; light curves via SNAD (Malanchev et al. 2023), alerts via ALeRCE (Förster et al. 2021). GRBweb: Coppin et al. 2020. This project has made use of the data of the Interplanetary Network (ssl.berkeley.edu/ipn3/index.html), previously maintained by K. Hurley.'
known_check:
  date: '2026-12-26'
  sources:
  - NASA ADS full text (by Gaia number, burst date and position name); arXiv; Zenodo; GitHub code
  - All 46,475 GCN circulars; Interplanetary Network master list and map directory (Berkeley); Ioffe Institute list of triangulated bursts
  - Skydex entries and pull requests; ALeRCE (ZTF alerts); AAVSO VSX; NED; Gaia DR3; Pan-STARRS, CatWISE and Swift 2SXPS (VizieR, Harvard mirror)
  - 'Asked on 2026-12-24: Gaia DR4 table of science alerts; OpenAlex; GRBweb'
  result: 'The burst is in the network lists as a confirmed cosmic event seen by Konus-Wind and INTEGRAL and not by Fermi. The Berkeley list, compiled in 2021, leaves its Mars (MO) and Swift columns blank for this burst, which it defines as data not examined. We found no position, triangulation map or circular for it, no optical counterpart, and no report of the Gaia source. Not checked: SIMBAD (offline), Transient Name Server (needs an account).'
reported_to: not yet
---

## Plain-language summary
On 5 February 2019 the Gaia satellite recorded a point of light that faded by 2.2 magnitudes in six hours, where deep images show nothing. Sixty-four minutes before Gaia first saw it, other spacecraft had recorded a gamma-ray burst from an unknown direction. A spacecraft orbiting Mars recorded a weak signal at the moment when a burst from this point should have reached it. The light may be the burst's afterglow, but this is not proven: a rare giant flare of a red dwarf too faint to see is not ruled out.

## Introduction
Gaia was expected to record fewer than ten afterglows of gamma-ray bursts in five years ([Japelj and Gomboc 2011](https://arxiv.org/abs/1107.2858)). Mars Odyssey has long timed bursts ([Hurley et al. 2006](https://arxiv.org/abs/astro-ph/0508379)).

## Methods
Before opening the Mars data we computed the arrival time that the Gaia position demands, then searched for the Konus-Wind burst shape at every possible delay. A second analysis, not told the result, found the same delay.

## Results
- **Fade:** counted from the burst, the light fell as time to the power -0.90 ± 0.03, then -1.20 ± 0.04. The colour BP-RP on the first pass was 0.78 ± 0.06, normal for an afterglow, but a quarter of the red-dwarf flares brighter than G 19.5 in our wider search are as red.
- **Place:** Gaia recorded nothing there on some 90 other passes in five years. Images from 2014 to 2018 are blank to r 24.3 (3 sigma).
- **Mars Odyssey:** 3.5 to 4.1 sigma at the demanded delay, 0.096 ± 0.024 Mars counts per Konus count. Eight bursts of known position give 0.091 ± 0.011, mostly from two. Eleven other pairs of a Gaia flash and an earlier burst, tested the same way, give -0.9 to 1.1 sigma.
- **Fermi and Swift:** the place was behind the Earth for Fermi, which saw no burst, and outside Swift's field of view. Swift's 50 to 350 keV counts rise by 3.3 sigma at the right time.
- **Chance:** only 0.03 to 0.05% of the sky fits the spacecraft data as well as this place does. A burst falls in the 4.2 hours before Gaia's first detection 21% of the time. Together: about 1 in 9,000 to 18,000 for an unrelated burst.

## Ruled out or unlikely
| Idea | Result |
|---|---|
| Asteroid | Same place to 0.1 arcsec for 6 hours |
| Nova, dwarf nova or supernova | Fades far more slowly |
| Gaia fault | Seen on three passes, by both telescopes |
| Star that flares like this more than about once in 50 days | ATLAS shows no other flash on 1,241 nights, 2015 to 2026 |
| Rare giant flare of an unseen red dwarf | Not excluded: a flare shape fits. Needs about 7 magnitudes or more ([9](https://arxiv.org/abs/1310.4515) and [over 11](https://arxiv.org/abs/1605.04313) in V are known) and a chance match with the burst |

## Limits
- ATLAS nights typically reach magnitude 19.9 (5 sigma), but would have caught a repeat this short only if it began within about 160 of the 4,082 days covered. It has no data between 18 January and 4 April 2019.
- One power law from the burst does not fit (chi2 18.4 for 1 degree of freedom); left free, it starts near 05:43 UT (95%: 04:19 to 06:30), before the burst. The link needs a fade that steepens, as many afterglows do; three points cannot test that.
- The Mars signal alone is weak. Our sigma values use the measured scatter of the counts, only about 0.6 of pure counting noise (the 0.25 s data hold half of the counts in the instrument's own spectra); taken at face value the counts give 2.5 sigma. With a curved background over 40 to 52 s either side, not 80 s, the signal falls to 2.4 to 3.3 sigma and another possible delay is about as high; the share of the sky stays at 0.03%.
- Unrelated peaks are as high: one of 5.8 sigma on a control day, and a few on 5 February at times that no direction of the burst allows. We chose two time windows before opening the data: 0.02% of other windows that day are as high as the 16 s one, but 3% are as high as the 24 s one. What counts is the match in both time and strength.
- We picked this source by hand, then found the burst; the chance above leaves that choice out. Our wider search found no excess of fading sources or of such pairs.
- No host is certain: a galaxy of r 22.5 lies 2.6 arcsec away, as at 2 to 7% of random places.

## Corrections
- 2026-12-27: Title, short description and claim no longer call the light probably the afterglow of the burst; whether the two belong together is left open. The claim now gives the chance of an unrelated burst and says that a single power law from the burst does not fit the fade. The measurements are unchanged.
