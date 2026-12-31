"""Select transient point sources and link them. usage: run_search.py <table.npz> <near.npz> <out.json> [scramble seed]
Without a seed: the real data. Controls: seed 0 mirrors the whole sky east-west, so that every true motion runs the wrong way
for a bound orbit while all clustering of detections is kept; seed >= 1 shifts each epoch by its own 150-400 arcsec, in directions
60 degrees apart, which breaks links between epochs and keeps the density and the visit pattern."""
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from link import DIST as GRID, Linker  # noqa: E402

import os
EPS = [int(v) for v in os.environ.get("EPS", "0,1,2,3,4,5,6,7,8").split(",")]  # epochs that are linked; the others only veto fixed sources
NE = 11
CUT = dict(sn=4.5, near=0.15, gof0=2.2, gofsn=15.0, sharp=(-0.1, 1.12), semi=0.35, floor=0.009)


def select(T, near, c=CUT):
    sn = T["psf_flux"] / T["psf_flux_err"]
    return (sn > c["sn"]) & (near > c["near"]) & (T["psf_gof"] < c["gof0"] + (sn / c["gofsn"]) ** 2) & \
        np.isin(T["ep"], EPS) & (T["sharpness"] > c["sharp"][0]) & (T["sharpness"] < c["sharp"][1]) & (T["semimajor"] < c["semi"])


def linker(T, X, k):
    s = np.hypot(T["ra_psf_err"][k], T["dec_psf_err"][k]) / np.sqrt(2)
    return Linker(T["t"][k], T["x"][k], T["y"][k], s, T["psf_flux"][k], T["psf_flux_err"][k], T["img"][k], T["ep"][k],
                  np.array([e["t"] for e in X]), CUT["floor"])


def describe(L, T, k, ids, f, X):
    i = np.asarray(ids); g = np.where(k)[0][i]
    v = np.hypot(*(np.array([f[3], f[5]]) - 206264.8 / GRID[int(f[1])] * VE)) / 24
    return dict(n=len(i), epochs=sorted({int(e) for e in T["ep"][g]}), chi2=round(float(f[0]), 2), dof=2 * len(i) - 5, dist=round(float(GRID[int(f[1])]), 1),
                rate=round(float(v), 3), mag=[round(float(m), 2) for m in 31.4 - 2.5 * np.log10(T["psf_flux"][g])],
                x=round(float(T["x"][g].mean()), 2), y=round(float(T["y"][g].mean()), 2), rows=g.tolist(), ep=T["ep"][g].tolist(),
                det=[X[q]["det"] for q in T["img"][g]], sn=[round(float(a), 1) for a in T["psf_flux"][g] / T["psf_flux_err"][g]])


VE = np.zeros(2)
if __name__ == "__main__":
    Z = np.load(sys.argv[1]); T = {k: Z[k] for k in Z.files}; near = np.load(sys.argv[2])["near"]
    X = json.load(open(sys.argv[1].replace(".npz", "_exp.json")))
    k = select(T, near)
    nim = np.array([sum(e["epoch"] == j for e in X) for j in range(NE)])
    print("selected", int(k.sum()), "per image by epoch", np.round(np.bincount(T["ep"][k], minlength=NE) / np.maximum(nim, 1), 1), flush=True)
    if len(sys.argv) > 4:
        seed = int(sys.argv[4])
        if seed == 0:
            T["x"] = -T["x"]
        else:
            rng = np.random.default_rng(seed); ang = rng.uniform(0, 2 * np.pi) + rng.permutation(NE) * 2 * np.pi / NE
            rad = rng.uniform(150, 400, NE)
            T["x"] = T["x"] + (rad * np.cos(ang))[T["ep"]]; T["y"] = T["y"] + (rad * np.sin(ang))[T["ep"]]
    L = linker(T, X, k); t0 = time.time()
    VE[:] = L.vobs
    tr, out = L.run(); print("tracklets", len(tr), "chains", len(out), round(time.time() - t0, 1), "s")
    res = [describe(L, T, k, i, f, X) for i, f in out]
    json.dump(res, open(sys.argv[3], "w"))
    h = {}
    for r in res:
        key = (len(r["epochs"]), r["n"]); h[key] = h.get(key, 0) + 1
    print("(epochs, detections): count", sorted(h.items(), reverse=True))
    for r in sorted(res, key=lambda r: (-len(r["epochs"]), -r["n"]))[:25]:
        print(r["n"], r["epochs"], "chi2/dof %.1f/%d" % (r["chi2"], r["dof"]), "D", r["dist"], "rate", r["rate"], "mag", min(r["mag"]), max(r["mag"]), "xy", r["x"], r["y"])
