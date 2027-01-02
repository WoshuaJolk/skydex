---
id: ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik
name: 'OGLE-LMC-ECL-06385: three stars in the Large Magellanic Cloud that eclipse one another, outer orbit 143.2 days'
short_description: 'A third star joins the eclipses every 143 days, the first such triple we could find outside the Milky Way'
claim: 'OGLE-LMC-ECL-06385 is very likely a compact triple star in which the third star eclipses the inner pair and is eclipsed by it. Six long or irregular dips between December 2022 and April 2024 do not follow the known 6.4702-day period of the inner pair, whose own eclipses have been missing since about 2016. They repeat at two points of an outer orbit of about 143.2 days. A single value 0.48 mag deep from April 2016 falls on one of these points 17 orbits earlier. MACHO (1992 to 2000) and TESS (2018 to 2025) show the same rhythm. The second point has moved by about 25 days in 30 years, as expected if the outer orbit is stretched and slowly turns. No earlier triply eclipsing triple outside the Milky Way was found in the literature searched.'
claim_type: discovery
status: candidate
kind: 'triply eclipsing triple star'
uat:
- Eclipsing binary stars
- Trinary stars
- Large Magellanic Cloud
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-31'
viewer: figure
images:
  cutout: findings/assets/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/context.jpg
  figure: findings/assets/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/eclipses.webp
  cutout_label: 'The star in the box, SkyMapper survey, north up'
  fov_arcsec: 120
coords:
  ra_deg: 76.02325
  dec_deg: -68.85547
  epoch_mjd: 60283.5
identifiers:
- 'OGLE-LMC-ECL-06385'
- 'LMC_SC14_175132'
- 'Gaia DR3 4661257710687207296'
summary_rows:
- label: 'outer period'
  value: '143.17 days'
  dim: 'follow-up by Avi Agola, 32 crossings from 1992 to 2025; first version: 143.3 +- 0.3 from OGLE alone'
- label: 'shape and turn of the outer orbit'
  value: 'eccentricity about 0.37, turning by about 2 degrees per year'
  dim: 'same follow-up; our own fit to the same crossings gives 0.39 and 1.9'
- label: 'events'
  value: '11 Dec 2022, 23 Feb, 23 Sep and 6 Dec 2023, 14 Feb and 27 Apr 2024'
  dim: 'OGLE-IV, I band'
- label: 'deepest'
  value: '0.47 mag on 23 Sep 2023, 0.48 mag on 16 Apr 2016'
  dim: 'the second is a single value'
- label: 'longest'
  value: 'more than 3 days, 4 to 7 Dec 2023'
  dim: 'with structure inside'
- label: 'inner period'
  value: '6.4702 days'
  dim: 'OGLE; its eclipses were last clear in 2014'
- label: 'values more than 0.08 mag low since 2015'
  value: '87 of 89 lie within 3 days of an expected crossing'
  dim: ''
- label: 'low nights in two 6-day windows of the outer orbit'
  value: '86 percent, best of 300 random draws 64 percent'
  dim: ''
- label: 'next crossings'
  value: 'about 22 to 24 Jan and 5 to 6 Apr 2027'
  dim: 'corrected on 2 Jan 2027, uncertain by 1 to 1.5 days; the first version gave 25 Jan from a fixed rhythm'
reproduce:
  command: uv run --with numpy python findings/code/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/reproduce.py
  files:
  - path: findings/code/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/reproduce.py
    label: 'Lists the low nights, folds them on the outer orbit and compares with random nights'
  - path: findings/code/ogle-lmc-ecl-06385-triply-eclipsing-triple-star-hendrik/lightcurve.csv
    label: 'OGLE-IV I-band light curve, 5795 values'
  repo: null
  data_inputs: 'OGLE-IV catalog of eclipsing binaries in the Large Magellanic Cloud, public light curves'
credit:
  observed_by: 'OGLE'
  measured_by: Hendrik (@Ginandstocks) with Claude (Anthropic)
  found_by: 'Hendrik (@Ginandstocks) with Claude (Anthropic), search for eclipses that move or vanish over the decades'
data:
  survey: 'OGLE'
  release: 'public light curve, 2010 to 2024'
  usage_rules: Public data; reduced extracts and small images
known_check:
  date: '2026-12-31'
  sources:
  - 'Skydex main branch'
  - 'SIMBAD through a mirror'
  - 'OGLE catalogs and remarks'
  - 'VizieR mirror'
  - 'OpenAlex, arXiv and Zenodo'
  result: 'Known as an eclipsing binary with vanishing eclipses: type ED/TEB in Graczyk et al. (2011, AcA 61, 103), who name an inclined third star as the cause of that class, and listed in Jurysek et al. (2018, A&A 609, A46) without parameters. No report of eclipses involving the third star or of an outer period was found (31 Dec 2026) in these papers, the OGLE-IV catalog and remarks, SIMBAD (mirror), arXiv, OpenAlex, Zenodo or Skydex. The same search found no triply eclipsing triple outside the Milky Way. Closest cases: OGLE-LMC-ECL-17782 has additional minima that Graczyk et al. explain by a disk, and OGLE-LMC-ECL-10350 has a remark on double primary eclipses. Papers that mention such eclipses only in the main text could have been missed.'
reported_to: not yet
---

## Plain-language summary

Two stars circle each other every six and a half days. A third star circles both every 143 days. When it crosses in front of the pair or passes behind it, the light drops for up to three days. The shape of such eclipses can reveal the masses and sizes of all three stars.

## Results

- **Not the inner pair.** The early eclipses sit at two sharp phases of 6.47 days. The new dips fall at many different phases, last longer and are up to three times deeper.
- **A steady outer rhythm.** All six events lie at two points of a 143.3-day orbit, about half an orbit apart. The low value of April 2016 fits as well.
- **Seen in two more surveys.** The follow-up by Avi Agola finds the crossings in TESS from 2018 to 2025 and in MACHO from 1992 to 2000. Our own search of MACHO, made separately, gives the same: all 12 nights with a dip in both colors fit one outer period between 143.0 and 143.2 days, while random nights reach at most 8.
- **The outer orbit turns.** The first crossing has kept its place to within about 3 days since 1992. The second came about 100 days after it in the 1990s, 80 days around 2020 and 74 days in 2024.
- **Not a camera effect.** Seventeen other eclipsing stars on the same detector stayed steady on those nights.

## Discussion

- **Dips that do not fit.** Gaia saw a dip of 0.13 mag on 11 May 2015, away from the expected crossings and from the inner eclipses. The MACHO dip of December 1994, listed here as unexplained in the first version, does fit, because the second crossing came later in the orbit at that time. A Gaia dip of January 2015 falls on an eclipse of the inner pair. Two single OGLE values in December 2023 and January 2024 are also low.
- **Two pairs instead of three stars.** Mutual eclipses in a system of four stars are not excluded. A full model of the light curve is needed.
- **Membership.** Motion and brightness fit the Large Magellanic Cloud. There is no spectrum.
- **Why the inner eclipses stopped.** The third star probably tilts the orbit of the pair, as suggested for this class in 2011.

## Correction of 2 January 2027

The first version predicted the next crossing for 25 January 2027, uncertain by 1 to 2 days. It assumed that both crossings keep a fixed rhythm. The second one comes a little earlier on each orbit, so the better date is 22 to 24 January. The follow-up by Avi Agola found this first. Our own fit to its 32 crossings gives 22 January (95 percent: 21 to 24 January) and 6 April (5 to 7 April).

Dense brightness measurements from 21 to 26 January 2027 would test the prediction. The crossing around 5 to 6 April is the safer target, because the first crossing has been more regular.
