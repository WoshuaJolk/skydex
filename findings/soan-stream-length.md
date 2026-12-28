---
id: soan-stream-length
name: 'Soan stellar stream: 22 stars west of its published end follow its orbit, where 1.5 are expected'
short_description: '22 stars up to about 34 degrees west of the star stream Soan follow its orbit, where 1.5 are expected by chance'
claim: 'Public velocities put the stellar stream candidate Soan (Ferguson & Shipp 2026, published over 18 degrees) on one orbit, with about +212 km/s at its middle (RA 226.7, Dec +7.9). An orbit fitted only to 14 stars inside the published ends predicts the place, motion and velocity of 22 stars west of them, where about 1.5 are expected. Gaia motions and colours alone, along an orbit refitted to all stars, pick out 53 western stars, where 3 are expected. Whether these stars are a longer Soan or wider debris in the crowded Virgo region is not settled; if they belong to Soan, it spans about 52 degrees (RA 184 to 236). The group is broad, and between RA 190 and 209 it may include part of the original 2009 detection of the stream Cocytos.'
claim_type: 'measurement: velocity of a published stellar stream candidate, and stars beyond its end that share its orbit (no prior report found as of 2026-12-26)'
kind: stellar-stream
hunt: new-stellar-streams
uat:
- Stellar streams
- Stellar kinematics
- Milky Way stellar halo
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/soan-stream-length/figure.webp
  figure_caption: 'Top: stars with the motion and velocity of the orbit, on the sky, with two older stream tracks (dashed and dotted). The black line is the orbit fitted only to 14 stars inside the published length (11 of them are drawn here; the other three have larger errors or lie just outside the velocity limit); the grey line is refitted to all stars. Open squares are not counted. Second: velocities of stars with the motion of the black orbit, near its path; stars measured to be metal-rich are left out. Third: number of stars along the grey orbit with its motion and with the colours of an old population, no velocities used. Bottom left: motions of the 40 western stars at the right velocity; the circle is the limit of 0.5 mas/yr and holds the 22 that are counted. Bottom right: colours and brightnesses at the distance of the grey orbit, against the cluster M3.'
coords:
  ra_deg: 226.7
  dec_deg: 7.89
  epoch_mjd: null
identifiers:
- Soan stellar stream
summary_rows:
- label: Stars west of the published end
  value: 22, against 1.5 expected
  dim: place, motion and velocity of the orbit
- label: Length if the western stars belong to it
  value: about 52°, RA 184 to 236
  dim: published 18°, a trimmed track
- label: Chosen without velocities, west
  value: 53, against 3 expected
  dim: Gaia motions and colours, refitted orbit
- label: Velocity at the middle
  value: about +212 km/s
  dim: heliocentric
- label: Distance along it
  value: about 12 to 21 kpc
  dim: from the orbit and colours
reproduce:
  command: 'cd findings/code/soan-stream-length/ && uv run --with numpy python check_extension.py'
  files:
  - path: findings/code/soan-stream-length/README.md
    label: What each file is
  - path: findings/code/soan-stream-length/stars.csv
    label: Stars near the path, or with the motion of the orbit, with velocities
  - path: findings/code/soan-stream-length/orbit.csv
    label: The two orbits, inside stars only and refitted
  - path: findings/code/soan-stream-length/orbit_stars.csv
    label: The 14 stars behind the first orbit
  - path: findings/code/soan-stream-length/coverage.csv
    label: How many stars the surveys cover on and off the path
  - path: findings/code/soan-stream-length/counts.csv
    label: Star counts without velocities
  - path: findings/code/soan-stream-length/gaia_only.csv
    label: The 53 western stars chosen without velocities
  - path: findings/code/soan-stream-length/check_extension.py
    label: Counts the stars outside the published ends, with controls
  - path: findings/code/soan-stream-length/orbit_models.py
    label: Nine Galaxy models, errors of the orbit, and the orbit in reverse
  repo: null
  data_inputs: Public survey tables, listed under data. The full tables are not attached.
credit:
  observed_by: ESA Gaia (DPAC); DESI; SDSS; LAMOST
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. The stream itself was found by Ferguson & Shipp (2026, arXiv:2612.11672).'
data:
  survey: Gaia DR4; DESI DR1; SDSS; LAMOST
  release: Gaia DR4 source and RR Lyrae tables; DESI DR1 Milky Way Survey stellar catalogue; SDSS DR17 stellar parameters (sppParams); SDSS-V DR20 (Astra BossNet); LAMOST DR10 v2.0
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). DESI DR1: DESI Collaboration 2025, Koposov et al. 2025, arXiv:2505.14787 (CC BY 4.0). SDSS and SDSS-V (www.sdss.org). LAMOST: Guoshoujing Telescope, National Astronomical Observatories, Chinese Academy of Sciences. Stream track, motion and distance: Ferguson & Shipp 2026 (Zenodo 25063149, CC BY 4.0). Older stream tracks: galstreams (Mateu 2023). Virgo groups: Duffau et al. 2014, via VizieR. Orbits: galpy (Bovy 2015) with the potential of McMillan 2017. Dust: Schlegel et al. 1998, as given in the DESI catalogue.'
known_check:
  date: '2026-12-26'
  sources:
  - The discovery paper and its Zenodo tables
  - 'Skydex (2,627 entries by name, position and Gaia number; open and merged pull requests), ADS full text and citations, arXiv, Zenodo, GitHub code: searched on 2026-12-26'
  - galstreams (217 stream tracks); Grillmair 2009 (arXiv:0811.3965), Duffau et al. 2014, Weiss et al. 2018 (1807.03754), Donlon et al. 2019 (1903.10136) and Aganze et al. 2025 (2504.11687)
  result: 'No velocity of Soan and no report of a greater length found. No stream in galstreams with a measured motion within 5 degrees of the path moves the same way: the nearest differs by 3 mas/yr. Two other candidates of the discovery paper are closer in motion: Potomac, which runs beside our western path from RA 199 to 218, differs by about 1.2 mas/yr, and Brazos by about 1.4. None of our western stars is in their published member lists. Among older reports, the nearest match found is a group of four stars in Virgo that Donlon et al. (2019) link to Cocytos (their Group H, RA 192, 12.5 kpc). It is about 5 degrees from the path, at almost the same distance (Soan: 13 to 14 kpc), and its orbital plane is only about 10 degrees from that of Soan, but its motion differs by about 4 mas/yr. Two older tracks run close to Soan in the west. For Cocytos, Grillmair (2009) gives no measured motion, only one predicted from its shape; Aganze et al. (2025) measured the stream at 25 kpc that they identify with it, and it moves differently (1.1 and 0.0 mas/yr at RA 195, where Soan has +3.6 and -1.3). The Parallel stream (Weiss et al. 2018, about 15 kpc) does not match: the orbit that Donlon et al. tie to it moves at about (-5, -2) mas/yr near RA 184, where Soan has (+4, -1). Not checked: SIMBAD, which was offline; member lists of other streams in VizieR, where our searches failed; and lists of DESI member stars that are not public.'
