---
id: gaia-dr4-white-dwarfs-beside-brighter-stars
name: 'A second colour in Gaia DR4 places 384 faint companions of brighter stars among the white dwarfs'
short_description: A second Gaia colour places 384 faint companions of brighter stars among white dwarfs; 20 to 50 may be red dwarfs
claim: 'The pseudocolour in Gaia DR4, a colour that comes from the position measurements, separates white dwarfs from red dwarfs among faint companions of brighter stars, for most pairs down to about 0.75 arcsec. We list 384 companions within 167 parsecs that it places among the white dwarfs and that the lists we checked do not mark as white dwarfs or possible ones: 363 probable ones and 21 candidates. By two ways of counting, about 20 to 50 of the 384 are red dwarfs, and we cannot say which. Public SDSS and DESI spectra show white dwarf features in 13 of them; the others have no confirming spectrum that we know of. El-Badry et al. (2021) had already listed 291 of the 384 pairs, none as holding a white dwarf.'
claim_type: 'identification: Gaia DR4 sources recognised here as probable white dwarfs from published Gaia columns'
kind: white dwarfs beside brighter stars (probable, and candidates)
batch_count: 384
uat:
- White dwarf stars
- Visual binary stars
- Solar neighborhood
moving: false
discoverer: Haden Wasserbaech (@spartanhaden)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/gaia-dr4-white-dwarfs-beside-brighter-stars/figure.webp
  figure_caption: 'Top: pseudocolour and brightness of faint companions of ordinary stars. Light grey: red dwarfs (one in ten drawn). Dark grey: the 453 undecided ones, less than 1.5 errors from our dividing line (dashed). Blue and orange: white dwarfs by that line; orange ones are listed here. Bottom left: share of these white dwarfs that is listed here, by distance from the star. Bottom right: least mass of companions that measurably pull on their star.'
coords:
  ra_deg: 44.627125
  dec_deg: -60.86234
  epoch_mjd: null
identifiers:
- Gaia DR4 4722011191252497152
- LEHPM 2953B
summary_rows:
- label: The list
  value: 384 companions of ordinary stars, 27 to 167 parsecs away
  dim: 363 probable, 21 candidates; 4 within 40 parsecs
- label: Distance from the star
  value: 0.75 to 11.6 arcsec, 303 of them under 2 arcsec
  dim: closer pairs are left out, because the two groups run together there
- label: Spectra
  value: 13 show white dwarf features (SDSS DR20, DESI DR1)
  dim: no spectrum studied contradicts the list; most stars have none
- label: Coordinates on this page
  value: LEHPM 2953 B, 55 parsecs away
  dim: one of the 13; 1.33 arcsec from a red dwarf
reproduce:
  command: 'cd findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/ && python3 check_list.py'
  files:
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/README.md
    label: What each file is, how the stars were chosen, the tests, and notes on single stars
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/companions.csv
    label: The 384 companions
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/check_list.py
    label: Recounts the numbers that the tables can give; the README lists the others
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/spectra.csv
    label: 'SDSS DR20 spectra: hydrogen lines measured, and 60 single red dwarfs for comparison'
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/spectra_desi.csv
    label: 'DESI DR1 spectra: the same measurement'
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/known_close_pairs.csv
    label: 'Pairs known from earlier spectra: where the pseudocolour puts them'
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/taken_out.csv
    label: '107 companions left out, with the reason: 75 marked in another list, 32 closer than 0.75 arcsec'
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/weights.csv
    label: Least masses from the pull on the star
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/ultraviolet.csv
    label: Far-ultraviolet detections
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/known_white_dwarfs.csv
    label: 'Known white dwarfs beside ordinary stars: where the pseudocolour puts them'
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/comparison.csv
    label: Companions drawn in the figure
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/queries.sql
    label: Gaia archive queries
  - path: findings/code/gaia-dr4-white-dwarfs-beside-brighter-stars/make_figure.py
    label: Draws the figure from these tables
  repo: null
  data_inputs: Public data, listed under data.
