---
id: spektr-rg-gaia-dr4
name: 'A moving point in Gaia DR4 data that matches the space telescope Spektr-RG'
short_description: A one-time moving point in Gaia data matches the space telescope Spektr-RG, 1.17 million km away
claim: 'One Gaia DR4 onboard detection of 16 September 2019 (crossing 118823292512027457, G 20.05) lies 4 arcsec from the predicted place of the space telescope Spektr-RG and moves at 32.4 ± 0.4 mas/s along the scan, where 31.9 is predicted. No star is catalogued there, and none of 81 other passes over the place shows it.'
claim_type: identification
kind: spacecraft
uat:
- Space vehicles
- Space telescopes
- Astrometry
moving: true
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-28'
viewer: figure
images:
  cutout: null
  survey: auto
  figure: findings/assets/spektr-rg-gaia-dr4/figure.webp
  figure_caption: 'Top: Gaia''s sky mapper images of the neighbouring star on 16 September 2019 (second source boxed) and on another pass. Middle: the source''s place after the star, against the predicted motion. Bottom: light left in the star''s readout after removing the star.'
coords:
  ra_deg: 255.576431
  dec_deg: -32.810051
  epoch_mjd: 58742.70124
identifiers:
- Spektr-RG (SRG), 2019-040A, NORAD 44432
- Gaia DR4 onboard detection 118823292512027457
- Gaia DR4 6026563935010959232 (star beside it)
summary_rows:
- label: Speed along the scan
  value: 32.4 ± 0.4 mas/s
  dim: predicted 31.9; a star has 0
- label: Offset from the predicted place
  value: 4.2 arcsec (24 km)
  dim: smooth orbit, no small thruster firings
- label: Distance from Gaia
  value: 1.17 million km
  dim: 16 September 2019, 16:50 UTC
- label: Other passes over the place
  value: 81, none shows it
  dim: 80% of equally faint stars beside it are seen per pass
reproduce:
  command: 'cd findings/code/spektr-rg-gaia-dr4/ && uv run --with numpy,scipy python measure.py'
  files:
  - path: findings/code/spektr-rg-gaia-dr4/README.md
    label: What each file is
  - path: findings/code/spektr-rg-gaia-dr4/measure.py
    label: Speed, distance, offset, pass counts and chance (offline)
  - path: findings/code/spektr-rg-gaia-dr4/windows.csv
    label: Gaia readout of the star on this and five other passes
  - path: findings/code/spektr-rg-gaia-dr4/sky_mapper.csv
    label: Sky mapper images of the same passes
  - path: findings/code/spektr-rg-gaia-dr4/passes.csv
    label: All 97 predicted passes over the place
  - path: findings/code/spektr-rg-gaia-dr4/controls.csv
    label: The same search in other crossings
  - path: findings/code/spektr-rg-gaia-dr4/one_time_detections.csv
    label: Other one-time detections of the same pass, for the chance of 1 in 2,000
  - path: findings/code/spektr-rg-gaia-dr4/geometry.json
    label: Places and velocities of Spektr-RG and Gaia at that moment
  - path: findings/code/spektr-rg-gaia-dr4/numbers.json
    label: Quoted numbers
  - path: findings/code/spektr-rg-gaia-dr4/orbit_fit.py
    label: Orbit from the ground positions (needs three downloads)
  - path: findings/code/spektr-rg-gaia-dr4/make_figure.py
    label: Figure
  repo: null
  data_inputs: Gaia DR4 onboard detections and epoch images; ground positions of Spektr-RG collected by Project Pluto
credit:
  observed_by: ESA Gaia (DPAC); ground positions of Spektr-RG by the observers listed by Project Pluto
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: Haden Wasserbaech, working with Claude AI agents. The idea follows ESA's Gaia team, who photographed the Webb telescope with Gaia in February 2022.
data:
  survey: Gaia DR4
  release: Gaia DR4 onboard detection lists, epoch images and source list
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Ground positions: Project Pluto (Bill Gray), cited and not redistributed. Planet positions: JPL DE440s (Park et al. 2021). Asteroid check: SkyBoT (IMCCE).'
known_check:
  date: '2026-12-28'
  sources:
  - Skydex main branch and pull requests (Spektr-RG, SRG, 2019-040, the crossing number, the onboard tables)
  - ADS full text, arXiv, web search
  - Zenodo, GitHub code search, and local copies of 22 public Gaia DR4 repositories
  result: 'No report of Spektr-RG in Gaia data found. ESA published a Gaia image of Webb on 16 March 2022; that was taken in February 2022, after the period DR4 covers.'
reported_to: not yet
---

## Plain-language summary
On 16 September 2019 Gaia recorded a faint point beside a star. It appeared once, and it was moving. Its speed matches that of Spektr-RG, an X-ray telescope then 1.17 million km from Gaia, and it lies 4 arcsec from the predicted place. Two things count against the match: 4 arcsec is more than the test we had set in advance allowed, and two later passes showed nothing.

## Introduction
Gaia's team photographed the Webb telescope on purpose in February 2022 (Uli Bastian of Heidelberg University, François Mignard of Nice Observatory and Juanma Martin-Fleitas of ESA). Spektr-RG was launched in July 2019 to the same region of space. We searched the DR4 list of everything Gaia detected on board for it.

## Methods
We fitted an orbit to 61 of the 64 ground positions collected by Bill Gray's Project Pluto (the other three lie 1.6 arcsec or more from the fit) and predicted where Gaia should have seen Spektr-RG. We predicted the speed before looking at the image data. We found no readout of the point itself in DR4. But 39 seconds after the first image it had drifted into the part of the sky that Gaia read out for the neighbouring star. That gives the speed.

## Results
| Quantity | Measured | Predicted |
|---|---|---|
| Speed along the scan | 32.4 ± 0.4 mas/s | 31.9 mas/s |
| Offset from the orbit | 4.2 arcsec, 24 km | 0 |
| Brightness | G 20.05 | about 20, uncertain by 0.8 |

## Ruled out
| Idea | Why not |
|---|---|
| A star | None is catalogued there. It is absent on 81 other passes, and it moves. |
| A known asteroid | The nearest as seen from Gaia (SkyBoT) is 2.9 arcmin away and 3 magnitudes fainter. |
| Something unrelated passing by | Detections like this lie within 4.2 arcsec of a random place 0.7% of the time on this pass, or up to about 4% over the six passes we searched. Accidental light that fits such a speed turned up in 2 of 179 other crossings (next row). Both together: about 1 in 2,000, or 1 in 1,000 because we also searched for the rocket's upper stage. |
| A chance bump in the star's readout | The same search in 179 other crossings finds one as strong and of like light in 2, and in none of the 122 where the star alone fits as well as here. |

## Discussion
This is a strong match, not proof. The 4 arcsec offset is 4.5 to 12 times the formal error of an orbit without small thruster firings, depending on the weights. So the detection failed the position test we had set in advance. Spektr-RG does fire small thrusters to unload its reaction wheels (Sunyaev et al. 2021). Weekly pushes of about 1 mm/s remove the offset and leave the ground fit as good. We found no public log of the firings. The speed rests on two detectors, and only on motion along the scan. On the five other passes we predicted, Gaia missed the place twice and recorded nothing three times. Spektr-RG should then have been 0.6 mag fainter than at the detection once and only 0.15 mag fainter twice, so its distance and lighting explain only the first of these. The two empty passes of 22 December 2019 stay unexplained. We also searched for the rocket's upper stage in the same way and found one possible point, but could not test its motion and do not claim it.
