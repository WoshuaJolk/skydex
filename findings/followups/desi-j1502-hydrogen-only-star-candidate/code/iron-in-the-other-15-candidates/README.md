# Iron in the 15 candidates that only DESI had measured

| File | What it does |
|---|---|
| `mean_iron.py` | Fetches 46 public DESI DR1 spectra and prints the mean iron of three groups (about a minute) |
| `iron_stars.csv` | The 46 stars: 15 candidates and 31 stars with published iron, with the source of each value |
| `iron_model.csv` | Hydrogen-only model spectrum and depth of the iron lines (times 100,000) for four temperatures and five [Fe/H] |
| `fifteen_results.csv` | Star by star: iron from two analyses, verdict and reason |
| `sloan_calcium.py` | Fetches six public Sloan spectra and measures the calcium K line of J1228+4912 and J0006+2724 |
| `first_supernova.py` | Compares J1502+3505 with explosion models (needs the StarFit 0.19.1 tables, see its header) |
| `element_limits.csv` | The numbers used for J1502+3505 on three abundance scales, with the source of each correction |

## Order of events

The tests and their pass marks were written down on 2026-12-27 at 09:26 UTC, before anything was measured. What differs from the plan, or failed:

1. **Calcium in the other spectra.** The planned test (all light missing within 6 A of calcium K) was too weak: it could not confirm even published stars, and it rejected 22 of 25 ordinary Sloan stars where the plan asked for 90%. We then used the line fit of the original page. That choice came after seeing the first one fail. With it, 23 of 25 ordinary Sloan stars are rejected and none is confirmed by mistake. Both versions wrongly reject one published star near -3.6, SDSS J1436+0301. With LAMOST spectra the line fit confirmed two ordinary stars by mistake, so LAMOST is not used for any verdict. By the strict rule of the plan (no published star below -3.5 may be rejected) the test is void, so the two stars that pass it are called supported, not confirmed.
2. **Far-red calcium lines** (8500 to 8660 A). In the check stars they disagree with calcium K by more than the 0.3 allowed, in the direction that three-dimensional models predict. No verdict rests on them.
3. **Star by star.** The plan tested iron only for the 15 together. The values for single stars were added later.
4. **Mass of the first star.** The plan allowed a mass only if the 95% range was narrower than a factor of 2. It never was.

## Mean iron

- All iron lines between 3835 and 5395 A are fitted at once. Calcium, magnesium b, the CH band and the hydrogen cores are left out. The noise is the scatter of the same fit at wrong speeds, 250 to 2,600 km/s away.
- Models: Korg.jl 1.3, one-dimensional MARCS atmospheres, LTE. A = 7.51 for solar iron in the models.
- Candidates: -4.11 (-4.28 to -3.96) with this script, -4.29 (-4.52 to -4.13) with our longer version, -4.19 (-4.30 to -4.09) from a second analysis with separate code that got the spectra without names. We quote -4.2 +/- 0.2.
- Known stars: published means -2.86 and -3.40 come back as -2.80 and -3.35 here, and as -2.84 and -3.44 in the second analysis.
- 150 K cooler or hotter moves the mean by 0.1. Leaving out any one star gives -4.19 to -4.00. J1426+5201 carries about 41% of the weight. With equal weight for every star the detection drops to 3.1 to 3.6 sigma.
- The 15 stars were picked for weak calcium, and the mean describes the group. It does not apply to each star.

## Columns of fifteen_results.csv

- `iron_sigma`, `fe_over_h`, `fe_low`, `fe_high`, `fe_below_2sigma`: our analysis. A value is given only from 2 sigma up; an empty limit means it is above the range of the models.
- `second_*`: the second analysis. "<" marks a limit.
- `verdict` compares with the claim of the original page (iron below about 1/3,000 of the Sun).

## Other public data

- LAMOST spectra of J0229+0220, J1426+5201 and J1610+0419: too noisy to decide.
- MMT/Hectochelle spectrum of J1228+4912 (public archive, 5150 to 5300 A): signal-to-noise 5, no help. That team observed the star before us.
- J-PLUS DR3 narrow-band brightness: covers J1426+5201 and J1435+5037, with errors 5 to 10 times the difference to be tested.
- Not used, because the archives ask for a user account or an e-mail address: WHT/ISIS spectra of J0006+2724 (October 2018) and Subaru/HDS spectra of J0946-0340 (April 2023). Other teams chose and observed these stars before us.

## First supernova

- Masses are on the model grids: 10 to 100 Suns for ordinary explosions, 140 to 260 for pair-instability ones (helium cores of 64 to 133). Theory error 0.2 dex per element. The mix with hydrogen may not go below the minimum of Magg et al. (2020).
- Two more kinds named in the plan, spinning first stars (56 published models) and a plain mixture of ordinary halo gas, and one added later, hypernovae, were tested with a longer script that is not included here. With 0.2 dex theory error their best chi2 is 56, 91 and 61 on the one-dimensional scale and 20, 37 and 26 on the three-dimensional one, so all three are excluded there.
- Corrections are one shift per element, taken at the abundance of the limit or at the nearest edge of the published grid.
- Three hundred artificial stars were drawn from each family. The 68% mass range held the true mass in 83% (one supernova) and 73% (small leak) of cases, against a planned 58 to 78%.
- Three scales: one-dimensional; three-dimensional and out of equilibrium; and the same with carbon set from the atomic lines (0.6 above CH, as found in J0815+4729, arXiv:2608.26731).
- Carbon from CH moves by -0.9 (arXiv:2509.24555, hottest models 6250 K, so slightly extrapolated). The original page used -0.6 to -1.0 as a range.

## Acknowledgements

DESI DR1 is used under CC BY 4.0 (DESI Collaboration, https://data.desi.lbl.gov/doc/acknowledgments/). Funding for the Sloan Digital Sky Survey V has been provided by the Alfred P. Sloan Foundation, the Heising-Simons Foundation, the National Science Foundation, and the Participating Institutions; see https://www.sdss.org. StarFit: A. Heger and collaborators. Software: Korg.jl, numpy, scipy, pandas, astropy.
