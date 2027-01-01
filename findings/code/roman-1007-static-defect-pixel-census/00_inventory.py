import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import warnings; warnings.filterwarnings('ignore')
import sys, csv, math
sys.path.insert(0, 'code')
from s3util import get, ls
import asdf

WORK = "work/muse_1007hotpixels"
os.makedirs(f"{WORK}/wcs", exist_ok=True)

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return 0.0

def gate():
    L = load1()
    if L >= 48: print("GATE load>=48 never-start", L, flush=True); sys.exit(4)
    if L >= 40: print("GATE load>=40 wait", L, "exit3 (rerun resumes)", flush=True); sys.exit(3)

def wcs_row(exp, filt):
    dest = f"{WORK}/wcs/{exp}_wfi01_{filt}_wcs.asdf"
    if not os.path.exists(dest):
        gate()
        get(f"roman/public/1007/L2/{exp}_wfi01_{filt}_wcs.asdf", dest)
    with asdf.open(dest) as af:
        m = af["roman"]["meta"]
        return dict(exp=exp, filt=str(m["instrument"]["optical_element"]).lower(),
                    start=str(m["exposure"]["start_time"]),
                    exptime=float(m["exposure"]["effective_exposure_time"]),
                    ra=float(m["pointing"]["target_ra"]), dec=float(m["pointing"]["target_dec"]))

