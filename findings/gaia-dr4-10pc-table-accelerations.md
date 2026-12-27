---
id: gaia-dr4-10pc-table-accelerations
name: "As a group, 13 white dwarfs fitted with zero velocity in a Gaia DR4 table have accelerations along their motion"
short_description: ESA's table has 13 white dwarfs fitted with zero velocity; as a group, their accelerations lie along their motion
claim: "On 2026-12-26, ESA's archive copy of Gaia DR4's table of stars within 10 parsecs (gaiadr4.nearest_stars_dynamics) held 13 single white dwarfs fitted with zero line-of-sight velocity. As a group, their accelerations lie along their motion on the sky (chi-square 327 for 13 stars) and not across it (13.3), as a missing velocity would make them. Five of the stars supply about 300 of the 327 and have a signal-to-noise of 4.1 to 11.3: published spectra support a missing velocity for Wolf 489 and CD-32 5613; LAWD 37, van Maanen 2 and HL 4 are consistent with missing velocities of about +24, -13 and +62 km/s. The red dwarf L 788-34 (signal-to-noise 43.6) was fitted with -1,486 km/s, a thousand times its HARPS velocity of -1.48 km/s. The table's authors had already corrected L 788-34 and four of the 13 (Wolf 489, CD-32 5613, LAWD 26 and LAWD 96) in their Zenodo copy of 2026-12-11; for the other nine the chi-square is 119 along the motion and 11.5 across."
claim_type: catalogue audit
kind: perspective effect in catalogue accelerations of nearby stars
uat:
- White dwarf stars
- Astrometry
- Solar neighborhood
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-24'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-dr4-10pc-table-accelerations/figure.webp
  figure_caption: "Top: accelerations in ESA's archive copy, split along (blue) and across (orange) each white dwarf's motion on the sky. Diamonds: what the published spectral velocity, less the gravitational redshift, predicts along the motion, with the published velocity error where it is larger than the symbol. The points allow for the correlation between the RA and Dec errors, so they differ a little from the table's own S/N (Wolf 489: 12.8 here, 11.3 there). Bottom: L 788-34 in the archive copy, the effect of its wrong velocity, and the authors' newer copy on Zenodo."
identifiers:
- Wolf 489 = Gaia DR4 3713594960831605760
- LAWD 37 = Gaia DR4 5332606522595645952
- CD-32 5613 = Gaia DR4 5639391810273308416
- HL 4 = Gaia DR4 3022956969731332096
- van Maanen 2 = Gaia DR4 2552928187080872832
- L 788-34 = GJ 4274 = Gaia DR4 2595284016771502080
summary_rows:
- label: 13 single white dwarfs without a velocity
  value: chi-square 327 along the motion, 13.3 across
  dim: with the RA-Dec error correlation; without it 273 and 14.5. The nine that the authors did not correct give 119 and 11.5
- label: Four of them, using published spectra
  value: chi-square along the motion falls from 208 to 9.5
  dim: line velocity minus gravitational redshift; without Wolf 489, 45 to 4.0; table errors only
- label: L 788-34
  value: -1,486 km/s in the archive copy, -1.48 in the authors' newer copy
  dim: Gaia's own spectrometer gives -2.9 ± 0.2
reproduce:
  command: 'cd findings/code/gaia-dr4-10pc-table-accelerations/ && uv run --with numpy,pandas python verify.py'
  files:
  - path: findings/code/gaia-dr4-10pc-table-accelerations/README.md
    label: What each file is, and how the numbers were made
  - path: findings/code/gaia-dr4-10pc-table-accelerations/verify.py
    label: Recomputes the numbers
  - path: findings/code/gaia-dr4-10pc-table-accelerations/stars.csv
    label: The 13 white dwarfs and L 788-34, both copies of the table
  - path: findings/code/gaia-dr4-10pc-table-accelerations/other_no_velocity.csv
    label: The 18 other stars without a velocity
  - path: findings/code/gaia-dr4-10pc-table-accelerations/control_stars.csv
    label: 140 single stars with a known velocity
  - path: findings/code/gaia-dr4-10pc-table-accelerations/velocities.csv
    label: Archive velocities against Gaia's spectrometer, 264 stars
  - path: findings/code/gaia-dr4-10pc-table-accelerations/epoch_speeds.csv
    label: Speeds of five white dwarfs from DR4 positions alone
  - path: findings/code/gaia-dr4-10pc-table-accelerations/epoch_fit.py
    label: The fit behind epoch_speeds.csv (needs a download)
  - path: findings/code/gaia-dr4-10pc-table-accelerations/wolf489_halpha.py
    label: Refits the hydrogen line of Wolf 489 (needs four ESO spectra)
  - path: findings/code/gaia-dr4-10pc-table-accelerations/make_figure.py
    label: Draws the figure
  repo: null
  data_inputs: 'Gaia DR4 tables nearest_stars_dynamics and all_source_rvs; the Zenodo copy (doi:10.5281/zenodo.25077138). The rows used are attached. Gaia epoch astrometry and the ESO spectra, named in wolf489_halpha.py, are not.'
