import os, sys, re, json
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
"""Actual footprint: L2 _wcs.asdf (_0001, F213, all detectors) s_region polygons.
Caches parsed polygons to footprint_cache.json (resume without redownload);
raw files deleted after parsing. Writes footprint.csv + systems_fp.csv
(in-footprint flags for primary NSS systems at PM-propagated positions)."""
sys.path.insert(0, "code"); sys.path.insert(0, "code/muse_1007nss")
from common import gate, W
from nsslib import parse_sregion, poly_area_deg2, classify_one
import numpy as np, pandas as pd, requests
from s3util import B
import asdf

os.makedirs(f"{W}/cache", exist_ok=True)
CACHE = f"{W}/cache/footprint_cache.json"
cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}

keys = []
for line in open(f"{W}/keys_L2.txt"):
    k = line.split("\t")[0]
    m = re.match(r"roman/public/1007/L2/(r\d+_0001)_wfi(\d\d)_f213_wcs\.asdf$", k)
    if m: keys.append((k, m.group(1), int(m.group(2))))
keys.sort()
print("wcs files:", len(keys), flush=True)
UA = {"User-Agent": "nss1007/1.0"}
for i, (k, exp, det) in enumerate(keys):
    gate(f"wcs {i}")
    ck = f"{exp}_wfi{det:02d}"
    if ck in cache: continue
    raw = f"{W}/cache/tmp_wcs.asdf"
    ok = False
    for att in range(4):
        try:
            with requests.get(B + k, headers=UA, timeout=120) as r:
                r.raise_for_status()
            open(raw, "wb").write(r.content); ok = True; break
        except Exception as e:
            print("retry", k, att, repr(e)[:120], flush=True)
    if not ok: raise RuntimeError(k)
    with asdf.open(raw) as af:
        sreg = str(af["roman"]["meta"]["wcsinfo"]["s_region"])
    os.remove(raw)
    poly = parse_sregion(sreg)
    cache[ck] = dict(exp=exp, det=det, s_region=sreg, poly=poly)
    if i % 50 == 0:
        json.dump(cache, open(CACHE, "w")); print(i, ck, "nvtx", len(poly), flush=True)
json.dump(cache, open(CACHE, "w"))

polys = [dict(exp=v["exp"], det=v["det"], poly=[tuple(p) for p in v["poly"]], s_region=v["s_region"]) for v in cache.values()]
rows = []
for p in polys:
    a = np.array(p["poly"], float)
    rows.append(dict(exp=p["exp"], det=p["det"], filt="f213", n_vertices=len(p["poly"]),
                     ra_c=float(a[:,0].mean()), dec_c=float(a[:,1].mean()),
                     area_deg2=poly_area_deg2(p["poly"]), s_region=p["s_region"]))
fp = pd.DataFrame(rows).sort_values(["exp","det"])
fp.to_csv(f"{W}/footprint.csv", index=False)
print(f"polys={len(fp)} exps={fp.exp.nunique()} total_area_deg2={fp.area_deg2.sum():.4f}")

sys_s = pd.read_csv(f"{W}/nss_systems.csv", low_memory=False)
out = []
for _, s in sys_s.iterrows():
    infp, exp, det, edge, bbox = classify_one(float(s.ra_p), float(s.dec_p), polys)
    out.append(dict(source_id=s.n_source_id, ra_p=s.ra_p, dec_p=s.dec_p, in_footprint=infp,
                    fp_exp=exp, fp_det=det, edge_dist_arcsec=edge, edge_flag=bool(edge < 2.0),
                    bbox_cells=";".join(f"{e}|{d}" for e, d in bbox)))
odf = pd.DataFrame(out)
odf.to_csv(f"{W}/systems_fp.csv", index=False)
print(f"systems={len(odf)} in_footprint={int(odf.in_footprint.sum())}")
