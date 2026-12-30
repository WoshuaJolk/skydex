"""Mark 5: whole pictures, one at a time, measured and deleted.  pics.py GROUP SOURCE HOW_MANY FROM TO SEED OUT.jsonl
Asks catch-api.astro.umd.edu, sbnsurveys.astro.umd.edu or sbnarchive.psi.edu, and vizier.cfa.harvard.edu; one question at a time, 5 s apart. Prints no shift."""
import json, os, random, sys, time, urllib.parse, urllib.request, urllib.error, warnings; warnings.filterwarnings("ignore")
import numpy as np
from astropy.io import fits
from picture import stars, measure
UA = {"User-Agent": "research-client/1.0"}; bad = [0]
def get(u, to=None):
    time.sleep(5)
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=300) as r:
            if to is None: return r.read()
            with open(to, "wb") as f:
                while b := r.read(1 << 20): f.write(b)
            return to
    except urllib.error.HTTPError as e:
        print("answer", e.code, u[:120], flush=True)
        if e.code in (403, 429): raise SystemExit("refused, end")
    except Exception as e: print(type(e).__name__, u[:120], flush=True)
    bad[0] += 1
    if bad[0] >= 5: raise SystemExit("five failures, end")
def galactic(ra, de): a, d, p = np.radians(ra), np.radians(de), np.radians(27.12825); return np.degrees(np.arcsin(np.sin(d) * np.sin(p) + np.cos(d) * np.cos(p) * np.cos(a - np.radians(192.85948))))
DEC = {"atlas_haleakela": (-40, 80), "atlas_mauna_loa": (-40, 80), "atlas_rio_hurtado": (-80, 35), "atlas_sutherland": (-80, 35), "catalina_lemmon": (-25, 65)}
def middle(A, H, G, lo, hi):
    k = (G["Gmag"] >= lo) & (G["Gmag"] <= hi); G = {c: v[k] for c, v in G.items()}; yr, o = measure(A, H, G, 0.6 * float(H.get("SATURATE", 60000)))
    if len(o) < 300: return dict(useless="under 300 stars", stars=len(o))
    e, n = o[:, 1], o[:, 2]; k = np.ones(len(o), bool)
    for _ in range(8): m = np.array([e[k].mean(), n[k].mean()]); r = np.hypot(e - m[0], n - m[1]); s = np.sqrt((r[k] ** 2).mean() / 2); k = r < 3.5 * s
    ny, nx = A.shape; c = (np.minimum(o[:, 7] * 8 // ny, 7) * 8 + np.minimum(o[:, 6] * 8 // nx, 7)).astype(int); q = np.array([[e[k & (c == i)].mean(), n[k & (c == i)].mean()] for i in range(64) if (k & (c == i)).sum() >= 5])
    return dict(year=yr, stars=int(k.sum()), scatter=float(s), east=float(m[0]), north=float(m[1]), pm_east=float(o[k, 3].mean()), pm_north=float(o[k, 4].mean()), cells=len(q), err=float(np.sqrt(q.var(0).mean() / len(q)))) if s < 400 else dict(useless="scatter over 400 mas")
def main(group, source, many, a, b, seed, out):
    rng = random.Random(f"{seed} {group}"); cat = source.startswith("catalina"); lo, hi, box = (14.5, 17, 2.4) if cat else (13, 15, 5.6); done = 0
    old = [json.loads(l) for l in open(out)] if os.path.exists(out) else []; seen = {x["name"] for x in old}; done = sum(x["group"] == group and "useless" not in x for x in old)
    for t in range(1, 8 * int(many)):
        if done >= int(many): break
        s0, s1 = (np.sin(np.radians(x)) for x in DEC[source]); ra = rng.uniform(0, 360); de = float(np.degrees(np.arcsin(rng.uniform(s0, s1)))); pick = rng.random(); name = f"{group}-{t:03d}"
        if abs(galactic(ra, de)) < 20 or name in seen: continue
        r = get("https://catch-api.astro.umd.edu/fixed?" + urllib.parse.urlencode(dict(ra=f"{ra:.5f}", dec=f"{de:.5f}", sources=source, start_date=a, stop_date=b, radius=0)))
        d = sorted((x for x in (json.loads(r).get("data") or []) if x.get("archive_url")), key=lambda x: x["product_id"]) if r else []
        if not d: print(name, "no picture there", flush=True); continue
        x = d[int(pick * len(d))]; p = get(x["archive_url"], "now.fz")
        if p is None: continue
        try:
            with fits.open(p) as h:
                q = next(y for y in h if y.data is not None and y.data.ndim == 2); H = q.header; w = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?" + urllib.parse.urlencode({"-source": "I/355/gaiadr3", "-c": f"{float(H['CRVAL1']):.5f} {float(H['CRVAL2']):+.5f}", "-c.bd": f"{box}x{box}", "Gmag": f"{lo}..{hi}", "-out": "Source,RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag,RUWE", "-out.max": "200000"})
                s = get(w)
                if s is None: continue
                open("now.tsv", "wb").write(s); m = middle(q.data, H, stars("now.tsv"), lo, hi) | dict(ra=float(H["CRVAL1"]), dec=float(H["CRVAL2"]), refcat=str(H.get("WCSRFCAT", H.get("RP_ICDIR", ""))))
        except Exception as e: m = dict(useless=type(e).__name__ + " " + str(e)[:80])
        m |= dict(name=name, group=group, source=source, picture=x["product_id"], date=x["date"]); open(out, "a").write(json.dumps(m) + "\n"); done += "useless" not in m; print(name, x["date"][:10], m.get("stars"), "stars", m.get("useless", "scatter of one %.0f mas, middle +- %.0f" % (m.get("scatter", 0), m.get("err", 0))), time.strftime("%H:%M", time.gmtime()), flush=True)
    print(group, done, "pictures", flush=True)
if __name__ == "__main__": main(*sys.argv[1:])