credit:
  observed_by: ESA Gaia (DPAC); SDSS-V; DESI; GALEX
  measured_by: Haden Wasserbaech, working with Claude AI agents
  found_by: 'Haden Wasserbaech, working with Claude AI agents. All stars and their pseudocolours are in Gaia DR4; 291 of the pairs are in El-Badry et al. (2021), and many are in the Gaia DR4 table of resolved pairs (Dsilva et al. 2026). Companions that others had marked as white dwarfs or possible ones are left out and credited in taken_out.csv, among them 30 of Nayak et al. (2024, 2026), 17 of Lima Alves (Zenodo 25603998), 12 of Rebassa-Mansergas et al. (2013), 4 of Li et al. (2025) and 3 of Srinivas (Zenodo 20614895 and 23793621).'
data:
  survey: Gaia DR4; SDSS-V; DESI; GALEX
  release: Gaia DR4 gaia_source, all_source_astrometry, nss_resolved_pair, nss_acceleration_astro, nss_masses, vari_classifier_result and gbms; SDSS DR20 BOSS spectra (v6_2_1); DESI DR1 spectra; GALEX GR6/7
  usage_rules: 'Public data. Gaia: ESA Gaia mission, processed by the Gaia DPAC (CC BY-NC 3.0 IGO, credit required); read in part through Gaia@AIP. SDSS-V (www.sdss.org). DESI: DESI Collaboration et al. 2026, AJ 171, 285 (CC BY 4.0), read through SPARCL and the Astro Data Lab at NOIRLab. GALEX: NASA, via MAST at STScI. This research has made use of the Washington Double Star Catalog maintained at the U.S. Naval Observatory, of the SIMBAD database, operated at CDS, Strasbourg, France, of the VizieR catalogue access tool, CDS, and of the International Variable Star Index (VSX) database, operated at AAVSO.'
known_check:
  date: '2026-12-26'
  sources:
  - 'All stars, 2026-12-23 and 24, by position or Gaia number: Gentile Fusillo et al. 2021, the Montreal White Dwarf Database, SIMBAD, El-Badry et al. 2021, the Montreal table of DR4 white dwarf candidates (Gagné et al., Zenodo 24783628), Gaia DR4 nss_masses and vari_classifier_result, the orbit list of Russell (Zenodo 25089048), and VSX (copy of November 2026)'
  - 'All stars, 2026-12-26: Skydex entries, tables in Zenodo records on Gaia DR4, white dwarfs or wide pairs, the Gaia Catalogue of Nearby Stars, and VizieR catalogues of white dwarfs and of pairs of a white dwarf with a red dwarf or a Sun-like star (Rebassa-Mansergas et al. 2010, 2013, 2016; Ren et al. 2014, 2018; Parsons et al. 2016; Nayak et al. 2026, and others), and the tables of such pairs in Nayak et al. 2024, Li et al. 2025 and Srinivas (Zenodo 20614895, 23793621 and 24609160)'
  - 'ADS, arXiv, GitHub and Skydex pull requests, 2026-12-26: searched by topic, and by name for the nearest, the brightest and the weighed systems'
  result: 'Stars that any of these marks as a white dwarf or possible white dwarf were removed, 75 of them on 2026-12-26. SIMBAD was offline on 2026-12-26. El-Badry et al. 2021 has 291 of the 384 as pairs: 257 with the companion not typed, 34 with both typed as ordinary stars. Gaia DR4 has 168 of the 384 in gbms, its catalogue of faint dwarfs, from which it removed white dwarfs by their BP and RP colours. The Gaia Catalogue of Nearby Stars gives four of the 384 a white dwarf probability of 0.32 to 0.49. VSX has 28 of the 384 pairs as variable stars, none typed as holding a white dwarf. The automatic labels of SDSS DR20 call four of the 384 a white dwarf in at least one spectrum. Not checked, because we could not get the tables: Rebassa-Mansergas et al. 2012 and 2021, Anguiano et al. 2022 and Garbutt et al. 2026 (arXiv 2609.25216). Not checked either: papers on each single star.'
