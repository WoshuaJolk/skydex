# Reproducibility Companion: DESI DR1 Asteroids in Fibres (`desi-dr1-asteroids-in-fibres`)

Standalone tables and Python standard-library verification scripts reproducing all four pillars of the DESI DR1 fibre-asteroid investigation:

```bash
python3 check_counts.py
python3 refit.py
```

- `check_counts.py` verifies all detection counts (326 distinct asteroids across multi-exposure `TGT`, pure `SKY`, and single-exposure `TGT` passes), all three negative controls, JPL Horizons (`0.014"` median, `N=34`), independent `DOP853` orbit integration (`326/326` within `1.32"`, `0.0027"` median), independent median/MAD flux confirmation (`236/254 = 92.9%`), the 20 vetted `ZWARN=0` misclassifications (`16` confirmed + `4` probable; `17/20` corrupting `zpix` `ZCAT_PRIMARY`; `20/20` extragalactic DR9.1 `photo-z`), and the 98-asteroid three-arm reflectance taxonomy (`97` previously unclassified, `48` with WISE/IRAS albedos).
- `refit.py` recomputes the physical $V$-band dwell-flux correlation, the WISE/IRAS thermal-albedo Spearman rank correlations ($4.0\sigma$), and the Gradie & Tedesco (1982) main-belt compositional gradient directly from the CSV tables.