reported_to: not yet
---

## Plain-language summary
Soan is a faint stream of stars, probably the remains of a small galaxy or star cluster torn apart by the Milky Way. It was published in December 2026 as a candidate, 18 degrees long. In public data we find 22 stars, up to about 34 degrees beyond its western end, that share its orbit; about 1.5 are expected by chance. Whether they belong to Soan is not settled. If they do, it spans about 52 degrees.

## Methods
We fitted an orbit to 14 stars inside the published ends that share the motion, one velocity and the colours of an old population. We then counted stars beyond them within 2.5 degrees of its path, 0.5 mas/yr of its motion across the sky and 25 km/s of its velocity along the line of sight. Left out are stars measured to be metal-rich ([Fe/H] above -1.1) and two whose surveys disagree on the velocity; one of the two would have been a 23rd western star. As a control we moved the path sideways by 6 to 15 degrees.

## Results
| Degrees from the middle | Stars on the orbit | Expected |
|---|---|---|
| -46 to -38 | 10 | 0.4 |
| -38 to -20 | 7 | 0.7 |
| -20 to -9 | 5 | 0.5 |
| 9 to 14 (not counted) | 5 | 0.1 |

The match is not exact: the 22 western stars average 9 ± 2 km/s below the orbit and 0.9 ± 0.2 degrees north of it. The same fit finds 15 to 24 western stars in nine Galaxy models, but only 4 in a much heavier one, and 12 to 26 within its errors (68% range). An orbit fitted only to the western stars leads back to the published middle within 0.5 degrees, 1 kpc and 0.2 mas/yr, but with 196 ± 5 km/s, about 16 km/s below the velocity measured there. In a second analysis with other code, 12 of 14 western velocities match, and none on paths moved by 6 degrees or more.

Gaia motions and colours alone, along an orbit refitted to all stars, pick out 53 western stars against 3 expected (41 against 3 along the first orbit). Of the 53, 21 have a velocity, and 20 of these lie within 30 km/s of the first orbit; 16 are already among the 22. New spectra of the other 32, listed in `gaia_only.csv`, would test the claim.

## Ruled out
| Idea | Result |
|---|---|
| Ordinary halo stars | Few on the moved paths |
| Cocytos at 25 kpc (Aganze et al. 2025) | +55 km/s near RA 195, where Soan has about +190 |
| Virgo velocity groups (Duffau et al. 2014) | None of the 34 members with a motion in our table moves like Soan |
| Sagittarius stream | Its orbit is turned by about 140 degrees from that of Soan |

## Limits
- **What the western stars are.** Ferguson & Shipp warn that some stars of Soan may belong to the Virgo overdensity. Our western stars may be broader debris in that crowded region rather than a longer Soan; our data do not settle this. They hug the path, but west of RA 189 the surveys hardly cover its south side.
- **The published stream.** Ferguson & Shipp call Soan one of their less secure candidates and trimmed its track, so 18 degrees is not a measured end.
- **Potomac.** They suggest that this second candidate may be related to Soan. Its published track runs within 2 degrees of our western path from RA 199 to 218. There it differs in motion (by about 1.2 mas/yr), distance (19.7 kpc against 13 to 17) and velocity (+100 to +160 km/s against about +200; our own estimate, the Potomac stars are not attached). None of its 124 listed stars is among ours.
- **Cocytos.** Between RA 190 and 209 its 2009 track (11 ± 2 kpc) lies within 2 degrees of Soan, there 13 to 15 kpc away: they may share stars. Both later papers (Aganze et al.; Ferguson & Shipp) instead assign the 2009 detection to the stream at 24 to 25 kpc, ruled out above.
- We noticed the extension first and tested it afterwards. Without DESI, only 4 western stars remain (0.5 expected).
- Gaia-only counts are thin between RA 197 and 207, and not significant east of RA 236.
- No RR Lyrae star on the path shares the motion, so the distance rests on the orbit and colours. Two SDSS-V stars have the motion but not the velocity.

## Corrections
- 2026-12-27: Title, short description, claim and summary now lead with the 22 stars that share the orbit. The length of 52 degrees is given only on the condition that they belong to Soan, which is not settled. The measurements are unchanged.
