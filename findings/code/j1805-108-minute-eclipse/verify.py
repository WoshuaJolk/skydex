"""Run with Python, NumPy, pandas, SciPy, Astropy, Matplotlib and Pillow."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from astropy.timeseries import LombScargle
from astropy.time import Time
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.constants import c
from astropy.utils import iers
import astropy.units as u
iers.conf.auto_download = False
root = Path(__file__).resolve().parent
phot = pd.read_csv(root / "photometry.csv")
def peak(data, weighted):
    ls = LombScargle(data.t.values, data.dm.values, data.err.values if weighted else None)
    f, y = ls.autopower(minimum_frequency=.05, maximum_frequency=100,
                         samples_per_peak=5, method="fast")
    center = f[y.argmax()]
    w = .35 / np.ptp(data.t)
    z = minimize_scalar(lambda v: -ls.power(v, method="cython"),
                        bounds=(center-w,center+w), method="bounded", options={"xatol":1e-11})
    return 1440 / z.x

g = phot[phot.band == "G"]
r = phot[phot.band == "zr"]
p = peak(g, True)
dips = g[g.dm > .6]
t0 = 58521.69617
print("Gaia weighted, without deep points, r unweighted, r weighted, r weighted trimmed (min)")
print(p, peak(g[g.dm.abs()<.5], True), peak(r, False), peak(r, True), peak(r[r.dm.abs()<.5], True))
print("G dips, cycle separation", dips.dm.values, np.ptp(dips.t)*1440/p)
assert abs(p-108.581763)<.00001 and len(dips)==2
obs = pd.read_csv(root / "epochs.csv", dtype={"oid":str})
unit = SkyCoord(271.464471,12.653932,unit="deg").cartesian.xyz.value
rows = []
for b, target in [("zg","537110300001504"),("zr","537210300032854")]:
    w = obs[obs.band==b]
    ref = w[w.oid!=target]
    z = np.sort(ref.mjd.values)
    z = z[np.r_[True,np.diff(z)>3/86400]]
    def near(a):
        return np.min(abs(z[:,None]-a.mjd.values[None,:]),axis=1)<3/86400
    n = sum(near(k) for _,k in ref.groupby("oid"))
    t = Time(z,format="mjd",scale="utc")
    tb = t.tdb.mjd + ((unit@get_body_barycentric("sun",t).xyz)/c).to_value(u.day)
    x = ((tb-t0)*1440+p/2)%p-p/2
    y = near(w[w.oid==target])
    rows.extend(zip([b]*len(t),z,tb,x,n,y))
a = pd.DataFrame(rows,columns="band mjd t offset n detected".split())
q = (a.offset>=0)&(a.offset<7)
a["parity"] = np.rint((a.t-t0)*1440/p).astype(int)%2
a["year"] = Time(a.t.values,format="mjd").datetime.astype("datetime64[Y]").astype(int)+1970
print(a.groupby(["band",q]).detected.agg(["sum","size"]))
print(a[q].groupby(["year","parity"]).detected.agg(["sum","size"]))
print("With at least two controls",sum(q&(a.n>=2)),sum(q&(a.n>=2)&a.detected))
assert q.sum()==80 and not a.detected[q].any()
assert (int(a.detected[~q].sum()), int((~q).sum())) == (777, 1201)
dt_min = np.ptp(dips.t.to_numpy()) * 1440
for cycles, expected in [(314, (50, 81)), (315, (0, 79)), (316, (61, 83))]:
    trial = dt_min / cycles
    inside = ((a.t - t0) * 1440 % trial) < 7
    counts = (int(a.detected[inside].sum()), int(inside.sum()))
    print("Trial cycles, minutes, detections and opportunities", cycles, trial, counts)
    assert counts == expected
def longest(x):
    ix = np.flatnonzero(a.detected.values[np.argsort(x)])
    return np.max(np.diff(np.r_[ix,ix[0]+len(x)]))-1
rng = np.random.default_rng(736)
days,grp = np.unique(np.floor(a.mjd),return_inverse=True)
x = a.offset.values
actual = longest(x)
sim = np.array([longest((x+rng.uniform(0,p,len(days))[grp])%p) for _ in range(10000)])
print("Longest gap in opportunities, shuffled maximum, exceedances",actual,sim.max(),sum(sim>=actual))
if "--plot" in sys.argv:
    import matplotlib.pyplot as plt
    fig,axes = plt.subplots(2,1,figsize=(8,6),layout="constrained")
    fig.suptitle("J1805+1239   |   A gap every 108.58 minutes",fontsize=16,weight="bold")
    af = pd.read_csv(root/"ingress.csv")
    for j,b in enumerate([axes[0]]):
        for i,row in af.iterrows():
            b.errorbar(np.arange(8)*4.86,[row[f"af{k}"] for k in range(1,9)],
                       yerr=[row[f"err{k}"] for k in range(1,9)],fmt="o-",capsize=3,
                       label=f"Gaia dip {i+1}",color=["#097a77","#ad4221"][i])
        b.set(xlabel="Seconds since first CCD",ylabel="Relative flux",ylim=(0,1.24))
        b.legend(frameon=False,ncol=2)
    b=axes[1]
    edges=np.arange(-22,23)
    for h,col,lab in [(a,"#c6d0df","Neighbor detected"),(a[a.detected],"#146983","Target also detected")]:
        b.bar(edges[:-1]+.5,np.histogram(h.offset,edges)[0],color=col,width=.85,label=lab)
    b.axvspan(0,7,color="#ac4822",alpha=.12)
    b.text(3.5,3,"0 / 80",ha="center",color="#8b3e1a",weight="bold")
    b.set(xlabel="Minutes from the first Gaia dip, folded at the Gaia period",ylabel="ZTF visits (g and r)",ylim=(0,b.get_ylim()[1]*1.25))
    b.legend(ncol=2,frameon=False)
    for b in axes: b.spines[["top","right"]].set_visible(False)
    fig.savefig(root.parents[1]/"assets"/root.name/"evidence.webp",dpi=160,pil_kwargs={"quality":88})
