"""Fold the Gaia velocities using each model's own fitted outer motion."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from check import D, OUT, rv, rvcols, velocity_data, np, json

fits=json.loads((D/'results.json').read_text())['velocities']
t,v,e=velocity_data(rv)
ink,teal,rust="#152f46","#00776f","#be501c"
plt.rcParams.update({"text.color":ink,"axes.labelcolor":ink,"xtick.color":ink,
                     "ytick.color":ink,"font.size":12,"axes.spines.top":False,
                     "axes.spines.right":False,"axes.edgecolor":"#aabfc6"})
fig,axes=plt.subplots(2,1,figsize=(10,7.2),dpi=150)
fig.subplots_adjust(left=.116,right=.977,top=.855,bottom=.105,hspace=.44)
for ax,key,name in zip(axes,["short","listed"],["Short period","Near the catalog period"]):
    fit=fits[key]
    b=np.array(fit["coeff"])
    orbit=fit['orbit']
    y=v-b[0]-rvcols(t,OUT)@b[3:]
    p=orbit[0]
    ph=(t/p)%1
    u=np.linspace(0,1,1001)
    ax.axhline(0,c="#c3d2d7",lw=.9)
    ax.plot(u,rvcols(u*p,orbit)@b[1:3],color=ink,lw=1.9,label="Fitted inner orbit")
    for mask,color,marker,title in [(rv.sb1,teal,'o',"27 fitted velocities"),(~rv.sb1,rust,'D',"3 omitted velocities")]:
        ax.errorbar(ph[mask],y[mask],e[mask],fmt=marker,color=color,mec="white",mew=.8,
                    ms=8,capsize=2.5,elinewidth=1.5,label=title,zorder=4)
    ax.set(xlim=(0,1),ylim=(-13,13),yticks=[-10,-5,0,5,10],xticks=np.arange(0,1.01,.1))
    ax.grid(axis='y',alpha=.26)
    ax.set_title(f"{name}  ·  {p:.5f} d",loc="left",fontsize=14,weight="bold",pad=10,color=ink)
    ax.set_title(f"Fit RMS  {fit['rms']:.2f} km/s",loc="right",fontsize=13,pad=10,color=ink)
fig.legend(*axes[0].get_legend_handles_labels(),loc="upper center",bbox_to_anchor=(.535,.999),
           ncol=3,frameon=False,columnspacing=2,fontsize=12)
fig.text(.028,.48,"Inner radial velocity (km/s)",ha="center",va="center",rotation=90,fontsize=14)
axes[1].set_xlabel("Orbital phase measured from J2017.5",labelpad=8,fontsize=13)
fig.savefig('figure.webp',pil_kwargs={'quality':91})