def main():
    _, keys = ls("roman/public/1007/L2/")
    cal = [k for k, _, _ in keys if k.endswith("_cal.asdf")]
    exps = sorted(set(k.split('/')[-1].split('_wfi')[0] for k in cal))
    exp_filt = {}
    for k in cal:
        base = k.split('/')[-1][:-len("_cal.asdf")]
        expdet, filt = base.rsplit("_", 1)
        exp = expdet.rsplit("_wfi", 1)[0]
        exp_filt[exp] = filt.lower()
    visits = sorted(set(e.rsplit("_", 1)[0] for e in exps))
    print("1007 L2 cal files", len(cal), "exposures", len(exps), "visits", len(visits), flush=True)
    # Audit: one wcs header per visit (_0001, wfi01). No SCI pixel content read.
    vrows = []
    for v in visits:
        e = v + "_0001"
        r = wcs_row(e, exp_filt[e]); r["visit"] = v; vrows.append(r)
    # Greedy clustering of visit centres (>0.01 deg from all centroids = new pointing),
    # then order pointings by (ra, dec) centroid. Same procedural rule as muse_1007cosmic.
    centroids = []; visit_pointing = {}
    for r in sorted(vrows, key=lambda t: (t["ra"], t["dec"])):
        best, bd = None, 1e9
        for i, c in enumerate(centroids):
            d = math.hypot(r["ra"] - c[0], r["dec"] - c[1])
            if d < bd: best, bd = i, d
        if best is None or bd > 0.01:
            centroids.append([r["ra"], r["dec"], [r["visit"]]]); visit_pointing[r["visit"]] = len(centroids) - 1
        else:
            centroids[best][2].append(r["visit"]); visit_pointing[r["visit"]] = best
            vs = centroids[best][2]
            members = [x for x in vrows if x["visit"] in vs]
            centroids[best][0] = sum(x["ra"] for x in members) / len(members)
            centroids[best][1] = sum(x["dec"] for x in members) / len(members)
    perm = sorted(range(len(centroids)), key=lambda i: (centroids[i][0], centroids[i][1]))
    remap = {old: new for new, old in enumerate(perm)}
    visit_pointing = {v: remap[p] for v, p in visit_pointing.items()}
    cents = [(centroids[old][0], centroids[old][1], len(centroids[old][2])) for old in perm]
    by_visit = {r["visit"]: r for r in vrows}
    print(f"pointings clustered: {len(cents)}", flush=True)
    for i, (ra, dec, nv) in enumerate(cents):
        print(f"pointing {i:02d} ra={ra:.6f} dec={dec:.6f} visits={nv}", flush=True)
    # Overlap audit quantities (metadata only).
    seps = []
    for i in range(len(cents)):
        for j in range(i + 1, len(cents)):
            seps.append((math.hypot(cents[i][0]-cents[j][0], cents[i][1]-cents[j][1]) * 3600, i, j))
    seps.sort()
    print("closest pointing-centre pairs (arcsec):", [(round(s,1), i, j) for s, i, j in seps[:5]], flush=True)
    # Same-pointing centre spread across filters (max pairwise within a pointing).
    spreads = []
    for p in range(len(cents)):
        mem = [by_visit[v] for v, pp in visit_pointing.items() if pp == p]
        mx = 0.0
        for a in range(len(mem)):
            for b in range(a+1, len(mem)):
                mx = max(mx, math.hypot(mem[a]["ra"]-mem[b]["ra"], mem[a]["dec"]-mem[b]["dec"]) * 3600)
        spreads.append(mx)
    print("within-pointing cross-filter centre spread arcsec: min/med/max",
          round(min(spreads),2), round(sorted(spreads)[len(spreads)//2],2), round(max(spreads),2), flush=True)
    # Frozen procedural selection (RULES.md written after this audit, before pixel counting):
    # pointings 0 and 16 (sorted centroids), filters f062/f146, all 18 detectors, repeats _0001.._0004.
    SEL_P, SEL_F = [0, 16], ["f062", "f146"]
    sel_exps = []
    for v in visits:
        p = visit_pointing[v]; f = exp_filt[v + "_0001"]
        if p in SEL_P and f in SEL_F:
            for rep in (1, 2, 3, 4):
                e = f"{v}_{rep:04d}"
                assert e in exp_filt, f"missing repeat {e}"
                sel_exps.append((p, f, rep, e))
    sel_exps.sort()
    assert len(sel_exps) == 16, f"expected 16 selected exposures, got {len(sel_exps)}"
    rows = []
    for p, f, rep, e in sel_exps:
        r = wcs_row(e, f)
        rows.append(dict(exp=e, visit=e.rsplit("_",1)[0], pointing=p, filt=f, repeat=rep,
                         exptime=r["exptime"], start=r["start"], ra=r["ra"], dec=r["dec"]))
        print("SELECTED", rows[-1], flush=True)
    # Within-cell repeat offsets (arcsec from repeat 1).
    for p in SEL_P:
        for f in SEL_F:
            cell = [r for r in rows if r["pointing"] == p and r["filt"] == f]
            offs = [round(math.hypot(r["ra"]-cell[0]["ra"], r["dec"]-cell[0]["dec"])*3600, 3) for r in cell]
            print(f"cell p{p:02d} {f} repeat offsets arcsec {offs} exptime {cell[0]['exptime']}", flush=True)
    with open(f"{WORK}/main_sample.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(f"{WORK}/inventory.txt", "w") as fh:
        fh.write(f"1007 L2 cal files {len(cal)} exposures {len(exps)} visits {len(visits)}\n")
        fh.write(f"pointings clustered {len(cents)}\n")
        for i, (ra, dec, nv) in enumerate(cents):
            fh.write(f"pointing {i:02d} ra={ra:.6f} dec={dec:.6f} visits={nv}\n")
        fh.write(f"closest pointing-centre pairs arcsec: {[(round(s,1), i, j) for s, i, j in seps[:5]]}\n")
        fh.write(f"within-pointing cross-filter centre spread arcsec min/med/max: "
                 f"{min(spreads):.2f} {sorted(spreads)[len(spreads)//2]:.2f} {max(spreads):.2f}\n")
        fh.write("selected (pointings 0 and 16 sorted by centroid, f062/f146, repeats _0001.._0004, all 18 detectors):\n")
        for r in rows: fh.write(str(r) + "\n")
    print("INVENTORY DONE n_sel_exp", len(rows), "detexp", len(rows) * 18, flush=True)

if __name__ == "__main__":
    main()
