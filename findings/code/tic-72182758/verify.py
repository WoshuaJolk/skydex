"""Reproduce the Gaia velocity screen, event medians and image offsets with Python 3 and NumPy."""
import csv
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
def table(name):
    with (root/name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))
ep=table("ephemeris.csv")[0]
v=table("epochs.csv")
valid=[r for r in v if r["rv_validity_flag"]=="True" and r["rv"] and float(r["error"])>0]
assert len(valid)==int(ep["valid"])
print("Source table transit count, epoch rows, usable velocities",ep["rv_nb_transits"],len(v),len(valid))
time,rv,err=np.array([[float(r[k]) for k in ("time","rv","error")] for r in valid]).T
phase=((time-float(ep["gaia_epoch"]))/float(ep["gaia_period"]))%1
chart=np.array([[float(r[k]) for k in ("phase","velocity","error")] for r in table("chart.csv")])
assert np.allclose(chart,np.column_stack([phase,rv,err]),atol=1.e-7,rtol=0)
def fit(phase,rv,err):
    x=-np.sin(2*np.pi*phase)
    w=1/err**2
    u=x-np.average(x,weights=w)
    y=rv-np.average(rv,weights=w)
    k=(w*y*u).sum()/(w*u*u).sum()
    c2=(w*(y-k*u)**2).sum()
    return k,np.sqrt(max(1,c2/(len(x)-2))/(w*u*u).sum())
print("Gaia ephemeris. Signed coefficient and standard error (km/s)",fit(phase,rv,err))
alternate=((time-float(ep["tess_epoch"]))/float(ep["tess_period"]))%1
print("TESS ephemeris sensitivity check",fit(alternate,rv,err))
omit=[fit(*[np.delete(a,i) for a in [phase,rv,err]])[0] for i in range(len(phase))]
print("Leave-one-out coefficient range",min(omit),max(omit))
events=table("events.csv")
for q in (0,.5):
    rows=[r for r in events if float(r["phase"])==q]
    y=np.array([float(r["dep"]) for r in rows])
    parity=np.array([int(r["n"])%2 for r in rows])
    print("Phase, windows, positive, median ppt",q,len(y),sum(y>0),np.median(y))
    if q==0:
        rng=np.random.default_rng(20261229)
        def boot(v):
            return np.median(rng.choice(v,(10000,len(v))),axis=1)
        print("Odd minus even 95% interval, ppt",np.percentile(boot(y[parity==1])-boot(y[parity==0]),[2.5,97.5]))
        print("Median without largest dip",np.median(np.sort(y)[:-1]))
img=[float(r["offset_as"]) for r in table("images.csv")]
print("Image offsets, arcseconds",min(img),max(img))
