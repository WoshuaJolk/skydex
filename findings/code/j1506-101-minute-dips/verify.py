"""Check the derived measurements and plot the Gaia and TESS phase curves."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

here = Path(__file__).resolve().parent
gaia = pd.read_csv(here / "gaia.csv")
timing = pd.read_csv(here / "timing.csv")
sectors = pd.read_csv(here / "sectors.csv")
days = pd.read_csv(here / "days.csv")
comp = pd.read_csv(here / "comparison.csv", dtype={"source_id": str})
bins = pd.read_csv(here / "bins.csv")
fast = sectors.cadence == 200
days = days[days.sector.isin(sectors.sector[fast])]
print("TESS samples", sectors.N.sum(), "at 200 s", sectors.N[fast].sum())
print("Four-harmonic sector periods, minutes", 1440 / sectors.f4[fast].to_numpy())
print("Target pixel is deepest:", (sectors.pixel[fast] == sectors.peak_pixel[fast]).sum())
print("Matched-day estimates (mean, SE, n)")
for values in [days.opposite-days.dip, days.odd-days.even]:
    print(values.mean(), values.sem(), values.count())
print("Other Gaia sources with deep dips:", (comp.dips_in > 0).sum()-1)
deep = gaia.dmag > .35
print("Deep Gaia points, maximum magnitude loss", deep.sum(), gaia.dmag.max())
for row in timing.itertuples():
    offset = (gaia.day * row.frequency - row.centre + .5) % 1 - .5
    print("TESS minutes, Gaia hits, largest offset", row.minutes,
          (offset[deep].abs() < .04).sum(), offset[deep].abs().max())

# Both panels use the original Gaia trial frequency. The three independent
# TESS predictions above use the TESS solutions without a Gaia phase shift.
phase = (gaia.day * 14.1394) % 1
s = bins.groupby("bin")[["count", "sum", "sq"]].sum()
n = s["count"]
mean = s["sum"] / n
se = np.sqrt((s.sq - n*mean**2) / (n-1) / n)
plt.rcParams.update({"font.size": 12, "axes.spines.top": False, "axes.spines.right": False,
                     "text.color": "#122b42", "axes.labelcolor": "#122b42",
                     "axes.edgecolor": "#9cabb6","xtick.color":"#40566b","ytick.color":"#40566b"})
fig, (a,b) = plt.subplots(2,1,sharex=True,figsize=(8.7,7.6))
fig.subplots_adjust(left=.135,right=.96,bottom=.125,top=.812,hspace=.32)
fig.text(.052,.93,"J1506−6503    /    One dip every 101.84 minutes",weight="bold",size=18)
fig.text(.053,.882,"The shaded windows are half a cycle apart. Only one contains a deep dip.",size=12)
for ax in [a,b]:
    ax.set_xlim(0,1)
    ax.axvspan(.0277,.1077,fc="#e4ebf2",lw=0)
    ax.axvspan(.5277,.6077,fc="#ffdfc6",lw=0)
    ax.grid(axis="y",color="#e2e7eb",lw=.8)
    ax.set_axisbelow(True)
a.scatter(phase,gaia.dmag,c=np.where(deep,"#bb471b","#204674"),s=23,edgecolors="white",lw=.5)
a.set_ylabel("G − median G (mag)")
a.set_ylim(1.19,-.4)
a.set_title("Gaia G    /    176 visits",loc="left",weight="bold",fontsize=13)
a.text(.98,.13,"8 dips deeper\nthan 0.35 mag",ha="right",va="center",color="#a33c15",transform=a.transAxes)
b.errorbar((s.index+.5)/100,mean,yerr=se,fmt="o",ms=3.9,lw=1,c="#00776c")
b.set_ylim(-3.14,1)
b.set_title("TESS    /    51,120 exposures in five sectors",loc="left",weight="bold",fontsize=13)
b.set_ylabel("Weighted flux change (e⁻/s)")
b.set_xlabel("Phase at 101.843 minutes")
b.set_xticks(np.arange(0,1.01,.1))
fig.text(.055,.028,"Gaia DR4 5872888635064556288     •     TIC 1123223292     •     ESA / DPAC and NASA / MAST",size=10,color="#415366")
out = here.parents[1] / "assets" / here.name
out.mkdir(exist_ok=True,parents=True)
fig.savefig(out / "fold.webp",dpi=154,pil_kwargs={"quality":88,"method":6})

