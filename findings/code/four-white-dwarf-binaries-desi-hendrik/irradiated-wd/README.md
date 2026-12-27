# two-white-dwarfs-irradiated-companions-hendrik

- `catalog.csv`: the two stars.
- `spectra.csv`: DESI DR1 co-added spectra between 8440 and 8720 A.
- `ztf_J0825.csv`: ZTF g and r magnitudes of WD J0825+7411 (IRSA).
- `analyze.py`: period, phases of the DESI spectra and line strengths (needs numpy).
- `pipeline/desi_lines.py`: reads the public DESI files and measures the lines. It expects a candidate list of the author's own search for two further stars, set the coordinates in `T` by hand to run it alone.
