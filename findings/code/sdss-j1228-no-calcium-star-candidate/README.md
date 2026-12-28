# SDSS J1228+0002: files

`python3 measure.py` repeats the main measurement in under a minute (numpy only).

| File | Content |
|---|---|
| `spectra.csv` | Public spectra: SDSS J1228+0002 from Sloan DR20 (MJD 60030, field 103247, sdss_id 79236199; already shifted to rest) and LAMOST DR12 (obsid 902316143), plus LAMOST spectra of the published stars J1029+1729, J1253+0753 and J0815+4729 as controls |
| `models.csv` | One-dimensional equilibrium model spectra (Korg, MARCS atmospheres) at 5,750 and 6,000 K, log g 3.5: without metals, and with calcium or carbon added |
| `measure.py` | Calcium K strength, calcium limit and carbon band for every spectrum |
| `candidates.csv` | The 33 stars with the weakest calcium for their colour, with published stars marked |
| `model_spectra.jl` | How the models were computed |

**Search.** Sloan: 19,407 stars of DR20 with BOSS spectra and a colour or a pipeline metallicity that allows a very iron-poor star. LAMOST: 734,532 spectra in the DR12 A-type catalogue, matched to Gaia; 2,052 spectra of 1,844 stars are too red for A stars and have a weak calcium K index. Each spectrum with little calcium K for its colour was fitted with model spectra, with speed, calcium, carbon and all other metals free.

**Cuts for `candidates.csv`.** Signal to noise above 10 near the K line, best calcium plus one sigma below 1/1,600 of the Sun ([Ca/H] <= -3.2), other metals below 1/2,000 (95%), away from the plane of the Milky Way. We removed spectra where the pixels at the K line are missing in the original Sloan file, one star with calcium in emission and one noisy hot star.

**Columns.** `ca_h_best` and the limits come from the automatic survey fit; "none" means that no calcium is preferred. For J1228+0002 use the safer limits from `measure.py`. Colours are Gaia BP - RP, corrected with the SFD dust map; temperatures follow from the colour and stop at 6,500 K.

**Acknowledgements.** Sloan Digital Sky Survey V (www.sdss.org), funded by the Alfred P. Sloan Foundation, the Heising-Simons Foundation, the National Science Foundation and the participating institutions. Guoshoujing Telescope (LAMOST), a National Major Scientific Project built by the Chinese Academy of Sciences. ESA mission Gaia (www.cosmos.esa.int/gaia), processed by the Gaia DPAC. VizieR (CDS). Line lists: VALD and Masseron et al. (2014).
