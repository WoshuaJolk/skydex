"""Draws the figure from times.csv and speeds.csv with the orbits in fit.py. usage: python figure.py OUTPUT.png"""
import sys,io,contextlib,numpy as np,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
with contextlib.redirect_stdout(io.StringIO()): import fit as F
from astropy.time import Time
t,e,deep,*_=F.star("TIC 265143271"); c=F.tau(t,**F.A0,amp=F.amp); n=F.count(t,e,deep,c,1.570,1.588,5e-7)[0][2]; p=F.lin(t,e,deep,n,c)[1]
shift=(t-np.column_stack([deep*1.,~deep*1.,n])@p)*1440; year=lambda x:Time(x+2457000,format="jd").jyear; g=np.linspace(1560,4260,900); x=F.x; INK,BLUE,GREY="#1d2430","#2b66c4","#9aa4b2"
plt.rcParams.update({"font.size":12,"axes.spines.top":False,"axes.spines.right":False,"axes.edgecolor":GREY,"text.color":INK,"axes.labelcolor":"#333c4b","xtick.color":"#333c4b","ytick.color":"#333c4b"})
f,(a,b)=plt.subplots(1,2,figsize=(14,5.4),gridspec_kw=dict(width_ratios=[1.5,1]))
a.plot(year(g),F.tau(g,**F.A0,amp=F.amp),color=INK,lw=2,label="Expected from Gaia's wide orbit and masses")
for k,m,l in ((deep,"o","Deep eclipses"),(~deep,"D","Shallow eclipses")): a.errorbar(year(t[k]),shift[k],e[k],fmt=m,ms=7,color=BLUE,mfc=BLUE if m=="o" else "white",label=l,zorder=3)
a.set(xlabel="Year",ylabel="Eclipses late (+) or early (-), minutes",ylim=(-22,24)); a.set_title("The eclipses run early and late on the wide orbit",loc="left",fontweight="bold"); a.legend(frameon=False,loc="upper right",fontsize=11)
r=F.rv-x[11]-F.vel(F.tv,x[5],x[9],*x[6:9]); u=np.linspace(0,1,400); z=F.REF+x[4]
b.plot(u,F.vel(z+u*x[0],*x[:5]),color=INK,lw=2,label=f"Fit: {x[1]:.1f} ± {F.er_[1]:.1f} km/s"); b.errorbar(((F.tv-z)/x[0])%1,r,F.er,fmt="o",ms=6,color=BLUE,label=f"Gaia DR4, {len(r)} speeds",zorder=3)
b.set(xlabel="Part of the 8.879-day orbit",ylabel="Bright star's speed (km/s)",xlim=(0,1)); b.set_title("An unseen star pulls the bright one",loc="left",fontweight="bold"); b.legend(frameon=False,loc="lower center",fontsize=11)
for q in (a,b): q.axhline(0,color=GREY,lw=1,zorder=0); q.grid(alpha=.25)
f.suptitle("TIC 265143271",x=.012,ha="left",fontweight="bold",fontsize=16); f.tight_layout(); f.savefig(sys.argv[1],dpi=150)
