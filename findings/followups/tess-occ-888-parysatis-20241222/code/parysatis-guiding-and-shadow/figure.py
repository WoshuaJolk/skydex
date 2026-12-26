"""Plot measured rates and conditional predictions. Run after guide.py."""
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from PIL import Image
from io import BytesIO

ink, sub, green, orange, grid = "#172D43", "#4B6172", "#006D70", "#B43D1F", "#D8E0E4"
plt.rcParams.update({"font.size": 10, "text.color": ink, "axes.labelcolor": sub,
                     "xtick.color": sub, "ytick.color": sub, "axes.edgecolor": grid})
fig = plt.figure(figsize=(11.7, 5.35), dpi=146, facecolor="white")
fig.text(.045,.914,"A one-frame dip at the predicted Parysatis crossing",fontsize=19,weight="bold")
fig.text(.045,.85,"TESS sector 87     /     22 December 2024     /     Camera 1, CCD 3     /     200 s exposures",color=sub,fontsize=11)
a = fig.add_axes([.081,.253,.353,.444])
b = fig.add_axes([.634,.253,.322,.444])
fig.text(.045,.755,"The predicted exposure",fontsize=12.5,weight="bold")
fig.text(.51,.755,"How much starlight is missing?",fontsize=12.5,weight="bold")
def read(file):
    with open(file) as f:
        return list(csv.DictReader(f))
c = read("cadences.csv")
x = np.array([int(r["row"]) - 1833 for r in c])
flux = np.array([float(r["raw_e_s"]) for r in c])/1000
actual = flux[x==0].item()
missing = next(float(r["loss_e_s"]) for r in c if int(r["row"])==1833)
pred = actual + missing/1000
keep = (abs(x)<=6) & (x!=0)
a.scatter(x[keep],flux[keep],s=31,color=green,zorder=4)
u = np.array([-2,-1,1,2]); xs = np.linspace(-2,2,40)
co = np.polyfit(u,[flux[x==k].item() for k in u],3)
a.plot(xs,np.polyval(co,xs),ls="--",color=green,linewidth=1.3)
a.scatter([0],[pred],fc="white",edgecolor=green,linewidth=1.6,s=56,zorder=5)
a.plot([0,0],[actual,pred],color=orange,lw=1.6,zorder=3)
a.scatter([0],[actual],marker="D",color=orange,s=50,zorder=5)
a.text(.42,actual-.005,"229 e⁻/s",ha="left",va="center",color=orange,weight="bold")
a.text(-.55,pred+.025,"Interpolated",color=green,ha="right",va="bottom",fontsize=9)
a.set(xlim=(-6.65,6.65),ylim=(25.13,25.73),xticks=range(-6,7,2),yticks=[25.2,25.3,25.4,25.5,25.6,25.7])
a.set_xlabel("Exposure relative to FFI 1054002",labelpad=7)
a.set_ylabel("4 × 4 pixel total (10³ e⁻/s)",labelpad=8)
a.grid(axis="y",color=grid,lw=.7)
m = [r for r in read("guide_marginal.csv") if r["model"]=="guide"]
r = read("filters.csv")[0]
obs,noise = float(r["event_pct"]),float(r["mad_pct"])
labels = ["Measured","Sphere","5820, area","5821, area","5820, volume","5821, volume"]
intervals = [[obs-noise,obs,obs+noise]]
for key in ("sphere","5820_area","5821_area","5820_volume","5821_volume"):
    v = next(row for row in m if row["chord"]==key)
    intervals.append([float(v[k])*100 for k in ("q16","q50","q84")])
b.axvspan(obs-noise,obs+noise,color="#FAE8DF",zorder=0)
for i,(lo,mid,hi) in enumerate(intervals):
    color = orange if i==0 else green
    b.plot([lo,hi],[i,i],lw=2.4,color=color)
    b.scatter(mid,i,s=42,color=color,zorder=3,marker="D" if i==0 else "o")
    b.text(hi+.028,i,f"{mid:.2f}%",color=color,va="center",fontsize=9.5,weight="bold")
b.set(xlim=(1.10,2.17),ylim=(5.55,-.58),yticks=np.arange(6),yticklabels=labels,xticks=np.arange(1.2,2.11,.2))
b.xaxis.set_major_formatter(FuncFormatter(lambda x,_:f"{x:.1f}%"))
b.set_xlabel("Loss relative to the stationary star",labelpad=7)
b.grid(axis="x",color=grid,lw=.7)
for ax in [a,b]:
    ax.spines[["top","right","left"]].set_visible(False)
    ax.tick_params(length=0,pad=6)
    ax.set_axisbelow(True)
fig.text(.045,.091,"Orange gives the measured loss and robust control scatter. Green intervals cover the central 68% of guide-based simulations.",fontsize=9.4,color=sub)
fig.text(.045,.043,"DAMIT shapes use two scale choices at a fixed spin phase. The simulations omit full-exposure scatter and absolute clock errors.",fontsize=9.4,color=sub)
buf=BytesIO()
fig.savefig(buf,format="png")
Image.open(buf).convert("RGB").save("parysatis.webp",quality=90,method=6)
