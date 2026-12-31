# Spitzer check of December 30, 2026: files
Measured by an AI session (Claude) for @lbillings-pixel; reviewed by a second one.
- `RULES.md`: the rules, written before the controls, with every later change. For this copy a name was replaced by the handle, and three mentions of private files and of the reviewer were reworded; no rule, number or date was changed.
- `code/`: `run_all.sh RAWDIR` repeats everything up to the limits from public archives (7.8 GB). `06` to `09` measure the sources, test the neighbors, compare with the published catalog and repeat the noise estimate.
- `tables/result.csv`: the five sources (AB J, fluxes and errors in microJy for 3.6 and 4.5 microns, colors, verdicts of both methods). `result_region_noise.csv`: the same with the first noise estimate.
- `tables/noise_draws.csv`: 20 random choices of blank sky with each noise estimate.
- `tables/controls_real.csv`: every galaxy, star-like source and the known T2 dwarf that was measured. The planted dwarfs and blank places (large) are summed up in `gates.csv` and `gates_first.csv`; `02_controls.py` makes the full table (`controls.csv.gz`), which `03` and `04` read.
- `tables/red_stars.csv`, `neighbor_check.csv`, `catalog_check.csv`, `regions.json`: simulated red stars, neighbor test, comparison with the published catalog, star images and noise per region.

Sources: DeepDrill images (Lacy et al. 2021, DOI 10.26131/IRSA491), DeepDrill forced photometry (Nyland et al. 2023) and VIDEO DR5 (ESO). T dwarf colors: Kirkpatrick et al. 2021.
Weak points: only 19 of the 86 star-like red sources look like M dwarfs in J-Ks, so the red-star test rests on simulated stars with rough typical colors.
