"""TIC 440606996: eclipses predicted by the catalogue of IJspeert et al. (2021) compared with the public TESS QLP light curve of sector 11.
Raw data stay in memory. Also counts how many of the entry's systems are in that catalogue: audit.py headline121.csv"""
import sys, csv, io, json, urllib.request, urllib.parse
import numpy as np
from astropy.io import fits
get = lambda u: urllib.request.urlopen(u, timeout=60).read()
o = get("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/A%2BA/652/A120/eb-cat&-out.max=9999&-out=TIC,tsupcon,eclPer,DepthP").decode()
E = {int(p[0]): p[1:] for p in (l.split("\t") for l in o.splitlines()) if p[0].strip().isdigit()}
T = [int(r["tic"]) for r in csv.DictReader(open(sys.argv[1]))]; hit = [t for t in T if t in E]
print(len(E), "catalogue stars;", len(T), "systems in the entry; in both:", hit)
t0, p = float(E[440606996][0]), float(E[440606996][1]); print("IJspeert et al. 2021: T0 %.4f, P %.5f d" % (t0, p))
def mast(s, a): return json.loads(get("https://mast.stsci.edu/api/v0/invoke?request=" + urllib.parse.quote(json.dumps(dict(service=s, params=a, format="json")))))["data"]
Q = mast("Mast.Caom.Filtered", dict(columns="*", filters=[dict(paramName="target_name", values=["440606996"]), dict(paramName="provenance_name", values=["QLP"]), dict(paramName="sequence_number", values=[11])]))
F = [x["dataURI"] for x in mast("Mast.Caom.Products", dict(obsid=Q[0]["obsid"])) if x["dataURI"].endswith("llc.fits")]
d = fits.open(io.BytesIO(get("https://mast.stsci.edu/api/v0.1/Download/file?uri=" + F[0])))[1].data
f = d["KSPSAP_FLUX"] if "KSPSAP_FLUX" in d.names else d["SAP_FLUX"]; ok = (d["QUALITY"] == 0) & np.isfinite(f); t, y = d["TIME"][ok], f[ok] / np.median(f[ok])
W = [["predicted_btjd", "measured_btjd", "offset_h", "depth_ppm"]]
for k in range(-2, 7):
    c = t0 + k * p; i = abs(t - c) < .35; m = abs(t - c) < .2
    if m.sum() < 15 or (i & ~m).sum() < 6: continue
    z = np.clip(np.median(y[i & ~m]) - y[m], 0, None); tm = (z * t[m]).sum() / z.sum(); W.append([round(c, 3), round(tm, 3), round((tm - c) * 24, 2), int(1e6 * np.sort(z)[-4:].mean())])
csv.writer(open("sector11.csv", "w")).writerows(W); [print(*w) for w in W]