credit:
  observed_by: ESA Gaia (DPAC); ESA Hipparcos; ESO VLT (UVES, X-shooter, ESPRESSO); HARPS velocities of L 788-34 as plotted by the table's authors
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: "Haden Wasserbaech, working with Claude AI agents. The table and its geometric velocities are the work of Gaia Collaboration, Kervella et al. 2026, who corrected the velocities of L 788-34, Wolf 489, CD-32 5613, LAWD 26 and LAWD 96 before us in their Zenodo copy. The same effect in other DR4 tables was shown before, van Maanen 2 included: in two Skydex entries, eggr-199-orbit-interpretation (anonymous; it credits AS-047 by Sean Russell, doi:10.5281/zenodo.25082097, with noticing the alignment with the proper motion) and van-maanen-2-dr4-orbit-perspective-artefact (@lbillings-pixel with Claude), and for five white dwarfs in a preprint by Arhan Canli (Quantavane, 2026-12-23, doi:10.5281/zenodo.25579263). The planets of L 788-34 (GJ 4274) were found by Charpentier et al. 2026."
data:
  survey: Gaia DR4; ESO archive
  release: 'Gaia DR4 nearest_stars_dynamics (ESA archive, read 2026-12-23, whole table read again 2026-12-26) and its Zenodo copy of 2026-12-11; Gaia DR4 all_source_rvs and epoch astrometry; SPY line velocities (Napiwotzki et al. 2020); UVES, X-shooter and ESPRESSO spectra'
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required). Zenodo copy: Gaia Collaboration 2026, doi:10.5281/zenodo.25077138 (CC BY 4.0). Based on data obtained from the ESO Science Archive Facility, programmes 099.D-0661(A), 165.H-0588(A), 167.D-0407(A) and 108.22PK.002 (CC BY 4.0). Catalogues read through VizieR (CDS, Strasbourg).'
known_check:
  date: '2026-12-26'
  sources:
  - "The authors' Zenodo record (doi:10.5281/zenodo.25077138), table and plots; ESA's page of known DR4 issues and its description of the table (all read 2026-12-26)"
  - 'Papers: Gaia Collaboration, Kervella et al. 2026 (arXiv:2612.03619), Lindegren & Dravins 2021 (arXiv:2105.09014), Brandt 2026 (arXiv:2601.14459); abstract and VizieR table of Charpentier et al. 2026 (doi:10.1051/0004-6361/202557666)'
  - ADS full text, arXiv, Zenodo and GitHub code for the table's name; ADS for all six stars, Zenodo for four and arXiv abstracts for three of them (2026-12-26)
  - "Arhan Canli's preprint 'False companions of nearby white dwarfs in Gaia DR4 from invalid radial velocities' (doi:10.5281/zenodo.25579263)"
  - Skydex entries and pull requests for the six stars and the table's name (2026-12-26)
  result: "Three of the six stars in the results table were corrected first by the table's authors, whose plots of the old fits are named 'bad_rv' (L 788-34) and 'old_rv' (Wolf 489, CD-32 5613). We found nobody who points out the other three, or that ESA's archive still has the old values. ESA's page of known issues lists one fault of this table, in the Galactic coordinates and velocities of its `lin` rows. AS-047's files on Zenodo do not mention these six stars or the table. Not checked: SIMBAD (offline), the calcium-line velocities of Aannestad et al. 1993 (AJ 105, 1033; paper not opened), and AS-012 on slopdealer.com, a white dwarf census which we did not open. The authors were not asked."
reported_to: not yet
---

## Plain-language summary
A Gaia DR4 table lists how stars within 10 parsecs speed up or slow down on the sky, which can betray an unseen companion. But any star also seems to speed up as it approaches and to slow as it recedes. In ESA's copy of the table, 13 white dwarfs had no line-of-sight velocity. As a group, their listed accelerations lie along their motion, as this effect predicts; five of the 13 give most of the signal. A red dwarf had a wrong velocity, and its acceleration matches that. Others showed the same effect in other DR4 tables before us: two Skydex entries for EGGR 199 and van Maanen 2, then Arhan Canli for five white dwarfs (see the credits). The table's authors corrected four of the 13 and the red dwarf before us, in their Zenodo copy of 11 December. On 26 December ESA's archive still had the old values, and ESA's page of known DR4 issues did not mention them.