reported_to: not yet
---

## Plain-language summary
White dwarfs are the cooling remains of dead stars. Close to a brighter star, glare spoils their measured colour and they pass for small red stars. Gaia's fourth data release holds a second colour that suffers less. It points to 384 probable white dwarfs and candidates that the lists we checked do not mark as such. About 20 to 50 of them are probably red dwarfs after all, and we cannot say which.

## Introduction
Gaia's usual colour, BP-RP, is often missing or mixed with a close neighbour's light. The pseudocolour comes from how a star's measured position shifts with its colour.

## Methods
We took 36,991 faint companions (absolute G 10.5 to 16) that share the distance and motion of a brighter ordinary star. They form two groups in pseudocolour (figure). We kept those at least 1.5 errors on the white dwarf side of a line between the groups. We left out pairs closer than 0.75 arcsec, where the groups run together, and those already marked elsewhere.

## Results
Of the 1,729 on the white dwarf side, 58% of those 0.75 to 2 arcsec from their star are listed here, but 2% beyond 4 arcsec.

Tests:
- **Known white dwarfs.** Of 502 companions typed as white dwarfs in the Montreal database, 487 fall on the white dwarf side, 14 are undecided, 1 is on the red side. Only 11 lie within 2 arcsec, where 303 of ours are.
- **Known close pairs.** Earlier SDSS and LAMOST spectra showed 24 of the 36,991 pairs, 0.75 to 2 arcsec apart, to hold a white dwarf and a red dwarf: 22 companions fall on the white dwarf side. Closer than that, 3 of 6 do.
- **Spectra.** In 23 listed pairs an SDSS or DESI fibre sat on the companion: 8 show the broad hydrogen lines of a white dwarf, 3 show other white dwarf features, 12 are undecided, mostly because the light of the star dominates. Two more pairs show the lines with the fibre elsewhere.
- **Far-ultraviolet.** All 27 listed companions brighter than absolute G 12.1 with a GALEX entry are seen, against 72 of 289 red dwarfs.
- **Weight.** Four listed companions measurably pull their star. Each needs at least 0.53 to 0.69 suns (errors 0.07 to 0.13), more than two red dwarfs of its light have.

## Ruled out

| Other explanation | Why not |
|---|---|
| Red dwarfs made blue by glare | Not most: beyond 2 arcsec, 56 of 69 have BP-RP below 1.7, as white dwarfs do but only 6% of red dwarfs; 13 lie at 1.7 to 2.3. Closer in, where 303 of the 384 are, BP-RP is too often spoiled to tell |
| Chance neighbours | With the star's motion reversed, so that only strangers can match, 1 passes; with the true motion 1,698. In 11 of the 384 the star moves too slowly for this test; there the distances of star and companion agree within 10% |

## Limits
- Blending can make a pseudocolour too blue (Marquart, arXiv 2612.32202). By two ways of counting, about 20 to 50 of the 384 are red dwarfs, and we cannot say which (95% limit about 75, from counting noise alone).
- The line was drawn after seeing the groups; 161 probable ones lie within 3 errors of it.
- Gaia flags 89 position fits as unreliable.
- Candidate HD 88072 B was published as a red dwarf (González-Payo et al. 2024).
- We could not read four lists of similar pairs (Rebassa-Mansergas et al. 2012 and 2021, Anguiano et al. 2022, Garbutt et al. 2026); some of ours may be in them.
- The list is incomplete, and most of its stars have no spectrum.

## Corrections
- 2026-12-27: The title now states what was measured, the claim says that about 20 to 50 of the 384 are red dwarfs (before, only the limits did), and it names El-Badry et al. (2021). The list is unchanged.
