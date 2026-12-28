# Two motions in the Ylgr stellar stream field

The data show a velocity difference between two catalogued stars only 2.97 arcmin apart and two concentrations of fainter stars in proper motion nearby. Two additional Sloan spectra and one Gaia radial velocity agree approximately with forecasts for those concentrations. Which stars belong together remains uncertain. The DESI comparisons give mixed results. The data cannot identify a particular perturbation.

### Run the offline check

From this directory, use Python 3.10 or newer. This command needs only the standard library. It reads the files here without fetching data, changing files or importing any local modules.

```sh
python3 -B review.py
```

The script verifies SHA-256 digests in `receipts.json`, rotates the close pair into a common tangent plane, recomputes the velocity differences, reconstructs the local proper-motion coordinates, counts the three bins, checks the Gaia velocity selection, compares withheld log scores and checks the compactness of illustrative sets of past orbits. It also prints failed forecasts. It uses the supplied fit coefficients and per-star scores. The commands below evaluate models directly.

The offline audit also verifies C minus A by exposure date, direct and adjusted DESI forecasts, and the two targeted checks against Gaia DR3 and DR4. A second table [auxiliary.json](auxiliary.json) bundles eight smaller CSV tables as lists of text lines keyed by table name. The readers in `review.py` and `geometry.py` handle either layout.

### How to read the files

* [FORECASTS.md](FORECASTS.md) records which measurements were examined at each stage. The decisions were recorded locally. No predictions were registered externally.
* [METHODS.md](METHODS.md) explains definitions, assumptions, controls, exceptions and uncertainty.
* [SOURCES.md](SOURCES.md) identifies the catalogs and prior work. [sources.json](sources.json) contains full public queries, endpoints, release paths, byte counts and checksums.
* [stars.csv](stars.csv) gives the close pair, an adjacent star, a low-weight comparison and two additional Sloan targets. [luminous_measured.csv](luminous_measured.csv) gives the two additional Gaia RVS targets and six stars with blue colors. [wings_test.csv](wings_test.csv) includes the failed northern forecast. Use the integer source IDs as strings when importing into spreadsheet software.
* The census table in [auxiliary.json](auxiliary.json) lists the nearest entries in a second compilation for the historical velocity sample and five new RVS and Sloan tests. The last four columns refer only to matches within one arcsecond, including a velocity calculation at the compilation’s adopted orbital distance for three stars.
* The lower plot of `motions.webp` magnifies the central portion of the proper-motion distribution. The sky positions stay fixed as the highlights cycle. The two white outlines mark the bright pair, excluded from the 1,109-source sample. `spectra.webp` compares forecasts with cataloged radial velocities. Lilac on the velocity plot flags a low signal-to-noise spectrum. The plot omits other tests described below and in the tables.

### Additional offline tests

The numerical scripts use NumPy, pandas and SciPy. The rendering script uses Pillow and Matplotlib's bundled DejaVu fonts. Raw-data checks additionally use Astropy, PyArrow and requests. The analysis used Python 3.12, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, Pillow 13.0.0, Matplotlib 3.10.8, Astropy 7.2.4, PyArrow 27.0.0 and requests 2.34.2. A single BLAS thread is sufficient.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -B motion.py --refit
python3 -B bridge.py --complete
python3 -B population.py --refit
python3 -B bright.py --refit
python3 -B counts.py --refit --cells
python3 -B photometry.py
python3 -B offsets.py
python3 -B poles.py
python3 -B dynamics.py --six --seven
python3 -B north.py --refit
python3 -B visuals.py rendered
```

* `motion.py` evaluates the frozen even-index fit on odd-index stars and optionally refits the perspective coefficient in each half and both together. `bridge.py` omits entire longitude bands and refits the geometric alternatives. Some of the narrowest training samples give optimization warnings. The script reports deviations from the tabulated scores.
* `population.py` evaluates the broader exploratory mixture and refits after dropping legacy and SDSS counterparts. Add `--bootstrap 240` to refit on resampled sky cells. The fitted solutions can differ across optimizers. `bright.py` recomputes the extended velocity selection, shifted controls and the trial omitting two degrees around the new Gaia target.
* `counts.py` evaluates the local velocity mixtures and foregrounds. `photometry.py` leaves out the highlighted Sloan stars when fitting the color sequence. `offsets.py` checks four clusters and nearby RR Lyrae stars.
* `poles.py` evaluates the conditional pole separation of the close pair on a distance grid with both formal and inflated velocity errors. [outer_rvs.csv](outer_rvs.csv) includes the weak seventh velocity measurement and 128 comparisons.
* `dynamics.py` independently integrates the reported five-star and optional six- and seven-star solutions using DOP853. This verifies existence for the tabulated fitted parameters. It does not optimize a new progenitor.
* To repeat the slower 400,000-particle population stress test on Linux, compile the included C++ source into a local shared library. Only use a library you built and trust. The executable path below is relative to this directory.

```sh
g++ -O3 -fPIC -shared integrate.cpp -o liborbit.so
python3 -B dynamics.py --forward liborbit.so
python3 -B encounters.py liborbit.so
```

The last command screens 147 globular clusters for recent close passages. It compares the maximum per trial with the passages table in [auxiliary.json](auxiliary.json). To verify the derivation of the clusters table in [auxiliary.json](auxiliary.json), add `--sources orbits_table.txt harris_mwgc.txt` with local paths to the matching files in `sources.json`.

### Optional cross-check against public releases

```sh
python3 -B archive.py cache --download
python3 -B calibrate.py cache
python3 -B offsets.py --cache cache
python3 -B spectra.py cache --download
python3 -B survey_checks.py cache --download
python3 -B north.py --cache cache --fetch-matches
python3 -B visuals.py plots --cache cache
```

Choose a cache directory outside version control. The first run requests roughly 487 MB before compression in the cache. Omit `--download` when using an existing cache. The archive script checks the sixteen versioned files by SHA-256, the row counts of 53 survey queries and key derived tables by identifier and value. TAP row ordering and service availability may change. A checksum mismatch on a returned TAP text response is reported separately from disagreements in the data. The two mutable literature references for cluster properties are recorded separately and need no download. `calibrate.py` checks the other-stream velocity benchmark, Sloan repeats and stellar parameters against the gravity table in [auxiliary.json](auxiliary.json). These routines were checked against the analysis cache. The additional spectra and sky image require about 31 MB. The DESI and Gaia checks request about 92 MB more, including 117 DESI coadd files. Both commands take the same cache path, and `--download` is unnecessary once all files are present. The replay was checked against the archived analysis products. A separate end-to-end download was not attempted. The optional `visuals.py` command with a cache renders the submitted cutout and velocity chart. Without a cache, it produces a different chart of Gaia positions plus the velocity chart.

The optional northern check refits the two orbits against their seed samples and regenerates radial-velocity forecasts from stored Gaia measurements. With an archive cache it checks the northern Sloan rows against SSPP. The explicit `--fetch-matches` flag downloads four additional DESI coadds for matched stars, about 0.52 MB in total. The control counts use the supplied table.

The package tests the main conclusions and includes summaries of additional trials. It does not regenerate every archived fit, exploratory sky search, alternate orbit initial condition, sensitivity table or failed query. The observatory source products remain with their respective archives.

Analysis by Wentao Li, with AI assistance from GPT-6.3 Astra (OpenAI).
