# Motion of interplanetary dust in DESI's night-sky spectra

`uv run --with numpy python analyse.py` prints nearly every number on the page from the tables here (about 20 seconds). Not attached: the simulation of DESI's wavelength step and the check with moonlit sky as the template. Speeds in km/s, positive = moving away.

| File | What it is |
| :--- | :--- |
| `exposures.csv` | 3,776 dark DESI exposures (Sun more than 18° below the horizon, Moon below the horizon, 600 s or longer). `dlon`: ecliptic longitude minus that of the Sun (positive = evening side); `beta`: height above the ecliptic; `sunlon`: longitude of the Sun; `gal_l`, `gal_b`; `vrot`: motion of the telescope from the Earth's rotation; `at_rest`: shift that a source at rest would show; `star_map`: starlight in 10th-magnitude stars per square degree, from Gaia DR3; `sunlight1`, `sunlight3`: strength of the solar lines; `fit1`, `fit2`, `fit3`: speeds from three programs |
| `stacks_plane.csv`, `stacks_high.csv`, `stack_errors.csv` | Average evening-side and morning-side spectra, the solar atlas at DESI's resolution, and errors from drawing whole nights again |
| `planted.csv` | Made-up spectra with a known shift, sent through the same averaging |
| `spectrographs.csv` | The ten spectrographs of DESI one by one (`fit3`) |
| `moonlit.csv` | Control: exposures lit by the Moon, with the Moon's own speed taken off |
| `wham.csv` | Speeds from table 1 of Reynolds, Madsen & Moseley (2004) |
| `disc_models.csv`, `model_grid.csv` | Shifts of model dust discs, from `dust_model.py` |
| `starlight.py` | Fits discs and a free share of starlight together (about 3 minutes) |
| `fetch_sky.py`, `make_stacks.py` | Rebuild the averages from DESI's public files (about 19 GB of traffic) |
| `make_figure.py` | Draws the figure |

## How the speeds were measured
- **Three programs**, each written separately, fit every exposure (`fit3`: 3,642 of the 3,753) with a shifted solar atlas, a smooth continuum and night-glow terms. `fit1` and `fit2` use spectrograph 0; `fit3` uses the median of all ten and was made without seeing the other two. Their code is not attached, only their results.
- **The averages** need no fit of single exposures: average evening spectrum minus average morning spectrum, compared with the change that 1 km/s makes in the solar atlas.

## What is weak
- **The averaging recipe was chosen after seeing results.** With the broad bands of the night glow left in, the four wavelength parts disagreed (24.7, 16.3, 16.7, 15.8 km/s at 90 to 120° from the Sun). Taking off a running mean of 5 Å makes them agree (18.9, 17.8, 18.4, 17.4). `analyse.py` prints all 15 versions, and the page gives the full range over them and the three programs. Straight-line interpolation was tried first and dropped, because it returned only 11 to 15 of a planted 16 km/s.
- **The planted test** checks the averaging only. Its night glow is by construction free of solar lines.
- **The template.** With the average of 154 moonlit DESI spectra in place of the solar atlas, the averages give 17.0 km/s at 90 to 120° (16.0, 17.1 and 17.6 with the faintest, middle and brightest third of them). Night glow left in the moonlit spectra probably lowers the value.
- **Only differences count.** Opposite the Sun, where the shift should be zero, the programs give between -7 and +2 km/s. The figure therefore puts zero midway between evening and morning.
- **DESI's own wavelength step.** The DESI pipeline lines up each science exposure with a fixed night-sky spectrum that contains solar lines. In our simulation this takes out 4 to 16 % of a real shift, depending on the noise. We assumed the public version of the code; nothing is corrected for this.
- **Starlight.** Letting its share float gives 4 to 17 % near the planets' plane, depending on the program. Taking it out leaves 11 to 19 km/s for the dust at 90 to 120° from the Sun. Thicker discs fit better than thin ones, but a thin disc with 17 to 27 % starlight is not safely excluded, so we make no claim about the thickness of the cloud.
- **Change through the year.** Opposite the Sun the speeds change by 1 to 4 km/s through the year. Starlight would do this with the same timing. No claim.
- The disc models are simple: smooth, no planets, the Earth on a circle.

## Credits
DESI Data Release 1 (DESI Collaboration et al. 2026, AJ 171, 285), CC BY 4.0. Changed: we took medians over sky fibres, divided by a smooth continuum and averaged over exposures.

This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI). DESI construction and operations is managed by the Lawrence Berkeley National Laboratory. This material is based upon work supported by the U.S. Department of Energy, Office of Science, Office of High-Energy Physics, under Contract No. DE-AC02-05CH11231, and by the National Energy Research Scientific Computing Center, a DOE Office of Science User Facility under the same contract. Additional support for DESI was provided by the U.S. National Science Foundation (NSF), Division of Astronomical Sciences under Contract No. AST-0950945 to the NSF's National Optical-Infrared Astronomy Research Laboratory; the Science and Technology Facilities Council of the United Kingdom; the Gordon and Betty Moore Foundation; the Heising-Simons Foundation; the French Alternative Energies and Atomic Energy Commission (CEA); the National Council of Humanities, Science and Technology of Mexico (CONAHCYT); the Ministry of Science and Innovation of Spain (MICINN), and by the DESI Member Institutions: www.desi.lbl.gov/collaborating-institutions. The DESI collaboration is honored to be permitted to conduct scientific research on I'oligam Du'ag (Kitt Peak), a mountain with particular significance to the Tohono O'odham Nation. Any opinions, findings, and conclusions or recommendations expressed in this material are those of the author(s) and do not necessarily reflect the views of the U.S. National Science Foundation, the U.S. Department of Energy, or any of the listed funding agencies.

Solar atlas: TSIS-1 Hybrid Solar Reference Spectrum, version 2 (Coddington et al. 2021, Geophys. Res. Lett. 48, e2020GL091709), LASP, University of Colorado. Phase function of the dust: Hong (1985). Star map: ESA Gaia DR3, processed by the Gaia DPAC.
