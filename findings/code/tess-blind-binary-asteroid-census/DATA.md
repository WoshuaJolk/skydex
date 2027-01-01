# Data these scripts read

Scripts read their inputs from a `data/` folder beside them. It is not committed, because it holds bulk light curves rebuilt from public TESS full-frame images (AWS bucket `stpubdata`, read with `s3phot.py`) and caches made from them.

- `data/lc/<number>_s<sector>.npz`: per-sector light curves from `s3phot.py`
- `data/hits_v2.json`, `data/paircache_v2.json`, `data/shapecache_v2.json`, `data/b_census_v2.jsonl`, `data/satcache.json`, `data/vet/`: census caches written by `score_v2.py`, `mm_v2.py` and `shape.py`
- `data/obs_2736_fold.npz`: ATLAS/ZTF photometry from the MPC get-obs API (`prep_obs.py`, `fold_obs.py`)

The 2027 forecast needs none of this: `python3 ops_predict.py 30` runs from the committed files alone.
