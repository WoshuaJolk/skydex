---
id: "tic-154266038-probable-triple"
name: "TIC 154266038 (Gaia DR4 1985094649691233024): a probable triple star hiding an eclipsing pair"
short_description: "TIC 154266038: two dim stars eclipse each other every 16 days, probably while circling a brighter one"
claim: "TIC 154266038 (G = 13.25) shows two V-shaped eclipses per 15.963-day orbit. The bright star shows no motion on that orbit (velocity semi-amplitude below about 7.5 km/s, nominal 95% limit), and its Gaia velocities and the eclipse times shift in opposite directions on Gaia's 9-year orbit. We propose a probable triple star, not yet confirmed: a pair of likely red dwarfs and a brighter star."
claim_type: "new discovery"
kind: "eclipsing binary, probable triple star"
uat: ["Eclipsing binary stars", "Trinary stars"]
moving: false
discoverer: "Simonluca Landi (@simonlucalandi)"
discovered_date: "2026-12-28"
viewer: "data-plot"
images: {"cutout": null, "fov_arcsec": 60, "survey": "auto"}
coords: {"ra_deg": 342.063947, "dec_deg": 47.828368, "epoch_mjd": null}
identifiers: ["TIC 154266038", "Gaia DR4 1985094649691233024", "Gaia DR3 1985094649691233024", "2MASS J22481533+4749421", "UCAC4 690-121540", "AllWISE J224815.34+474942.1"]
summary_rows: [{"label": "eclipse period", "value": "15.963 d", "dim": "two eclipses per orbit, 25 timed in 8 TESS sectors"}, {"label": "eclipse depth", "value": "about 3.5%", "dim": "of the star's light; V-shaped, 3.3 and 4.3 h long"}, {"label": "bright star at 15.96 d", "value": "below about 7.5 km/s", "dim": "nominal 95% limit over the orbits tested, 49 Gaia velocities"}, {"label": "outer orbit (Gaia DR4)", "value": "3326 +/- 365 d", "dim": "longer than the Gaia data used, so still loose"}, {"label": "status", "value": "probable, not confirmed", "dim": "the link between the pair and the bright star needs a test"}]
viewer_data: {"plot": {"mode": "timeseries", "x_label": "Hours from the middle of the eclipse", "y_label": "Brightness (1 = normal)", "y_ref": 1, "series": [{"label": "Eclipse A (6 combined)", "points": [[-7.0, 1.0002], [-6.75, 0.9999], [-6.5, 1.0], [-6.25, 0.9982], [-6.0, 1.0], [-5.75, 1.0005], [-5.5, 1.0017], [-5.25, 1.0003], [-5.0, 1.0025], [-4.75, 1.0003], [-4.5, 1.0012], [-4.25, 1.001], [-4.0, 1.0002], [-3.75, 1.0031], [-3.5, 0.9984], [-3.25, 0.9984], [-3.0, 1.0018], [-2.75, 0.9983], [-2.5, 1.0036], [-2.25, 0.999], [-2.0, 1.0009], [-1.75, 0.9962], [-1.5, 0.9953], [-1.25, 0.9916], [-1.0, 0.9822], [-0.75, 0.9773], [-0.5, 0.9694], [-0.25, 0.9615], [0.0, 0.9625], [0.25, 0.9667], [0.5, 0.9718], [0.75, 0.9768], [1.0, 0.9825], [1.25, 0.9924], [1.5, 0.9964], [1.75, 1.0001], [2.0, 1.0014], [2.25, 1.004], [2.5, 0.9992], [2.75, 1.0003], [3.0, 0.9992], [3.25, 0.9993], [3.5, 1.0], [3.75, 1.0003], [4.0, 0.9979], [4.25, 0.9981], [4.5, 0.9993], [4.75, 0.9991], [5.0, 1.0008], [5.25, 1.0017], [5.5, 1.0011], [5.75, 0.9994], [6.0, 1.0013], [6.25, 1.0002], [6.5, 1.0019], [6.75, 1.0], [7.0, 1.0004]]}, {"label": "Eclipse B (8 combined)", "points": [[-7.0, 1.0005], [-6.75, 0.9981], [-6.5, 1.0014], [-6.25, 0.9997], [-6.0, 1.0012], [-5.75, 0.9995], [-5.5, 0.9994], [-5.25, 0.9989], [-5.0, 0.9997], [-4.75, 0.9989], [-4.5, 0.9986], [-4.25, 1.0011], [-4.0, 1.0005], [-3.75, 1.0015], [-3.5, 1.0008], [-3.25, 0.9972], [-3.0, 1.0003], [-2.75, 1.0019], [-2.5, 0.999], [-2.25, 0.9968], [-2.0, 0.995], [-1.75, 0.9916], [-1.5, 0.9851], [-1.25, 0.982], [-1.0, 0.9766], [-0.75, 0.9724], [-0.5, 0.9707], [-0.25, 0.9659], [0.0, 0.968], [0.25, 0.9697], [0.5, 0.9738], [0.75, 0.976], [1.0, 0.9822], [1.25, 0.9867], [1.5, 0.9884], [1.75, 0.9945], [2.0, 1.0002], [2.25, 0.9999], [2.5, 1.0004], [2.75, 1.0014], [3.0, 1.001], [3.25, 0.9999], [3.5, 1.0022], [3.75, 1.0009], [4.0, 1.0], [4.25, 0.9993], [4.5, 1.0002], [4.75, 0.9989], [5.0, 1.0011], [5.25, 0.9988], [5.5, 0.9985], [5.75, 0.999], [6.0, 1.0009], [6.25, 0.9999], [6.5, 1.0024], [6.75, 0.9995], [7.0, 1.0003]]}]}}
reproduce: {"command": "python3 findings/code/tic-154266038-probable-triple/check.py", "files": [{"path": "findings/code/tic-154266038-probable-triple/README.md", "label": "What each file is"}, {"path": "findings/code/tic-154266038-probable-triple/check.py", "label": "Fits, controls and forecast"}, {"path": "findings/code/tic-154266038-probable-triple/eclipse_times.csv", "label": "The 25 eclipse times"}, {"path": "findings/code/tic-154266038-probable-triple/folded_eclipses.csv", "label": "The two eclipses, combined"}, {"path": "findings/code/tic-154266038-probable-triple/gaia_velocities.csv", "label": "49 Gaia DR4 velocities"}, {"path": "findings/code/tic-154266038-probable-triple/gaia_orbit.csv", "label": "Gaia DR4 orbit with correlations"}, {"path": "findings/code/tic-154266038-probable-triple/forecast.csv", "label": "Expected eclipse times, July to December 2027"}], "repo": null, "data_inputs": "Public TESS light curves (QLP) and full-frame images (TESSCut) from MAST; Gaia DR4 orbit, velocities and spectra"}
credit: {"observed_by": "NASA TESS; ESA Gaia (DPAC)", "measured_by": "Simonluca Landi, working with Claude AI agents; reviewed by a second AI model (Codex), not by a professional astronomer", "found_by": "Listed without a period among about 900,000 unvetted eclipse candidates by Kostov et al. (2025). Outer orbit: Gaia DR4. Eclipse period and probable triple: Simonluca Landi, working with Claude AI agents"}
data: {"survey": "TESS; Gaia", "release": "TESS sectors 16, 17, 56, 57, 76, 77, 83 and 84; Gaia DR4", "usage_rules": "Public data. TESS: MAST, QLP (Huang et al. 2020) and TESSCut (Brasseur et al. 2019). Gaia: ESA/Gaia/DPAC, credit required"}
known_check: {"date": "2026-12-28", "sources": ["VizieR (mirror), by position: 737 catalogues, including the October 2026 copy of AAVSO VSX, Gaia DR3 variables and Kostov et al. 2025", "NASA ADS, OpenAlex and DataCite, by TIC and Gaia names", "TESS Eclipsing Binary catalogue; NED; Skydex"], "result": "We found no published period and no confirmed eclipses. The star is in Kostov et al. (2025) as an unvetted candidate without a period, and in VSX as a rotating variable. Gaia DR3 already listed its curved sky motion, and Gaia DR4 the 9-year orbit."}
reported_to: "not yet"
---

