"""Direct, model-independent seasonal pulse phases and a folded validation plot."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator
from astropy.time import Time
from timing import REF, DAY, PULSE, wrap
from ground import Ground


def annual(source):
    # Combine edge fragments with the adjacent season. Preserve all individual
    # object x original season nuisance intercepts inside the combined bins.
    out = []
    for year, piece in source.groupby(source.season.clip(2019, 2025)):
        g = Ground(piece)
        fit = g.test(0.)
        omissions = np.array([Ground(piece[piece.night != day]).test(0.)["lag"]
                              for day in piece.night.unique()])
        error = wrap(omissions - fit["lag"]).std()*np.sqrt(len(omissions)-1)
        out.append(dict(year=year, n=g.n, t=g.t.mean(),
                        bjdt=REF+g.t.mean(), error=error, **fit))
    return pd.DataFrame(out)


def profile(source, model):
    # The profile has its own season/object zero points but no phase fit.
    # Means and uncertainty estimates are clustered by observing night.
    g = Ground(source)
    phase = ((g.t*DAY - np.polyval(model,g.t))/PULSE + .5) % 1 - .5
    brightness = 1e3*g.y
    out = []
    bins = np.linspace(-.5,.5,21)
    for lo,hi in zip(bins,bins[1:]):
        m = (phase >= lo) & (phase < hi)
        y = brightness[m]
        nights = g.nights[m]
        n_nights = len(np.unique(nights))
        bynight = np.bincount(nights,weights=y-y.mean())
        error = np.linalg.norm(bynight) / y.size * np.sqrt(n_nights/(n_nights-1))
        out.append((phase[m].mean(),y.mean(),error,y.size))
    return np.array(out)


def plot(rows, source, model, seasons, filename):
    bg = "#fcfaf6"
    text = "#182940"
    light = "#546579"
    blue = "#1651a1"
    gold = "#ba5018"
    plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":11,
        "text.color":text, "axes.labelcolor":text, "xtick.color":light,
        "ytick.color":light, "axes.spines.top":False, "axes.spines.right":False,
        "axes.spines.left":False, "axes.spines.bottom":False})
    fig = plt.figure(figsize=(8,8.1),facecolor=bg)
    ax = fig.add_axes([.124,.456,.834,.337],facecolor=bg)
    fold = fig.add_axes([.124,.101,.834,.202],facecolor=bg)
    fig.text(.055,.943,"V405 Aur",size=23,weight="bold")
    fig.text(.947,.947,"OPTICAL PULSE TIMING",size=11,color=light,ha="right",weight="bold")
    fig.text(.058,.896,"The 2022 pulse arrived 23.2 s earlier than predicted",size=14.4)
    fig.text(.058,.863,"by a constant period linking the 2019 and 2023 data.",size=14.4)
    select = rows[(rows.test=="SAP") & (rows["product"]!="59fast")]
    tim = select.t.to_numpy()
    convert = lambda t: Time(REF+t,format="jd",scale="tdb").decimalyear
    for a in (ax,fold):
        a.grid(axis="y",color="#dcdedc",lw=.8,zorder=0)
        a.set_axisbelow(True)
        a.tick_params(length=0,pad=6,labelsize=10)
    x = convert(tim)
    y = select.oc.to_numpy()
    data = seasons
    s = convert(data.t.to_numpy())
    ax.errorbar(s, data.lag, data.error, fmt="o", mfc=bg, mec=gold, ms=6,
                mew=1.5, ecolor=gold, elinewidth=1.3, capsize=3, zorder=4)
    t_grid = np.linspace(tim[0],tim[-1],200)
    ax.fill_between(convert(t_grid),np.polyval(model,t_grid),
                    np.interp(t_grid,tim[::2],y[::2]),color="#e0eaf3",zorder=1)
    ax.plot(x[::2],y[::2],color=light,lw=1.4,zorder=2)
    ax.vlines(x[1],y[1],np.interp(x[1],x[::2],y[::2]),
              colors=blue,linestyles="solid",lw=1.8,zorder=2)
    for i,(lo,hi) in enumerate([(source.t.min(),tim[0]), (tim[0],tim[2]),
                                (tim[2],source.t.max())]):
        t = np.linspace(lo,hi,301)
        ax.plot(convert(t),np.polyval(model,t),color=blue,lw=2.1,
                ls="solid" if i==1 else (0,(3,2)),zorder=3)
    ax.errorbar(x,y,select.e_oc,fmt="o",ms=8,mfc=blue,mec=bg,mew=1.3,zorder=5)
    for j,(dx,dy) in enumerate(((-.42,-24),(-.12,-25),(-.19,15))):
        ax.text(x[j]+dx,y[j]+dy,["S19","S59","S73"][j],
                size=10.5,color=blue,weight="bold")
    ax.set(xlim=(2018.1,2025.91),ylim=(-60,160),ylabel="Arrival residual  (s)")
    ax.yaxis.set_major_locator(MultipleLocator(40))
    ax.set_xticks(np.arange(2019,2026))
    handles = [Line2D([0],[0],marker='o',lw=2,color=blue,label="TESS quadratic"),
               Line2D([0],[0],marker='o',lw=0,color=gold,mfc=bg,mew=1.5,
                      label="ZTF seasons"),
               Line2D([0],[0],lw=1.4,color=light,label="Constant period")]
    ax.legend(handles=handles,ncol=1,frameon=False,loc="upper left",
              columnspacing=1.,fontsize=10,borderaxespad=.3)

    fig.text(.058,.356,"ZTF folded on the TESS prediction",size=14,weight="bold")
    fig.text(.95,.357,"1,414 exposures",size=11,color=light,ha="right")
    data = profile(source,model)
    fold.axvline(0,ls=(0,(4,3)),color=blue,lw=1.4,zorder=1)
    fold.errorbar(data[:,0],data[:,1],data[:,2],fmt="o",color=gold,ms=4.8,
                  elinewidth=1.3,capsize=2.5,zorder=3)
    fold.set(xlim=(-.52,.52),ylim=(-90,90),
             ylabel="Brightness  (mmag)", xlabel="Pulse phase  (cycles from predicted maximum)")
    fold.set_yticks([-60,-30,0,30,60])
    fold.set_xticks(np.linspace(-.5,.5,5))
    fig.savefig(filename,dpi=175,pil_kwargs={"quality":90,"method":6})
    plt.close(fig)
