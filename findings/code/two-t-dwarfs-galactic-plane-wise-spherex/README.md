Working scripts for the two candidates, numbered in the order they ran. They are research code: module names were changed for this copy (spherex_psf = sx, neighbours = ts, 3_spectrum = rc) and paths point to a local `work` folder, so imports need adjusting before a rerun.

Inputs are public: unTimely (unWISE NEO7 time-domain catalogue), WISE and NEOWISE single exposures, and SPHEREx spectral images, all from IRSA's public cloud buckets.

- `candidates.csv`: measured values for both objects
- `spectra.csv`: binned SPHEREx spectra, microjanskys