## Results
In the archive copy, 13 single white dwarfs have no velocity and were fitted with zero. Their accelerations lie along the motion (chi-square 327 for 13 stars), not across it (13.3). Nine of them have no velocity in the authors' Zenodo copy either; they give 119 and 11.5. Five of the 13 have a signal-to-noise (S/N) above 4. Speeds in km/s, redshift taken off:

| Star | Velocity, archive | S/N, archive | S/N, Zenodo | Speed implied | Other measurement |
|---|---|---|---|---|---|
| L 788-34 | -1,486 | 43.6 | 1.7 | +28 ± 30 | -2.9 ± 0.2, Gaia spectrometer |
| Wolf 489 | none | 11.3 | 4.2 | +135 ± 11 | +160 ± 9, spectra |
| CD-32 5613 | none | 5.6 | 0.5 | +48 ± 8 | +34 ± 1, spectra |
| LAWD 37 | none | 8.1 | 8.1 | +24 ± 3 | +28 ± 5, Hipparcos |
| van Maanen 2 | none | 4.1 | 4.1 | -13 ± 3 | -12 ± 7, Hipparcos |
| HL 4 | none | 4.6 | 4.6 | +62 ± 14 | not compared, see Limits |

**L 788-34 (GJ 4274).** The authors' plots show the same two HARPS velocities a thousand times larger in the old fit, in a file named "bad_rv". The listed acceleration needs nothing beyond that.

**Spectra (independent).** With the velocities of four of the 13 (Napiwotzki et al. 2020), chi-square along the motion falls from 208 to 9.5. Wolf 489 supplies 163 of the 208, and its velocity is uncertain: its two spectra give 204 ± 17 and 176 ± 10 before the redshift, our refits 156 to 236. Without it, 45 falls to 4.0.

**Hipparcos (not independent).** Lindegren & Dravins (2021) used the same Hipparcos positions as the table. DR4 alone gives +15 ± 5 for LAWD 37 (its acceleration is then 2.8 sigma, not 8.1) and -13 ± 4 for van Maanen 2.

## Ruled out

| Other explanation | Why not |
|---|---|
| Companions cause the white dwarf pattern | They pull in any direction; across the motion no star exceeds 1.9 sigma |
| L 788-34 is that fast | CARMENES spectra: -1.8 (Reiners et al. 2018), -2.6 (Lafarga et al. 2020) |
| Its two planets | Periods of 1.6 and 69.6 days (Charpentier et al. 2026) cannot make a steady acceleration over five years |

## Limits
- No star is cleared of companions: of 127 single control stars, 7 (L 788-34 included) miss their known velocity by over 3 sigma.
- Those 127 suggest errors 30% too small; HL 4 would then be at 3.6, van Maanen 2 at 3.1.
- The red dwarf UPM J0815-2344 (S/N 5.0) also lacks a velocity, but that does not explain its acceleration: it would need +780 ± 220, and Gaia's spectrometer gives +44.
- LP 944-20 also has a wrong velocity in the archive copy (-259; Gaia's spectrometer +7 ± 3), but no significant acceleration. The authors removed that velocity from their copy.
- HL 4 is the weakest case: it rests on Gaia's positions alone. Public ESO spectra show its calcium lines, but we have not measured them carefully. A text search finds HL 4 in the calcium-line paper of Aannestad et al. (1993), which we could not open.
- For van Maanen 2, published calcium-line velocities run from +15 to +54 km/s before the redshift of 39 is taken off (quoted by Lindegren & Dravins 2021); pressure in the star probably shifts its lines. We did not use them.
- The effect is textbook. The table's paper (Gaia Collaboration, Kervella et al. 2026) warns that a velocity set to zero can imitate a planet on a long orbit, but did not expect this in its own results (Sect. 5.6). Others showed the effect before us for white dwarfs in other DR4 tables (see the credits).

## Corrections
- 2026-12-27: Title and claim now lead with the test on all 13 white dwarfs as a group instead of six stars; five of the 13 give most of the signal. The claim also says that the table's authors had corrected four of the 13, not only two, and gives the result for the other nine. The measurements are unchanged.
