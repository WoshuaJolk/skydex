# stars-vanished-gaia-dr4-hendrik

Star codes: aur, oph, cma and cep, after their constellations.

- `gaia.csv`: Gaia DR4 epoch photometry.
- `ztf_images.csv`: our own aperture photometry on single ZTF r images, relative to neighbor stars. 1 is the Pan-STARRS level for oph and the level since 2024 for aur. For aur, the median image from before late 2023 was subtracted first, because a very bright star is nearby.
- `neowise.csv`: NEOWISE single exposures of good quality. The cma star is blended with its neighbor.
- `analyze.py`: summary of all numbers (standard library only).
