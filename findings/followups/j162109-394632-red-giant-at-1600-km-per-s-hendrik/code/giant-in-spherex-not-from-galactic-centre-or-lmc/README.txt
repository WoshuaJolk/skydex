Work on SDSS J162109.60+394632.6. Needs Python with numpy, scipy, pandas, astropy 8, requests, psutil.

Run without downloads, in this folder:
  mkdir -p data/gaia data/spx
  cp epoch_astrometry.csv data/gaia/ea.bin; cp m33_red_stars.csv data/gaia/m33.csv
  cp lmc_variables.csv data/gaia/lmcK.csv;  cp spherex_phot.csv data/spx/phot.csv
  python epoch.py data/gaia/ea.bin     refit of the Gaia DR4 epoch astrometry
  python path.py                       speed, escape speed, closest pass by the Galactic Centre
  python source_all.py                 possible source galaxies, chance rate
  python origin.py                     miss distances, companion mass, speeds from black-hole kicks
  python gc_robust.py                  Galactic Centre and LMC with other error choices
  python dist_k.py                     distance from the K band

With downloads (set DATA to the data folder):
  redctl.py   also needs gaia/m31.csv: gaiadr4.gaia_source within 1.3 deg of 10.685 +41.269, 19.3 < G < 20.2, 2.0 < BP-RP < 3.3
  vel.py, dwarf.py   SDSS DR17 full spectrum 10730-58244-0850 (sdss/), SDSS idlspec2d templates spEigenStar-55734.fits (templates/), PyHammer dwarf templates (templates/pyh/)
  spxget.py, spxphot.py k n, spxmerge.py   SPHEREx DR1 cutouts from IRSA; frames.csv lists spherex.obscore frames that cover the star; legacy/nb.csv lists Legacy Surveys DR9 neighbours
  spxfit.py, chart_data.py   spectra from the IRTF Spectral Library (irtf/)
  backtrace.py (library), bt_check.py, bt_run.py lg | far 10.7 | near 0, bt_ctrl.py, bt_far2.py   path back; gal/ holds the VizieR tables J/ApJ/843/16 and J/AJ/145/101 as .tsv (names with _ for /)
  mist_unpack.py, giant_limit.py   star size when thrown out; mist/ holds p0.00.txz, m0.50.txz, m1.00.txz, the MIST v1.2 EEP tracks without rotation
source_all.py is the older straight-line version, kept because it tests more galaxies by name, M87 among them.
The .txt files are the outputs quoted in the text. In the SPHEREx table, star 0 is the target, f and e are microjansky.