## Plain-language summary
Two dim red stars seem to pass in front of each other every 16 days, hidden in the light of a brighter star. All three probably belong together, with the pair and the bright star circling each other in about nine years.

## Introduction
Triple stars are common, but the third star is often known from a single clue. Here the eclipses, the velocities and the motion on the sky can be compared.

## Methods
We timed 25 eclipses in eight TESS sectors and compared them with 49 Gaia DR4 velocities and the Gaia orbit. We wrote the rule for the first velocity test before looking at the data; the other tests came later. We also searched the 55 Gaia spectra for a second set of lines.

## Results
- **The bright star is unlikely to be one of the eclipsing stars.** With a companion of similar mass it would swing by tens of km/s. We find less than about 7.5 km/s (nominal 95% limit over the orbits tested). A two-star model barely improves the fit to the spectra (chi-square 6.5 better, against 103 to 170 for simulated twin stars).
- **The eclipses fit a dim pair.** Two stars of about 0.6 Suns, giving roughly a tenth of the light, roughly match the depths. This is an estimate, not a fit.
- **The outer motion agrees.** On the Gaia orbit, the eclipse times shift by +11.2 ± 1.8 minutes and the bright star by -5.8 ± 1.6 km/s (about 5.4 to 6.8 expected in size, depending on the pair's light). The opposite signs are what one system requires.
- **The size agrees too.** For a bright star of one Sun, two 0.6-Sun stars would give a sky orbit of 2.5 au for the centre of light. Gaia measures 2.4.

## Discussion
**The link is not proven.** Of random circular outer orbits, 4% fit the times and velocities as well; with Gaia's period and any phase, 19% do. These are not probabilities of a chance link. The times alone fit a smooth curve equally well. An unrelated eclipsing pair on the same line of sight remains possible, and Gaia lists a neighbour 2.4 arcsec away, though it seems too faint (0.4% of the G light).

**New eclipse times would help.** The first good eclipse for Europe is expected around 02:29 UTC on 19 July 2027, then every 15.96 days. That is 30 minutes after our reference time (68% range 19 to 46, 95% range 12 to 67). A constant period predicts 14 ± 2 minutes and a smooth curve 62 ± 8. The ranges are wide, so one eclipse may not decide, but several would narrow the orbit. The star has TESS magnitude 12.7, and a 3.5% dip should be within reach of a good amateur telescope. Sharp images could also show whether the bright star itself dims.

## Names and citation
This star is also listed as: TIC 154266038, Gaia DR4 1985094649691233024 (the same number in Gaia DR2 and DR3), 2MASS J22481533+4749421, UCAC4 690-121540, AllWISE J224815.34+474942.1.

To cite this entry: Landi, S. (2026), "TIC 154266038 (Gaia DR4 1985094649691233024): a probable triple star hiding an eclipsing pair", Skydex, https://skydex.org/tic-154266038-probable-triple

New observations are welcome as a follow-up to this entry; the most useful ones are described in the Discussion.
